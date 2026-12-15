#!/usr/bin/env python3
"""Lossless MP3 trailing-silence trimmer for Spanish studio Neural audio (es-ES-ElviraNeural).

Zero re-encoding, 100% bit-identical speech waveform prefix:
edge-tts emits uniform 144-byte MPEG-2 Layer 3 (24kHz mono, 48kbps) frames.
"""
import json
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WEB_DIR = os.path.join(ROOT, "web", "spanish")
DATA_JOBS = os.path.join(WEB_DIR, "data", "audio_jobs.json")
AUDIO_DIR = os.path.join(WEB_DIR, "audio")

FRAME_SIZE = 144
MIN_VOICED_GAIN = 142
TAIL_SAFETY_FRAMES = 5  # 120 ms natural decay tail


def trim_mp3_trailing_silence(raw: bytes, min_gain: int = MIN_VOICED_GAIN, tail_frames: int = TAIL_SAFETY_FRAMES) -> bytes:
    n = len(raw)
    if n < FRAME_SIZE * 10 or n % FRAME_SIZE != 0:
        return raw
    nf = n // FRAME_SIZE
    last_voiced = -1
    for i in range(nf):
        off = i * FRAME_SIZE
        if raw[off] != 0xFF or raw[off + 1] != 0xF3 or (raw[off + 2] & 0xFC) != 0x64:
            return raw
        bits = int.from_bytes(raw[off + 4 : off + 13], "big")
        part2_3_len = (bits >> 51) & 0xFFF
        global_gain = (bits >> 34) & 0xFF
        if part2_3_len > 0 and global_gain >= min_gain:
            last_voiced = i
    if last_voiced < 0:
        return raw
    keep_frames = min(nf, last_voiced + 1 + tail_frames)
    keep_frames = max(keep_frames, min(nf, 18))
    return raw[: keep_frames * FRAME_SIZE]


def audit_audio():
    spec = json.load(open(DATA_JOBS, encoding="utf-8"))
    jobs = spec["jobs"]
    cat_stats = defaultdict(lambda: {"count": 0, "bytes": 0})
    missing = 0
    for j in jobs:
        fp = os.path.join(AUDIO_DIR, j["f"].replace("/", os.sep))
        if not os.path.exists(fp):
            missing += 1
            continue
        sz = os.path.getsize(fp)
        cat_stats[j["c"]]["count"] += 1
        cat_stats[j["c"]]["bytes"] += sz
    total_bytes = sum(v["bytes"] for v in cat_stats.values())
    print(f"=== Spanish Studio Audio Audit ({len(jobs)} jobs, missing={missing}) ===")
    for cat in spec["dirs"]:
        st = cat_stats[cat]
        print(f"  {cat:14s}: {st['count']:4d} clips | {st['bytes']/1048576:6.2f} MiB")
    print(f"  TOTAL         : {len(jobs)-missing} clips | {total_bytes/1048576:.2f} MiB")


if __name__ == "__main__":
    audit_audio()
