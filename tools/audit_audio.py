"""
Deep audio integrity & runtime-coverage auditor for the Spanish DELE B2 platform.
Checks every MP3 clip in audio_jobs.json and every Gemini 3.8 demo WAV using ffmpeg:
  1. File existence & size > 400 bytes
  2. Full ffmpeg PCM decode (zero decode errors/corrupted frames)
  3. Waveform sanity: peak amplitude, RMS loudness, DC offset, clipping check
  4. Duration sanity vs Spanish character count (catches truncated or looped/glitched clips)
  5. 100% runtime hash coverage: verifies audio_index.json matches build_audio_jobs.mjs & common.js
"""
import array
import concurrent.futures
import hashlib
import json
import math
import pathlib
import re
import subprocess
import sys
import wave

import imageio_ffmpeg

ROOT = pathlib.Path(__file__).resolve().parents[2]
WEB_DIR = ROOT / "web" / "spanish"
DATA_DIR = WEB_DIR / "data"
AUDIO_DIR = WEB_DIR / "audio"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

SR = 24000


def decode_with_ffmpeg(path: pathlib.Path) -> tuple[bool, str, bytes]:
    cmd = [
        FFMPEG,
        "-v", "error",
        "-i", str(path),
        "-ac", "1",
        "-ar", str(SR),
        "-f", "s16le",
        "-",
    ]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.stderr.decode("utf-8", "ignore").strip()
    if p.returncode != 0 or err:
        return False, f"ffmpeg error (rc={p.returncode}): {err[:160]}", b""
    return True, "", p.stdout


def analyze_pcm(pcm: bytes) -> dict:
    n = len(pcm) // 2
    if n == 0:
        return {"dur": 0.0, "peak": 0.0, "rms": 0.0, "dc": 0.0, "clipped": 0}
    s = array.array("h")
    s.frombytes(pcm[: n * 2])
    mean = sum(s) / n / 32768.0
    peak = max(abs(x) for x in s) / 32768.0
    sq_sum = 0.0
    clipped = 0
    for x in s:
        v = x / 32768.0
        sq_sum += v * v
        if abs(x) >= 32760:
            clipped += 1
    rms = math.sqrt(sq_sum / n)
    return {
        "dur": n / float(SR),
        "peak": peak,
        "rms": rms,
        "dc": abs(mean),
        "clipped": clipped,
        "samples": n,
    }


def check_job(job: dict) -> dict | None:
    rel = job["f"]
    p = AUDIO_DIR / rel
    text = job["t"]
    if not p.exists():
        return {"file": rel, "text": text, "voice": job["v"], "issue": "MISSING"}
    sz = p.stat().st_size
    if sz < 500:
        return {"file": rel, "text": text, "voice": job["v"], "issue": f"TOO_SMALL ({sz}B)"}
    ok, err, pcm = decode_with_ffmpeg(p)
    if not ok:
        return {"file": rel, "text": text, "voice": job["v"], "issue": err}
    m = analyze_pcm(pcm)
    dur = m["dur"]
    char_len = len(re.sub(r"\s+", "", text))
    # Duration heuristics:
    # - Very short single words/numbers ("y", "en", "a", "un") can be ~0.35-0.9s
    # - Long sentences (>40 chars) should be > 1.8s and < char_len * 0.22 + 3.0s
    min_dur = 0.28 if char_len <= 4 else max(0.38, char_len * 0.032)
    max_dur = max(3.5, char_len * 0.24 + 3.5)
    issues = []
    if m["peak"] < 0.04:
        issues.append(f"LOW_PEAK({m['peak']:.3f})")
    if m["rms"] < 0.008:
        issues.append(f"LOW_RMS({m['rms']:.4f})")
    if m["dc"] > 0.03:
        issues.append(f"HIGH_DC({m['dc']:.4f})")
    if dur < min_dur:
        issues.append(f"TOO_SHORT({dur:.2f}s < {min_dur:.2f}s for {char_len}ch)")
    if dur > max_dur:
        issues.append(f"TOO_LONG({dur:.2f}s > {max_dur:.2f}s for {char_len}ch)")
    if m["clipped"] > max(40, int(m["samples"] * 0.005)):
        issues.append(f"CLIPPING({m['clipped']} samples)")
    if issues:
        return {
            "file": rel,
            "text": text,
            "voice": job["v"],
            "dur": round(dur, 2),
            "peak": round(m["peak"], 3),
            "rms": round(m["rms"], 4),
            "issue": "; ".join(issues),
        }
    return None


def main():
    jobs_payload = json.loads((DATA_DIR / "audio_jobs.json").read_text(encoding="utf-8"))
    index_payload = json.loads((DATA_DIR / "audio_index.json").read_text(encoding="utf-8"))
    jobs = jobs_payload["jobs"]
    dirs = index_payload["dirs"]
    files_es = index_payload["files"]
    files_mx = index_payload.get("mx", {})

    # 1. Verify hash & index consistency
    hash_mismatches = []
    for j in jobs:
        expected_h = hashlib.sha1(f"f|{j['t']}".encode("utf-8")).hexdigest()[:16]
        if j["h"] != expected_h:
            hash_mismatches.append((j["f"], j["h"], expected_h))
        idx_map = files_mx if j["c"].startswith("latam/") else files_es
        rec = idx_map.get(j["h"])
        if not rec or dirs[rec[0]] != j["c"] or rec[1] != j["s"]:
            hash_mismatches.append((j["f"], "INDEX_MISS", j["h"]))

    # 2. Check for orphan MP3 files on disk not referenced in audio_jobs.json
    job_set = {j["f"].replace("\\", "/") for j in jobs}
    disk_mp3s = {
        p.relative_to(AUDIO_DIR).as_posix()
        for p in AUDIO_DIR.rglob("*.mp3")
    }
    orphans = sorted(disk_mp3s - job_set)

    # 3. Full ffmpeg decode & waveform audit of all MP3s in parallel
    print(f"Auditing {len(jobs)} MP3 clips via ffmpeg ({FFMPEG})...", flush=True)
    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(check_job, jobs):
            if res:
                failures.append(res)

    # 4. Audit Gemini 3.8 demo WAVs
    gemini_dir = AUDIO_DIR / "gemini"
    wav_failures = []
    wav_ok = []
    for name in ["demo_kore.wav", "demo_orus.wav", "demo_zephyr.wav", "demo_charon.wav"]:
        wp = gemini_dir / name
        if not wp.exists():
            wav_failures.append((name, "MISSING"))
            continue
        ok, err, pcm = decode_with_ffmpeg(wp)
        if not ok:
            wav_failures.append((name, err))
            continue
        m = analyze_pcm(pcm)
        if m["dur"] < 1.2 or m["dur"] > 6.5 or m["peak"] < 0.2 or m["rms"] < 0.02 or m["dc"] > 0.02:
            wav_failures.append((name, f"BAD_WAVEFORM dur={m['dur']:.2f}s peak={m['peak']:.2f} rms={m['rms']:.3f} dc={m['dc']:.4f}"))
        else:
            wav_ok.append((name, round(m["dur"], 2), round(m["peak"], 2), round(m["rms"], 3)))

    print("\n=== SPANISH AUDIO DEEP AUDIT REPORT ===")
    print(f"Total MP3 clips audited : {len(jobs)}")
    print(f"Hash / index mismatches : {len(hash_mismatches)}")
    print(f"Orphan MP3 files on disk: {len(orphans)}")
    print(f"MP3 decode/audio issues : {len(failures)}")
    print(f"Gemini demo WAVs OK     : {len(wav_ok)}/4")
    for w in wav_ok:
        print(f"  [WAV OK] {w[0]}: dur={w[1]}s peak={w[2]} rms={w[3]}")
    if wav_failures:
        print("Gemini demo WAV issues:")
        for wf in wav_failures:
            print("  [WAV FAIL]", wf)
    if hash_mismatches:
        print("Hash/index mismatches (first 15):")
        for hm in hash_mismatches[:15]:
            print(" ", hm)
    if orphans:
        print("Orphan MP3s (first 15):")
        for o in orphans[:15]:
            print(" ", o)
    if failures:
        print("MP3 failures (first 30):")
        for f in failures[:30]:
            print(" ", json.dumps(f, ensure_ascii=False))

    out_report = ROOT / "tools" / "spanish" / "_audit_report.json"
    out_report.write_text(
        json.dumps(
            {
                "total": len(jobs),
                "hash_mismatches": hash_mismatches,
                "orphans": orphans,
                "failures": failures,
                "wav_ok": wav_ok,
                "wav_failures": wav_failures,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Saved detailed JSON report -> {out_report}")
    if hash_mismatches or wav_failures or failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
