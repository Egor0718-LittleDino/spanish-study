// Generates fish-app/web/spanish/data/practice.json:
// 90 DELE A1-B2 sentences for LCS word-order training + Dictado, plus Spanish number/time audio building blocks.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const outPath = path.resolve(__dirname, '..', '..', 'web', 'spanish', 'data', 'practice.json');

const UNITS = [
  { id: 'pron', name: '受詞代名詞連用', desc: 'me lo / se la / te los 的位置與變形規則' },
  { id: 'gustar', name: 'gustar 逆向語序', desc: 'me gusta / nos encantan / le duele 的主詞一致' },
  { id: 'past', name: '過去兩大時態', desc: '簡單過去（事件）vs 過去未完成（背景習慣）' },
  { id: 'subj', name: '現在虛擬式觸發', desc: 'espero que / es necesario que / antes de que' },
  { id: 'cond', name: '條件句與讓步', desc: 'si 假設句、條件式與 aunque 語氣區分' },
  { id: 'b2', name: 'DELE B2 論述與被動 se', desc: '無人稱 se、連接詞與高階評論文語序' }
];

// [unitId, level, es, zh, dictadoKey, tip]
const SENTENCES = [
  // 1. 受詞代名詞連用 (15)
  ['pron', 'A2', 'Te lo explico mañana con calma.', '我明天慢慢向你解釋這件事。', 'explico', '間接受詞 te 在前，直接受詞 lo 在後，合置於變位動詞前。'],
  ['pron', 'A2', 'Me la regaló mi abuela el año pasado.', '這是我奶奶去年送我的。', 'regaló', 'me（間接）＋la（陰性直接）置於簡單過去 regaló 之前。'],
  ['pron', 'A2', '¿Puedes pasármelo por favor?', '請問你可以把它遞給我嗎？', 'pasármelo', '原形動詞後方可直接黏接代名詞，倒數第三音節加重音符號。'],
  ['pron', 'B1', 'Se lo dije ayer por la tarde.', '我昨天下午跟他說過這件事了。', 'dije', 'le + lo 必須變形為 se lo（避免連音衝突）！'],
  ['pron', 'B1', 'Ya se las envié por correo electrónico.', '我已經用電子郵件把那些寄給他／他們了。', 'envié', 'le/les + las → se las，envié 注意重音。'],
  ['pron', 'B1', 'No me lo puedo creer todavía.', '我到現在還是不敢相信。', 'creer', '代名詞可置於 poder 前，也可黏在 creer 後（creérmelo）。'],
  ['pron', 'B1', 'Nos los trajeron recién hechos.', '他們把那些剛做好的端給我們了。', 'trajeron', 'nos（給我們）＋los（陽性複數）＋traer 簡單過去 trajeron。'],
  ['pron', 'B1', '¿Me lo puedes repetir más despacio?', '你可以再慢一點重複給我聽嗎？', 'despacio', 'me lo 放在 puedes 前面，是最自然的口語順序。'],
  ['pron', 'B1', 'Se lo voy a contar en cuanto llegue.', '我一到就會把這件事告訴他。', 'contar', 'en cuanto＋未來動作必須接虛擬式 llegue。'],
  ['pron', 'B1', 'Dímelo antes de que salgas de casa.', '在你出門之前告訴我。', 'Dímelo', '肯定命令式必須把代名詞黏在動詞後方並加重音（dí-me-lo）。'],
  ['pron', 'B2', 'No se lo digas a nadie todavía.', '先不要把這件事告訴任何人。', 'digas', '否定命令式用虛擬式，代名詞必須放回動詞前面（no se lo digas）。'],
  ['pron', 'B2', 'Te lo agradezco de todo corazón.', '我打從心底感謝你。', 'agradezco', '-cer 動詞 yo→agradezco。'],
  ['pron', 'B2', 'Estoy buscándolo desde esta mañana.', '我從今天早上就一直在找它。', 'buscándolo', '現在分詞黏接受詞 lo 時需加重音（bus-cán-do-lo）。'],
  ['pron', 'B2', 'Se me olvidó traer el pasaporte.', '我忘了帶護照（意外忘記）。', 'olvidó', '意外構式 se + 間接受詞 + 動詞（與忘記的東西單複數一致）。'],
  ['pron', 'B2', 'Se nos acabaron las entradas ayer.', '我們的票昨天賣光了。', 'acabaron', 'las entradas 為複數，因此動詞用複數 acabaron。'],

  // 2. gustar 逆向語序 (15)
  ['gustar', 'A1', 'Me gusta mucho escuchar música española.', '我很喜歡聽西班牙音樂。', 'escuchar', '後接原形動詞時，gustar 一律用單數 gusta。'],
  ['gustar', 'A1', 'Nos encantan las tapas de este bar.', '我們超愛這間酒吧的小菜。', 'encantan', '主詞 las tapas 是複數，因此用 encantan。'],
  ['gustar', 'A1', 'A mi hermana le duele la cabeza hoy.', '我姊姊今天頭痛。', 'duele', 'A＋人名強調對象，le 不可省略；la cabeza 單數用 duele。'],
  ['gustar', 'A1', '¿Te apetece tomar un café conmigo?', '你想跟我一起喝杯咖啡嗎？', 'apetece', 'apetecer（想做／想吃）是西班牙極高頻的 gustar 類動詞。'],
  ['gustar', 'A2', 'Me interesan los documentales de historia.', '我對歷史紀錄片很感興趣。', 'interesan', '主詞 los documentales 為複數，動詞用 interesan。'],
  ['gustar', 'A2', 'Nos hace falta practicar más la escucha.', '我們需要多練習聽力。', 'falta', 'hacer falta＝需要，用法完全同 gustar。'],
  ['gustar', 'A2', 'A ellos les molesta el ruido del tráfico.', '他們討厭交通噪音。', 'molesta', 'el ruido 單數，因此動詞用 molesta。'],
  ['gustar', 'A2', 'Me parece una idea muy práctica.', '我覺得這是一個很實用的點子。', 'parece', 'parecer＋間接受詞表示「對某人來說覺得……」。'],
  ['gustar', 'B1', 'Lo que más me sorprende es su paciencia.', '最讓我驚訝的是他的耐心。', 'sorprende', 'Lo que（……的事）當主詞，搭配單數 sorprende。'],
  ['gustar', 'B1', 'Me da igual el color de la camiseta.', '我對這件 T 恤的顏色無所謂。', 'igual', 'dar igual＝無所謂，el color 單數用 da。'],
  ['gustar', 'B1', 'A muchos jóvenes les preocupa el alquiler.', '許多年輕人擔心房租問題。', 'preocupa', 'el alquiler 為單數主詞，所以用 preocupa。'],
  ['gustar', 'B1', 'Nos quedan solo dos semanas para estudiar.', '我們只剩下兩週可以準備讀書。', 'quedan', 'dos semanas 複數，用 quedan（剩下）。'],
  ['gustar', 'B2', 'Me fascina cómo explica la gramática.', '我很著迷他講解文法的方式。', 'fascina', '子句當主詞時動詞用單數 fascina。'],
  ['gustar', 'B2', 'Me dan ganas de viajar por Andalucía.', '這讓我想去安達盧西亞旅行。', 'ganas', 'ganas 固定為複數，故用 dan ganas de。'],
  ['gustar', 'B2', 'No le conviene aceptar esa oferta todavía.', '他現在接受那份報價並不合適。', 'conviene', 'convenir（對某人有利／合適）屬 gustar 類動詞。'],

  // 3. 過去兩大時態 (15)
  ['past', 'A2', 'Ayer compré un diccionario en la librería.', '昨天我在書店買了一本字典。', 'compré', '明確時間點 ayer＋單次完成動作 → 簡單過去。'],
  ['past', 'A2', 'Cuando era pequeño, jugaba en el parque.', '我小時候常在公園玩。', 'jugaba', '描述童年狀態與過去習慣 → 過去未完成。'],
  ['past', 'A2', 'El verano pasado viajamos a Valencia.', '去年夏天我們去了瓦倫西亞旅行。', 'viajamos', '已結束的特定期間 el verano pasado → 簡單過去。'],
  ['past', 'A2', 'Mientras cenábamos, sonó el teléfono.', '我們正在吃晚餐時，電話響了。', 'sonó', '背景進行用未完成（cenábamos），突然打斷用簡單過去（sonó）。'],
  ['past', 'A2', 'Hacía mucho frío cuando salí de casa.', '我出門的時候天氣非常冷。', 'Hacía', '過去的天氣背景描述用未完成 hacía。'],
  ['past', 'B1', 'Anoche no pude dormir por el calor.', '昨晚因為太熱我沒能睡著。', 'pude', 'poder 的簡單過去 pude 表示當次結果「沒能做到」。'],
  ['past', 'B1', 'Antes vivía lejos, pero ahora voy andando.', '以前我住得很遠，但現在都走路去。', 'vivía', 'antes 對比過去持續狀態 → 未完成 vivía。'],
  ['past', 'B1', 'De repente empezó a llover muy fuerte.', '突然下起傾盆大雨。', 'empezó', 'de repente（突然）觸發事件開端 → 簡單過去 empezó。'],
  ['past', 'B1', 'Conocí a mi mejor amiga en la universidad.', '我在大學認識了我最好的朋友。', 'Conocí', 'conocer 用簡單過去表示「初次認識／結識」。'],
  ['past', 'B1', 'Sabía la respuesta, pero me quedé callado.', '我原本知道答案，但我保持了沉默。', 'Sabía', 'saber 未完成＝原本知道；簡單過去 supe＝突然得知。'],
  ['past', 'B1', 'Estuvimos esperando media hora en la estación.', '我們在車站等了整整半小時。', 'Estuvimos', '有明確結束時長（media hora）的過去動作 → 簡單過去。'],
  ['past', 'B1', 'Todos los domingos íbamos a casa de los abuelos.', '以前每個星期天我們都會去爺爺奶奶家。', 'íbamos', '重複習慣（todos los domingos）→ ir 未完成 íbamos。'],
  ['past', 'B2', 'Cuando llegué al cine, la película ya había empezado.', '當我到電影院時，電影已經開始了。', 'había', '過去的過去 → 過去完成式 había + 過去分詞。'],
  ['past', 'B2', 'Quise avisarte, pero no tenía cobertura.', '我當時試著想通知你，但沒有收訊。', 'Quise', 'querer 簡單過去 quise＝當時試圖要做。'],
  ['past', 'B2', 'Al final lograron resolver el problema a tiempo.', '最後他們成功及時解決了問題。', 'lograron', 'al final 表最終結果 → 簡單過去 lograron。'],

  // 4. 現在虛擬式觸發 (15)
  ['subj', 'B1', 'Espero que tengas un excelente fin de semana.', '希望你有個超棒的週末。', 'tengas', '願望動詞 esperar que＋不同主詞 → 現在虛擬式 tengas。'],
  ['subj', 'B1', 'Es importante que practiques todos los días.', '每天練習是非常重要的。', 'practiques', '主觀評價 es importante que＋虛擬式（-car → -ques）。'],
  ['subj', 'B1', 'Ojalá no llueva mañana por la tarde.', '但願明天下午不會下雨。', 'llueva', 'ojalá 後面一律接虛擬式！'],
  ['subj', 'B1', 'Te recomiendo que leas noticias en español.', '我建議你讀西班牙語新聞。', 'leas', '建議動詞 recomendar que＋虛擬式 leas。'],
  ['subj', 'B1', 'No creo que sea una buena decisión.', '我不認為這是一個好決定。', 'sea', '否定觀點 no creer que → 虛擬式（肯定 creo que 用直陳式）。'],
  ['subj', 'B1', 'Me alegro mucho de que hayas venido.', '我很高興你來了。', 'hayas', '情緒動詞 alegrarse de que＋現在完成虛擬式 hayas venido。'],
  ['subj', 'B1', 'Dudo que puedan terminar antes de las seis.', '我懷疑他們能不能在六點前完成。', 'puedan', '懷疑動詞 dudar que → 虛擬式 puedan。'],
  ['subj', 'B1', 'Avísame cuando llegues al aeropuerto.', '你到機場的時候通知我。', 'llegues', 'cuando 指向「尚未發生的未來動作」→ 必須用虛擬式 llegues。'],
  ['subj', 'B2', 'Busco un piso que tenga mucha luz natural.', '我在找一間採光很好的公寓。', 'tenga', '未知／尚未確認是否存在的先行詞 → 形容詞子句用虛擬式。'],
  ['subj', 'B2', 'Te presto el libro para que lo repases.', '我把書借你，好讓你複習。', 'repases', 'para que（為了讓）永遠接虛擬式！'],
  ['subj', 'B2', 'Reserva la mesa antes de que se llene.', '趁客滿之前先訂位。', 'llene', 'antes de que 永遠接虛擬式！'],
  ['subj', 'B2', 'Saldremos pronto a menos que surja un imprevisto.', '除非有突發狀況，否則我們會早點出發。', 'surja', 'a menos que（除非）永遠接虛擬式（surgir → surja）。'],
  ['subj', 'B2', 'Te ayudaré siempre y cuando te esfuerces.', '只要你肯努力，我就會幫你。', 'esfuerces', 'siempre y cuando（只要）必接虛擬式（-zar → -ces）。'],
  ['subj', 'B2', 'Es imprescindible que reduzcamos el consumo.', '減少消耗是勢在必行的。', 'reduzcamos', 'reducir 虛擬式由 yo（reduzco）衍生 → reduzcamos。'],
  ['subj', 'B2', 'Quizá sepamos el resultado esta misma semana.', '也許我們這週就能知道結果。', 'sepamos', 'quizá / tal vez 置於動詞前表不確定，常搭配虛擬式 sepamos。'],

  // 5. 條件句與讓步 (15)
  ['cond', 'A2', 'Si hace buen tiempo, iremos a la playa.', '如果天氣好，我們就去海邊。', 'iremos', '第一類真實條件句：Si＋現在直陳式，未來式／現在式。'],
  ['cond', 'B1', 'Me gustaría vivir un año en Madrid.', '我很想在馬德里住一年。', 'gustaría', '禮貌表達願望使用條件式 gustaría。'],
  ['cond', 'B1', '¿Podrías ayudarme a corregir este texto?', '你可以幫我修改這篇文章嗎？', 'Podrías', '條件式 podrías 讓請求更禮貌得體。'],
  ['cond', 'B1', 'Yo en tu lugar aceptaría ese trabajo.', '如果我是你，我會接受那份工作。', 'aceptaría', '提建議萬用句：Yo en tu lugar＋條件式。'],
  ['cond', 'B1', 'Si tuviera más tiempo, aprendería a tocar la guitarra.', '如果我有更多時間，我會學彈吉他。', 'tuviera', '第二類非真實條件句：Si＋過去虛擬式，條件式。'],
  ['cond', 'B1', 'Si pudiera viajar hoy, elegiría el norte de España.', '如果今天能去旅行，我會選西班牙北部。', 'pudiera', 'poder 過去虛擬式 pudiera，主句配條件式 elegiría。'],
  ['cond', 'B2', 'Si fuera más barato, lo compraría sin dudar.', '如果再便宜一點，我會毫不猶豫買下來。', 'fuera', 'ser 過去虛擬式 fuera（注意不可在 si 後面接條件式！）。'],
  ['cond', 'B2', 'Aunque llueva mañana, no cancelaremos la excursión.', '就算明天下雨，我們也不會取消郊遊。', 'llueva', 'aunque＋虛擬式表示「尚未發生／假設性讓步」。'],
  ['cond', 'B2', 'Aunque llueve mucho, la gente sigue paseando.', '雖然現在下著大雨，大家仍在散步。', 'llueve', 'aunque＋直陳式表示「眼前已知的事實」。'],
  ['cond', 'B2', 'Sería conveniente que el municipio mejorara el servicio.', '如果市政府能改善服務將會很合適。', 'mejorara', 'DELE B2 正式建言高分句：條件式＋過去虛擬式。'],
  ['cond', 'B2', 'De haberlo sabido antes, habría actuado diferente.', '要是早點知道的話，我就會採取不同做法。', 'habría', 'De + haber + 分詞＝Si hubiera...（B2 高階書面語）。'],
  ['cond', 'B2', 'Si hubieras estudiado más, habrías aprobado fácil.', '如果你當時多讀一點，早就輕鬆過關了。', 'hubieras', '第三類與過去事實相反條件句：Si＋過去完成虛擬式，複合條件式。'],
  ['cond', 'B2', 'Habría que fomentar el transporte público gratuito.', '應該要推廣免費大眾運輸。', 'fomentar', 'Habría que＋原形＝客觀提出建議（DELE 寫作神句）。'],
  ['cond', 'B2', 'Como si no hubiera pasado nada, siguió hablando.', '他彷彿什麼都沒發生一樣繼續說話。', 'hubiera', 'como si（彷彿）後面一律接過去虛擬式！'],
  ['cond', 'B2', 'Incluso si fuera difícil, valdría la pena intentarlo.', '即使很困難，也值得一試。', 'valdría', 'valer 不規則條件式 valdría。'],

  // 6. DELE B2 論述與被動 se (15)
  ['b2', 'B1', 'Aquí se habla español con mucha naturalidad.', '這裡說西班牙語說得非常自然。', 'habla', '被動／無人稱 se：單數受詞配第三人稱單數 habla。'],
  ['b2', 'B1', 'En esa tienda se venden productos ecológicos.', '那間店販售有機環保產品。', 'venden', '被動 se：複數主詞 productos 必須配複數動詞 venden。'],
  ['b2', 'B1', 'En primer lugar, conviene analizar los datos.', '首先，有必要先分析這些數據。', 'conviene', 'DELE 寫作第一段標準展開語序。'],
  ['b2', 'B1', 'Sin embargo, no todos comparten esta opinión.', '然而，並非所有人都認同這個觀點。', 'embargo', '轉折連接詞 sin embargo 置於句首，後接逗號。'],
  ['b2', 'B2', 'Cabe destacar que el reciclaje ha crecido mucho.', '值得一提的是，資源回收率大幅成長了。', 'destacar', 'Cabe destacar que 是 DELE B2 圖表與閱讀摘要金句。'],
  ['b2', 'B2', 'Pese a las críticas, la medida resultó eficaz.', '儘管面臨批評，這項措施仍證明有效。', 'eficaz', 'pese a 後面直接接名詞，不加 que。'],
  ['b2', 'B2', 'No cabe duda de que la educación es clave.', '毫無疑問，教育是關鍵所在。', 'duda', 'No cabe duda de que 不可漏掉 de，後接直陳式。'],
  ['b2', 'B2', 'Desde mi punto de vista, urge tomar medidas.', '以我的觀點來看，迫切需要採取措施。', 'medidas', '口說獨白與評論文開場雙連擊。'],
  ['b2', 'B2', 'Por un lado ahorra tiempo, pero por otro aísla.', '一方面省時間，但另一方面卻造成疏離。', 'aísla', 'DELE 正反對比必備句型；aísla 注意重音在 í。'],
  ['b2', 'B2', 'A diferencia de antes, hoy todo es digital.', '與過去不同，現在一切都數位化了。', 'diferencia', '今昔對比高分銜接語。'],
  ['b2', 'B2', 'Se espera que la nueva ley entre en vigor pronto.', '預計新法規很快就會正式生效。', 'entre', 'Se espera que 觸發虛擬式 entre（entrar en vigor＝生效）。'],
  ['b2', 'B2', 'Dicho de otro modo, prevenir es más barato.', '換句話說，預防比事後補救更省錢。', 'modo', '同義換句話說連接詞，提升文章連貫度。'],
  ['b2', 'B2', 'No obstante, habría que matizar este argumento.', '不過，這項論點還必須加以補充界定。', 'matizar', 'matizar（細緻區分／補充說明）是 B2 核心高分動詞。'],
  ['b2', 'B2', 'En definitiva, el esfuerzo diario siempre compensa.', '歸根結底，每天的努力終究會有回報。', 'definitiva', '文章結尾強而有力的總結句型。'],
  ['b2', 'B2', 'Le agradezco de antemano su amable atención.', '預先感謝您親切的關注。', 'antemano', 'DELE B2 正式書信必背結尾語。']
];

// Spanish number & clock building blocks (all pre-recorded in es-ES & es-MX for smooth 0..1,000,000 & time playback)
const NUM_BLOCKS = [
  'cero', 'uno', 'un', 'una', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve',
  'diez', 'once', 'doce', 'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve',
  'veinte', 'veintiuno', 'veintiún', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve',
  'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa', 'y',
  'cien', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos', 'ochocientos', 'novecientos',
  'mil', 'un millón', 'es la una', 'son las', 'en punto', 'y cuarto', 'y media', 'menos cuarto', 'menos', 'euros'
];

const payload = {
  units: UNITS,
  sentences: SENTENCES.map(([u, l, es, zh, k, tip], idx) => ({
    id: `p${idx + 1}`, u, l, es, zh, k, tip
  })),
  numBlocks: NUM_BLOCKS
};

fs.writeFileSync(outPath, JSON.stringify(payload), 'utf8');
console.log(`Generated practice.json: ${payload.sentences.length} sentences across ${UNITS.length} units, ${NUM_BLOCKS.length} number/time blocks`);
