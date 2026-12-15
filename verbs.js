/* 西語 DELE B2 學習站 — 動詞分類與 8 大核心時態活用引擎（比照日檢站 verbs.js）
 * 提供：精準分類（-ar / -er / -ir 規則、語幹變化 e→ie / o→ue / e→i / u→ue、不規則、反身動詞）、
 * 8 種 DELE 核心活用（現在式 yo / él、簡單過去 yo / él、過去未完成 yo、未來式 yo、現在虛擬式 yo、過去分詞／現在分詞）、
 * 例句與防混淆陷阱選項的活用測驗。 */
(function (g) {
  "use strict";

  /* 完全／高頻不規則動詞表：[pres1, pres3, pret1, pret3, imp1, fut1, subj1, part, ger, rule] */
  const IRREG = {
    ser: ["soy", "es", "fui", "fue", "era", "seré", "sea", "sido", "siendo", "完全不規則動詞：簡單過去與 ir 同形（fui/fue），未完成過去為 era，現在虛擬式為 sea。"],
    estar: ["estoy", "está", "estuve", "estuvo", "estaba", "estaré", "esté", "estado", "estando", "高頻不規則：現在式 yo→estoy，簡單過去語幹 estuv-（無重音），現在虛擬式 esté。"],
    ir: ["voy", "va", "fui", "fue", "iba", "iré", "vaya", "ido", "yendo", "完全不規則：現在式 voy/va，簡單過去 fui/fue，未完成 iba，虛擬式 vaya，分詞 yendo。"],
    hay: ["hay", "hay", "hubo", "hubo", "había", "habrá", "haya", "habido", "habiendo", "無人稱存在動詞（haber）：各時態固定用第三人稱單數（hay / hubo / había / habrá / haya）。"],
    tener: ["tengo", "tiene", "tuve", "tuvo", "tenía", "tendré", "tenga", "tenido", "teniendo", "雙重變化：-go 動詞（tengo）＋ e→ie（tiene），簡單過去 tuv-，未來式 tendr-，虛擬式 tenga。"],
    sostener: ["sostengo", "sostiene", "sostuve", "sostuvo", "sostenía", "sostendré", "sostenga", "sostenido", "sosteniendo", "tener 衍生複合動詞，完全套用 tener 規則（sostengo / sostuve / sostendré / sostenga）。"],
    hacer: ["hago", "hace", "hice", "hizo", "hacía", "haré", "haga", "hecho", "haciendo", "核心不規則：yo→hago，簡單過去 hic-（第三人稱 hizo），未來式 har-，過去分詞 hecho。"],
    poner: ["pongo", "pone", "puse", "puso", "ponía", "pondré", "ponga", "puesto", "poniendo", "核心不規則：yo→pongo，簡單過去 pus-，未來式 pondr-，過去分詞 puesto。"],
    proponer: ["propongo", "propone", "propuse", "propuso", "proponía", "propondré", "proponga", "propuesto", "proponiendo", "poner 衍生複合動詞，套用 poner 規則（propongo / propuse / propondré / propuesto）。"],
    suponer: ["supongo", "supone", "supuse", "supuso", "suponía", "supondré", "suponga", "supuesto", "suponiendo", "poner 衍生複合動詞，套用 poner 規則（supongo / supuse / supondré / supuesto）。"],
    poder: ["puedo", "puede", "pude", "pudo", "podía", "podré", "pueda", "podido", "pudiendo", "o→ue ＋不規則：簡單過去 pud-，未來式 podr-，現在分詞 pudiendo。"],
    querer: ["quiero", "quiere", "quise", "quiso", "quería", "querré", "quiera", "querido", "queriendo", "e→ie ＋不規則：簡單過去 quis-，未來式 querr-（雙 r）。"],
    saber: ["sé", "sabe", "supe", "supo", "sabía", "sabré", "sepa", "sabido", "sabiendo", "核心不規則：現在式 yo→sé，簡單過去 sup-（得知），未來式 sabr-，虛擬式 sepa。"],
    salir: ["salgo", "sale", "salí", "salió", "salía", "saldré", "salga", "salido", "saliendo", "-go 動詞＋未來式不規則：現在式 salgo，虛擬式 salga，未來式 saldré。"],
    traer: ["traigo", "trae", "traje", "trajo", "traía", "traeré", "traiga", "traído", "trayendo", "-igo 動詞：現在式 traigo，簡單過去語幹 traj-，虛擬式 traiga，分詞 trayendo。"],
    ver: ["veo", "ve", "vi", "vio", "veía", "veré", "vea", "visto", "viendo", "單音節不規則：yo→veo，簡單過去 vi/vio（無重音），未完成 veía，過去分詞 visto。"],
    leer: ["leo", "lee", "leí", "leyó", "leía", "leeré", "lea", "leído", "leyendo", "母音相鄰 i→y 變化：簡單過去第三人稱 leyó，現在分詞 leyendo，過去分詞帶重音 leído。"],
    conducir: ["conduzco", "conduce", "conduje", "condujo", "conducía", "conduciré", "conduzca", "conducido", "conduciendo", "-ducir 規則：現在式 yo→conduzco（虛擬式 conduzca），簡單過去語幹 conduj-。"],
    freír: ["frío", "fríe", "freí", "frió", "freía", "freiré", "fría", "frito", "friendo", "e→í 變化＋不規則分詞：現在式 frío/fríe，簡單過去 frió，常用過去分詞 frito。"],
    dormir: ["duermo", "duerme", "dormí", "durmió", "dormía", "dormiré", "duerma", "dormido", "durmiendo", "-ir 動詞 o→ue / o→u：現在式 duermo，簡單過去第三人稱 durmió，分詞 durmiendo。"],
    abrir: ["abro", "abre", "abrí", "abrió", "abría", "abriré", "abra", "abierto", "abriendo", "一般時態依規則 -ir 變化，但過去分詞為不規則 abierto。"],
    escribir: ["escribo", "escribe", "escribí", "escribió", "escribía", "escribiré", "escriba", "escrito", "escribiendo", "一般時態依規則 -ir 變化，但過去分詞為不規則 escrito。"],
    volver: ["vuelvo", "vuelve", "volví", "volvió", "volvía", "volveré", "vuelva", "vuelto", "volviendo", "語幹變化 o→ue，且過去分詞為不規則 vuelto。"],
    devolver: ["devuelvo", "devuelve", "devolví", "devolvió", "devolvía", "devolveré", "devuelva", "devuelto", "devolviendo", "volver 衍生動詞：語幹 o→ue（devuelvo），過去分詞不規則 devuelto。"],
    jugar: ["juego", "juega", "jugué", "jugó", "jugaba", "jugaré", "juegue", "jugado", "jugando", "唯一 u→ue 語幹變化＋ -gar 拼字變化（jugué / juegue）。"],
    soler: ["suelo", "suele", "solí", "solió", "solía", "soleré", "suela", "solido", "soliendo", "o→ue 習慣動詞（常接原形動詞），實際溝通主要使用現在式（suelo）與未完成過去（solía）。"]
  };

  /* 語幹變化分類 */
  const STEM_E_IE = new Set(["cerrar", "empezar", "nevar", "entender", "perder", "encender", "defender", "sentir", "preferir", "hervir", "invertir", "arrepentir"]);
  const STEM_O_UE = new Set(["llover", "recordar", "costar", "acostar", "acordar", "probar", "doler", "demostrar", "comprobar"]);
  const STEM_E_I = new Set(["pedir", "despedir", "rendir"]);
  const ZCO_VERBS = new Set(["conocer", "reconocer", "nacer", "crecer", "parecer"]);
  const IAR_ACCENT = new Set(["enviar", "confiar"]);
  const IMPERSONAL = new Set(["hay", "llover", "nevar"]);
  const GUSTAR_TYPE = new Set(["gustar", "encantar", "doler"]);

  function replaceLast(str, from, to) {
    const i = str.lastIndexOf(from);
    return i < 0 ? str : str.slice(0, i) + to + str.slice(i + from.length);
  }

  /* 拆解詞條（處理反身 -se 與後方介系詞 de / a / en / + inf.） */
  function parseVerb(w) {
    if (!w || w.r !== "v.") return null;
    const raw = String(w.e || "").trim();
    if (!raw) return null;
    if (raw === "hay") return { raw, base: "hay", refl: false, prep: "", end: "er" };
    const m = /^([a-záéíóúüñ]+)(?:\s+(.*))?$/i.exec(raw);
    if (!m) return null;
    const head = m[1].toLowerCase();
    const prep = (m[2] || "").trim();
    const refl = /(ar|er|ir|ír)se$/.test(head);
    const base = refl ? head.slice(0, -2) : head;
    const end = /ar$/.test(base) ? "ar" : /er$/.test(base) ? "er" : /(ir|ír)$/.test(base) ? "ir" : "";
    if (!end) return null;
    return { raw, base, refl, prep, end };
  }

  /* 拼字變化（-car/-gar/-zar/-cer） */
  function orthoBeforeE(stem, end) {
    if (end !== "ar") return stem;
    if (stem.endsWith("c")) return stem.slice(0, -1) + "qu";
    if (stem.endsWith("g")) return stem.slice(0, -1) + "gu";
    if (stem.endsWith("z")) return stem.slice(0, -1) + "c";
    return stem;
  }

  function addRefl(form, pron, refl) {
    return refl ? pron + " " + form : form;
  }

  function classify(w) {
    const p = parseVerb(w);
    if (!p) return null;
    const { base, refl, end } = p;
    let group = end === "ar" ? 1 : 2; // 1: -ar, 2: -er/-ir, 3: 語幹/不規則
    let kind = "reg-" + end;
    let shortGroup = `規則 -${end}`;
    let subLabel = `-${end} 結尾`;
    if (IRREG[base]) {
      group = 3; kind = "irreg"; shortGroup = "不規則動詞";
      subLabel = IMPERSONAL.has(base) ? "無人稱不規則" : `高頻不規則（-${end}）`;
    } else if (STEM_E_IE.has(base)) {
      group = 3; kind = "stem"; shortGroup = "語幹 e→ie";
      subLabel = end === "ir" ? "-ir 雙重變化（e→ie / e→i）" : `-${end} 語幹變化（e→ie）`;
    } else if (STEM_O_UE.has(base)) {
      group = 3; kind = "stem"; shortGroup = "語幹 o→ue";
      subLabel = IMPERSONAL.has(base) ? "無人稱 o→ue" : `-${end} 語幹變化（o→ue）`;
    } else if (STEM_E_I.has(base)) {
      group = 3; kind = "stem"; shortGroup = "語幹 e→i";
      subLabel = "-ir 語幹變化（e→i）";
    } else if (ZCO_VERBS.has(base)) {
      group = 3; kind = "irreg"; shortGroup = "-zco 動詞";
      subLabel = "yo→-zco・虛擬式同步";
    } else if (base === "convencer") {
      group = 3; kind = "irreg"; shortGroup = "c→z 拼字";
      subLabel = "子音＋-cer（yo→-zo）";
    } else if (IAR_ACCENT.has(base)) {
      group = 1; kind = "reg-ar"; shortGroup = "-iar 重音";
      subLabel = "-iar 變位重音（-ío）";
    } else if (base === "prohibir") {
      group = 2; kind = "reg-ir"; shortGroup = "重音 -ir";
      subLabel = "變位重音（prohíbo）";
    } else if (end === "ar" && /(car|gar|zar)$/.test(base)) {
      group = 1; kind = "reg-ar"; shortGroup = `規則 -ar`;
      subLabel = base.endsWith("car") ? "-car（c→qu）" : base.endsWith("gar") ? "-gar（g→gu）" : "-zar（z→c）";
    }
    return { ...p, group, kind, shortGroup, subLabel, reflTag: refl ? "反身 -se" : "" };
  }

  /* 計算單一動詞的 8 大核心變位 */
  function buildRawForms(cls) {
    const { base, end } = cls;
    if (IRREG[base]) {
      const [p1, p3, i1, i3, imp1, f1, s1, pt, gr, rule] = IRREG[base];
      return { p1, p3, i1, i3, imp1, f1, s1, pt, gr, rule };
    }
    const stem = base.slice(0, -2);
    let boot = stem;
    let pret3Stem = stem;
    let gerStem = stem;
    let rule = end === "ar"
      ? "規則 -ar 動詞：現在式 -o / -a，簡單過去 -é / -ó，未完成 -aba，未來式原形＋-é，現在虛擬式改用 -e。"
      : end === "er"
        ? "規則 -er 動詞：現在式 -o / -e，簡單過去 -í / -ió，未完成 -ía，未來式原形＋-é，現在虛擬式改用 -a。"
        : "規則 -ir 動詞：現在式 -o / -e，簡單過去 -í / -ió，未完成 -ía，未來式原形＋-é，現在虛擬式改用 -a。";

    if (STEM_E_IE.has(base)) {
      boot = replaceLast(stem, "e", "ie");
      if (end === "ir") {
        pret3Stem = replaceLast(stem, "e", "i");
        gerStem = pret3Stem;
        rule = "-ir 語幹變化：現在式與虛擬式單數 e→ie，簡單過去第三人稱與現在分詞 e→i。";
      } else {
        rule = `-${end} 語幹變化：靴型人稱（yo/tú/él/ellos）e→ie，簡單過去與未完成維持原語幹。`;
      }
    } else if (STEM_O_UE.has(base)) {
      boot = replaceLast(stem, "o", "ue");
      rule = `-${end} 語幹變化：靴型人稱（yo/tú/él/ellos）o→ue，簡單過去與未完成維持原語幹。`;
    } else if (STEM_E_I.has(base)) {
      boot = replaceLast(stem, "e", "i");
      pret3Stem = boot;
      gerStem = boot;
      rule = "-ir 語幹變化（e→i）：現在式靴型、簡單過去第三人稱、虛擬式與現在分詞全部 e→i。";
    } else if (IAR_ACCENT.has(base)) {
      boot = stem.slice(0, -1) + "í";
      rule = "-iar 重音變化：現在式與虛擬式靴型人稱 i 加重音符號（-ío / -ía / -íe）。";
    } else if (base === "prohibir") {
      boot = replaceLast(stem, "i", "í");
      rule = "母音分讀重音：靴型人稱 i 加重音符號（prohíbo / prohíbe / prohíba）。";
    }

    let p1 = boot + "o";
    let p3 = boot + (end === "ar" ? "a" : "e");
    let i1 = orthoBeforeE(stem, end) + (end === "ar" ? "é" : "í");
    let i3 = pret3Stem + (end === "ar" ? "ó" : "ió");
    let imp1 = stem + (end === "ar" ? "aba" : "ía");
    let f1 = base + "é";
    let s1 = orthoBeforeE(boot, end) + (end === "ar" ? "e" : "a");
    let pt = stem + (end === "ar" ? "ado" : "ido");
    let gr = gerStem + (end === "ar" ? "ando" : "iendo");

    if (ZCO_VERBS.has(base)) {
      const zStem = stem.slice(0, -1) + "zc";
      p1 = zStem + "o";
      s1 = zStem + "a";
      rule = "-cer/-cir（母音前）規則：現在式 yo→-zco，現在虛擬式全部跟隨 yo 語幹變成 -zca。";
    } else if (base === "convencer") {
      const zStem = stem.slice(0, -1) + "z";
      p1 = zStem + "o";
      s1 = zStem + "a";
      rule = "子音＋-cer 拼字保持發音：在 o / a 前 c→z（convenzo / convenza）。";
    } else if (end === "ar" && /(car|gar|zar)$/.test(base)) {
      const tag = base.endsWith("car") ? "c→qu" : base.endsWith("gar") ? "g→gu" : "z→c";
      rule = `規則 -ar ＋拼字變化（${tag}）：在 e 前改變拼字以維持原發音（簡單過去 yo：${i1}；虛擬式：${s1}）。`;
    }

    if (IMPERSONAL.has(base)) {
      p1 = p3;
      i1 = i3;
      imp1 = stem + (end === "ar" ? "aba" : "ía");
      f1 = base + "á";
      s1 = orthoBeforeE(boot, end) + (end === "ar" ? "e" : "a");
      rule = "天氣／存在無人稱動詞：僅使用第三人稱單數（" + p3 + " / " + i3 + " / " + imp1 + " / " + f1 + "）。";
    } else if (GUSTAR_TYPE.has(base)) {
      rule += " ※屬於 gustar 類逆向動詞，常搭配 me / te / le＋第三人稱（例如 me " + p3 + "）。";
    }

    if (cls.refl) {
      rule += " ※反身動詞變位時需在前面加上反身代名詞（me / te / se / nos / os / se）。";
    }
    return { p1, p3, i1, i3, imp1, f1, s1, pt, gr, rule };
  }

  /* 為重點核心動詞提供精選自然例句，其餘以語境模板生成 */
  const CURATED_EX = {
    ser: {
      pres1: ["Soy estudiante de español en Taiwán.", "我是在台灣的西語學生。"],
      pres3: ["Madrid es una ciudad muy animada.", "馬德里是一座很有活力的城市。"],
      pret1: ["El año pasado fui voluntario en un evento.", "去年我在一場活動當志工。"],
      pret3: ["La película de ayer fue increíble.", "昨天的電影太精彩了。"],
      imp1: ["Cuando era niño, vivía cerca del mar.", "我小時候住在海邊附近。"],
      fut1: ["Algún día seré capaz de hablar con fluidez.", "總有一天我能流利地說西語。"],
      subj1: ["Espero que sea un buen día para todos.", "希望對大家來說都是美好的一天。"],
      part: ["Siempre he sido una persona puntual.", "我一直都是很準時的人。"]
    },
    estar: {
      pres1: ["Hoy estoy muy contento con mi progreso.", "今天我對自己的進度很滿意。"],
      pres3: ["La farmacia está al lado del metro.", "藥局在捷運站旁邊。"],
      pret1: ["Ayer estuve estudiando toda la tarde.", "昨天我整個下午都在讀書。"],
      pret3: ["Mi amigo estuvo en Barcelona dos semanas.", "我朋友在巴塞隆納待了兩週。"],
      imp1: ["Estaba cansado después del trabajo.", "下班後我覺得很累。"],
      fut1: ["Mañana estaré en casa a las ocho.", "明天八點我會在家。"],
      subj1: ["Ojalá esté todo listo antes del examen.", "希望考試前一切都準備妥當。"],
      part: ["Nunca he estado en España todavía.", "我還沒去過西班牙。"]
    },
    tener: {
      pres1: ["Tengo clase de español los miércoles.", "我星期三有西語課。"],
      pres3: ["Ella tiene mucha paciencia para enseñar.", "她教書很有耐心。"],
      pret1: ["Ayer tuve que terminar un informe.", "昨天我必須完成一份報告。"],
      pret3: ["El equipo tuvo una idea brillante.", "團隊想到了一個很棒的點子。"],
      imp1: ["Antes tenía menos tiempo para leer.", "以前我讀書的時間比較少。"],
      fut1: ["El próximo mes tendré unos días libres.", "下個月我會有幾天休假。"],
      subj1: ["Espero que tenga suerte en la entrevista.", "希望在面試中一切順利。"],
      part: ["Hemos tenido una semana muy productiva.", "我們度過了收穫滿滿的一週。"]
    },
    hacer: {
      pres1: ["Hago ejercicio tres veces por semana.", "我每週運動三次。"],
      pres3: ["Hoy hace buen tiempo para caminar.", "今天天氣很適合散步。"],
      pret1: ["Ayer hice todos los ejercicios de gramática.", "昨天我把所有文法練習都做完了。"],
      pret3: ["Mi hermana hizo una paella deliciosa.", "我姊姊煮了超好吃的海鮮飯。"],
      imp1: ["Siempre hacía los deberes por la noche.", "我以前總是在晚上寫作業。"],
      fut1: ["Mañana haré un simulacro de DELE B2.", "明天我要做一份 DELE B2 模擬考。"],
      subj1: ["Es importante que haga un repaso diario.", "每天做一次複習是很重要的。"],
      part: ["Ya he hecho la reserva del hotel.", "我已經訂好飯店了。"]
    },
    ir: {
      pres1: ["Voy a la biblioteca después de clase.", "下課後我去圖書館。"],
      pres3: ["Este tren va directamente al aeropuerto.", "這班火車直達機場。"],
      pret1: ["El verano pasado fui de viaje al sur.", "去年夏天我去南部旅行。"],
      pret3: ["Ayer fue al médico por la mañana.", "他昨天早上去看醫生了。"],
      imp1: ["De pequeño iba en bicicleta al colegio.", "小時候我騎腳踏車上學。"],
      fut1: ["El sábado iré a ver una exposición.", "星期六我會去看展覽。"],
      subj1: ["Aunque vaya tarde, te aviso antes.", "就算晚點去，我也會先通知你。"],
      part: ["Ya he ido a ese restaurante dos veces.", "那間餐廳我已經去過兩次了。"]
    },
    poder: {
      pres1: ["Puedo entender mejor las noticias ahora.", "我現在更能聽懂新聞了。"],
      pres3: ["¿Puede repetir la pregunta, por favor?", "請問可以再重複一次問題嗎？"],
      pret1: ["Al final pude conseguir las entradas.", "最後我成功買到票了。"],
      pret3: ["No pudo llegar a tiempo por el tráfico.", "因為塞車他沒能準時到達。"],
      imp1: ["Antes no podía dormir con ruido.", "以前只要有噪音我就睡不著。"],
      fut1: ["Pronto podré leer novelas en español.", "不久後我就能讀西語小說了。"],
      subj1: ["Avísame en cuanto pueda ayudarte.", "只要我幫得上忙就告訴我。"],
      part: ["Todavía no he podido revisar el correo.", "我還沒來得及看電子郵件。"]
    },
    querer: {
      pres1: ["Quiero aprobar el examen DELE B2.", "我想通過 DELE B2 考試。"],
      pres3: ["Mi amigo quiere viajar por Latinoamérica.", "我朋友想去拉丁美洲旅行。"],
      pret1: ["Quise llamarte ayer, pero era muy tarde.", "昨天我試著打給你，但太晚了。"],
      pret3: ["No quiso aceptar la propuesta.", "他拒絕接受那項提議。"],
      imp1: ["De niño quería ser astronauta.", "小時候我想當太空人。"],
      fut1: ["Seguro que querré volver a visitar esa ciudad.", "我一定會想再訪那座城市。"],
      subj1: ["Dime lo que quiera practicar hoy.", "告訴我今天想練習什麼。"],
      part: ["Siempre he querido aprender un idioma nuevo.", "我一直都很想學一門新語言。"]
    },
    saber: {
      pres1: ["Sé cómo usar el subjuntivo en frases simples.", "我知道怎麼在簡單句中使用虛擬式。"],
      pres3: ["Nadie sabe exactamente qué pasará mañana.", "沒人確切知道明天會發生什麼事。"],
      pret1: ["Ayer supe la fecha oficial del examen.", "昨天我得知了正式考試日期。"],
      pret3: ["En ese momento supo toda la verdad.", "那一刻他得知了全部真相。"],
      imp1: ["Antes no sabía nada de español.", "以前我對西語一竅不通。"],
      fut1: ["La semana que viene sabré el resultado.", "下週我就能知道結果。"],
      subj1: ["Dudo que sepa la respuesta sin buscarla.", "我懷疑不查資料的話會知道答案。"],
      part: ["No hemos sabido nada de él últimamente.", "我們最近都沒有他的消息。"]
    }
  };

  function makeExample(cls, fKey, formStr, w) {
    const cur = CURATED_EX[cls.base];
    if (cur && cur[fKey]) return cur[fKey];
    const meaning = String(w.m || "").split(/[；;，,、／（(]/)[0] || cls.raw;
    const isImp = IMPERSONAL.has(cls.base);
    const isGust = GUSTAR_TYPE.has(cls.base);
    const suffix = cls.prep && !/^\+/.test(cls.prep) ? " " + cls.prep + " eso" : "";
    if (isImp) {
      const m = {
        pres1: [`Hoy ${formStr} mucho por aquí.`, `今天這裡常「${meaning}」。`],
        pres3: [`En invierno ${formStr} con frecuencia.`, `冬天時常會「${meaning}」。`],
        pret1: [`Ayer ${formStr} durante la tarde.`, `昨天下午發生了「${meaning}」。`],
        pret3: [`Anoche ${formStr} bastante.`, `昨晚「${meaning}」得很明顯。`],
        imp1: [`Antes ${formStr} casi todos los días.`, `以前幾乎每天都「${meaning}」。`],
        fut1: [`Mañana probablemente ${formStr}.`, `明天大概會「${meaning}」。`],
        subj1: [`Ojalá no ${formStr} este fin de semana.`, `希望這週末不會「${meaning}」。`],
        part: [`Esta semana ha ${formStr.split(" / ")[0]} poco.`, `這週很少「${meaning}」。`]
      };
      return m[fKey];
    }
    if (isGust) {
      const p3 = formStr;
      const m = {
        pres1: [`Me ${p3} mucho estudiar idiomas.`, `我很「${meaning}」學語言。`],
        pres3: [`A mi amigo le ${p3} este lugar.`, `我朋友很「${meaning}」這個地方。`],
        pret1: [`Me ${p3} mucho la experiencia de ayer.`, `我很「${meaning}」昨天的體驗。`],
        pret3: [`A todos les ${p3} la idea.`, `大家都很「${meaning}」這個點子。`],
        imp1: [`Antes me ${p3} salir por la noche.`, `以前我常「${meaning}」晚上出門。`],
        fut1: [`Seguro que te ${p3} esta película.`, `你一定會「${meaning}」這部電影。`],
        subj1: [`Espero que te ${p3} el regalo.`, `希望你會「${meaning}」這份禮物。`],
        part: [`Siempre me ha ${formStr.split(" / ")[0]} aprender.`, `我一直都很「${meaning}」學習。`]
      };
      return m[fKey];
    }
    const templates = {
      pres1: [`Todos los días ${formStr}${suffix}.`, `我每天都會「${meaning}」。`],
      pres3: [`Ella siempre ${formStr}${suffix} con cuidado.`, `她總是很仔細地「${meaning}」。`],
      pret1: [`Ayer ${formStr}${suffix} por la tarde.`, `昨天下午我「${meaning}」了。`],
      pret3: [`La semana pasada ${formStr}${suffix}.`, `上週他／她「${meaning}」了。`],
      imp1: [`Antes ${formStr}${suffix} muy a menudo.`, `以前我經常「${meaning}」。`],
      fut1: [`Mañana ${formStr}${suffix} sin falta.`, `明天我一定會「${meaning}」。`],
      subj1: [`Es necesario que ${formStr}${suffix}.`, `有必要「${meaning}」。`],
      part: [`Hoy ya ${cls.refl ? "me " : ""}he ${formStr.split(" / ")[0]}${suffix}.`, `今天我已經「${meaning}」了。`]
    };
    return templates[fKey];
  }

  /* 完整 6 人稱變位表（yo / tú / él / nosotros / vosotros / ellos），涵蓋 5 大核心時態 */
  const REFL_PRONS = ["me ", "te ", "se ", "nos ", "os ", "se "];
  const IRREG_PRES6 = {
    ser: ["soy", "eres", "es", "somos", "sois", "son"],
    estar: ["estoy", "estás", "está", "estamos", "estáis", "están"],
    ir: ["voy", "vas", "va", "vamos", "vais", "van"],
    ver: ["veo", "ves", "ve", "vemos", "veis", "ven"]
  };
  const IRREG_PRET6 = {
    ser: ["fui", "fuiste", "fue", "fuimos", "fuisteis", "fueron"],
    ir: ["fui", "fuiste", "fue", "fuimos", "fuisteis", "fueron"],
    ver: ["vi", "viste", "vio", "vimos", "visteis", "vieron"],
    estar: ["estuve", "estuviste", "estuvo", "estuvimos", "estuvisteis", "estuvieron"],
    tener: ["tuve", "tuviste", "tuvo", "tuvimos", "tuvisteis", "tuvieron"],
    sostener: ["sostuve", "sostuviste", "sostuvo", "sostuvimos", "sostuvisteis", "sostuvieron"],
    hacer: ["hice", "hiciste", "hizo", "hicimos", "hicisteis", "hicieron"],
    poner: ["puse", "pusiste", "puso", "pusimos", "pusisteis", "pusieron"],
    proponer: ["propuse", "propusiste", "propuso", "propusimos", "propusisteis", "propusieron"],
    suponer: ["supuse", "supusiste", "supuso", "supusimos", "supusisteis", "supusieron"],
    poder: ["pude", "pudiste", "pudo", "pudimos", "pudisteis", "pudieron"],
    querer: ["quise", "quisiste", "quiso", "quisimos", "quisisteis", "quisieron"],
    saber: ["supe", "supiste", "supo", "supimos", "supisteis", "supieron"],
    traer: ["traje", "trajiste", "trajo", "trajimos", "trajisteis", "trajeron"],
    conducir: ["conduje", "condujiste", "condujo", "condujimos", "condujisteis", "condujeron"],
    leer: ["leí", "leíste", "leyó", "leímos", "leísteis", "leyeron"],
    freír: ["freí", "freíste", "frió", "freímos", "freísteis", "frieron"]
  };
  const IRREG_IMP6 = {
    ser: ["era", "eras", "era", "éramos", "erais", "eran"],
    ir: ["iba", "ibas", "iba", "íbamos", "ibais", "iban"],
    ver: ["veía", "veías", "veía", "veíamos", "veíais", "veían"]
  };
  const IRREG_SUBJ6 = {
    ser: ["sea", "seas", "sea", "seamos", "seáis", "sean"],
    estar: ["esté", "estés", "esté", "estemos", "estéis", "estén"],
    ir: ["vaya", "vayas", "vaya", "vayamos", "vayáis", "vayan"],
    saber: ["sepa", "sepas", "sepa", "sepamos", "sepáis", "sepan"]
  };

  function buildSixPersons(cls, raw) {
    const { base, end, refl } = cls;
    const stem = base.slice(0, -2);
    const wrap = arr => refl ? arr.map((f, i) => REFL_PRONS[i] + f) : arr;
    if (IMPERSONAL.has(base)) {
      return [
        { tense: "現在式", forms: ["—", "—", raw.p3, "—", "—", "—"] },
        { tense: "簡單過去", forms: ["—", "—", raw.i3, "—", "—", "—"] },
        { tense: "過去未完成", forms: ["—", "—", raw.imp1, "—", "—", "—"] },
        { tense: "未來式", forms: ["—", "—", raw.f1, "—", "—", "—"] },
        { tense: "現在虛擬式", forms: ["—", "—", raw.s1, "—", "—", "—"] }
      ];
    }
    /* Presente */
    let pres;
    if (IRREG_PRES6[base]) pres = IRREG_PRES6[base];
    else {
      const p3Stem = raw.p3.slice(0, -1);
      const nos = end === "ar" ? stem + "amos" : end === "er" ? stem + "emos" : (base === "freír" ? "freímos" : stem + "imos");
      const vos = end === "ar" ? stem + "áis" : end === "er" ? stem + "éis" : (base === "freír" ? "freís" : stem + "ís");
      pres = [raw.p1, p3Stem + (end === "ar" ? "as" : "es"), raw.p3, nos, vos, raw.p3 + "n"];
    }
    /* Indefinido */
    let pret;
    if (IRREG_PRET6[base]) pret = IRREG_PRET6[base];
    else {
      const p3Stem = (end === "ir" && (STEM_E_IE.has(base) || STEM_E_I.has(base) || base === "dormir"))
        ? raw.i3.slice(0, -2) : stem;
      pret = end === "ar"
        ? [raw.i1, stem + "aste", raw.i3, stem + "amos", stem + "asteis", stem + "aron"]
        : [raw.i1, stem + "iste", raw.i3, stem + "imos", stem + "isteis", p3Stem + "ieron"];
    }
    /* Imperfecto */
    let imp;
    if (IRREG_IMP6[base]) imp = IRREG_IMP6[base];
    else if (end === "ar") imp = [stem + "aba", stem + "abas", stem + "aba", stem + "ábamos", stem + "abais", stem + "aban"];
    else imp = [stem + "ía", stem + "ías", stem + "ía", stem + "íamos", stem + "íais", stem + "ían"];
    /* Futuro */
    const fStem = raw.f1.slice(0, -1);
    const fut = [fStem + "é", fStem + "ás", fStem + "á", fStem + "emos", fStem + "éis", fStem + "án"];
    /* Subjuntivo */
    let subj;
    if (IRREG_SUBJ6[base]) subj = IRREG_SUBJ6[base];
    else {
      const sStem = raw.s1.slice(0, -1);
      const v = end === "ar" ? "e" : "a";
      let nosStem = sStem;
      if (STEM_E_IE.has(base) || STEM_O_UE.has(base) || base === "volver" || base === "devolver" || base === "jugar" || base === "poder" || base === "querer" || base === "soler") {
        if (end === "ir") nosStem = replaceLast(orthoBeforeE(stem, end), STEM_O_UE.has(base) ? "o" : "e", STEM_O_UE.has(base) ? "u" : "i");
        else nosStem = orthoBeforeE(stem, end);
      } else if (base === "dormir") nosStem = "durm";
      else if (IAR_ACCENT.has(base) || base === "prohibir") nosStem = stem;
      subj = [sStem + v, sStem + v + "s", sStem + v, nosStem + v + "mos", nosStem + (v === "e" ? "éis" : "áis"), sStem + v + "n"];
    }
    return [
      { tense: "現在式", forms: wrap(pres) },
      { tense: "簡單過去", forms: wrap(pret) },
      { tense: "過去未完成", forms: wrap(imp) },
      { tense: "未來式", forms: wrap(fut) },
      { tense: "現在虛擬式", forms: wrap(subj) }
    ];
  }

  function conjugate(w) {
    const cls = classify(w);
    if (!cls) return null;
    const raw = buildRawForms(cls);
    const { refl } = cls;
    const isImp = IMPERSONAL.has(cls.base);
    const isGust = GUSTAR_TYPE.has(cls.base);

    const fPres1 = isGust ? raw.p3 : addRefl(raw.p1, "me", refl);
    const fPres3 = addRefl(raw.p3, "se", refl);
    const fPret1 = isGust ? raw.i3 : addRefl(raw.i1, "me", refl);
    const fPret3 = addRefl(raw.i3, "se", refl);
    const fImp1 = isGust ? raw.imp1 : addRefl(raw.imp1, "me", refl);
    const fFut1 = isGust ? cls.base + "á" : addRefl(raw.f1, "me", refl);
    const fSubj1 = isGust ? raw.s1 : addRefl(raw.s1, "me", refl);
    const gerRefl = refl ? raw.gr.replace(/ando$/, "ándose").replace(/iendo$/, "iéndose").replace(/yendo$/, "yéndose") : raw.gr;
    const fPartGer = `${raw.pt} / ${gerRefl}`;

    const forms = {
      pres1: [fPres1, isImp ? "現在式（無人稱）" : isGust ? "現在式（單數）" : "現在式 (yo)"],
      pres3: [fPres3, isImp ? "現在式" : "現在式 (él/ella)"],
      pret1: [fPret1, isImp ? "簡單過去（無人稱）" : isGust ? "簡單過去（單數）" : "簡單過去 (yo)"],
      pret3: [fPret3, "簡單過去 (él/ella)"],
      imp1: [fImp1, isImp ? "過去未完成" : "過去未完成 (yo)"],
      fut1: [fFut1, isImp ? "未來式（無人稱）" : "未來式 (yo)"],
      subj1: [fSubj1, isImp ? "現在虛擬式" : "現在虛擬式 (yo)"],
      part: [fPartGer, "過去分詞 / 現在分詞"]
    };

    const meta = [
      ["pres1", "現在式 (yo)", "日常習慣・事實"],
      ["pres3", "現在式 (él)", "第三人稱單數"],
      ["pret1", "簡單過去 (yo)", "已完成事件"],
      ["pret3", "簡單過去 (él)", "注意第三人稱變化"],
      ["imp1", "過去未完成", "背景・過去習慣"],
      ["fut1", "未來式 (yo)", "推測・將來計畫"],
      ["subj1", "現在虛擬式", "DELE B1/B2 核心"],
      ["part", "過去／現在分詞", "完成式・進行式"]
    ];

    const list = meta.map(([key, name, tag]) => {
      const f = forms[key][0];
      const [ex, zh] = makeExample(cls, key, f, w);
      return { key, name, tag, f, ex, zh };
    });

    return {
      ...cls,
      e: cls.raw,
      rule: raw.rule,
      forms,
      list,
      table: buildSixPersons(cls, raw)
    };
  }

  /* 產生防混淆陷阱選項（例如把不規則規則化、把虛擬式母音搞反） */
  function makeQuiz(w, targetKey) {
    const conj = conjugate(w);
    if (!conj) return null;
    const quizKeys = ["pres1", "pres3", "pret1", "pret3", "imp1", "fut1", "subj1", "part"];
    const key = (targetKey && quizKeys.includes(targetKey))
      ? targetKey
      : quizKeys[Math.floor(Math.random() * quizKeys.length)];
    const target = conj.list.find(x => x.key === key);
    if (!target) return null;

    const ans = target.f;
    const stem = conj.base.slice(0, -2);
    const end = conj.end;
    const p1 = conj.refl ? "me " : "";
    const p3 = conj.refl ? "se " : "";

    /* 依目標時態設計逼真干擾項 */
    const rawCands = [];
    if (key === "pres1") {
      rawCands.push(p1 + stem + "o", p1 + stem + (end === "ar" ? "a" : "e"), p1 + stem + (end === "ar" ? "e" : "a"), conj.forms.subj1[0], conj.forms.pres3[0], p1 + stem + "go");
    } else if (key === "pres3") {
      rawCands.push(p3 + stem + (end === "ar" ? "a" : "e"), p3 + stem + (end === "ar" ? "e" : "a"), p3 + stem + "o", conj.forms.subj1[0].replace(/^me /, p3), conj.forms.pret3[0]);
    } else if (key === "pret1") {
      rawCands.push(p1 + stem + (end === "ar" ? "é" : "í"), p1 + stem + (end === "ar" ? "í" : "é"), p1 + stem + (end === "ar" ? "ó" : "ió"), p1 + stem + "e", conj.forms.imp1[0], conj.forms.subj1[0]);
    } else if (key === "pret3") {
      rawCands.push(p3 + stem + (end === "ar" ? "ó" : "ió"), p3 + stem + (end === "ar" ? "ió" : "ó"), p3 + stem + "o", conj.forms.pres3[0], p3 + stem + (end === "ar" ? "aba" : "ía"));
    } else if (key === "imp1") {
      rawCands.push(p1 + stem + (end === "ar" ? "ía" : "aba"), p1 + stem + (end === "ar" ? "aba" : "ía"), conj.forms.pret1[0], conj.forms.pres1[0], conj.forms.fut1[0]);
    } else if (key === "fut1") {
      rawCands.push(p1 + conj.base + "é", p1 + conj.base + "ía", p1 + stem + "aré", p1 + stem + "eré", p1 + stem + "iré", conj.forms.pret1[0], conj.forms.imp1[0]);
    } else if (key === "subj1") {
      rawCands.push(p1 + stem + (end === "ar" ? "a" : "e"), p1 + stem + (end === "ar" ? "e" : "a"), conj.forms.pres1[0], conj.forms.pres3[0].replace(/^se /, p1), p1 + stem + (end === "ar" ? "é" : "í"));
    } else {
      const gAr = conj.refl ? "ándose" : "ando";
      const gEr = conj.refl ? "iéndose" : "iendo";
      rawCands.push(
        `${stem}${end === "ar" ? "ado" : "ido"} / ${stem}${end === "ar" ? gAr : gEr}`,
        `${stem}${end === "ar" ? "ido" : "ado"} / ${stem}${end === "ar" ? gEr : gAr}`,
        `${stem}${end === "ar" ? "ado" : "ido"} / ${stem}${end === "ar" ? gEr : gAr}`,
        `${stem}${end === "ar" ? "to" : "do"} / ${stem}${end === "ar" ? gAr : gEr}`
      );
    }

    const distractors = [];
    const seen = new Set([ans]);
    for (const c of rawCands) {
      const clean = String(c || "").trim();
      if (!clean || seen.has(clean)) continue;
      seen.add(clean);
      distractors.push(clean);
      if (distractors.length >= 3) break;
    }
    /* 萬一候選不足 3 個，從其他時態補足 */
    for (const f of conj.list) {
      if (distractors.length >= 3) break;
      if (!seen.has(f.f)) { seen.add(f.f); distractors.push(f.f); }
    }
    if (distractors.length < 3) return null;
    return { conj, target, ans, distractors: distractors.slice(0, 3) };
  }

  g.V = { classify, conjugate, makeQuiz };
})(window);
