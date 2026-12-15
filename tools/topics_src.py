# DELE B2 高頻專題單字本（4 大高報酬專題：論述連接詞、動詞固定介系詞搭配、高頻慣用語、書信與評論文句型）
# 格式：詞條|詞性|中文釋義|西語例句|例句中譯|用法提醒

TOPICS_RAW = []
def tp(cat, lv, s):
    TOPICS_RAW.append((cat, lv, [x.strip() for x in s.strip().split("\n") if x.strip()]))

tp("論述連接詞", "B1", """
sin embargo|conj.|然而；不過|El plan parecía perfecto; sin embargo, surgieron varios problemas.|計畫看似完美，然而卻出現了不少問題。|寫作與口說最高頻轉折詞，前後常加分號與逗號。
no obstante|conj.|儘管如此；然而|La propuesta es costosa; no obstante, resulta muy eficaz.|這項提議花費高昂，但儘管如此仍非常有效。|比 sin embargo 更正式，DELE B2 評論文加分首選。
a pesar de que|conj.|儘管；雖然|A pesar de que llovía mucho, decidimos salir a caminar.|儘管下著大雨，我們還是決定出門散步。|表既成事實接直陳式；表假設或未知情況接虛擬式。
pese a|prep.|儘管（後接名詞／原形動詞）|Pese a las dificultades, lograron terminar el proyecto a tiempo.|儘管困難重重，他們仍準時完成了專案。|後接名詞或原形動詞，不直接接變位動詞。
ahora bien|conj.|不過話說回來；但是|El teletrabajo ahorra tiempo; ahora bien, puede reducir el contacto social.|遠距工作節省時間，不過話說回來，它可能減少社交接觸。|用來引入補充限制或另一面向的觀點。
en cambio|conj.|相反地；相較之下|A mi hermano le encanta el verano; a mí, en cambio, me gusta el invierno.|我哥超愛夏天；相反地，我喜歡冬天。|用於對比兩個不同對象的情況。
mientras que|conj.|然而；而（對比）|El tren tarda dos horas, mientras que el autobús tarda cuatro.|火車要兩小時，而公車要四小時。|強調兩個事實之間的對比。
por el contrario|loc.|恰恰相反|No se mostró molesto; por el contrario, agradeció el consejo.|他並未生氣，恰恰相反，他很感謝這個建議。|常接在否定句之後加強反差。
si bien|conj.|雖然；儘管|Si bien el sueldo es alto, el horario resulta bastante exigente.|雖然薪水很高，但工時相當嚴苛。|書面語氣較強，固定接直陳式。
aun así|loc.|即便如此|Estaba agotado; aun así, terminó de repasar todo el temario.|他精疲力竭；即便如此，仍把所有考綱複習完了。|注意 aun 無重音（表示「即使」）。
por lo tanto|conj.|因此；所以|No quedan entradas; por lo tanto, tendremos que ir otro día.|票已經賣完了，因此我們只好改天去。|最標準的邏輯推論結果連接詞。
por consiguiente|conj.|因此；從而|Faltan pruebas suficientes; por consiguiente, el caso queda cerrado.|缺乏足夠證據，因此案件宣告結案。|正式書面語，DELE B2 寫作極佳。
de ahí que|conj.|因此；這就是為何（＋虛擬式）|Vive lejos del centro; de ahí que siempre use el metro.|他住得離市中心很遠，這就是為什麼他總是搭地鐵。|必考陷阱：de ahí que 後面必須接虛擬式！
dado que|conj.|鑑於；既然|Dado que todos estamos de acuerdo, pasemos al siguiente punto.|既然大家都同意，我們就進入下一項議題吧。|比 porque 更正式，常置於句首。
puesto que|conj.|既然；因為|Puesto que ya tienes experiencia, te encargarás del equipo.|既然你已有經驗，就由你負責這個團隊。|用於雙方已知的原因。
debido a|prep.|由於（後接名詞）|El vuelo se retrasó debido a la intensa niebla.|班機因為濃霧而延誤。|後面直接接名詞，不可接句子（接句子用 debido a que）。
a causa de|prep.|由於；因為（多為負面原因）|Se suspendió el partido a causa de la tormenta.|比賽因為暴風雨而取消。|後接名詞，常表示造成不良結果的原因。
de modo que|conj.|因此；以至於|Se preparó muy bien, de modo que aprobó sin dificultad.|他準備得非常充分，因此毫無困難地通過了。|表結果用直陳式；表目的（「以便」）用虛擬式。
además|adv.|此外；而且|El hotel es económico y, además, está muy cerca de la estación.|這間飯店很實惠，而且離車站非常近。|最實用的遞進補充詞。
asimismo|adv.|同樣地；此外|Asimismo, conviene fomentar el transporte público en las ciudades.|此外，在城市裡推廣大眾運輸也是適宜的。|正式書面語，寫作段落銜接很自然。
es más|loc.|更進一步說；甚至|No solo habla español; es más, traduce novelas literarias.|她不只會說西語，更進一步說，她還翻譯文學小說。|加強前面論點的程度。
no solo... sino también|conj.|不僅……而且……|Leer noticias no solo amplía el vocabulario, sino también mejora la redacción.|讀新聞不僅能擴大詞彙量，也能提升寫作能力。|成對關聯詞，後面若接句子常加 que（sino que también）。
en primer lugar|loc.|首先；第一點|En primer lugar, debemos analizar las causas del problema.|首先，我們必須分析問題的成因。|與 en segundo lugar、por último 搭配使用。
por un lado... por otro|loc.|一方面……另一方面……|Por un lado ofrece flexibilidad, pero por otro exige mucha disciplina.|一方面它提供彈性，但另一方面也需要高度自律。|B2 口說與評論文平衡正反觀點必備。
en cuanto a|loc.|關於；至於|En cuanto al presupuesto, todavía estamos esperando la aprobación.|至於預算方面，我們仍在等待核准。|用於自然切換討論主題。
respecto a|loc.|關於；就……而言|Respecto a tu pregunta, creo que conviene revisar el contrato.|關於你的問題，我認為應該重新檢視合約。|正式語氣，也可用 con respecto a。
es decir|loc.|也就是說；換言之|El curso es intensivo, es decir, tenemos cuatro horas de clase al día.|這門課是密集班，也就是說我們每天有四小時課。|用於進一步解釋或換句話說。
dicho de otro modo|loc.|換句話說|Dicho de otro modo, la prevención siempre sale más barata que la cura.|換句話說，預防總是比治療更划算。|DELE B2 高分重述連接詞。
en definitiva|loc.|歸根結底；總而言之|En definitiva, aprender un idioma abre puertas personales y profesionales.|總而言之，學一門語言能開啟個人與職涯的大門。|非常適合放在文章最後一段作總結。
en conclusión|loc.|總結來說|En conclusión, necesitamos un equilibrio entre desarrollo y sostenibilidad.|總結來說，我們需要在發展與永續之間取得平衡。|標準結論開頭。
en resumen|loc.|簡而言之；總括來說|En resumen, el viaje superó todas nuestras expectativas.|簡而言之，這趟旅程超越了我們所有的期待。|口說獨白收尾超好用。
con el fin de|loc.|為了；以便|Se organizó una campaña con el fin de concienciar a los jóvenes.|舉辦這場活動是為了提升年輕人的意識。|後接原形動詞；接不同主詞子句用 con el fin de que＋虛擬式。
siempre y cuando|conj.|只要（＋虛擬式）|Te presto mis apuntes siempre y cuando me los devuelvas el lunes.|只要你星期一還我，我就把筆記借你。|必考：後面一律接虛擬式！
a menos que|conj.|除非（＋虛擬式）|Saldremos a las siete, a menos que surja algún imprevisto.|除非有突發狀況，否則我們七點出發。|等同 a no ser que，後面必接虛擬式。
en caso de que|conj.|萬一；如果（＋虛擬式）|En caso de que necesites ayuda, llámame sin dudarlo.|萬一你需要幫忙，別猶豫直接打給我。|後面必接虛擬式。
antes de que|conj.|在……之前（＋虛擬式）|Reserva el billete antes de que suban los precios.|趁票價還沒漲之前先訂票。|固定接虛擬式（主詞相同時直接用 antes de＋原形）。
""")

tp("動詞介系詞搭配", "B1", """
acabar de + inf.|v.|剛剛做完某事|Acabo de terminar mi sesión diaria de vocabulario.|我剛剛做完今天的單字練習。|現在式表「剛做完」，未完成過去表「那時剛做完」。
dejar de + inf.|v.|停止做某事；戒掉|Dejó de fumar hace tres años y se siente mucho mejor.|他三年前戒菸了，現在感覺好多了。|固定搭配 de，常用於戒除習慣或中斷動作。
tratar de + inf.|v.|試圖；設法|Trato de escuchar al menos diez minutos de podcast cada día.|我每天設法至少聽十分鐘西語播客。|注意與 tratarse de（關於）區分。
tratarse de|v.|關於；是關於……的|La película se trata de la amistad entre dos músicos.|這部電影講述兩位音樂家之間的友誼。|常用第三人稱單數 se trata de。
darse cuenta de|v.|意識到；發覺|Me di cuenta de que había olvidado las llaves en casa.|我發覺自己把鑰匙忘在家裡了。|後接子句時不可漏掉 de（darse cuenta de que）。
encargarse de|v.|負責；承辦|Elena se encarga de coordinar las reuniones semanales.|艾蓮娜負責協調每週會議。|反身動詞＋de，職場與日常高頻。
arrepentirse de|v.|後悔；懊悔|Nunca me arrepentiré de haber aprendido español.|我永遠不會後悔學了西班牙文。|語幹變化 e→ie / e→i，搭配 de。
alegrarse de|v.|為……感到高興|Me alegro mucho de que hayas aprobado el examen.|我很高興你通過了考試。|後接不同主詞子句時用 de que＋虛擬式。
depender de|v.|取決於；依賴|El éxito del plan depende de nuestra constancia diaria.|計畫的成功取決於我們每天的毅力。|不可用 on/en，西語固定用 depender de。
quejarse de|v.|抱怨……|Muchos vecinos se quejan del ruido nocturno.|許多鄰居抱怨夜間噪音。|反身動詞＋de（de + el → del）。
aprovecharse de|v.|利用；佔……的便宜|No dejes que nadie se aproveche de tu amabilidad.|別讓任何人佔你善良的便宜。|帶貶義；中性「善用機會」直接用 aprovechar（不反身）。
despedirse de|v.|向……道別|Nos despedimos de nuestros amigos en la estación.|我們在車站向朋友道別。|語幹變化 e→i（me despido）。
soñar con|v.|夢見；夢想……|Desde pequeño sueño con viajar a Sudamérica.|我從小就夢想去南美洲旅行。|必考搭配：英文用 about/of，西語固定用 con！
contar con|v.|指望；擁有；算上|Puedes contar conmigo para preparar la presentación.|準備簡報這件事你可以放心交給我。|con + mí → conmigo。
conformarse con|v.|滿足於；將就|No te conformes con aprobar; intenta dominar el idioma.|別只滿足於及格，試著真正精通這門語言。|B2 閱讀與口說常見。
comprometerse con|v.|對……作出承諾；投入|La empresa se comprometió con el uso de energías limpias.|公司承諾使用潔淨能源。|後接動詞時用 comprometerse a + inf.。
estar de acuerdo con|loc.|同意某人／某看法|Estoy totalmente de acuerdo con tu análisis.|我完全同意你的分析。|同意某事也可用 estar de acuerdo en。
consistir en|v.|由……組成；在於|La prueba oral consiste en tres tareas diferentes.|口說測驗由三項不同的任務組成。|DELE 介紹考試或活動結構必用。
insistir en|v.|堅持……|El profesor insistió en practicar la pronunciación todos los días.|老師堅持每天都要練習發音。|後接子句用 insistir en que＋虛擬式。
fijarse en|v.|注意到；留意|Fíjate en las tildes cuando escribas el pretérito indefinido.|寫簡單過去式時要特別留意重音符號。|口語中比 notar 更常用。
confiar en|v.|信任；信賴|Confío plenamente en que lograrás tu objetivo.|我完全相信你一定會達成目標。|注意現在式重音：confío / confías / confía。
pensar en|v.|想念；思考……|Siempre pienso en aquel verano en Valencia.|我總會想起在瓦倫西亞的那個夏天。|pensar en＝想著；pensar de＝對……有什麼看法。
tardar en + inf.|v.|花費（時間）做某事|No tardé mucho en acostumbrarme al ritmo de la ciudad.|我沒花多久就習慣了這座城市的節奏。|固定搭配 en＋原形動詞。
convertirse en|v.|變成；轉變為|El reciclaje se ha convertido en un hábito imprescindible.|資源回收已經成為不可或缺的習慣。|強調本質或身分的轉變。
influir en|v.|對……產生影響|El entorno familiar influye mucho en los hábitos de lectura.|家庭環境對閱讀習慣有很大影響。|注意變位加 y：influyo / influye。
acostumbrarse a|v.|習慣於……|Ya me he acostumbrado a leer noticias en español.|我已經習慣看西語新聞了。|後接名詞或原形動詞。
atreverse a + inf.|v.|敢於……|Por fin me atreví a hablar con nativos sin miedo a equivocarme.|我終於敢不怕犯錯地跟母語者開口說話了。|反身動詞＋a。
negarse a + inf.|v.|拒絕做某事|Se negó a firmar el documento sin leerlo antes.|他拒絕在還沒閱讀前就簽署文件。|語幹變化 e→ie（me niego）。
dedicarse a|v.|從事；專注於……|Mi tía se dedica a la investigación médica.|我阿姨從事醫學研究。|詢問職業常用 ¿A qué te dedicas?。
renunciar a|v.|放棄……|No pienso renunciar a mis metas por un mal día.|我絕不因為一天的不順就放棄目標。|B2 常見動詞，固定接 a。
oponerse a|v.|反對……|Varios grupos se oponen a la construcción de esa autopista.|好幾個團體反對興建那條高速公路。|套用 poner 不規則變化（me opongo）。
interesarse por|v.|對……感興趣|Cada vez más jóvenes se interesan por la cultura hispana.|越來越多學子對西班牙語文化感興趣。|也常與 estar interesado en 互換。
preocuparse por|v.|為……擔心|No te preocupes por los errores; son parte del aprendizaje.|別擔心犯錯，那是學習的一部分。|反身動詞＋por。
optar por|v.|選擇；決定採用|Al final optamos por viajar en tren en lugar de avión.|最後我們選擇搭火車而不是搭飛機。|比 elegir 更書面正式。
luchar por|v.|為……而奮鬥／爭取|Debemos luchar por una sociedad más justa e inclusiva.|我們必須為更公平包容的社會而努力。|B2 社會議題寫作高頻詞。
""")

tp("高頻慣用語 Modismos", "B2", """
echar de menos|loc.|想念；懷念|Echo mucho de menos la comida casera de mi madre.|我非常想念媽媽做的家常菜。|西班牙最常用；拉美也常說 extrañar。
echar una mano|loc.|幫一把；搭把手|¿Me puedes echar una mano con estas cajas?|你能幫我搬一下這些箱子嗎？|極自然的生活口語。
tener en cuenta|loc.|考慮到；把……納入考量|Hay que tener en cuenta el presupuesto antes de decidir.|做決定之前必須把預算納入考量。|DELE 寫作與口說超高頻片語。
dar igual|loc.|無所謂；都一樣|Me da igual cenar pasta o ensalada hoy.|我今天晚餐吃義大利麵或沙拉都無所謂。|類似 gustar 結構：me da igual / me dan igual。
dar ganas de|loc.|讓人想做……|Al ver esa foto me dan ganas de ir a la playa.|看到那張照片讓我想去海邊。|固定複數 ganas，所以動詞常用 dan。
ponerse las pilas|loc.|打起精神；加把勁|Quedan tres meses para el examen; toca ponerse las pilas.|距離考試剩三個月，該上緊發條加把勁了！|字面「裝上電池」，西班牙超常用。
tomar el pelo|loc.|開玩笑；戲弄某人|¿De verdad ganaste la lotería o me estás tomando el pelo?|你真的中樂透了，還是在耍我？|字面「拉頭髮」。
meter la pata|loc.|出糗；說錯話／辦砸事|Metí la pata al preguntar por su exnovio delante de todos.|我在大家面前問起他前男友，真是說錯話出糗了。|非常道地的口語表現。
costar un ojo de la cara|loc.|貴得要命（花一大筆錢）|Alquilar un piso en el centro cuesta un ojo de la cara.|在市中心租一間公寓貴得要命。|等同英文 cost an arm and a leg。
estar en las nubes|loc.|心不在焉；發呆做白日夢|Perdona, hoy estoy en las nubes y no te escuché bien.|抱歉，我今天一直在放空，沒聽清楚你說的。|字面「在雲端上」。
no tener ni idea|loc.|完全不知道；毫無頭緒|No tengo ni idea de dónde dejé mis gafas.|我完全不知道把眼鏡放哪裡了。|比 no sé 語氣更自然強烈。
dar en el clavo|loc.|一針見血；說中要害|Con tu comentario diste en el clavo.|你的評論真是一針見血。|字面「敲中釘子」。
llamar la atención|loc.|引起注意；引人注目|Lo que más me llamó la atención fue su hospitalidad.|最引起我注意的是他們的好客。|DELE 口說描述圖片與經歷神句！
valer la pena|loc.|值得|El esfuerzo diario realmente vale la pena.|每天的努力真的非常值得。|也可說 merecer la pena（西班牙更偏愛）。
hacer caso|loc.|聽從；理會|Hice caso a tu consejo y empecé a repasar cada mañana.|我聽了你的建議，開始每天早上複習。|否定 no hacer ni caso＝完全不理睬。
hacer falta|loc.|需要；缺乏|Hace falta practicar la escucha todos los días.|每天練習聽力是必要的。|用法像 gustar：me hace falta / hacen falta。
llevarse bien|loc.|相處融洽|Me llevo muy bien con mis compañeros de clase.|我和班上同學相處得很融洽。|相反：llevarse mal（處不來）。
pasarlo bien|loc.|玩得開心|Lo pasamos genial durante las vacaciones en Granada.|我們在格拉納達度假時玩得超開心。|口語更強烈：pasarlo bomba / fenomenal。
quedarse en blanco|loc.|腦袋一片空白|Me puse tan nervioso en el oral que me quedé en blanco.|我在口說考場太緊張，腦袋頓時一片空白。|考試情境必背表達。
ir al grano|loc.|開門見山；直奔主題|Tenemos poco tiempo, así que vayamos directo al grano.|我們時間不多，就直接切入正題吧。|開會與口說討論實用。
en un abrir y cerrar de ojos|loc.|轉眼間；一眨眼|El año pasó en un abrir y cerrar de ojos.|這一年一眨眼就過去了。|生動的敘事片語。
por si acaso|loc.|以防萬一|Lleva un paraguas por si acaso llueve más tarde.|帶把傘吧，以防等一下下雨。|超實用的日常萬用片語。
a fin de cuentas|loc.|說到底；歸根結底|A fin de cuentas, lo más importante es la salud.|說到底，最重要的還是健康。|等同 al fin y al cabo。
a largo plazo|loc.|長期來看|La repetición espaciada da mejores resultados a largo plazo.|間隔複習在長期來看效果好得多。|對應 a corto plazo（短期來看）。
en absoluto|loc.|完全不；一點也不|—¿Te molesta si abro la ventana? —No, en absoluto.|「我開窗會打擾你嗎？」「不會，一點也不。」|禮貌又道地的強烈否定。
dar por hecho|loc.|視作理所當然；認定|No des por hecho que aprobarás sin practicar la escritura.|別理所當然以為不練寫作就能通過。|DELE B2 高階慣用語。
tener buena pinta|loc.|看起來很不錯（食物／計畫）|Esta paella tiene muy buena pinta.|這道海鮮飯看起來超好吃。|口語稱讚食物、餐廳或點子都適用。
sin duda alguna|loc.|毫無疑問|Sin duda alguna, la lectura diaria enriquece el vocabulario.|毫無疑問，每天閱讀能豐富詞彙量。|比 sin duda 更具說服力。
de vez en cuando|loc.|偶爾；時不時|De vez en cuando veo series españolas sin subtítulos.|我偶爾會不開字幕看西班牙影集。|敘述頻率必備。
a propósito|loc.|順便一提；故意地|A propósito, ¿ya te inscribiste en la convocatoria de julio?|順便一提，你已經報名七月梯次了嗎？|置於句首表「順帶一提」；置於動詞後表「故意」。
""")

tp("書信與評論文句型", "B2", """
Estimado/a señor/a:|loc.|敬啟者（正式書信稱呼）|Estimado señor director: me dirijo a usted para expresar mi opinión.|敬愛的主任先生：我寫信給您是為了表達我的意見。|DELE B2 Prueba 3 正式書信必背開頭（注意西語用冒號，不用逗號！）。
Le escribo con motivo de|loc.|我寫信是為了……（事由）|Le escribo con motivo del artículo publicado el pasado martes.|我寫信是針對上週二發表的文章。|正式投書、抱怨信、申請信皆萬用。
Me pongo en contacto con usted para|loc.|我與您聯繫是為了……|Me pongo en contacto con usted para solicitar información sobre el curso.|我與您聯繫是為了詢問課程相關資訊。|極自然的正式商務開頭。
Desde mi punto de vista|loc.|以我的觀點來看|Desde mi punto de vista, la educación ambiental debe empezar en la escuela.|以我的觀點來看，環境教育應從學校開始。|口說與寫作亮點開頭。
A mi juicio|loc.|依我判斷；在我看來|A mi juicio, esta medida beneficiará a toda la comunidad.|依我判斷，這項措施將造福整個社區。|比 creo que 更具 B2 學術質感。
No cabe duda de que|loc.|毫無疑問……（＋直陳式）|No cabe duda de que la inteligencia artificial está cambiando el empleo.|毫無疑問，人工智慧正在改變就業型態。|肯定表確定用直陳式；否定（cabe duda de que）則用虛擬式。
Cabe destacar que|loc.|值得一提的是……|Cabe destacar que la tasa de reciclaje aumentó un veinte por ciento.|值得一提的是，回收率提高了百分之二十。|DELE B2 圖表分析與文章摘要神句！
Conviene señalar que|loc.|有必要指出的是……|Conviene señalar que no todos los usuarios tienen el mismo acceso.|有必要指出的是，並非所有使用者都享有同等資源。|客觀、專業的論述句型。
Resulta evidente que|loc.|顯而易見的是……|Resulta evidente que necesitamos invertir más en energías renovables.|顯而易見，我們需要在再生能源上投入更多。|比 es obvio que 更優雅正式。
A modo de ejemplo|loc.|舉例來說|A modo de ejemplo, varias ciudades europeas ya limitan el tráfico en el centro.|舉例來說，好幾座歐洲城市已經限制市中心車流。|代替重複使用 por ejemplo。
A diferencia de|loc.|與……不同的是|A diferencia de hace diez años, hoy casi todo se gestiona en línea.|與十年前不同，如今幾乎所有事情都能線上辦理。|對比今昔或兩種方案超好用。
En comparación con|loc.|與……相比|En comparación con otros medios, el tren contamina mucho menos.|與其他交通工具相比，火車的污染少得多。|DELE B2 數據比較核心句型。
Sería conveniente que|loc.|如果能……將會很合適（＋過去虛擬式）|Sería conveniente que el ayuntamiento ampliara el horario de las bibliotecas.|如果市政府能延長圖書館開放時間將會很合適。|DELE B2 提建議高分句型：條件式＋過去虛擬式！
Urge tomar medidas para|loc.|迫切需要採取措施以……|Urge tomar medidas para reducir el desperdicio de alimentos.|迫切需要採取措施來減少食物浪費。|評論文與抗議信超有氣勢。
Si bien es cierto que|loc.|雖然……的確是事實（讓步句）|Si bien es cierto que el proyecto es caro, sus beneficios son duraderos.|雖然這項計畫的確昂貴，但它的效益是長遠的。|標準 B2 讓步＋反轉高分框架。
No obstante, habría que matizar que|loc.|不過，必須補充說明的是……|No obstante, habría que matizar que la situación varía según la región.|不過，必須補充說明的是，情況會因地區而異。|展現 B2 思辨深度的殺手級句型。
Le agradezco de antemano su atención|loc.|預先感謝您的關注|Le agradezco de antemano su atención y colaboración.|預先感謝您的關注與協助。|正式書信結尾萬用句。
Quedo a la espera de su respuesta|loc.|靜候您的回覆|Quedo a la espera de su pronta respuesta.|靜候您的早日回覆。|DELE B2 投書／申請信標準收尾。
Atentamente,|loc.|此致敬禮（正式信件署名）|Sin otro particular, le saluda atentamente, Carlos Lin.|無他事項，此致敬禮，林卡洛斯。|正式書信最後一行必寫。
Por todo lo expuesto|loc.|綜上所述|Por todo lo expuesto, considero imprescindible revisar la normativa actual.|綜上所述，我認為修訂現行規範勢在必行。|正式議論文壓軸總結句！
""")
