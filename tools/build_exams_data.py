"""Generates data/exams.json for the interactive DELE A1-C2 Exam Hub (exam.html).
Contains 18 complete graded exam sets across all 6 CEFR levels (A1, A2, B1, B2, C1, C2)
x 3 official objective exam types:
  - reading : Comprensión de lectura (graded passages + comprehension MCQs + evidence + audio)
  - listen  : Comprensión auditiva (graded spoken scripts + blind-listening player + MCQs + transcript)
  - use     : Uso de la lengua / Conciencia comunicativa (multi-blank exam cloze + Chinese option glosses)
Every option includes a Chinese gloss (`sub`) so wrong options immediately show their Chinese meaning
and can be clicked for detailed review after submission!
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_PATH = ROOT / "web" / "spanish" / "data" / "exams.json"

EXAMS = [
    # ==================== A1 ====================
    {
        "id": "A1-R1", "l": "A1", "kind": "reading", "src": "DELE A1・Examen 1 & 2",
        "title": "社區布告欄與餐廳優惠公告", "mins": 10,
        "passage": "AVISO A LOS VECINOS: El próximo sábado abrimos una cafetería nueva en la calle Mayor, número doce, al lado de la farmacia. De lunes a viernes el menú del día cuesta doce euros e incluye primer plato, segundo plato, pan, bebida y postre. Los domingos cerramos por la tarde, pero por la mañana servimos desayunos con zumo de naranja natural y café cortado desde las ocho hasta las doce. ¡Os esperamos!",
        "passageZh": "致鄰居公告：下週六我們在主街 12 號藥局旁新開一家咖啡餐館。週一至週五每日套餐 12 歐元，含前菜、主菜、麵包、飲料與甜點。週日下午公休，但上午八點至十二點供應含現榨柳橙汁與瑪奇朵的早餐。期待您的光臨！",
        "questions": [
            {
                "q": "¿Dónde está la nueva cafetería?",
                "qZh": "這家新咖啡餐館位在哪裡？",
                "opts": [
                    {"t": "Al lado de la farmacia.", "sub": "在藥局旁邊。"},
                    {"t": "Detrás de la estación de metro.", "sub": "在地鐵站後面。"},
                    {"t": "En el cuarto piso del edificio.", "sub": "在大樓的四樓。"}
                ],
                "a": 0,
                "exp": "原文明確寫道「en la calle Mayor, número doce, al lado de la farmacia（主街 12 號藥局旁）」。"
            },
            {
                "q": "¿Cuánto cuesta el menú del día entre semana?",
                "qZh": "平日的每日套餐多少錢？",
                "opts": [
                    {"t": "Ocho euros.", "sub": "八歐元（那是早餐開始時間 8 點）。"},
                    {"t": "Doce euros.", "sub": "十二歐元。"},
                    {"t": "Quince euros.", "sub": "十五歐元。"}
                ],
                "a": 1,
                "exp": "原文：「De lunes a viernes el menú del día cuesta doce euros（週一至週五每日套餐 12 歐元）」。"
            },
            {
                "q": "¿Cuándo cierra la cafetería los domingos?",
                "qZh": "咖啡餐館週日什麼時候休息？",
                "opts": [
                    {"t": "Todo el día.", "sub": "全天公休。"},
                    {"t": "Por la mañana.", "sub": "上午休息。"},
                    {"t": "Por la tarde.", "sub": "下午公休。"}
                ],
                "a": 2,
                "exp": "原文：「Los domingos cerramos por la tarde, pero por la mañana servimos desayunos（週日下午公休，上午供應早餐）」。"
            }
        ]
    },
    {
        "id": "A1-L1", "l": "A1", "kind": "listen", "src": "DELE A1・Examen 3 & 5",
        "title": "電話留言：預約看房與問路指引", "mins": 8,
        "passage": "Hola, Marta, soy Javier. Te llamo por el apartamento en alquiler. Es un estudio muy luminoso en la tercera planta con ascensor y calefacción central. Está en la avenida del Sol, muy cerca del parque. Para llegar desde la estación de metro, sal a la calle, sigue todo recto dos minutos y gira a la izquierda en la panadería. Podemos verlo mañana martes a las cinco de la tarde. Si no puedes a esa hora, escríbeme un mensaje.",
        "passageZh": "嗨，瑪塔，我是哈維爾。我打電話是為了出租公寓的事。那是一間位於三樓、非常明亮的套房，有電梯和中央暖氣，在太陽大道上，離公園很近。從地鐵站過來，出站直走兩分鐘在麵包店左轉就到了。我們明天週二下午五點可以去看房，若那時間不行再傳訊息給我。",
        "questions": [
            {
                "q": "¿En qué piso está el estudio?",
                "qZh": "這間套房在幾樓？",
                "opts": [
                    {"t": "En el primer piso.", "sub": "一樓。"},
                    {"t": "En el tercer piso.", "sub": "三樓（tercera planta）。"},
                    {"t": "En el quinto piso.", "sub": "五樓（5 是看房時間五點）。"}
                ],
                "a": 1,
                "exp": "聽力關鍵句：「en la tercera planta（三樓）」。DELE A1 常考序數（primero/segundo/tercero）與時間數字混淆陷阱。"
            },
            {
                "q": "¿Dónde tiene que girar Marta para llegar al edificio?",
                "qZh": "瑪塔走到哪裡需要左轉？",
                "opts": [
                    {"t": "En la farmacia.", "sub": "在藥局。"},
                    {"t": "En la panadería.", "sub": "在麵包店。"},
                    {"t": "En el supermercado.", "sub": "在超市。"}
                ],
                "a": 1,
                "exp": "原文：「sigue todo recto dos minutos y gira a la izquierda en la panadería（直走兩分鐘在麵包店左轉）」。"
            },
            {
                "q": "¿Cuándo quedan para ver el apartamento?",
                "qZh": "他們約好什麼時候看房？",
                "opts": [
                    {"t": "El martes por la tarde.", "sub": "週二下午五點。"},
                    {"t": "El lunes por la mañana.", "sub": "週一上午。"},
                    {"t": "El viernes por la noche.", "sub": "週五晚上。"}
                ],
                "a": 0,
                "exp": "原文：「Podemos verlo mañana martes a las cinco de la tarde（明天週二下午五點）」。"
            }
        ]
    },
    {
        "id": "A1-U1", "l": "A1", "kind": "use", "src": "DELE A1・Apuntes 綜合填空",
        "title": "A1 核心語法綜合克漏字：我的家庭與週末", "mins": 8,
        "passage": "Hola, me llamo Elena y ___(1)___ de Valencia. Tengo veinticinco años y ___(2)___ soltera. Mi hermano mayor es muy simpático, tiene el pelo corto y ___(3)___ gafas. De lunes a viernes trabajo ___(4)___ las nueve hasta las cinco, y siempre voy a la oficina ___(5)___ metro porque no tengo coche.",
        "passageFull": "Hola, me llamo Elena y soy de Valencia. Tengo veinticinco años y estoy soltera. Mi hermano mayor es muy simpático, tiene el pelo corto y lleva gafas. De lunes a viernes trabajo desde las nueve hasta las cinco, y siempre voy a la oficina en metro porque no tengo coche.",
        "passageZh": "你好，我叫艾蓮娜，來自瓦倫西亞。我二十五歲，目前單身。我哥哥非常友善，留短髮且戴眼鏡。週一到週五我從九點工作到五點，因為沒車，我都搭地鐵去辦公室。",
        "questions": [
            {
                "q": "空格 (1)：me llamo Elena y ___ de Valencia.",
                "qZh": "表達籍貫與來源地應選哪個動詞？",
                "opts": [
                    {"t": "soy", "sub": "ser（表籍貫／國籍：soy de Valencia）"},
                    {"t": "estoy", "sub": "estar（表位置或暫時狀態，不表籍貫）"},
                    {"t": "tengo", "sub": "tener（表擁有或年齡）"}
                ],
                "a": 0,
                "exp": "DELE A1 Unit 1 核心考點：國籍與出生地一律用 ser de。"
            },
            {
                "q": "空格 (2)：Tengo veinticinco años y ___ soltera.",
                "qZh": "表達婚姻狀態（單身）應搭配哪個動詞？",
                "opts": [
                    {"t": "hay", "sub": "haber（表存在「有」）"},
                    {"t": "estoy", "sub": "estar（表婚姻狀態：estar soltero/casado）"},
                    {"t": "llevo", "sub": "llevar（表穿戴眼鏡衣物）"}
                ],
                "a": 1,
                "exp": "Edelsa DELE A1 p.18 明載：表達婚姻狀態（soltero, casado, divorciado, viudo）標準搭配 estar。"
            },
            {
                "q": "空格 (3)：tiene el pelo corto y ___ gafas.",
                "qZh": "「戴眼鏡」應選哪個動詞？",
                "opts": [
                    {"t": "es", "sub": "ser（形容本質性格，不接眼鏡）"},
                    {"t": "lleva", "sub": "llevar（穿戴衣物、眼鏡、留鬍子）"},
                    {"t": "hace", "sub": "hacer（做動作或表天氣）"}
                ],
                "a": 1,
                "exp": "Edelsa DELE A1 p.18：描述眼鏡（gafas）、鬍子（barba / bigote）與衣物固定用 llevar 或 tener。"
            },
            {
                "q": "空格 (4)：trabajo ___ las nueve hasta las cinco",
                "qZh": "後方有定冠詞 las 且配 hasta 時，前方介系詞應用？",
                "opts": [
                    {"t": "de", "sub": "de... a...（前後不加冠詞，且須配 a）"},
                    {"t": "desde", "sub": "desde las... hasta las...（有冠詞且配 hasta）"},
                    {"t": "por", "sub": "por（表時段如 por la mañana）"}
                ],
                "a": 1,
                "exp": "Edelsa DELE A1 p.66 經典考點：de ocho a cinco（無冠詞）vs. desde las nueve hasta las cinco（有冠詞）。"
            },
            {
                "q": "空格 (5)：siempre voy a la oficina ___ metro",
                "qZh": "「搭地鐵」應使用哪個介系詞？",
                "opts": [
                    {"t": "a", "sub": "a（僅用於步行 ir a pie）"},
                    {"t": "con", "sub": "con（表陪伴「和…一起」）"},
                    {"t": "en", "sub": "en（搭乘所有交通工具：en metro/tren/avión）"}
                ],
                "a": 2,
                "exp": "Edelsa DELE A1 p.98：交通工具一律用 en（en metro / en autobús），唯有步行用 a pie。"
            }
        ]
    },

    # ==================== A2 ====================
    {
        "id": "A2-R1", "l": "A2", "kind": "reading", "src": "DELE A2・Examen 1 (p.8 改編)",
        "title": "鄰居便條、市政公告與合租啟事", "mins": 12,
        "passage": "TEXTO A (Nota para los vecinos): He encontrado una gorra pequeña de bebé en la puerta principal del edificio. Es azul con dibujos rojos. Pueden recogerla en el apartamento cuatro, segunda planta. Magda. — TEXTO B (Aviso del presidente): El próximo lunes pasará un camión del Ayuntamiento para recoger muebles y electrodomésticos viejos. Hagan el favor de dejarlos junto a los cubos de basura, a la derecha del portal. — TEXTO C (Amplio piso para compartir): Tres dormitorios, baño, cocina y gran terraza cerca de la universidad. Buscamos chica no fumadora para compartir piso con otras dos estudiantes.",
        "passageZh": "短文 A（給鄰居的便條）：我在大樓正門撿到一頂嬰兒小帽子，藍色帶紅色圖案，可至二樓四號公寓領取。瑪格達。— 短文 B（主委公告）：下週一市府清潔車將來回收舊家具與家電，請放至大廳右側垃圾桶旁。— 短文 C（寬敞合租公寓）：大學旁三房一衛一廚大露台，徵求不吸菸女性與另外兩名女學生合租。",
        "questions": [
            {
                "q": "¿Dónde pueden recoger la gorra perdida?",
                "qZh": "遺失的小帽子要去哪裡領取？",
                "opts": [
                    {"t": "En el portal principal.", "sub": "在大樓正門（那是撿到的地點）。"},
                    {"t": "En el apartamento 4 de la segunda planta.", "sub": "在二樓四號公寓。"},
                    {"t": "En el Ayuntamiento.", "sub": "在市政府。"}
                ],
                "a": 1,
                "exp": "原文 Texto A：「Pueden recogerla en el apartamento cuatro, segunda planta（可在二樓四號公寓領取）」。"
            },
            {
                "q": "Según el aviso B, ¿qué deben hacer los vecinos con los muebles viejos?",
                "qZh": "依公告 B，鄰居該把舊家具放在哪裡？",
                "opts": [
                    {"t": "Dejarlos a la derecha del portal junto a la basura.", "sub": "放在大廳右側垃圾桶旁。"},
                    {"t": "Llevarlos a una tienda de segunda mano.", "sub": "拿去二手店。"},
                    {"t": "Subirlos a la terraza del edificio.", "sub": "搬到大樓露台。"}
                ],
                "a": 0,
                "exp": "原文 Texto B：「dejarlos junto a los cubos de basura, a la derecha del portal」。"
            },
            {
                "q": "¿Qué requisito pide el anuncio C para la nueva compañera de piso?",
                "qZh": "合租啟事 C 對新室友有什麼要求？",
                "opts": [
                    {"t": "Que tenga coche propio.", "sub": "要有自己的車。"},
                    {"t": "Que sea chica y no fume.", "sub": "要是不吸菸的女性。"},
                    {"t": "Que trabaje por las tardes.", "sub": "要下午上班。"}
                ],
                "a": 1,
                "exp": "原文 Texto C：「Buscamos chica no fumadora（徵求不吸菸女性）」。"
            }
        ]
    },
    {
        "id": "A2-L1", "l": "A2", "kind": "listen", "src": "DELE A2・Examen 2 & 3",
        "title": "藥局對話與週末旅遊取消通知", "mins": 10,
        "passage": "Buenas tardes, doctora. Desde el martes me duele muchísimo la garganta y anoche tuve fiebre. Además, cuando me levanto rápido estoy un poco mareado. Creo que me resfrié en la excursión a la montaña porque hizo mucho viento y no llevé abrigo suficiente. — No te preocupes, Marcos, es una gripe leve. Te voy a recetar unas pastillas cada ocho horas después de comer y un jarabe para la tos. Bebe mucha agua templada y descansa en casa hasta el viernes.",
        "passageZh": "午安，醫師。從週二起我喉嚨非常痛，昨晚還發燒，而且快步站起來時有點頭暈。我想我是在爬山郊遊時著涼了，因為風很大我外套帶不夠。— 別擔心，馬可斯，只是輕微流感。我開藥丸給你每八小時飯後吃，再加一瓶止咳糖漿。多喝溫水，在家休息到週五。",
        "questions": [
            {
                "q": "¿Por qué cree Marcos que se ha puesto enfermo?",
                "qZh": "馬可斯覺得自己為什麼生病了？",
                "opts": [
                    {"t": "Porque comió marisco en mal estado.", "sub": "因為吃了不新鮮的海鮮。"},
                    {"t": "Porque pasó frío en una excursión a la montaña.", "sub": "因為去爬山吹風穿不夠暖。"},
                    {"t": "Porque durmió con el aire acondicionado.", "sub": "因為開著冷氣睡覺。"}
                ],
                "a": 1,
                "exp": "原文：「me resfrié en la excursión a la montaña porque hizo mucho viento y no llevé abrigo suficiente」。"
            },
            {
                "q": "¿Cómo debe tomar Marcos las pastillas?",
                "qZh": "馬可斯該怎麼服用藥丸？",
                "opts": [
                    {"t": "Antes de desayunar una vez al día.", "sub": "每天早餐前吃一次。"},
                    {"t": "Cada ocho horas después de comer.", "sub": "每八小時飯後服用。"},
                    {"t": "Solo antes de acostarse.", "sub": "只有睡前才吃。"}
                ],
                "a": 1,
                "exp": "原文：「unas pastillas cada ocho horas después de comer（每八小時飯後吃）」。"
            },
            {
                "q": "¿Hasta qué día le recomienda descansar la doctora?",
                "qZh": "醫師建議他休息到星期幾？",
                "opts": [
                    {"t": "Hasta el martes.", "sub": "到週二（那是開始喉嚨痛的日子）。"},
                    {"t": "Hasta el jueves.", "sub": "到週四。"},
                    {"t": "Hasta el viernes.", "sub": "到週五。"}
                ],
                "a": 2,
                "exp": "原文：「descansa en casa hasta el viernes（在家休息到週五）」。"
            }
        ]
    },
    {
        "id": "A2-U1", "l": "A2", "kind": "use", "src": "DELE A2・語法與生活用語克漏字",
        "title": "A2 綜合克漏字：購物、看診與日常習慣", "mins": 8,
        "passage": "El sábado pasado ___(1)___ de compras al centro comercial porque necesitaba una cazadora nueva. Me probé una azul muy bonita y me ___(2)___ genial. Como ___(3)___ dos años trabajando en la misma empresa, me dieron una paga extra y pude pagar ___(4)___ efectivo. Por desgracia, al volver a casa me empezaron a ___(5)___ los pies por caminar tanto.",
        "passageFull": "El sábado pasado fui de compras al centro comercial porque necesitaba una cazadora nueva. Me probé una azul muy bonita y me quedó genial. Como llevo dos años trabajando en la misma empresa, me dieron una paga extra y pude pagar en efectivo. Por desgracia, al volver a casa me empezaron a doler los pies por caminar tanto.",
        "passageZh": "上週六我去了商場購物，因為需要一件新夾克。我試穿一件超好看的藍色夾克且非常合身。因為我在同一家公司已經工作兩年，領了獎金所以能付現。可惜回家時走太多路腳開始痛起來。",
        "questions": [
            {
                "q": "空格 (1)：El sábado pasado ___ de compras",
                "qZh": "明確過去時間點「上週六我去購物」應選哪個時態？",
                "opts": [
                    {"t": "fui", "sub": "ir 簡單過去式（單一已結束過去事件）"},
                    {"t": "iba", "sub": "ir 過去未完成式（表過去習慣或背景）"},
                    {"t": "he ido", "sub": "現在完成式（用於今天／這週，不配 el sábado pasado）"}
                ],
                "a": 0,
                "exp": "有明確已結束時間標記 el sábado pasado，必用簡單過去式 fui。"
            },
            {
                "q": "空格 (2)：Me probé una azul y me ___ genial.",
                "qZh": "表達衣服「穿起來很合身好看」應選哪個動詞？",
                "opts": [
                    {"t": "quedó", "sub": "quedar bien/genial（衣物合身好看）"},
                    {"t": "hizo", "sub": "hacer（做／天氣）"},
                    {"t": "puso", "sub": "poner（放置）"}
                ],
                "a": 0,
                "exp": "DELE A2 Unit 2 核心考點：衣物大小合身好看固定用 quedar（me quedó genial）。"
            },
            {
                "q": "空格 (3)：Como ___ dos años trabajando",
                "qZh": "表達「已經持續兩年工作至今」應選哪個動詞？",
                "opts": [
                    {"t": "tengo", "sub": "tener（不接 gerundio 表持續時間）"},
                    {"t": "llevo", "sub": "llevar + 時間 + gerundio（持續至今多久）"},
                    {"t": "estoy", "sub": "estar（表正在進行，不直接加時間長度）"}
                ],
                "a": 1,
                "exp": "Edelsa A2 核心句型：llevar + 時間 + 現在分詞（Llevo dos años trabajando）。"
            },
            {
                "q": "空格 (4)：pude pagar ___ efectivo.",
                "qZh": "「用現金付款」的固定介系詞搭配是？",
                "opts": [
                    {"t": "con", "sub": "con（用於刷卡 con tarjeta）"},
                    {"t": "por", "sub": "por（表透過管道，不用於 efectivo）"},
                    {"t": "en", "sub": "en efectivo（付現固定片語）"}
                ],
                "a": 2,
                "exp": "DELE A2 p.31 必背對比：pagar en efectivo（付現）vs. pagar con tarjeta（刷卡）。"
            },
            {
                "q": "空格 (5)：me empezaron a ___ los pies",
                "qZh": "「腳開始痛起來」在 empezar a 後須接原形動詞？",
                "opts": [
                    {"t": "duelen", "sub": "第三人稱複數變位（不能接在介系詞 a 後）"},
                    {"t": "doler", "sub": "doler 原形動詞（empezar a + 原形）"},
                    {"t": "dolor", "sub": "名詞「疼痛」（不是動詞）"}
                ],
                "a": 1,
                "exp": "固定動詞迂說 empezar a + 原形動詞 → me empezaron a doler los pies。"
            }
        ]
    },

    # ==================== B1 ====================
    {
        "id": "B1-R1", "l": "B1", "kind": "reading", "src": "DELE B1・Examen 3 & 6",
        "title": "青年職場與生態慢旅新趨勢", "mins": 12,
        "passage": "Cada vez más jóvenes españoles que acaban la universidad deciden combinar su formación con estancias en el extranjero antes de buscar un contrato fijo. Según un informe reciente, casi la mitad valora más el horario flexible y un buen ambiente laboral que un salario muy alto al comienzo de su carrera. Al mismo tiempo, ha crecido el interés por el turismo rural y los viajes en tren frente a los vuelos cortos de bajo coste. Muchos viajeros señalan que prefieren alojarse en pequeñas casas rurales, apoyar el comercio local y evitar los atascos de las grandes ciudades durante los puentes festivos.",
        "passageZh": "越來越多剛畢業的西班牙年輕人決定在尋找正職合約前，先透過海外研習充實歷練。近期報告指出，近半數新鮮人比起剛入行就拿高薪，更重視彈性工時與良好職場氛圍。與此同時，鄉村旅遊與火車旅行相較於短程廉航越來越受歡迎；許多旅客表示更偏好入住小型鄉村旅宿、支持在地商家，並在連假期間避開大城市塞車。",
        "questions": [
            {
                "q": "Según el informe, ¿qué valoran más casi la mitad de los jóvenes al empezar a trabajar?",
                "qZh": "依據報告，近半數年輕人剛踏入職場時最看重什麼？",
                "opts": [
                    {"t": "Un salario muy alto desde el primer mes.", "sub": "從第一個月就拿超高薪水。"},
                    {"t": "El horario flexible y un buen ambiente laboral.", "sub": "彈性工時與良好職場氛圍。"},
                    {"t": "Trabajar siempre en el extranjero.", "sub": "永遠只在國外工作。"}
                ],
                "a": 1,
                "exp": "原文：「casi la mitad valora más el horario flexible y un buen ambiente laboral que un salario muy alto」。"
            },
            {
                "q": "¿Qué tipo de turismo está creciendo según el texto?",
                "qZh": "依據文章，哪一種旅遊型態正在成長？",
                "opts": [
                    {"t": "Los vuelos cortos de bajo coste.", "sub": "短程廉價航空（文章是與之對比）。"},
                    {"t": "Los cruceros de lujo en verano.", "sub": "夏季豪華郵輪。"},
                    {"t": "El turismo rural y los viajes en tren.", "sub": "鄉村旅遊與火車慢旅。"}
                ],
                "a": 2,
                "exp": "原文：「ha crecido el interés por el turismo rural y los viajes en tren frente a los vuelos cortos」。"
            },
            {
                "q": "¿Por qué evitan muchos viajeros las grandes ciudades en los puentes?",
                "qZh": "為什麼許多旅客在連假期間避開大城市？",
                "opts": [
                    {"t": "Para evitar los atascos y apoyar el comercio local en pueblos.", "sub": "為了避開塞車並支持鄉鎮在地商家。"},
                    {"t": "Porque todos los museos cierran en los puentes.", "sub": "因為連假所有博物館都關閉。"},
                    {"t": "Porque no hay estaciones de tren en las capitales.", "sub": "因為大城市沒有火車站。"}
                ],
                "a": 0,
                "exp": "原文：「apoyar el comercio local y evitar los atascos de las grandes ciudades durante los puentes festivos」。"
            }
        ]
    },
    {
        "id": "B1-L1", "l": "B1", "kind": "listen", "src": "DELE B1・Examen 1 & 4 (Conciencia comunicativa)",
        "title": "日常口語互動與銀行辦事對話", "mins": 10,
        "passage": "Hola, Alicia, ¿qué tal te llevas con el nuevo jefe del departamento? A mí al principio me parecía un poco serio, pero en realidad es muy atento y nos ayuda cuando tenemos demasiado trabajo. — Pues a mí me cae fenomenal, aunque la semana pasada la reunión del viernes fue un rollo porque duró tres horas. Por cierto, ¿puedes acompañarme luego al banco? Quiero abrir una cuenta sin comisiones y hacer una transferencia para pagar las prácticas del máster, que estoy casi sin blanca este mes.",
        "passageZh": "嗨，艾莉西亞，你跟部門新主管相處得怎麼樣？起初我覺得他有點嚴肅，但其實他很細心，工作太多時都會幫我們。— 我覺得他超不錯的，不過上週五那場會議超無聊，足足開了三小時。對了，待會可以陪我去銀行嗎？我想開一個免手續費帳戶並轉帳付碩士實習費，我這個月快口袋空空了。",
        "questions": [
            {
                "q": "Cuando el hombre pregunta «¿qué tal te llevas con el jefe?», quiere saber:",
                "qZh": "當男生問「¿qué tal te llevas con el jefe?」時，他想知道什麼？（Edelsa B1 p.22 真題）",
                "opts": [
                    {"t": "Cómo es la relación de Alicia con su jefe.", "sub": "艾莉西亞和主管的相處關係如何。"},
                    {"t": "Si Alicia tiene que llevarle un paquete al jefe.", "sub": "艾莉西亞是否要幫主管帶東西（陷阱：llevar vs llevarse）。"},
                    {"t": "Cómo está la salud del jefe.", "sub": "主管身體健康如何。"}
                ],
                "a": 0,
                "exp": "Edelsa DELE B1 p.22 真題核心考點：llevarse bien/mal con（與某人相處融洽與否）≠ llevar（攜帶）。"
            },
            {
                "q": "Alicia dice que la reunión del viernes «fue un rollo». Esto significa que:",
                "qZh": "艾莉西亞說週五會議「fue un rollo」，意思是什麼？（Edelsa B1 p.22 真題）",
                "opts": [
                    {"t": "Le resultó muy interesante.", "sub": "她覺得非常有趣。"},
                    {"t": "Se aburrió muchísimo.", "sub": "她覺得無聊透頂。"},
                    {"t": "No pudo asistir a la reunión.", "sub": "她沒能參加會議。"}
                ],
                "a": 1,
                "exp": "西班牙口語高頻詞 un rollo = algo muy aburrido（無聊透頂的事）。"
            },
            {
                "q": "¿Qué significa que Alicia «está casi sin blanca» este mes?",
                "qZh": "艾莉西亞說自己「está casi sin blanca」是什麼意思？",
                "opts": [
                    {"t": "Que casi no tiene dinero.", "sub": "幾乎沒錢、快口袋空空了。"},
                    {"t": "Que olvidó su camisa blanca.", "sub": "忘了穿白襯衫（字面陷阱）。"},
                    {"t": "Que tiene demasiadas vacaciones.", "sub": "假期太多。"}
                ],
                "a": 0,
                "exp": "Edelsa DELE B1 p.67 必背慣用語：estar sin blanca = no tener dinero（身無分文）。"
            }
        ]
    },
    {
        "id": "B1-U1", "l": "B1", "kind": "use", "src": "DELE B1・Examen 1 (p.23《La familia española》真題)",
        "title": "B1 真題克漏字：La familia española（西班牙家庭變遷）", "mins": 10,
        "passage": "Es normal que la familia ___(1)___ cambiando hoy en día en España ___(2)___ la misma manera que en otros lugares del mundo. En ___(3)___, el tamaño del hogar está disminuyendo y hay muchas familias con solo un hijo o ___(4)___ hijos. En cuanto al número de matrimonios, ___(5)___ ha mantenido estable en los diez últimos años. A pesar de todos los cambios, es evidente que la familia ___(6)___ todavía una de las instituciones más importantes.",
        "passageFull": "Es normal que la familia esté cambiando hoy en día en España de la misma manera que en otros lugares del mundo. En general, el tamaño del hogar está disminuyendo y hay muchas familias con solo un hijo o sin hijos. En cuanto al número de matrimonios, se ha mantenido estable en los diez últimos años. A pesar de todos los cambios, es evidente que la familia es todavía una de las instituciones más importantes.",
        "passageZh": "現今西班牙的家庭型態正以與世界各地相同的方式轉變，這很正常。總體而言，家戶規模正在縮小，有許多獨生子或無子女家庭。就結婚數而言，過去十年保持穩定。儘管歷經諸多變遷，顯然家庭依然是最重要的社會制度之一。",
        "questions": [
            {
                "q": "空格 (1)：Es normal que la familia ___ cambiando",
                "qZh": "主觀評價句 es normal que 後方應接？",
                "opts": [
                    {"t": "esté", "sub": "現在虛擬式（es normal que 必接虛擬式）"},
                    {"t": "está", "sub": "現在直陳式（評價句不可用直陳式）"},
                    {"t": "ha", "sub": "haber 助動詞（後面須接過去分詞，不能接 cambiando）"}
                ],
                "a": 0,
                "exp": "Edelsa DELE B1 p.23 第 16 題真題：Es normal / lógico / importante que 必接虛擬式 → esté。"
            },
            {
                "q": "空格 (2)：___ la misma manera que en otros lugares",
                "qZh": "「以同樣的方式」固定介系詞是？",
                "opts": [
                    {"t": "con", "sub": "con（不搭配 la misma manera）"},
                    {"t": "por", "sub": "por（表原因或經過）"},
                    {"t": "de", "sub": "de la misma manera（固定搭配「以相同方式」）"}
                ],
                "a": 2,
                "exp": "Edelsa DELE B1 p.23 第 17 題真題：固定片語 de la misma manera / de este modo。"
            },
            {
                "q": "空格 (3)：En ___, el tamaño del hogar está disminuyendo",
                "qZh": "「總體而言」正確固定副詞片語是？",
                "opts": [
                    {"t": "generalmente", "sub": "副詞本身單獨用，前不可加 en"},
                    {"t": "general", "sub": "en general（固定片語「總體而言」）"},
                    {"t": "normal", "sub": "通常說 por lo normal，非 en normal"}
                ],
                "a": 1,
                "exp": "Edelsa DELE B1 p.23 第 20 題真題：en general = generalmente（不能混寫成 en generalmente）。"
            },
            {
                "q": "空格 (4)：con solo un hijo o ___ hijos.",
                "qZh": "「沒有孩子」且後方為複數名詞 hijos 時應選？",
                "opts": [
                    {"t": "no", "sub": "副詞否定動詞，不直接修飾名詞"},
                    {"t": "ningún", "sub": "後方必接陽性單數名詞（ningún hijo）"},
                    {"t": "sin", "sub": "sin hijos（介系詞「沒有」，可接複數名詞）"}
                ],
                "a": 2,
                "exp": "Edelsa DELE B1 p.23 第 21 題真題：hijos 為複數，因此只能配介系詞 sin。"
            },
            {
                "q": "空格 (5)：___ ha mantenido estable en los diez últimos años.",
                "qZh": "「保持穩定」反身動詞 mantenerse 的正確代名詞是？",
                "opts": [
                    {"t": "le", "sub": "間接受詞代名詞「給他」"},
                    {"t": "lo", "sub": "直接受詞代名詞「它」"},
                    {"t": "se", "sub": "反身代名詞（mantenerse estable＝維持穩定）"}
                ],
                "a": 2,
                "exp": "Edelsa DELE B1 p.23 第 23 題真題：mantenerse + 形容詞（維持某種狀態）必帶反身代名詞 se。"
            },
            {
                "q": "空格 (6)：es evidente que la familia ___ todavía una de las instituciones más importantes.",
                "qZh": "客觀肯定句 es evidente que 後方應選哪個動詞與語氣？",
                "opts": [
                    {"t": "sea", "sub": "虛擬式（僅用於否定 no es evidente que）"},
                    {"t": "está", "sub": "estar（不接名詞定義「是一個制度」）"},
                    {"t": "es", "sub": "ser 直陳式（肯定事實 es evidente que + 直陳式）"}
                ],
                "a": 2,
                "exp": "Edelsa DELE B1 p.23 第 30 題真題：肯定事實 es evidente / cierto / verdad que 必接直陳式，且定義名詞用 ser → es。"
            }
        ]
    },

    # ==================== B2 ====================
    {
        "id": "B2-R1", "l": "B2", "kind": "reading", "src": "DELE B2・Examen 2 & 3",
        "title": "人才外流、獎學金與青年職場轉型", "mins": 15,
        "passage": "En la última década, numerosos países europeos han observado con preocupación la llamada fuga de cerebros: jóvenes investigadores con un brillante expediente académico que emigran tras concluir el doctorado ante la escasez de contratos indefinidos en sus universidades de origen. Aunque programas como las becas Erasmus han impulsado la movilidad y han enriquecido el bagaje cultural de millones de estudiantes, los expertos subrayan que la movilidad solo es verdaderamente positiva cuando resulta voluntaria y bidireccional. De lo contrario, el país que financia la formación profesional y universitaria pierde talento clave justo cuando este empieza a generar avances científicos. Para revertir la tendencia, varias instituciones proponen aumentar la inversión en ciencia, ofrecer retribuciones competitivas y agilizar los trámites de reincorporación.",
        "passageZh": "近十年來許多歐洲國家憂心所謂「人才外流」現象：成績優異的年輕研究員在取得博士學位後，因母國大學缺乏穩定正職合約而被迫外移。儘管 Erasmus 獎學金等計畫促進交流並豐富無數學生的文化底蘊，專家指出唯有在自願且雙向流動時，人才移動才真正正向；否則出資培育人才的國家將在他們正要產出科研突破時白白流失戰力。為扭轉趨勢，多方機構建議提高科研經費、提供具競爭力薪資並簡化返國任職手續。",
        "questions": [
            {
                "q": "¿Cuál es la causa principal de la fuga de cerebros mencionada en el texto?",
                "qZh": "文章指出造成人才外流的主因為何？",
                "opts": [
                    {"t": "La falta de contratos estables tras terminar el doctorado.", "sub": "取得博士學位後缺乏穩定正職合約。"},
                    {"t": "El cierre definitivo de las becas Erasmus.", "sub": "Erasmus 獎學金永久停辦。"},
                    {"t": "El desinterés de los jóvenes por estudiar ciencia.", "sub": "年輕人對科學研究不感興趣。"}
                ],
                "a": 0,
                "exp": "原文：「emigran tras concluir el doctorado ante la escasez de contratos indefinidos」。"
            },
            {
                "q": "¿Cuándo consideran los expertos que la movilidad estudiantil es realmente positiva?",
                "qZh": "專家認為學術流動在何種情況下才算真正正向？",
                "opts": [
                    {"t": "Cuando los estudiantes nunca regresan a su país.", "sub": "當學生永遠不回國時。"},
                    {"t": "Cuando es voluntaria y existe flujo en ambos sentidos.", "sub": "當它是自願且具備雙向流動時。"},
                    {"t": "Cuando solo participan empresas privadas.", "sub": "當只有私企參與時。"}
                ],
                "a": 1,
                "exp": "原文：「la movilidad solo es verdaderamente positiva cuando resulta voluntaria y bidireccional」。"
            },
            {
                "q": "¿Qué medida NO se menciona para frenar la pérdida de talento?",
                "qZh": "下列哪一項措施「沒有」被文章提及？",
                "opts": [
                    {"t": "Incrementar la inversión científica.", "sub": "提高科研經費（原文有提）。"},
                    {"t": "Prohibir a los doctores trabajar en el extranjero.", "sub": "禁止博士赴海外工作（原文未提）。"},
                    {"t": "Agilizar los trámites para regresar.", "sub": "簡化返國任職手續（原文有提）。"}
                ],
                "a": 1,
                "exp": "原文提出提高經費、具競爭力報酬與簡化返國程序，並未主張禁止赴海外工作。"
            }
        ]
    },
    {
        "id": "B2-L1", "l": "B2", "kind": "listen", "src": "DELE B2・Examen 5 & 7",
        "title": "廣播專訪：電信申訴與低碳旅遊觀察", "mins": 12,
        "passage": "Bienvenidos a nuestro programa de consumo. Hoy hablamos con Sofía, quien sufrió un corte inesperado de su línea telefónica durante diez días sin haber solicitado la baja. — Así es, llamé cuatro veces al servicio de atención al cliente y nadie me daba una solución concreta; cada operador me repetía lo mismo. Al final reuní todas las facturas, anoté las fechas de mis llamadas y puse una reclamación formal por escrito. Solo entonces restablecieron el servicio y me descontaron la cuota del mes. Mi consejo para los oyentes es claro: nunca se conformen solo con llamadas verbales, guarden siempre pruebas y reclamen con firmeza pero con educación.",
        "passageZh": "歡迎收聽消費權益節目，今天我們訪問蘇菲亞，她在未申請停話的情況下遭電信公司無故斷線長達十天。— 沒錯，我打了四次客服電話都沒人給出具體解方，每位客服都只重複官腔。最後我整理所有帳單、記下通話日期並提出書面正式申訴，他們這才恢復線路並退還當月月租。我給聽眾的建議很明確：絕不要只滿足於口頭通話，務必保留證據，以堅定但有禮的態度申訴。",
        "questions": [
            {
                "q": "¿Qué problema sufrió Sofía con su compañía telefónica?",
                "qZh": "蘇菲亞在電信公司遇到什麼問題？",
                "opts": [
                    {"t": "Le dieron de baja la línea sin haberlo pedido.", "sub": "未經申請就被無故停話十天。"},
                    {"t": "Le robaron el teléfono móvil en el metro.", "sub": "手機在地鐵上被偷。"},
                    {"t": "Olvidó pagar la factura durante dos meses.", "sub": "忘記繳兩個月電話費。"}
                ],
                "a": 0,
                "exp": "原文：「sufrió un corte inesperado de su línea telefónica durante diez días sin haber solicitado la baja」。"
            },
            {
                "q": "¿Qué logró desbloquear finalmente la situación?",
                "qZh": "最後是什麼做法讓問題獲得解決？",
                "opts": [
                    {"t": "Cambiar inmediatamente de número de teléfono.", "sub": "立刻更換電話號碼。"},
                    {"t": "Presentar una reclamación formal escrita con pruebas y fechas.", "sub": "檢附帳單證據與通話日期提出正式書面申訴。"},
                    {"t": "Llamar por quinta vez por teléfono.", "sub": "打第五通客服電話。"}
                ],
                "a": 1,
                "exp": "對應 Edelsa DELE B2 p.108 申訴信三大守則：檢附證據、精確紀錄日期、堅定有禮。"
            },
            {
                "q": "¿Qué compensación obtuvo Sofía?",
                "qZh": "蘇菲亞最後獲得了什麼補償？",
                "opts": [
                    {"t": "Un teléfono inteligente gratuito.", "sub": "一支免費智慧型手機。"},
                    {"t": "El restablecimiento de la línea y el descuento de la cuota mensual.", "sub": "恢復線路並減免當月月租費。"},
                    {"t": "Un año entero de internet gratis.", "sub": "免費一年網路。"}
                ],
                "a": 1,
                "exp": "原文：「restablecieron el servicio y me descontaron la cuota del mes」。"
            }
        ]
    },
    {
        "id": "B2-U1", "l": "B2", "kind": "use", "src": "DELE B2・虛擬式、條件句與連接詞綜合考題",
        "title": "B2 語用克漏字：環保能源與社區減碳", "mins": 10,
        "passage": "Resulta urgente que los ayuntamientos ___(1)___ en energías limpias para frenar el calentamiento global. Si los ciudadanos ___(2)___ con mayores subvenciones, instalarían placas fotovoltaicas en sus viviendas. No creo que esta transición ___(3)___ sencilla a corto plazo; ___(4)___, los beneficios para las futuras generaciones compensan cualquier esfuerzo. Además, la ley fue ___(5)___ por el Parlamento tras meses de debate.",
        "passageFull": "Resulta urgente que los ayuntamientos inviertan en energías limpias para frenar el calentamiento global. Si los ciudadanos contaran con mayores subvenciones, instalarían placas fotovoltaicas en sus viviendas. No creo que esta transición sea sencilla a corto plazo; no obstante, los beneficios para las futuras generaciones compensan cualquier esfuerzo. Además, la ley fue aprobada por el Parlamento tras meses de debate.",
        "passageZh": "各地市政府迫切需要投資潔淨能源以遏止全球暖化。如果市民享有更高額補助，就會在住宅安裝太陽能板。我不認為這項轉型短期內會很容易；然而對後代的益處遠勝過一切付出。此外，該法案在數月辯論後已獲國會通過。",
        "questions": [
            {
                "q": "空格 (1)：Resulta urgente que los ayuntamientos ___ en energías limpias",
                "qZh": "評價句 resulta urgente que 後方須接哪種語氣？",
                "opts": [
                    {"t": "invierten", "sub": "現在直陳式（評價句不可用直陳式）"},
                    {"t": "inviertan", "sub": "現在虛擬式（e→ie：invertir → inviertan）"},
                    {"t": "invertirán", "sub": "未來直陳式（不合評價句語法）"}
                ],
                "a": 1,
                "exp": "評價句 resulta urgente / imprescindible que + 現在虛擬式 → inviertan。"
            },
            {
                "q": "空格 (2)：Si los ciudadanos ___ con mayores subvenciones, instalarían...",
                "qZh": "主句為條件式 instalarían（與現在事實相反假設），si 子句應用？",
                "opts": [
                    {"t": "cuentan", "sub": "現在直陳式（須配未來式，不配條件式）"},
                    {"t": "cuenten", "sub": "現在虛擬式（si 之後絕不接現在虛擬式！）"},
                    {"t": "contaran", "sub": "過去虛擬式（si + imperf. subj. + condicional）"}
                ],
                "a": 2,
                "exp": "DELE B2 必考條件句鐵律：Si + 過去虛擬式（contaran），條件式（instalarían）。"
            },
            {
                "q": "空格 (3)：No creo que esta transición ___ sencilla",
                "qZh": "否定意見句 no creo que 後方應用？",
                "opts": [
                    {"t": "es", "sub": "直陳式（僅用於肯定意見 creo que es）"},
                    {"t": "sea", "sub": "現在虛擬式（no creo que + 虛擬式）"},
                    {"t": "fue", "sub": "簡單過去直陳式"}
                ],
                "a": 1,
                "exp": "DELE B2 核心考點：肯定意見（creo que）用直陳式，否定意見（no creo que）必用虛擬式 → sea。"
            },
            {
                "q": "空格 (4)：a corto plazo; ___, los beneficios compensan...",
                "qZh": "前後句為語氣轉折「然而、不過」，應選哪個連接詞？",
                "opts": [
                    {"t": "por lo tanto", "sub": "因此（表因果結果，非轉折）"},
                    {"t": "no obstante", "sub": "然而；不過（高階轉折連接詞）"},
                    {"t": "ya que", "sub": "因為（表原因，不放分號後單獨接逗號）"}
                ],
                "a": 1,
                "exp": "分號＋逗號之間接對比轉折副詞連接詞：no obstante / sin embargo。"
            },
            {
                "q": "空格 (5)：la ley fue ___ por el Parlamento.",
                "qZh": "ser 被動語態中，過去分詞須與主詞 la ley（陰性單數）一致：",
                "opts": [
                    {"t": "aprobado", "sub": "陽性單數（與陰性名詞 la ley 不一致）"},
                    {"t": "aprobada", "sub": "陰性單數（與 la ley 性數一致）"},
                    {"t": "aprobando", "sub": "現在分詞（非被動分詞）"}
                ],
                "a": 1,
                "exp": "新聞正式被動語態 ser + 過去分詞：主詞 la ley 為陰性單數 → fue aprobada。"
            }
        ]
    },

    # ==================== C1 ====================
    {
        "id": "C1-R1", "l": "C1", "kind": "reading", "src": "DELE C1・Modelo 3 Prueba 4 (p.124 改編)",
        "title": "地中海永續燈塔：連網自給自足的太陽能農莊", "mins": 15,
        "passage": "Tras dirigir la Agencia Europea de Medio Ambiente, Domingo Jiménez Beltrán se trasladó a la costa murciana decidido a demostrar en su propia finca que la llamada autosuficiencia conectada es posible. Con paneles fotovoltaicos de dieciocho kilovatios no solo cubre de sobra la demanda eléctrica de su vivienda, sino que vierte el excedente a la red general y logra transformar agua de un pozo cercano en hasta diez mil litros diarios de agua potable mediante una desaladora doméstica. Más ambicioso aún es su proyecto en la Fundación Castillo de Chuecos, donde ha invertido seiscientos mil euros en tuberías y energía solar con el fin de regenerar suelos en un pueblo en regresión demográfica y probar que la combinación de caudales propios con agua desalada solar puede asegurar el futuro de las regiones semiáridas.",
        "passageZh": "卸任歐洲環境署署長後，多明哥・希梅內斯遷居穆爾西亞海岸，決心在自家農莊證明「連網自給自足」切實可行。憑藉 18 千瓦太陽能光電板，他不僅滿足居家用電且將餘電回輸電網，更透過家用海水淡化裝置每日產出多達一萬公升飲用水。他更在基金會投入六十萬歐元推動土壤復育與再生能源，期望在人口外流的村鎮示範：自有水源結合太陽能淡化水，能為半乾旱地區開啟永續未來。",
        "questions": [
            {
                "q": "¿Qué consigue la finca de Domingo gracias a sus paneles fotovoltaicos de 18 kW?",
                "qZh": "這座農莊憑藉 18 千瓦光電板達成哪項成果？",
                "opts": [
                    {"t": "Cubre su consumo eléctrico, vierte sobrante a la red y alimenta una desaladora.", "sub": "滿足自家用電、回輸餘電並驅動淡化裝置。"},
                    {"t": "Abastece gratuitamente a toda la región de Murcia.", "sub": "免費供應整個穆爾西亞大區用電（過度誇大）。"},
                    {"t": "Elimina por completo la necesidad de conexión a la red.", "sub": "完全切斷電網連線（原文強調 autosuficiencia conectada）。"}
                ],
                "a": 0,
                "exp": "原文：「no solo cubre de sobra la demanda eléctrica... sino que vierte el excedente a la red y logra transformar agua... mediante una desaladora」。"
            },
            {
                "q": "¿Cuál es el objetivo principal de la Fundación Castillo de Chuecos en el pueblo cercano?",
                "qZh": "該基金會在鄰近村鎮的核心目標是什麼？",
                "opts": [
                    {"t": "Construir un gran complejo hotelero costero.", "sub": "興建大型海濱飯店園區。"},
                    {"t": "Regenerar suelos y fomentar un núcleo poblacional sostenible y resiliente.", "sub": "復育土壤並協助人口流失村鎮轉型為永續社區。"},
                    {"t": "Vender agua embotellada al extranjero.", "sub": "出口瓶裝水至海外。"}
                ],
                "a": 1,
                "exp": "原文：「regenerar suelos en un pueblo en regresión demográfica」。"
            },
            {
                "q": "¿Cuál es la clave del futuro hídrico en zonas semiáridas según el protagonista?",
                "qZh": "依主角觀點，半乾旱地區未來水資源的關鍵在於？",
                "opts": [
                    {"t": "Depender exclusivamente de lluvias invernales.", "sub": "完全仰賴冬季降雨。"},
                    {"t": "Combinar caudales naturales con desalación impulsada por energía solar.", "sub": "結合自然水源與太陽能驅動的海水淡化。"},
                    {"t": "Trasladar a la población hacia el norte.", "sub": "將人口全數遷往北方。"}
                ],
                "a": 1,
                "exp": "原文：「la combinación de caudales propios con agua desalada solar puede asegurar el futuro de las regiones semiáridas」。"
            }
        ]
    },
    {
        "id": "C1-L1", "l": "C1", "kind": "listen", "src": "DELE C1・Modelo 1 & 2 (Brecha y equipo)",
        "title": "學術訪談：遠距辦公下的性別落差與職涯挑戰", "mins": 12,
        "passage": "En nuestro espacio de análisis social conversamos hoy sobre un estudio de la Universidad Complutense basado en mil seiscientos noventa y un profesores. Los resultados son reveladores: durante el paso repentino a la docencia remota, aunque tanto hombres como mujeres dedicaron más horas a sus clases, las profesoras cargaron principalmente con el cuidado de la familia y las tareas domésticas. De ahí que el envío de artículos científicos a revistas especializadas descendiera con mucha mayor fuerza entre ellas. Además, solo el cuarenta y siete por ciento de las docentes dispuso de una vivienda amplia con espacio aislado para investigar, frente al sesenta y cinco por ciento de los varones. En resumidas cuentas, la crisis no creó la brecha académica, sino que amplificó una desigualdad estructural ya existente.",
        "passageZh": "今日社會剖析單元探討康普頓斯大學對 1,691 位教授的調查。結果極具啟發性：突然轉為遠距教學期間，雖然男女教師都增加了授課時數，但女教授承擔了主要的家庭照護與家務，正因如此女性投稿專業期刊的數量降幅遠大於男性。此外，僅 47% 女教師擁有寬敞住宅與獨立研究空間，男性則達 65%。簡而言之，這場危機並非憑空製造落差，而是放大了原本就存在的結構性不平等。",
        "questions": [
            {
                "q": "¿Por qué disminuyó más el envío de artículos científicos entre las profesoras?",
                "qZh": "為何女教授的學術論文投稿降幅更為顯著？",
                "opts": [
                    {"t": "Porque impartieron menos horas de clase durante el confinamiento.", "sub": "因為封控期間授課時數較少（相反，女性投入更多教學時數）。"},
                    {"t": "Porque asumieron mayor carga familiar, doméstica y tuvieron menos espacio aislado.", "sub": "因為承擔更多家務育兒責任且獨立工作空間較少。"},
                    {"t": "Porque las revistas suspendieron la publicación de artículos.", "sub": "因為期刊暫停出刊。"}
                ],
                "a": 1,
                "exp": "原文：「las profesoras cargaron principalmente con el cuidado de la familia y las tareas domésticas... solo el 47% dispuso de espacio aislado」。"
            },
            {
                "q": "¿Qué diferencia reveló el estudio respecto al espacio físico para investigar en casa?",
                "qZh": "這項研究揭示了男女教授在家中獨立研究空間上有何落差？",
                "opts": [
                    {"t": "Menos de la mitad de las profesoras tuvo espacio aislado, frente a casi dos tercios de los varones.", "sub": "不到半數女教授（47%）有獨立空間，男性則近三分之二（65%）。"},
                    {"t": "Las profesoras dispusieron de más despachos individuales que los hombres.", "sub": "女教授擁有比男性更多的個人書房（與數據相反）。"},
                    {"t": "Ningún docente pudo trabajar desde su vivienda.", "sub": "沒有任何教師能在家辦公。"}
                ],
                "a": 0,
                "exp": "原文：「solo el cuarenta y siete por ciento de las docentes dispuso de una vivienda amplia con espacio aislado... frente al sesenta y cinco por ciento de los varones」。"
            },
            {
                "q": "¿Qué conclusión sintetiza el entrevistado sobre la brecha académica?",
                "qZh": "受訪者對學術性別落差給出什麼核心結論？",
                "opts": [
                    {"t": "Que la pandemia amplificó una desigualdad estructural previa.", "sub": "疫情放大了原本就存在的結構性不平等。"},
                    {"t": "Que el problema desapareció por completo al terminar el curso.", "sub": "學期結束後問題就完全消失了。"},
                    {"t": "Que afecta únicamente a las facultades de ciencias.", "sub": "只影響理學院。"}
                ],
                "a": 0,
                "exp": "原文尾句：「la crisis no creó la brecha académica, sino que amplificó una desigualdad estructural ya existente」。"
            }
        ]
    },
    {
        "id": "C1-U1", "l": "C1", "kind": "use", "src": "DELE C1・Modelo 1 & 3 Tarea 5 真題精選",
        "title": "C1 真題克漏字：基因生理時鐘與火山危機", "mins": 12,
        "passage": "Nuestra vida cotidiana está orientada a los madrugadores: muchas oficinas abren al ___(1)___ y a quien le cuesta madrugar se le considera un ___(2)___. Sin embargo, investigadores de Dortmund obtuvieron un resultado ___(3)___: las habilidades ___(4)___ mejoran en el momento preferido por nuestro reloj interno, y quienes lo ignoran corren el riesgo de ___(5)___ enfermedades. Por otro lado, en emergencias como la erupción de La Palma, el volcán ___(6)___ toneladas de ceniza y su actividad podría ___(7)___ entre veinticuatro y ochenta y cuatro días.",
        "passageFull": "Nuestra vida cotidiana está orientada a los madrugadores: muchas oficinas abren al alba y a quien le cuesta madrugar se le considera un haragán. Sin embargo, investigadores de Dortmund obtuvieron un resultado contundente: las habilidades cognitivas mejoran en el momento preferido por nuestro reloj interno, y quienes lo ignoran corren el riesgo de padecer enfermedades. Por otro lado, en emergencias como la erupción de La Palma, el volcán conlleva toneladas de ceniza y su actividad podría oscilar entre veinticuatro y ochenta y cuatro días.",
        "passageZh": "我們的日常生活以早起者為中心：許多機構拂曉便開門，難以早起的人常被貼上懶散標籤。然而多特蒙德研究人員得出確鑿結論：認知能力會在生理時鐘偏好的時段大幅提升，忽視生理時鐘的人有罹患疾病風險。另一方面，在拉帕爾馬火山爆發等緊急事件中，火山活動伴隨大量火山灰，且其活躍期可能介於 24 至 84 天之間。",
        "questions": [
            {
                "q": "空格 (1)：muchas oficinas abren al ___（C1 M1 第 27 題真題）",
                "qZh": "「在黎明破曉時分」的固定搭配是？",
                "opts": [
                    {"t": "madrugada", "sub": "陰性名詞（須說 de madrugada，不可配 al）"},
                    {"t": "alba", "sub": "al alba（破曉時分；重讀 a 開頭配 al）"},
                    {"t": "crepúsculo", "sub": "黃昏暮色（語意與早起相反）"}
                ],
                "a": 1,
                "exp": "NUEVO DELE C1 M1 第 27 題真題：al alba＝拂曉時分（注意 alba 為陰性單數，但因重讀 a 開頭配陽性冠詞 el → al alba）。"
            },
            {
                "q": "空格 (2)：se le considera un dormilón o ___（C1 M1 第 29 題真題）",
                "qZh": "與「愛賴床的人（dormilón）」意思相近的「懶惰鬼」是？",
                "opts": [
                    {"t": "grosero", "sub": "粗魯無禮的人"},
                    {"t": "prematuro", "sub": "過早的；早產的"},
                    {"t": "haragán", "sub": "懶漢；遊手好閒的人"}
                ],
                "a": 2,
                "exp": "NUEVO DELE C1 M1 第 29 題真題：haragán＝懶惰愛偷懶的人。"
            },
            {
                "q": "空格 (3)：El resultado fue ___（C1 M1 第 35 題真題）",
                "qZh": "形容研究結果「確鑿有力、無可辯駁」應選？",
                "opts": [
                    {"t": "prepotente", "sub": "傲慢跋扈的"},
                    {"t": "contundente", "sub": "確鑿有力的；具說服力的"},
                    {"t": "docente", "sub": "教學的；教師"}
                ],
                "a": 1,
                "exp": "NUEVO DELE C1 M1 第 35 題真題：resultado / prueba contundente（確鑿有力的結果／證據）。"
            },
            {
                "q": "空格 (4)：las habilidades ___ y el aprendizaje motor（C1 M1 第 36 題真題）",
                "qZh": "與動作學習並列的「認知能力」應選？",
                "opts": [
                    {"t": "efusivas", "sub": "熱情洋溢的"},
                    {"t": "obsesivas", "sub": "強迫症／過度執迷的"},
                    {"t": "cognitivas", "sub": "認知的（habilidades cognitivas）"}
                ],
                "a": 2,
                "exp": "NUEVO DELE C1 M1 第 36 題真題：habilidades cognitivas＝認知能力。"
            },
            {
                "q": "空格 (5)：corren el riesgo de ___ enfermedades（C1 M1 第 39 題真題）",
                "qZh": "「罹患疾病」的正式書面動詞搭配是？",
                "opts": [
                    {"t": "padecer", "sub": "罹患、承受（病痛：padecer enfermedades）"},
                    {"t": "ceder", "sub": "讓步、轉讓"},
                    {"t": "superar", "sub": "克服（與「面臨風險」語意相反）"}
                ],
                "a": 0,
                "exp": "NUEVO DELE C1 M1 第 39 題真題：padecer / sufrir una enfermedad＝罹患疾病。"
            },
            {
                "q": "空格 (6)：el volcán ___ toneladas de ceniza（C1 M3 第 33 題真題）",
                "qZh": "「伴隨、帶來（問題／後果）」的高階動詞是？",
                "opts": [
                    {"t": "conlleva", "sub": "conllevar（帶來、伴隨某種後果或問題）"},
                    {"t": "corresponde", "sub": "對應、屬於（須接 a）"},
                    {"t": "resuelve", "sub": "解決（與問題語意相反）"}
                ],
                "a": 0,
                "exp": "NUEVO DELE C1 M3 第 33 題真題：conllevar 是 DELE C1 寫作與閱讀超高頻動詞。"
            },
            {
                "q": "空格 (7)：su actividad podría ___ entre 24 y 84 días（C1 M3 第 37 題真題）",
                "qZh": "數值「介於…與…之間浮動」應選哪個動詞？",
                "opts": [
                    {"t": "clausurar", "sub": "閉幕、查封"},
                    {"t": "oscilar", "sub": "oscilar entre A y B（在區間內波動／介於）"},
                    {"t": "apreciar", "sub": "欣賞、察覺"}
                ],
                "a": 1,
                "exp": "NUEVO DELE C1 M3 第 37 題真題：oscilar entre X y Y＝在 X 與 Y 之間浮動。"
            }
        ]
    },

    # ==================== C2 ====================
    {
        "id": "C2-R1", "l": "C2", "kind": "reading", "src": "DELE C2・Examen 4 & 5 深度評論",
        "title": "演算法決策、科學實證與經濟治理的界線", "mins": 15,
        "passage": "En la gestión económica contemporánea, numerosos organismos confían cada vez más en modelos predictivos automatizados para orientar inversiones y políticas fiscales. Si bien estas herramientas permiten cotejar en nanosegundos volúmenes ingentes de datos, diversos economistas advierten que ningún algoritmo resulta inocuo cuando sus premisas de partida incorporan sesgos históricos. A ciencia cierta, la ilusión de neutralidad matemática suele enmascarar decisiones profundamente políticas. De ahí que, por muy pormenorizado que se presente un informe técnico, resulte imprescindible someterlo a escrutinio público y contrastarlo con expertos independientes. En aras de la equidad, la tecnología debe servir para despejar incógnitas y erradicar la economía sumergida, jamás para justificar recortes ciegos que ahonden las brechas sociales.",
        "passageZh": "當代經濟治理中，許多機構日益仰賴自動化預測模型引導投資與財政政策。雖然這些工具能在奈秒間核對海量數據，不少經濟學家警告：當起始前提夾帶歷史偏誤時，沒有任何演算法是全然無害的。確切地說，數學中立的假象往往掩蓋了高度政治性的抉擇。因此無論技術報告再怎麼鉅細靡遺，仍須接受公眾檢驗並由獨立專家覆核。為了公平起見，科技應被用來解開未知與根除地下經濟，絕非用來替加劇社會裂痕的盲目削減背書。",
        "questions": [
            {
                "q": "¿Qué riesgo señalan los economistas respecto a los modelos predictivos automatizados?",
                "qZh": "經濟學家針對自動化預測模型點出什麼風險？",
                "opts": [
                    {"t": "Que pueden perpetuar sesgos históricos bajo una apariencia de neutralidad.", "sub": "可能在看似中立的外衣下延續歷史偏誤。"},
                    {"t": "Que procesan la información con demasiada lentitud.", "sub": "處理資訊速度過慢（原文說在奈秒間處理海量數據）。"},
                    {"t": "Que resultan inútiles para combatir la economía sumergida.", "sub": "對打擊地下經濟毫無用處（原文認為可善用於此）。"}
                ],
                "a": 0,
                "exp": "原文：「ningún algoritmo resulta inocuo cuando sus premisas de partida incorporan sesgos históricos. La ilusión de neutralidad matemática suele enmascarar decisiones profundamente políticas」。"
            },
            {
                "q": "¿Qué significa la expresión «enmascarar decisiones políticas» en el contexto del texto?",
                "qZh": "文中「enmascarar decisiones políticas」意指什麼？",
                "opts": [
                    {"t": "Ocultar elecciones ideológicas detrás de cálculos aparentemente objetivos.", "sub": "將立場抉擇隱藏在看似客觀的運算背後。"},
                    {"t": "Publicar abiertamente los criterios de cada ministerio.", "sub": "公開透明地發布各部會標準。"},
                    {"t": "Sustituir a los parlamentarios por programas informáticos.", "sub": "用電腦程式取代國會議員。"}
                ],
                "a": 0,
                "exp": "enmascarar（掩飾、偽裝）是 Edelsa DELE C2 p.79 科研單元核心動詞。"
            },
            {
                "q": "¿Qué postura adopta el autor ante la tecnología aplicada a la economía?",
                "qZh": "作者對科技應用於經濟採取何種立場？",
                "opts": [
                    {"t": "Rechazo absoluto a cualquier herramienta digital.", "sub": "全面排斥一切數位工具。"},
                    {"t": "Uso crítico con transparencia y supervisión humana en aras de la equidad.", "sub": "在透明與人類監督下批判性善用，以促進公平。"},
                    {"t": "Delegación total de las decisiones presupuestarias en algoritmos.", "sub": "將預算決策完全交由演算法。"}
                ],
                "a": 1,
                "exp": "原文結尾強調須經公眾檢驗與獨立覆核，並為公平服務。"
            }
        ]
    },
    {
        "id": "C2-L1", "l": "C2", "kind": "listen", "src": "DELE C2・Examen 1 & 6 深度評論對談",
        "title": "深度對談：極端氣候、媒體誇飾與科學共識", "mins": 12,
        "passage": "Lo que más me inquieta del debate actual sobre el cambio climático no es la falta de datos, sino el modo en que ciertos medios oscilan entre el alarmismo y la indiferencia. Cuando cae un chaparrón extraordinario o un temporal anega media comarca, las cadenas anuncian la tragedia a bombo y platillo durante cuarenta y ocho horas; sin embargo, apenas amaina la tormenta, el asunto desaparece de las portadas y muchos responsables hacen oídos sordos a las recomendaciones de prevención. Los informes científicos llevan décadas corroborando que la inversión en cortafuegos, gestión del agua y biodiversidad resulta infinitamente más rentable que reconstruir lo devastado. Digan lo que digan quienes prefieren escurrir el bulto, posponer medidas estructurales sale carísimo.",
        "passageZh": "關於氣候變遷的當前討論，最令我憂心的不是缺乏數據，而是部分媒體在過度渲染與冷漠之間劇烈擺盪。當特大暴雨或風暴淹沒半個地區時，電視台會大張旗鼓播報四十八小時；然而暴風雨剛一平息，議題便從頭版消失，許多決策者也對防災建議充耳不聞。科學報告數十年來不斷印證：投資防火帶、水資源治理與生物多樣性，遠比災後重建划算得多。無論愛推卸責任的人怎麼說，拖延結構性改革代價高得驚人。",
        "questions": [
            {
                "q": "¿Qué critica el hablante sobre la cobertura mediática de las catástrofes climáticas?",
                "qZh": "講者批評媒體對氣候災害的報導存在什麼問題？",
                "opts": [
                    {"t": "Que pasan del sensacionalismo inmediato al olvido en cuanto pasa la emergencia.", "sub": "災時大肆渲染，風暴一平息就迅速遺忘、忽略長期預防。"},
                    {"t": "Que nunca informan cuando ocurre una inundación.", "sub": "發生水災時從不報導。"},
                    {"t": "Que dependen únicamente de fuentes científicas rigurosas.", "sub": "只仰賴嚴謹科學來源。"}
                ],
                "a": 0,
                "exp": "原文：「anuncian la tragedia a bombo y platillo durante 48 horas; sin embargo, apenas amaina la tormenta, el asunto desaparece de las portadas」。"
            },
            {
                "q": "¿Qué sostienen los informes científicos citados en la conversación?",
                "qZh": "對談中引用的科學報告主張什麼觀點？",
                "opts": [
                    {"t": "Que invertir en prevención y gestión del agua es mucho más rentable que reconstruir tras un desastre.", "sub": "投資防災與水資源治理比災後重建划算得多。"},
                    {"t": "Que es imposible reducir los daños de un temporal extremo.", "sub": "完全不可能降低極端風暴的災損。"},
                    {"t": "Que la reconstrucción posterior resulta siempre más económica.", "sub": "事後重建總是更省錢（與原文相反）。"}
                ],
                "a": 0,
                "exp": "原文：「la inversión en cortafuegos, gestión del agua y biodiversidad resulta infinitamente más rentable que reconstruir lo devastado」。"
            },
            {
                "q": "¿Qué sentido tiene la expresión «escurrir el bulto» en la intervención final?",
                "qZh": "結尾的慣用語「escurrir el bulto」是什麼意思？",
                "opts": [
                    {"t": "Evitar asumir responsabilidades ante un problema difícil.", "sub": "面對棘手難題時推卸責任、逃避承擔。"},
                    {"t": "Donar fondos extraordinarios a la ciencia.", "sub": "捐贈大筆經費給科學研究。"},
                    {"t": "Revisar minuciosamente un informe técnico.", "sub": "仔細審查技術報告。"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 p.103 必考慣用語：escurrir el bulto＝臨陣脫逃、推卸責任。"
            }
        ]
    },
    {
        "id": "C2-U1", "l": "C2", "kind": "use", "src": "DELE C2・Examen 1 (p.8–9《Azares del oficio》真題)",
        "title": "C2 真題克漏字：Azares del oficio（Antonio Muñoz Molina）", "mins": 12,
        "passage": "Yo recortaba mis artículos del periódico y los guardaba en una carpeta: me asombraba y me ___(1)___ una modesta notoriedad local, y eso me animaba a ___(2)___ de nuevo la posibilidad de una novela. El talento no es nada sin ciertos ___(3)___ decisivos, detrás de los cuales hay un ___(4)___ de generosidad. Un pintor diseñó gratis la ___(5)___ y un conocido llevó los ___(6)___ por las librerías. Ver mi libro en el ___(7)___ de una librería o en un ___(8)___ de una papelería donde entraba a mirar de ___(9)___ me llenaba de una silenciosa ___(10)___.",
        "passageFull": "Yo recortaba mis artículos del periódico y los guardaba en una carpeta: me asombraba y me halagaba una modesta notoriedad local, y eso me animaba a tantear de nuevo la posibilidad de una novela. El talento no es nada sin ciertos azares decisivos, detrás de los cuales hay un acto de generosidad. Un pintor diseñó gratis la portada y un conocido llevó los ejemplares por las librerías. Ver mi libro en el escaparate de una librería o en un anaquel de una papelería donde entraba a mirar de soslayo me llenaba de una silenciosa congoja.",
        "passageZh": "我剪下自己在報上發表的文章收進資料夾：那點小小的在地名氣既讓我驚訝又令我欣喜受寵，激勵我重新試探寫小說的可能。天分若缺乏某些關鍵機緣便一無是處，而機緣背後往往藏著一份慷慨之舉。一位畫家免費替我設計封面，熟人幫我把書本樣冊送到各書店。看著自己的書擺在書店櫥窗或文具店書架隔層上，我走進去斜眼偷瞄，心中湧起一陣無聲的酸楚憂愁。",
        "questions": [
            {
                "q": "空格 (1)：me asombraba y me ___ una modesta notoriedad（C2 E1 第 1 題真題）",
                "qZh": "「令我欣喜／受寵若驚」的高雅動詞是？",
                "opts": [
                    {"t": "hastiaba", "sub": "hastiarse（使厭煩生厭，與下句「激勵我」相反）"},
                    {"t": "halagaba", "sub": "halagar（使欣喜、受寵若驚、奉承）"},
                    {"t": "agasajaba", "sub": "agasajar（款待招待賓客，主詞須為人）"}
                ],
                "a": 1,
                "exp": "Edelsa DELE C2 p.8–9 第 1 題真題：halagar 表「名聲／稱讚令某人感到欣慰受寵」。"
            },
            {
                "q": "空格 (2)：me animaba a ___ de nuevo la posibilidad（C2 E1 第 2 題真題）",
                "qZh": "「試探、嘗試探索可能性」最精準的動詞是？",
                "opts": [
                    {"t": "tantear", "sub": "tantear（摸索試探、嘗試評估可能性）"},
                    {"t": "cavilar", "sub": "cavilar（冥思苦想，不及物常配 sobre）"},
                    {"t": "indagar", "sub": "indagar（偵查探究事實，非試寫小說）"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 第 2 題真題：tantear la posibilidad / el terreno＝試探可能性。"
            },
            {
                "q": "空格 (3)：sin ciertos ___ decisivos（C2 E1 第 3 題真題）",
                "qZh": "呼應標題《Azares del oficio》，「關鍵的機緣巧合」是？",
                "opts": [
                    {"t": "azares", "sub": "azar（機緣、巧合、命運偶遇）"},
                    {"t": "sinos", "sub": "sino（宿命、命運，多用單數）"},
                    {"t": "riesgos", "sub": "風險（與慷慨幫助不符）"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 第 3 題真題：azares＝人生中意想不到的機緣巧合。"
            },
            {
                "q": "空格 (4)：hay al menos un ___ de generosidad（C2 E1 第 4 題真題）",
                "qZh": "「一份慷慨之舉」固定名詞搭配是？",
                "opts": [
                    {"t": "hecho", "sub": "事實／事件（不說 hecho de generosidad）"},
                    {"t": "acto", "sub": "acto de generosidad（慷慨的善舉，固定搭配）"},
                    {"t": "ademán", "sub": "手勢姿態"}
                ],
                "a": 1,
                "exp": "Edelsa DELE C2 第 4 題真題：固定搭配 un acto de generosidad / valentía。"
            },
            {
                "q": "空格 (5)：El pintor me diseñó gratis la ___（C2 E1 第 5 題真題）",
                "qZh": "畫家為書籍免費設計的是「書封（封面）」：",
                "opts": [
                    {"t": "cobertura", "sub": "新聞報導覆蓋／訊號覆蓋"},
                    {"t": "portada", "sub": "書本或雜誌的封面"},
                    {"t": "encuadernación", "sub": "裝訂工藝（裝訂廠負責，非畫家設計）"}
                ],
                "a": 1,
                "exp": "Edelsa DELE C2 第 5 題真題：diseñar la portada de un libro＝設計書籍封面。"
            },
            {
                "q": "空格 (6)：llevar los ___ por las librerías（C2 E1 第 7 題真題）",
                "qZh": "指印刷出版的「書籍複本／冊」最精準的詞是？",
                "opts": [
                    {"t": "ejemplares", "sub": "（書刊）冊、複本、發行本"},
                    {"t": "escritos", "sub": "文章手稿"},
                    {"t": "tomos", "sub": "（多卷套書中的）卷、分冊"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 第 7 題真題：ejemplares＝書的印刷複本（書店鋪貨標準詞）。"
            },
            {
                "q": "空格 (7)：Verlo en el ___ de la librería（C2 E1 第 8 題真題）",
                "qZh": "書店外面展示書籍的「櫥窗」是？",
                "opts": [
                    {"t": "umbral", "sub": "門檻、開端"},
                    {"t": "mirador", "sub": "觀景台"},
                    {"t": "escaparate", "sub": "商店櫥窗"}
                ],
                "a": 2,
                "exp": "Edelsa DELE C2 第 8 題真題：en el escaparate de una librería＝在書店櫥窗裡。"
            },
            {
                "q": "空格 (8)：en un ___ de una papelería（C2 E1 第 9 題真題）",
                "qZh": "指店內擺放商品與書籍的「架子隔層」：",
                "opts": [
                    {"t": "alféizar", "sub": "窗台（建築窗框下緣）"},
                    {"t": "aparador", "sub": "家用碗櫥／餐邊櫃"},
                    {"t": "anaquel", "sub": "書架或商店陳列架的隔層"}
                ],
                "a": 2,
                "exp": "Edelsa DELE C2 第 9 題真題：anaquel＝書架隔層（C2 高頻精準名詞）。"
            },
            {
                "q": "空格 (9)：entrar a mirar de ___（C2 E1 第 11 題真題）",
                "qZh": "「不好意思直看，斜眼偷瞄」的固定成語是？",
                "opts": [
                    {"t": "soslayo", "sub": "mirar de soslayo（斜眼偷瞄、瞥一眼）"},
                    {"t": "un tirón", "sub": "de un tirón（一口氣連續做完）"},
                    {"t": "hito en hito", "sub": "mirar de hito en hito（目不轉睛直盯著看）"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 第 11 題真題：作者害羞假裝買紙順便偷看自己的書有沒有賣掉 → mirar de soslayo。"
            },
            {
                "q": "空格 (10)：Vivía en la ___ de invisibilidad（C2 E1 第 12 題真題）",
                "qZh": "指新手作家無人問津的「無聲焦慮與苦悶」：",
                "opts": [
                    {"t": "congoja", "sub": "苦悶、憂鬱焦慮、心痛"},
                    {"t": "condolencia", "sub": "弔唁哀悼（喪禮慰問）"},
                    {"t": "osadía", "sub": "大膽魯莽"}
                ],
                "a": 0,
                "exp": "Edelsa DELE C2 第 12 題真題：congoja＝深層的焦慮、苦悶與心酸。"
            }
        ]
    }
]


def main():
    OUT_PATH.write_text(json.dumps(EXAMS, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    total_q = sum(len(x["questions"]) for x in EXAMS)
    by_lv = {}
    for x in EXAMS:
        by_lv[x["l"]] = by_lv.get(x["l"], 0) + len(x["questions"])
    print(f"Generated exams.json: {len(EXAMS)} exam sets, {total_q} questions across {by_lv}")


if __name__ == "__main__":
    main()
