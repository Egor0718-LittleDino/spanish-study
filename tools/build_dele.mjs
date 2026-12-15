// Generates fish-app/web/spanish/data/dele.json:
// 12 DELE B2 Writing (Prueba 3) & Speaking (Prueba 4) tasks with rubrics, connectors, and studio-audio model answers.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const outPath = path.resolve(__dirname, '..', '..', 'web', 'spanish', 'data', 'dele.json');

const TASKS = [
  {
    id: 'W1', part: 'write', type: '正式書信（投書報社）', title: '過度旅遊與居民生活品質',
    prompt: '請寫一封 150–180 字的正式投書給當地報社主任（Carta al director），表達你對市中心過度旅遊的看法：1) 說明寫信事由；2) 指出對房租與社區安寧的影響；3) 提出至少兩項具體改善措施；4) 正式結尾。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['Estimado señor director:', 'Le escribo con motivo de', 'Cabe destacar que', 'Sería conveniente que', 'Atentamente,'],
    checklist: ['正式開頭使用冒號（Estimado/a...:）', '清楚分段（開頭事由 → 問題分析 → 建議 → 結尾）', '至少使用 2 個 B2 連接詞（no obstante / asimismo / en definitiva）', '至少使用 1 句虛擬式建議句（Sería conveniente que + 過去虛擬式）'],
    modelEs: 'Estimado señor director: Le escribo con motivo del artículo publicado el pasado domingo sobre el aumento del turismo en el centro histórico. Si bien es cierto que el sector turístico genera empleo e impulsa la economía local, resulta evidente que la masificación está afectando gravemente a los vecinos. En primer lugar, la proliferación de pisos turísticos ha disparado el precio del alquiler, obligando a muchas familias a marcharse del barrio. Asimismo, el ruido nocturno dificulta el descanso diario. Por todo ello, sería conveniente que el ayuntamiento limitara las licencias vacacionales y fomentara rutas culturales en zonas menos concurridas. Asimismo, urge reforzar el transporte público para reducir el tráfico en las calles peatonales. En definitiva, no se trata de rechazar a los visitantes, sino de lograr un modelo sostenible que respete a quienes vivimos aquí todo el año. Le agradezco de antemano su atención. Atentamente, Sofía Chen.',
    modelZh: '敬愛的總編輯先生：我寫信是針對上週日刊登的歷史城區觀光激增報導。雖然觀光確實帶來就業與經濟動能，但過度擁擠已嚴重影響居民。首先，短租公寓暴增推高了房租；此外，夜間噪音妨礙作息。因此市政府宜限制度假屋執照並推廣分流路線，同時強化大眾運輸。歸根結底，我們並非排斥旅客，而是追求尊重居民的永續模式。預先感謝您的關注。此致敬禮。'
  },
  {
    id: 'W2', part: 'write', type: '正式書信（市府建言）', title: '延長公共圖書館與學習空間開放時間',
    prompt: '請寫一封 150–180 字的正式建議信給市長或文化局：1) 自我介紹並說明市民與學生的需求；2) 描述現行週末與夜間閉館造成的困擾；3) 提議具體調整方案（例如考季延長開放、增設安靜自修區）；4) 禮貌收尾。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['Me pongo en contacto con usted para', 'Desde mi punto de vista', 'Propongo que', 'Quedo a la espera de su respuesta'],
    checklist: ['使用您（usted）維持一致的正式敬語', '具體描述現況問題並提出可行方案', '正確使用 propongo que / aconsejo que + 虛擬式', '字數落在 150–180 字區間'],
    modelEs: 'Estimada señora concejala de Cultura: Me pongo en contacto con usted como vecina y estudiante universitaria para solicitar una ampliación del horario de la biblioteca municipal. Actualmente, el centro cierra a las ocho de la tarde entre semana y permanece cerrado los domingos. Sin embargo, muchas personas que trabajamos o asistimos a clase durante el día solo disponemos de la noche y el fin de semana para estudiar con tranquilidad. A mi juicio, la biblioteca cumple una función social imprescindible, especialmente para quienes no cuentan con un espacio silencioso en casa. Por consiguiente, propongo que se prolongue la apertura hasta las diez de la noche durante los periodos de exámenes y que se habilite al menos una sala de lectura los domingos. Confío en que estudien esta propuesta, ya que beneficiaría enormemente a toda la comunidad. Quedo a la espera de su pronta respuesta. Le saluda atentamente, Lucía Wang.',
    modelZh: '敬愛的文化局議員女士：我以市民與大學生身分致信，請求延長市立圖書館開放時間。目前平日晚間八點閉館且週日休館，但上班族與學生僅能在夜間與週末專心讀書。依我之見，圖書館具關鍵社會功能，因此建議考季延長至晚間十點並於週日開放至少一間閱覽室。期盼貴局研議。靜候佳音，此致敬禮。'
  },
  {
    id: 'W3', part: 'write', type: '正式書信（申訴抱怨）', title: '線上語言課程品質與服務申訴信',
    prompt: '你報名了一家語言學校的 DELE 線上課程，卻遇到平台斷線與教材遲未寄送問題。請寫一封 150–180 字的正式申訴信：1) 說明報名資訊；2) 條列遇到的兩個問題；3) 提出合理補償要求（補課或部分退費）；4) 語氣堅定而禮貌。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['Me dirijo a ustedes para', 'Pese a que', 'Exijo que', 'De no recibir solución'],
    checklist: ['清楚交代事件經過（使用過去式）', '禮貌但堅定地提出補償方案', '正確運用虛擬式（solicito que / espero que）', '包含正式署名與聯絡期待'],
    modelEs: 'Estimados responsables del departamento de atención al alumno: Me dirijo a ustedes para expresar mi malestar respecto al curso intensivo en línea de preparación al DELE B2 en el que me matriculé el mes pasado. En primer lugar, la plataforma de videoconferencia ha sufrido cortes continuos durante las últimas tres sesiones, lo que ha impedido seguir las explicaciones del profesor con normalidad. Además, pese a que pagué el suplemento correspondiente, todavía no he recibido el manual digital prometido al inicio del programa. Dado que elegí su academia por su prestigio, esta situación me resulta muy decepcionante. Por lo tanto, solicito que solucionen los fallos técnicos de inmediato, me envíen el material esta misma semana y nos ofrezcan dos clases adicionales de compensación. En caso contrario, me veré obligado a pedir el reembolso parcial de la matrícula. Quedo a la espera de una respuesta rápida. Atentamente, Mateo Lin.',
    modelZh: '敬愛的學員服務部負責人：我致信表達對上月報名之 DELE B2 線上密集班的不滿。首先，近三堂課視訊平台頻頻斷線；其次，儘管已繳交教材費仍未收到電子書。因此我請求立即修復技術問題、本週補發教材並提供兩堂補課，否則將申請部分退費。靜候迅速回覆，此致敬禮。'
  },
  {
    id: 'W4', part: 'write', type: '評論文（Artículo de opinión）', title: '遠距工作（Teletrabajo）是未來常態嗎？',
    prompt: '請寫一篇 150–180 字的評論文探討遠距工作的利與弊：1) 說明近年職場趨勢；2) 對比優點（省通勤、彈性）與缺點（社交孤立、工時模糊）；3) 提出你認為最理想的折衷模式（混合辦公）。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['Por un lado... por otro', 'No obstante', 'A largo plazo', 'En conclusión'],
    checklist: ['有吸引人的文章標題', '平衡呈現正反雙方論點', '使用至少 3 個高階論述連接詞', '結尾給出明確立場與展望'],
    modelEs: 'El teletrabajo: ¿ventaja o trampa? En los últimos años, trabajar desde casa ha dejado de ser una excepción para convertirse en una realidad habitual en numerosos sectores. Por un lado, sus beneficios son indiscutibles: permite ahorrar horas de desplazamiento diario, reduce las emisiones contaminantes y facilita la conciliación familiar. No obstante, también presenta inconvenientes que conviene analizar. Muchos empleados señalan que resulta difícil desconectar al final de la jornada, lo que a largo plazo puede generar agotamiento y sensación de aislamiento. Además, la falta de contacto directo con los compañeros a veces frena la creatividad en equipo. Desde mi punto de vista, la solución más equilibrada consiste en adoptar un modelo híbrido que combine dos o tres días presenciales con el trabajo remoto. En conclusión, siempre y cuando existan normas claras que protejan el derecho a la desconexión, el teletrabajo puede mejorar notablemente nuestra calidad de vida.',
    modelZh: '遠距工作：優勢還是陷阱？近年居家辦公已成常態。一方面能省通勤、減碳並兼顧家庭；不過另一方面也容易難以真正下班、產生孤立感並削弱團隊火花。我認為最平衡的解方是結合實體與遠距的混合模式。總之，只要保障離線權，遠距工作能顯著提升生活品質。'
  },
  {
    id: 'W5', part: 'write', type: '評論文（科技與教育）', title: '人工智慧（IA）在學習與教育中的角色',
    prompt: '請寫一篇 150–180 字的文章評論人工智慧對教育的影響：1) 舉出 AI 協助個人化學習的例子；2) 指出過度依賴的風險（抄襲、削弱獨立思考）；3) 建議學校與學生應如何正確使用。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['No cabe duda de que', 'A modo de ejemplo', 'Habría que', 'En definitiva'],
    checklist: ['清楚區分機會與風險兩大段落', '使用具體舉例句型（A modo de ejemplo）', '包含 1 句條件式建議（Habría que / Deberíamos）', '詞彙精準不重複'],
    modelEs: 'La inteligencia artificial en las aulas. No cabe duda de que la inteligencia artificial está transformando la manera en que aprendemos y enseñamos. A modo de ejemplo, estas herramientas permiten practicar idiomas de forma personalizada, corregir borradores al instante y adaptar los ejercicios al ritmo de cada estudiante. Sin embargo, su uso sin criterio despierta una preocupación legítima entre los docentes. Si los alumnos utilizan la tecnología únicamente para redactar trabajos sin reflexionar, corren el riesgo de perder su capacidad crítica y creativa. Por consiguiente, lejos de prohibirla por completo, habría que enseñar a los jóvenes a emplearla con responsabilidad y espíritu analítico. Conviene diseñar evaluaciones orales y proyectos prácticos donde el razonamiento propio sea insustituible. En definitiva, la inteligencia artificial debe funcionar como un apoyo que potencie el talento humano, nunca como un sustituto del esfuerzo personal.',
    modelZh: '教室裡的人工智慧。毫無疑問 AI 正改變教與學，例如能個人化練外語與即時批改草稿。然而盲目依賴恐削弱思辨與創造力。因此與其全面禁止，不如教導學生負責任使用並加強口說與實作評量。歸根結底，AI 應是放大天賦的助手，而非取代個人努力。'
  },
  {
    id: 'W6', part: 'write', type: '評論文（社會與環境）', title: '推廣永續交通與低碳城市',
    prompt: '請寫一篇 150–180 字的文章，分析大城市應如何減少私家車依賴：1) 說明目前交通與空汙現況；2) 比較地鐵、單車道與低排放區的效果；3) 提出兼顧郊區通勤族的配套措施。',
    minWords: 150, maxWords: 180, mins: 25,
    phrases: ['Resulta evidente que', 'En comparación con', 'Conviene señalar que', 'Por todo lo expuesto'],
    checklist: ['使用比較結構（En comparación con）', '展現換位思考（照顧郊區居民）', '至少 1 次虛擬式或條件句', '結尾有力總結'],
    modelEs: 'Hacia ciudades más limpias y habitables. Resulta evidente que el exceso de vehículos privados constituye uno de los mayores retos ambientales en las grandes metrópolis. En comparación con el coche particular, el transporte público y la bicicleta contaminan muchísimo menos y ocupan una fracción mínima del espacio urbano. Por ello, numerosas capitales europeas han creado carriles bici seguros y zonas de bajas emisiones en el centro. Conviene señalar, no obstante, que estas restricciones solo funcionan de manera justa si se acompaña a quienes viven en la periferia. Sería imprescindible aumentar la frecuencia de los trenes de cercanías y habilitar aparcamientos disuasorios gratuitos junto a las estaciones. Asimismo, tarifas más asequibles animarían a más ciudadanos a cambiar sus hábitos cotidianos. Por todo lo expuesto, lograr una movilidad sostenible exige combinar conciencia ecológica con inversiones decididas en infraestructuras públicas.',
    modelZh: '邁向更潔淨宜居的城市。顯然私家車過多是都會區一大挑戰，相較之下大眾運輸與單車污染低得多。然而管制措施必須搭配郊區配套，例如加密近郊火車班次、在車站旁設免費轉乘停車場並降低票價。綜上所述，永續交通需要環保意識與公部門建設並進。'
  },
  {
    id: 'S1', part: 'speak', type: 'Tarea 1（提案評估獨白）', title: '推動社區減塑與資源回收的方案',
    prompt: '【口說 Tarea 1：準備 2 分鐘 → 獨白 2–3 分鐘】請針對「社區減少塑膠垃圾」評估以下 3 個提案的優缺點，並選出你最支持的一個：A) 超市全面收費提供布袋；B) 在社區設置回收換點數機器；C) 在中小學舉辦零廢棄工作坊。',
    prepMin: 2, talkMin: 3,
    phrases: ['En primer lugar, me gustaría comentar...', 'A favor de esta propuesta diría que...', 'Sin embargo, veo un inconveniente:', 'Si tuviera que elegir una, optaría por...'],
    checklist: ['清楚開場點出主題', '每個方案各講 1 個優點與 1 個限制', '自然使用口語過渡詞（Bueno / Además / Por otra parte）', '最後明確選出最佳方案並總結原因'],
    modelEs: 'Hoy me gustaría analizar varias propuestas para reducir el consumo de plástico en nuestra comunidad. En primer lugar, cobrar por las bolsas y ofrecer telas reutilizables es una medida sencilla y de efecto inmediato; sin embargo, a veces la gente olvida llevar su bolsa y termina comprando más. Por otro lado, instalar máquinas que premien el reciclaje con puntos me parece una idea muy atractiva, ya que motiva especialmente a los jóvenes, aunque requiere una inversión inicial bastante alta. En tercer lugar, organizar talleres de residuo cero en los colegios tiene un impacto enorme a largo plazo, porque educa a las futuras generaciones, si bien sus resultados tardan más en notarse. Si tuviera que elegir la mejor opción, optaría por combinar la educación escolar con los puntos de reciclaje, puesto que así unimos conciencia ambiental con incentivos prácticos.',
    modelZh: '今天我想分析幾項社區減塑提案。首先收費改用布袋簡單見效，但民眾偶爾會忘記帶；其次回收換點數對年輕人很有吸引力，但初期成本較高；第三校園零廢棄工作坊長期影響深遠，只是見效較慢。若要選擇，我會結合校園教育與回收點數，兼顧環保意識與實際誘因。'
  },
  {
    id: 'S2', part: 'speak', type: 'Tarea 1（提案評估獨白）', title: '鼓勵青少年閱讀與減少手機成癮',
    prompt: '【口說 Tarea 1：準備 2 分鐘 → 獨白 2–3 分鐘】請評估以下鼓勵青少年多看書、少滑手機的方案：A) 校園上課期間全面禁用手機；B) 設立青少年讀書會與作家對談；C) 政府發放購書與文化消費券。',
    prepMin: 2, talkMin: 3,
    phrases: ['A mi modo de ver', 'No estoy del todo convencido de', 'Lo más positivo es que', 'En resumen, creo que...'],
    checklist: ['避免單調列點，使用連接詞串接', '針對禁手機提出正反平衡觀點', '至少使用 1 句虛擬式表達期望或建議', '控制在 2–3 分鐘自然語速'],
    modelEs: 'El exceso de tiempo frente a las pantallas es un tema que preocupa a muchas familias hoy en día. Respecto a prohibir el móvil en los institutos, reconozco que mejora la concentración en clase; no obstante, creo que prohibir sin educar puede generar rechazo. En cambio, organizar clubes de lectura juveniles y encuentros con autores resulta mucho más inspirador, ya que convierte la lectura en una actividad social y divertida. Por último, entregar bonos culturales para comprar libros me parece una iniciativa excelente para eliminar la barrera económica, siempre y cuando se acompañe de buenas recomendaciones. En resumen, si queremos que los adolescentes lean por placer, es fundamental ofrecerles historias cercanas a sus intereses en lugar de imponer castigos.',
    modelZh: '螢幕時間過長是許多家庭的擔憂。校園禁手機雖能提升專注，但缺乏引導易引起反彈；相反地，舉辦青少年讀書會與作家對談能把閱讀變成有趣的社交活動；發放文化購書券也能降低門檻。總之，想讓青少年愛上閱讀，提供貼近興趣的好書比懲罰更有效。'
  },
  {
    id: 'S3', part: 'speak', type: 'Tarea 1（提案評估獨白）', title: '改善職場壓力與員工身心健康',
    prompt: '【口說 Tarea 1：準備 2 分鐘 → 獨白 2–3 分鐘】一家企業想降低員工壓力，考慮三種方案：A) 試辦週休三日（四天工作制）；B) 辦公室提供免費心理諮商與瑜珈課；C) 嚴格禁止下班後傳送工作訊息。請評析並選擇。',
    prepMin: 2, talkMin: 3,
    phrases: ['Resulta muy interesante comparar...', 'A primera vista parece...', 'El problema es que...', 'Personalmente, me inclino por...'],
    checklist: ['分析實施可行性（中小企業 vs 大企業）', '運用職場 B2 詞彙（productividad / conciliación / agotamiento）', '用條件式提出改進建議', '清楚總結立場'],
    modelEs: 'Cada vez más empresas comprenden que cuidar la salud mental mejora también la productividad. A primera vista, la semana laboral de cuatro días parece la opción ideal porque ofrece más descanso; sin embargo, puede resultar difícil de aplicar en sectores de atención al público. Por otra parte, ofrecer clases de yoga o apoyo psicológico en la oficina demuestra interés por el equipo, pero no resuelve el problema de fondo si la carga de trabajo sigue siendo excesiva. Por eso, personalmente me inclino por prohibir los mensajes laborales fuera del horario oficial. Respetar el tiempo libre no cuesta dinero a la empresa y permite que cada empleado recargue energías de verdad. En definitiva, la clave está en organizar mejor las tareas y respetar la desconexión digital.',
    modelZh: '越來越多企業明白照顧心理健康也能提升生產力。四天工作制看似理想，但在服務業難以全面推行；提供瑜珈或心理諮商雖立意良好，卻未解決過勞根源。因此我最支持嚴格禁止下班傳工作訊息，零成本卻能讓員工真正充電。'
  },
  {
    id: 'S4', part: 'speak', type: 'Tarea 2（情境描述與延伸）', title: '咖啡館與共享空間的數位游牧文化',
    prompt: '【口說 Tarea 2：看情境想像與延伸】想像一張照片：兩位年輕人在明亮的咖啡館用筆電工作，桌上擺著咖啡與筆記本。請描述：1) 他們可能在做什麼、關係為何；2) 這種工作方式的優缺點；3) 你自己喜歡在哪裡讀書或工作？',
    prepMin: 2, talkMin: 3,
    phrases: ['En esta escena podemos ver...', 'Me da la impresión de que...', 'Probablemente estén...', 'En mi caso personal...'],
    checklist: ['使用推測語氣（parece que / probablemente + 虛擬式 / deben de ser）', '自然描述環境氛圍與人物表情', '連結到自身的學習／工作習慣', '語調自然不背稿'],
    modelEs: 'En esta escena podemos ver a dos jóvenes trabajando con sus portátiles en una cafetería muy luminosa y acogedora. Por su expresión concentrada y los apuntes sobre la mesa, me da la impresión de que son compañeros de universidad o profesionales independientes preparando un proyecto conjunto. Probablemente hayan elegido este lugar porque les resulta más estimulante que trabajar solos en casa. Sin duda, este ambiente fomenta la creatividad; no obstante, el ruido de fondo o una conexión inestable pueden convertirse en distracciones. En mi caso personal, suelo alternar entre mi escritorio en casa, donde necesito silencio para memorizar vocabulario, y una biblioteca cercana cuando quiero mantener la disciplina durante varias horas.',
    modelZh: '在這個場景中可以看到兩位年輕人在明亮溫馨的咖啡館用筆電工作。從專注神情與筆記推測，他們可能是同學或自由工作者正在討論專案。這種環境有助激發創意，但背景噪音與網路不穩也是缺點。就我個人而言，背單字時喜歡在家安靜讀，想長時間專注則會去圖書館。'
  },
  {
    id: 'S5', part: 'speak', type: 'Tarea 2（情境描述與延伸）', title: '都會生活與健康飲食運動習慣',
    prompt: '【口說 Tarea 2：看情境想像與延伸】想像一張照片：週末早晨許多人在城市公園慢跑、騎單車與伸展，旁邊有市集攤位販售新鮮蔬果。請描述：1) 畫面傳達的生活方式；2) 現代人維持健康的困難；3) 你平常如何紓壓與保持活力？',
    prepMin: 2, talkMin: 3,
    phrases: ['Lo que más llama la atención es...', 'Se nota que...', 'Hoy en día cuesta mucho...', 'Para mantener el equilibrio...'],
    checklist: ['運用感官與氛圍形容詞', '對比忙碌平日與放鬆週末', '自然帶入自身運動／作息經驗', '使用正確的過去與現在時態切換'],
    modelEs: 'Lo que más llama la atención en esta imagen es la energía positiva de un parque urbano un domingo por la mañana. Se nota que las personas de distintas edades aprovechan el buen tiempo para hacer ejercicio al aire libre y comprar alimentos frescos en el mercado cercano. Hoy en día, con jornadas largas y tanta comida ultraprocesada, cuesta mucho mantener hábitos saludables entre semana. Sin embargo, pequeños gestos marcan una gran diferencia. Para mantener el equilibrio, intento caminar al menos treinta minutos diarios, cocinar en casa siempre que puedo y dormir ocho horas. Cuando logro seguir esa rutina, me siento con mucha más claridad mental para estudiar español y disfrutar del día.',
    modelZh: '這幅畫面最吸睛的是週日早晨城市公園裡滿滿的正能量，不同年齡層的人正把握好天氣運動並採買新鮮蔬果。現代人平日工時長，要維持健康習慣並不容易，但我會盡量每天走三十分鐘、自己下廚並睡足八小時，讓頭腦更清晰也更有動力學西語。'
  },
  {
    id: 'S6', part: 'speak', type: 'Tarea 2（情境描述與延伸）', title: '語言學習與跨文化交流經驗',
    prompt: '【口說 Tarea 2：看情境想像與延伸】想像一張照片：來自不同國家的朋友在餐桌前邊吃海鮮飯（paella）邊開懷大笑聊天。請描述：1) 跨文化聚會的價值；2) 學外語時最大的挑戰與突破；3) 你拿到 DELE B2 後最想做什麼？',
    prepMin: 2, talkMin: 3,
    phrases: ['Esta imagen refleja perfectamente...', 'Lo más enriquecedor de aprender un idioma es...', 'Al principio me costaba mucho...', 'Mi mayor ilusión es...'],
    checklist: ['自然切換過去經驗（imperfecto / indefinido）與未來目標（futuro）', '使用高分慣用語（merecer la pena / abrir puertas / quedarse en blanco）', '展現真實個人動機與情感', '流暢收尾'],
    modelEs: 'Esta imagen refleja perfectamente lo más enriquecedor de aprender un idioma extranjero: conectar con personas de otras culturas alrededor de una mesa. Al principio, estudiar español me costaba bastante, sobre todo distinguir los tiempos del pasado y entender cuando los nativos hablaban muy deprisa. A veces incluso me quedaba en blanco por miedo a cometer errores. Sin embargo, gracias a la práctica constante, a escuchar noticias cada día y a perder la vergüenza, he notado un progreso enorme. Mi mayor ilusión tras aprobar el examen DELE B2 es viajar por España y Latinoamérica con total independencia, conversar sin barreras con la gente local y leer novelas en su versión original. Sin duda, todo el esfuerzo merece la pena.',
    modelZh: '這張照片完美呈現學外語最珍貴的價值：與不同文化背景的朋友圍桌交流。起初學西語時，分辨過去時態與聽懂母語者快語速對我來說很吃力，有時甚至怕犯錯而腦袋空白。但靠著每天持續練習與聽新聞，進步非常明顯。通過 DELE B2 後我最想自由走訪西班牙與拉美，無障礙聊天並閱讀原版小說。'
  }
];

fs.writeFileSync(outPath, JSON.stringify({ tasks: TASKS }), 'utf8');
console.log(`Generated dele.json: ${TASKS.length} DELE B2 tasks (${TASKS.filter(t => t.part === 'write').length} writing, ${TASKS.filter(t => t.part === 'speak').length} speaking)`);
