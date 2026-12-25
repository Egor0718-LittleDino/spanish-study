"""Structured textbook content extracted from the 3 newly added official Edelsa DELE books:
- Preparación al Diploma de Español Nivel A2 (Mónica García-Viñó Sánchez, Edelsa, 166 pp.)
- Preparación al Diploma de Español Nivel B1 (Mónica García-Viñó Sánchez, Edelsa, 181 pp.)
- Preparación al Diploma de Español Nivel C2 (Pilar Alzugaray & Paz Bartolomé, Edelsa, 160 pp.)
"""

# Format: (es, pos, zh, level, week, category_with_unit, example_es, example_zh, note)
A2_BOOK_VOCAB = [
    # Examen 1: Las personas y la vivienda
    ("el hermano gemelo", "m.", "雙胞胎兄弟", "A2", 5, "DELE A2・U1 人物與住宅", "Mi hermano gemelo y yo compartimos el mismo cumpleaños.", "我和雙胞胎兄弟同一天生日。", "陰性為 la hermana gemela。"),
    ("el hijo único", "m.", "獨生子", "A2", 5, "DELE A2・U1 人物與住宅", "Soy hijo único, pero tengo muchos primos cercanos.", "我是獨生子，但我有很多親近的表親。", "陰性為 hija única。"),
    ("el propietario", "m.", "房東；屋主", "A2", 5, "DELE A2・U1 人物與住宅", "El propietario del piso vive en el mismo edificio.", "這間公寓的房東住在同一棟大樓。", "同義詞為 el dueño / el casero。"),
    ("calvo", "adj.", "禿頭的", "A2", 5, "DELE A2・U1 人物與住宅", "Mi tío es calvo y siempre lleva gorra en verano.", "我叔叔是光頭，夏天總是戴帽子。", "外貌描述搭配 ser（es calvo）。"),
    ("egoísta", "adj.", "自私的", "A2", 5, "DELE A2・U1 人物與住宅", "No me gusta la gente egoísta que solo piensa en sí misma.", "我不喜歡只顧自己的自私的人。", "反義詞為 generoso/a（慷慨的）。"),
    ("generoso", "adj.", "慷慨的；大方的", "A2", 5, "DELE A2・U1 人物與住宅", "Es una persona muy generosa que siempre ayuda a los demás.", "他是個非常大方、總愛幫助別人的人。", "名詞為 la generosidad。"),
    ("el piso amueblado", "m.", "附家具公寓", "A2", 5, "DELE A2・U1 人物與住宅", "Busco un piso amueblado con dos habitaciones cerca del metro.", "我在找地鐵附近附家具的兩房公寓。", "未附家具為 sin amueblar。"),
    ("compartir piso", "loc.", "合租公寓", "A2", 5, "DELE A2・U1 人物與住宅", "Cuando estudiaba en Madrid compartía piso con dos amigos.", "在馬德里念書時，我和兩個朋友合租公寓。", "室友稱 compañero/a de piso。"),
    ("dejar un recado", "loc.", "留口信；留便條", "A2", 5, "DELE A2・U1 人物與住宅", "Si no está en casa, puedes dejar un recado al portero.", "如果他不在家，你可以請大樓管理員轉達口信。", "日常電話與居家溝通必備片語。"),

    # Examen 2: Comprar, ir de compras y comer fuera
    ("el probador", "m.", "試衣間", "A2", 5, "DELE A2・U2 購物與外食", "Perdone, ¿dónde están los probadores para probarme esta chaqueta?", "請問試衣間在哪裡？我想試穿這件外套。", "動詞為 probarse（試穿）。"),
    ("la talla", "f.", "尺碼；尺寸（衣物）", "A2", 5, "DELE A2・U2 購物與外食", "Esta camisa me queda grande, ¿tienen una talla más pequeña?", "這件襯衫對我太大了，有小一號的尺碼嗎？", "鞋子尺碼通常用 el número。"),
    ("la carnicería", "f.", "肉店", "A2", 5, "DELE A2・U2 購物與外食", "Compré carne de ternera muy fresca en la carnicería del barrio.", "我在社區肉店買了很新鮮的小牛肉。", "常見專賣店：frutería（水果店）、pescadería（魚店）、zapatería（鞋店）。"),
    ("la lata", "f.", "罐頭；易開罐", "A2", 5, "DELE A2・U2 購物與外食", "Necesito dos latas de atún y una botella de aceite.", "我需要兩罐鮪魚罐頭和一瓶油。", "常見包裝詞：paquete（包）、caja（盒）、bote（瓶罐）。"),
    ("la docena", "f.", "一打（十二個）", "A2", 5, "DELE A2・U2 購物與外食", "Póngame una docena de huevos y medio kilo de tomates.", "請給我一打雞蛋和半公斤番茄。", "市場採買高頻量詞。"),
    ("en efectivo", "loc.", "用現金（付款）", "A2", 5, "DELE A2・U2 購物與外食", "¿Prefiere pagar en efectivo o con tarjeta de crédito?", "您偏好付現還是刷信用卡？", "同義說法：en metálico。"),
    ("dejar propina", "loc.", "給小費", "A2", 5, "DELE A2・U2 購物與外食", "El servicio fue excelente y decidimos dejar propina al camarero.", "服務非常棒，我們決定給服務生小費。", "亦可用 dar propina。"),
    ("la cazadora", "f.", "夾克；短外套", "A2", 5, "DELE A2・U2 購物與外食", "Hoy refresca bastante, llévate una cazadora ligera.", "今天挺涼的，帶件薄夾克吧。", "拉美常稱 la campera 或 la chamarra。"),

    # Examen 3: La salud, la higiene y la alimentación
    ("la garganta", "f.", "喉嚨", "A2", 6, "DELE A2・U3 健康與衛生", "Me duele mucho la garganta y tengo un poco de tos.", "我喉嚨很痛，而且有點咳嗽。", "搭配 doler：me duele la garganta。"),
    ("la muela", "f.", "臼齒；大牙", "A2", 6, "DELE A2・U3 健康與衛生", "Tengo un dolor de muelas terrible y voy al dentista hoy.", "我牙痛得要命，今天要去看牙醫。", "牙齦為 la encía；門牙等牙齒泛稱 los dientes。"),
    ("el jarabe", "m.", "糖漿；止咳藥水", "A2", 6, "DELE A2・U3 健康與衛生", "El médico me recetó un jarabe para calmar la tos.", "醫生開了一瓶止咳糖漿給我。", "藥丸為 la pastilla；處方箋為 la receta。"),
    ("la pastilla", "f.", "藥片；藥丸", "A2", 6, "DELE A2・U3 健康與衛生", "Toma una pastilla después de comer cada ocho horas.", "每八小時飯後吃一顆藥丸。", "看病買藥核心詞。"),
    ("las urgencias", "f.pl.", "急診室", "A2", 6, "DELE A2・U3 健康與衛生", "Como tenía fiebre muy alta, fue a urgencias por la noche.", "因為發高燒，他晚上去了急診室。", "社區診所稱 el centro de salud。"),
    ("el cepillo de dientes", "m.", "牙刷", "A2", 6, "DELE A2・U3 健康與衛生", "No olvides meter el cepillo de dientes y la pasta en la mochila.", "別忘了把牙刷和牙膏放進背包。", "刷牙為 lavarse los dientes。"),
    ("afeitarse", "v.", "刮鬍子", "A2", 6, "DELE A2・U3 健康與衛生", "Mi padre se afeita todas las mañanas antes de desayunar.", "我爸爸每天早上吃早餐前都會刮鬍子。", "反身衛生動詞：ducharse、peinarse、lavarse、afeitarse。"),
    ("estar mareado", "loc.", "頭暈；暈車／暈船", "A2", 6, "DELE A2・U3 健康與衛生", "Abre la ventana, por favor, estoy un poco mareado.", "麻煩開一下窗戶，我有點頭暈。", "對應名詞 el mareo。"),
    ("el ajo", "m.", "大蒜", "A2", 6, "DELE A2・U3 健康與衛生", "En la cocina española se utiliza mucho el ajo y el perejil.", "西班牙料理非常常用大蒜和荷蘭芹。", "常見食材：cebolla（洋蔥）、zanahoria（紅蘿蔔）。"),

    # Examen 4: Los estudios y la cultura
    ("el aula", "f.", "教室", "A2", 6, "DELE A2・U4 學習與文化", "El aula de idiomas está en la segunda planta.", "語言教室在二樓。", "注意：陰性名詞單數因重讀 a 開頭配冠詞 el（el aula / las aulas）。"),
    ("la matrícula", "f.", "註冊手續；學費", "A2", 6, "DELE A2・U4 學習與文化", "El plazo de matrícula para el curso de español termina el viernes.", "西班牙語課程的報名期限到週五為止。", "動詞為 matricularse（報名註冊）。"),
    ("la redacción", "f.", "作文；寫作練習", "A2", 6, "DELE A2・U4 學習與文化", "Para mañana tenemos que escribir una redacción sobre nuestras vacaciones.", "明天我們得寫一篇關於假期的作文。", "DELE 寫作練習高頻詞。"),
    ("repasar", "v.", "複習；溫習", "A2", 6, "DELE A2・U4 學習與文化", "Antes del examen conviene repasar todos los apuntes de gramática.", "考試前最好複習所有文法筆記。", "與 memorizar（背誦）搭配記憶。"),
    ("el cuadro", "m.", "畫作；油畫", "A2", 6, "DELE A2・U4 學習與文化", "En el Museo del Prado vimos cuadros famosos de Velázquez y Goya.", "我們在普拉多博物館看了維拉斯奎茲與哥雅的名畫。", "雕像為 la estatua；展覽為 la exposición。"),

    # Examen 5: El trabajo
    ("el despacho", "m.", "辦公室（個人）；事務所", "A2", 7, "DELE A2・U5 職場工作", "La directora nos recibió en su despacho para hablar del proyecto.", "主管在她的辦公室接見我們討論專案。", "比 oficina 更強調獨立辦公間或律師會計事務所。"),
    ("el presupuesto", "m.", "預算；報價單", "A2", 7, "DELE A2・U5 職場工作", "Antes de empezar la obra pedimos un presupuesto detallado.", "動工前我們請對方提供詳細報價單。", "商業與生活皆超高頻。"),
    ("el requisito", "m.", "條件；必要資格", "A2", 7, "DELE A2・U5 職場工作", "Hablar dos idiomas es un requisito indispensable para este puesto.", "會說兩種語言是這份職缺的必備條件。", "徵才啟事必考詞。"),
    ("la incorporación inmediata", "f.", "可立即到職", "A2", 7, "DELE A2・U5 職場工作", "Buscamos técnico informático con disponibilidad e incorporación inmediata.", "徵求可立即到職的資訊技術人員。", "DELE A2/B1 求職閱讀高頻詞組。"),
    ("tener don de gentes", "loc.", "善於交際；親切好相處", "A2", 7, "DELE A2・U5 職場工作", "Para trabajar de recepcionista hace falta tener don de gentes.", "當櫃台接待必須具備親切待人的親和力。", "Edelsa A2 職場單元精選慣用語。"),
    ("la factura", "f.", "發票；帳單", "A2", 7, "DELE A2・U5 職場工作", "¿Podría prepararme una factura a nombre de mi empresa?", "請問可以幫我開一張公司抬頭的發票嗎？", "動詞搭配 preparar / pedir una factura。"),

    # Examen 6: El ocio, los viajes y las comunicaciones
    ("el ajedrez", "m.", "西洋棋", "A2", 8, "DELE A2・U6 休閒旅遊與通訊", "Mi abuelo me enseñó a jugar al ajedrez cuando era pequeño.", "我小時候爺爺教我下西洋棋。", "休閒棋藝詞：cartas（撲克牌）、parchís（西班牙飛行棋）。"),
    ("el seguro de viaje", "m.", "旅遊保險", "A2", 8, "DELE A2・U6 休閒旅遊與通訊", "Siempre contrato un seguro de viaje antes de salir al extranjero.", "出國前我一定會投保旅遊險。", "旅遊安全高頻搭配。"),
    ("hacer las maletas", "loc.", "收拾行李", "A2", 8, "DELE A2・U6 休閒旅遊與通訊", "Todavía tengo que hacer las maletas porque el vuelo sale temprano.", "班機很早，我還得收拾行李。", "打開整理行李為 deshacer las maletas。"),
    ("la calle peatonal", "f.", "行人徒步區街道", "A2", 8, "DELE A2・U6 休閒旅遊與通訊", "Me encanta pasear por las calles peatonales del centro histórico.", "我超愛在歷史城區的行人徒步區漫步。", "城市旅遊常見詞。"),
    ("navegar por internet", "loc.", "上網瀏覽", "A2", 8, "DELE A2・U6 休閒旅遊與通訊", "Suelo navegar por internet para buscar ofertas de hoteles y vuelos.", "我常上網搜尋飯店與機票優惠。", "通訊單元基礎搭配。"),
]

B1_BOOK_VOCAB = [
    # Examen 1: Las relaciones personales
    ("el cuñado", "m.", "姊夫／妹夫；大伯／小叔（姻親）", "B1", 9, "DELE B1・U1 人際關係", "Mi cuñado cocina una paella increíble todos los veranos.", "我姊夫每年夏天都會煮超好吃的海鮮飯。", "姻親家族總稱 la familia política。"),
    ("la pandilla", "f.", "死黨；一群好友", "B1", 9, "DELE B1・U1 人際關係", "Quedé con toda la pandilla del instituto para cenar el sábado.", "我週六約了整群高中死黨一起吃晚餐。", "西班牙生活超高頻口語名詞。"),
    ("detallista", "adj.", "細心體貼的；注重小細節的", "B1", 9, "DELE B1・U1 人際關係", "Laura es muy detallista y siempre recuerda el cumpleaños de todos.", "蘿拉非常細心體貼，總記得每個人的生日。", "男女同形形容詞。"),
    ("caer bien", "loc.", "（某人）令人有好感／投緣", "B1", 9, "DELE B1・U1 人際關係", "Tu nuevo compañero me cayó muy bien desde el primer día.", "你那位新同事從第一天就讓我覺得很投緣。", "反義 caer mal；注意像 gustar 一樣運作！"),
    ("llevarse bien", "loc.", "相處融洽", "B1", 9, "DELE B1・U1 人際關係", "Aunque somos muy distintos, me llevo genial con mi hermana.", "雖然個性截然不同，我和妹妹相處得超好。", "固定搭配 llevarse bien / mal con alguien。"),
    ("ser uña y carne", "loc.", "形影不離；親密無間", "B1", 9, "DELE B1・U1 人際關係", "Desde que se conocieron en la universidad son uña y carne.", "從大學認識以來，他們兩人就形影不離。", "Edelsa B1 U1 經典慣用語。"),
    ("llevarse como el perro y el gato", "loc.", "水火不容；像貓狗一樣常吵架", "B1", 9, "DELE B1・U1 人際關係", "De pequeños nos llevábamos como el perro y el gato, pero ahora somos inseparables.", "小時候我們像貓狗一樣常吵架，現在卻密不可分。", "Edelsa B1 U1 必背對比慣用語。"),

    # Examen 2: La vivienda
    ("el portal", "m.", "大樓一樓大廳／正門入口", "B1", 10, "DELE B1・U2 居家生活", "Te espero abajo en el portal en cinco minutos.", "五分鐘後我在樓下大樓入口等你。", "西班牙租屋與約會超高頻詞。"),
    ("la mesilla de noche", "f.", "床頭櫃", "B1", 10, "DELE B1・U2 居家生活", "Siempre dejo el despertador y un libro en la mesilla de noche.", "我總是把鬧鐘和一本書放在床頭櫃上。", "亦稱 mesita de noche。"),
    ("la cocina vitrocerámica", "f.", "電陶爐；黑晶爐灶", "B1", 10, "DELE B1・U2 居家生活", "El piso reformado cuenta con cocina vitrocerámica y lavavajillas.", "翻新後的公寓配有電陶爐與洗碗機。", "西班牙租屋廣告高頻詞。"),
    ("tirar la casa por la ventana", "loc.", "一擲千金；毫不吝嗇大肆慶祝", "B1", 10, "DELE B1・U2 居家生活", "Para celebrar su boda tiraron la casa por la ventana.", "為了慶祝婚禮，他們大手筆盛大操辦。", "Edelsa B1 U2 必考慣用語。"),
    ("vivir en el quinto pino", "loc.", "住在天涯海角／超偏遠的地方", "B1", 10, "DELE B1・U2 居家生活", "Me da pereza ir hasta allí porque vive en el quinto pino.", "我懶得跑去那裡，因為他住得超級遠。", "西班牙超道地口語表達。"),

    # Examen 3: El mundo laboral y los estudios
    ("el autónomo", "m.", "自僱者；自由業／個體戶", "B1", 11, "DELE B1・U3 職場與進修", "Trabaja como autónomo diseñando páginas web para pequeñas empresas.", "他以自由接案者身分為中小企業設計網站。", "對比 el empleado / el funcionario（公務員）。"),
    ("el sindicato", "m.", "工會", "B1", 11, "DELE B1・U3 職場與進修", "El sindicato convocó una reunión para negociar el convenio laboral.", "工會召開會議協商勞動協議。", "職場與新聞高頻名詞。"),
    ("la jornada intensiva", "f.", "連續工時制（無長午休、提早下班）", "B1", 11, "DELE B1・U3 職場與進修", "En verano tenemos jornada intensiva de ocho a tres de la tarde.", "夏天我們採連續工時制，從早上八點上到下午三點。", "對比 jornada partida（分段工時）。"),
    ("estar pez", "loc.", "一竅不通；完全沒概念", "B1", 11, "DELE B1・U3 職場與進修", "En matemáticas estoy pez, necesito clases particulares cuanto antes.", "我對數學一竅不通，得盡快找家教補習。", "Edelsa B1 U3 學生必背慣用語。"),
    ("tener enchufe", "loc.", "有關係；走後門", "B1", 11, "DELE B1・U3 職場與進修", "Consiguió el puesto por sus propios méritos, sin tener enchufe.", "他是靠自己實力拿到職位的，並沒有走後門。", "Edelsa B1 U3 職場高頻慣用語。"),

    # Examen 4: Los bancos y las compras
    ("las rebajas", "f.pl.", "換季大減價；折扣季", "B1", 12, "DELE B1・U4 銀行與消費", "Aproveché las rebajas de enero para comprar un abrigo de lana.", "我趁一月冬季折扣買了一件羊毛大衣。", "常用複數 las rebajas。"),
    ("la transferencia", "f.", "銀行轉帳", "B1", 12, "DELE B1・U4 銀行與消費", "Pago el alquiler todos los meses mediante transferencia bancaria.", "我每個月都透過銀行轉帳付房租。", "動詞搭配 hacer una transferencia。"),
    ("ingresar dinero", "loc.", "存錢（進帳戶）", "B1", 12, "DELE B1・U4 銀行與消費", "Tengo que ir al banco para ingresar dinero en mi cuenta.", "我得去銀行存錢進我的帳戶。", "領錢為 sacar dinero。"),
    ("estar sin blanca", "loc.", "身無分文；口袋空空", "B1", 12, "DELE B1・U4 銀行與消費", "A final de mes casi siempre estoy sin blanca.", "到了月底我幾乎總是口袋空空。", "Edelsa B1 U4 經典金錢慣用語。"),
    ("el algodón", "m.", "棉花；純棉材質", "B1", 12, "DELE B1・U4 銀行與消費", "En verano prefiero llevar camisas de algodón o de lino.", "夏天我比較喜歡穿純棉或亞麻襯衫。", "衣物材質詞：lana（羊毛）、seda（絲綢）、cuero（皮革）。"),

    # Examen 5: El cuerpo y la salud
    ("la farmacia de guardia", "f.", "24 小時輪值藥局", "B1", 13, "DELE B1・U5 身體與健康", "Por suerte había una farmacia de guardia abierta a medianoche.", "幸好半夜還有一間輪值藥局開著。", "西班牙生活實用必知詞。"),
    ("el cirujano", "m.", "外科醫師", "B1", 13, "DELE B1・U5 身體與健康", "El cirujano explicó con claridad cómo sería la operación.", "外科醫師清楚說明了手術的進行方式。", "專科醫師：pediatra（兒科）、oftalmólogo（眼科）、fisioterapeuta（物理治療師）。"),
    ("la tirita", "f.", "OK 繃；創可貼", "B1", 13, "DELE B1・U5 身體與健康", "Me corté el dedo cocinando, ¿tienes una tirita?", "我做飯切到手了，你有 OK 繃嗎？", "拉美常稱 la curita。"),
    ("estar agotado", "loc.", "筋疲力盡；累壞了", "B1", 13, "DELE B1・U5 身體與健康", "Después de diez horas de viaje llegamos completamente agotados.", "搭了十小時車後，我們抵達時徹底筋疲力盡。", "比 cansado 語氣更強。"),
    ("estar como un roble", "loc.", "像橡樹一樣強壯硬朗", "B1", 13, "DELE B1・U5 身體與健康", "Mi abuelo camina cinco kilómetros diarios y está como un roble.", "我爺爺每天走五公里，身體像橡樹一樣健壯。", "Edelsa B1 U5 健康慣用語。"),

    # Examen 6: Los viajes, la naturaleza y el medio ambiente
    ("el andén", "m.", "（火車／地鐵）月台", "B1", 14, "DELE B1・U6 旅遊與自然", "El tren con destino a Córdoba sale del andén número cuatro.", "開往哥多華的火車從第四月台發車。", "火車旅行核心詞：vagón（車廂）、andén（月台）。"),
    ("la tarjeta de embarque", "f.", "登機證", "B1", 14, "DELE B1・U6 旅遊與自然", "Ya llevo la tarjeta de embarque descargada en el móvil.", "我已經把登機證下載在手機裡了。", "登機門為 la puerta de embarque。"),
    ("despegar", "v.", "（飛機）起飛", "B1", 14, "DELE B1・U6 旅遊與自然", "El avión despegó con veinte minutos de retraso por el viento.", "飛機因為風勢延誤了二十分鐘起飛。", "反義詞為 aterrizar（降落）。"),
    ("la energía eólica", "f.", "風力發電；風能", "B1", 14, "DELE B1・U6 旅遊與自然", "España es uno de los países líderes en energía eólica y solar.", "西班牙是風能與太陽能領域的領先國家之一。", "環保能源核心詞組。"),
    ("ir sobre ruedas", "loc.", "非常順利；一帆風順", "B1", 14, "DELE B1・U6 旅遊與自然", "Desde que cambiamos de método, el proyecto va sobre ruedas.", "自從換了方法後，這個專案進展得非常順利。", "Edelsa B1 U6 高分慣用語。"),

    # Examen 7 & 8: La ciudad, medios, ocio y deportes
    ("el atasco", "m.", "大塞車", "B1", 15, "DELE B1・U7 城市與媒體", "Llegué tarde a la reunión por un atasco enorme en la entrada.", "因為市區入口大塞車，我開會遲到了。", "城市問題詞：delincuencia（犯罪）、superpoblación（人口過剩）。"),
    ("el casco antiguo", "m.", "老城區；歷史城區", "B1", 15, "DELE B1・U7 城市與媒體", "El casco antiguo de Toledo conserva calles medievales fascinantes.", "托雷多的老城區保留了迷人的中世紀街道。", "同義 el casco histórico。"),
    ("el trasbordo", "m.", "轉乘（地鐵／公車）", "B1", 15, "DELE B1・U7 城市與媒體", "Para llegar al museo tienes que hacer trasbordo en la línea tres.", "要去博物館你得在三號線轉車。", "動詞搭配 hacer trasbordo。"),
    ("la cartelera", "f.", "電影／戲劇演出時刻表", "B1", 16, "DELE B1・U8 藝文與運動", "Vamos a mirar la cartelera para elegir una película en versión original.", "我們看看電影時刻表，挑一部原音上映的片子吧。", "原音配字幕縮寫為 V.O.S.。"),
    ("hacer cola", "loc.", "排隊", "B1", 16, "DELE B1・U8 藝文與運動", "Tuvimos que hacer cola media hora para entrar en la exposición.", "我們排了半小時的隊才進到展覽廳。", "拉美常說 hacer fila。"),
    ("aburrirse como una ostra", "loc.", "無聊透頂（像牡蠣一樣無聊）", "B1", 16, "DELE B1・U8 藝文與運動", "La conferencia duró tres horas y me aburrí como una ostra.", "那場演講長達三小時，我無聊透頂了。", "反義慣用語：pasarlo bomba（玩瘋了）。"),
]

C2_BOOK_VOCAB = [
    # Examen 1: Medios de comunicación
    ("la veracidad", "f.", "真實性；確鑿性", "C2", 29, "DELE C2・U1 媒體傳播", "Todo periodista riguroso debe comprobar la veracidad de sus fuentes.", "所有嚴謹的記者都必須核實消息來源的真實性。", "形容詞 veraz（真實的）；同組詞 fidedigno（可靠可信的）。"),
    ("fidedigno", "adj.", "確實可靠的；值得信賴的", "C2", 29, "DELE C2・U1 媒體傳播", "El informe se apoya en testimonios fidedignos y actas oficiales.", "這份報告建立在可靠證詞與官方紀錄之上。", "C2 學術與新聞評鑑高分形容詞。"),
    ("tendencioso", "adj.", "有偏見的；帶立場傾向的", "C2", 29, "DELE C2・U1 媒體傳播", "El artículo fue criticado por ofrecer una visión tendenciosa del conflicto.", "這篇文章因對衝突呈現帶有偏見的視角而遭批評。", "反義詞為 imparcial / objetivo。"),
    ("desmentir una noticia", "loc.", "闢謠；否認某則新聞", "C2", 29, "DELE C2・U1 媒體傳播", "El ministerio emitió un comunicado oficial para desmentir la noticia.", "該部會發布正式聲明闢謠。", "與 acallar un rumor（平息謠言）並用。"),
    ("hacerse eco de", "loc.", "響應；轉載報導某事", "C2", 29, "DELE C2・U1 媒體傳播", "La prensa internacional se hizo eco del hallazgo científico.", "國際媒體紛紛大幅報導這項科學發現。", "DELE C2 新聞評論極高頻搭配。"),
    ("hacer oídos sordos", "loc.", "充耳不聞；置若罔聞", "C2", 29, "DELE C2・U1 媒體傳播", "Las autoridades no pueden hacer oídos sordos ante las demandas vecinales.", "當局不能對居民的訴求置若罔聞。", "C2 議論文極佳成語。"),
    ("leer entre líneas", "loc.", "讀出弦外之音；看穿言外之意", "C2", 29, "DELE C2・U1 媒體傳播", "En los comunicados diplomáticos resulta esencial saber leer entre líneas.", "閱讀外交聲明時，懂得讀出弦外之音至關重要。", "經典跨文化表達。"),
    ("a los cuatro vientos", "loc.", "到處宣揚；昭告天下", "C2", 29, "DELE C2・U1 媒體傳播", "Anunciaron a los cuatro vientos el lanzamiento de su nueva plataforma.", "他們大張旗鼓地向四方宣告新平台上線。", "常與 proclamar / gritar / anunciar 連用。"),
    ("la brecha digital", "f.", "數位落差", "C2", 29, "DELE C2・U1 媒體傳播", "La pandemia dejó al descubierto la brecha digital en las zonas rurales.", "疫情徹底暴露了鄉村地區的數位落差。", "Edelsa C2 網路單元核心詞。"),

    # Examen 2: Historia y artes
    ("la erudición", "f.", "博學；深厚學養", "C2", 29, "DELE C2・U2 歷史與藝術", "Su ensayo destaca por la claridad expositiva y una admirable erudición.", "他的論文以論述清晰與令人欽佩的博學著稱。", "形容詞為 erudito/a。"),
    ("el melómano", "m.", "樂迷；熱愛音樂成痴者", "C2", 29, "DELE C2・U2 歷史與藝術", "El festival de música clásica congrega a melómanos de toda Europa.", "這場古典音樂節匯聚了全歐洲的樂迷。", "陰性為 la melómana。"),
    ("el transeúnte", "m.", "路人；過客", "C2", 29, "DELE C2・U2 歷史與藝術", "La fachada restaurada capta la mirada de cualquier transeúnte.", "修復後的建築立面吸引著每位路人的目光。", "書面雅詞，近義 el viandante。"),
    ("anunciar a bombo y platillo", "loc.", "大張旗鼓敲鑼打鼓地宣布", "C2", 29, "DELE C2・U2 歷史與藝術", "La editorial anunció a bombo y platillo la reedición de la novela.", "出版社大張旗鼓地宣布這本小說再版。", "Edelsa C2 音樂與慶典雙單元高頻慣用語。"),
    ("dar la campanada", "loc.", "爆冷門；一鳴驚人造成轟動", "C2", 29, "DELE C2・U2 歷史與藝術", "Una cineasta debutante dio la campanada al ganar el premio principal.", "一位新銳女導演奪下首獎，跌破眾人眼鏡一鳴驚人。", "文化與體育評論極道地慣用語。"),
    ("tirar piedras sobre su propio tejado", "loc.", "搬石頭砸自己的腳；自毀長城", "C2", 29, "DELE C2・U2 歷史與藝術", "Recortar en investigación a largo plazo es tirar piedras sobre nuestro propio tejado.", "長期削減研發經費無異於搬石頭砸自己的腳。", "DELE C2 辯論必殺慣用語。"),
    ("quedarse de piedra", "loc.", "目瞪口呆；震驚得動彈不得", "C2", 29, "DELE C2・U2 歷史與藝術", "Nos quedamos de piedra al enterarnos del cierre repentino del teatro.", "得知劇院突然關閉的消息時，我們震驚得目瞪口呆。", "Edelsa C2 歷史藝術單元慣用語。"),
    ("el anaquel", "m.", "書架隔層；陳列架", "C2", 29, "DELE C2・U2 歷史與藝術", "Los ejemplares antiguos descansaban olvidados en el último anaquel.", "那些舊書靜靜躺在高處最後一層書架上乏人問津。", "出自 Edelsa C2 Examen 1 真題《Azares del oficio》。"),
    ("mirar de soslayo", "loc.", "斜眼偷瞄；瞥一眼", "C2", 29, "DELE C2・U2 歷史與藝術", "Entraba en la librería solo para mirar de soslayo si quedaban ejemplares.", "他走進書店只是為了斜眼偷瞄書架上還剩幾本。", "出自 Edelsa C2 Examen 1 真題《Azares del oficio》。"),

    # Examen 3: Sentimientos, creencias y valores
    ("la ecuanimidad", "f.", "公正平允；沉著冷靜", "C2", 30, "DELE C2・U3 倫理與心理", "El juez valoró cada testimonio con absoluta ecuanimidad.", "法官以全然的公正與沉著評估每一份證詞。", "形容詞為 ecuánime。"),
    ("el prejuicio", "m.", "偏見；成見", "C2", 30, "DELE C2・U3 倫理與心理", "El diálogo intercultural ayuda a derribar prejuicios muy enraizados.", "跨文化對話有助於打破根深蒂固的偏見。", "搭配 enraizado（根深蒂固的）。"),
    ("la apatía", "f.", "冷漠；無動於衷", "C2", 30, "DELE C2・U3 倫理與心理", "La apatía ciudadana se refleja en la baja participación electoral.", "公民冷漠反映在低迷的投票率上。", "反義詞為 el entusiasmo / la implicación。"),
    ("nefasto", "adj.", "災難性的；極其有害的", "C2", 30, "DELE C2・U3 倫理與心理", "Aquella decisión precipitada tuvo consecuencias nefastas para el sector.", "那項草率的決定對產業造成了災難性後果。", "C2 評論文核心評價形容詞。"),
    ("sosegado", "adj.", "平和沉靜的；從容不迫的", "C2", 30, "DELE C2・U3 倫理與心理", "El asunto merece un debate sosegado, lejos del ruido partidista.", "這個議題值得一場遠離政黨喧囂的理性平和辯論。", "動詞為 sosegar(se)。"),
    ("carecer de escrúpulos", "loc.", "毫無顧忌；不擇手段", "C2", 30, "DELE C2・U3 倫理與心理", "Denunciaron a empresas que carecen de escrúpulos con tal de lucrarse.", "他們揭發了為牟利而不擇手段的企業。", "對比 tener principios férreos（堅守鐵一般的原則）。"),
    ("dar el pésame", "loc.", "致哀；表達慰問", "C2", 30, "DELE C2・U3 倫理與心理", "Acudieron a la ceremonia para dar el pésame a la familia.", "他們出席儀式向家屬致哀。", "對比 dar la enhorabuena（祝賀）。"),
    ("aguar la fiesta", "loc.", "掃興；潑冷水", "C2", 30, "DELE C2・U3 倫理與心理", "No quiero aguar la fiesta, pero todavía quedan varios obstáculos legales.", "我不想掃大家興，但目前仍有幾項法律障礙。", "C2 口說轉折極自然慣用語。"),
    ("augurar", "v.", "預示；預兆", "C2", 30, "DELE C2・U3 倫理與心理", "Los indicadores económicos auguran un periodo de recuperación moderada.", "經濟指標預示著一段溫和復甦期。", "同義雅詞為 vaticinar。"),

    # Examen 4: Ciencia y tecnología
    ("pormenorizado", "adj.", "鉅細靡遺的；詳盡細緻的", "C2", 30, "DELE C2・U4 科學與研究", "El comité redactó un análisis pormenorizado de cada variable clínica.", "委員會針對每項臨床變數撰寫了詳盡分析。", "比 detallado 更具 C2 學術層次。"),
    ("inocuo", "adj.", "無害的；無毒副作用的", "C2", 30, "DELE C2・U4 科學與研究", "Los ensayos confirmaron que la sustancia resulta completamente inocua.", "試驗確認該物質完全無害。", "反義詞為 nocivo / dañino（有害的）。"),
    ("corroborar", "v.", "證實；印證", "C2", 30, "DELE C2・U4 科學與研究", "Nuevos hallazgos arqueológicos corroboran la hipótesis planteada en 2010.", "新的考古發現印證了 2010 年提出的假說。", "學術常用組：cotejar（核對）、ratificar（確認）、rebatir（反駁）。"),
    ("cotejar", "v.", "核對；比對查證", "C2", 30, "DELE C2・U4 科學與研究", "Antes de publicar el estudio conviene cotejar los datos con otras fuentes.", "發表研究前宜與其他來源比對查證數據。", "研究方法論核心動詞。"),
    ("rebatir una hipótesis", "loc.", "反駁假說／論點", "C2", 30, "DELE C2・U4 科學與研究", "Aportó pruebas empíricas contundentes para rebatir la hipótesis inicial.", "她提出強而有力的實證證據反駁原先假說。", "C2 辯論與論文必備搭配。"),
    ("suscitar dudas", "loc.", "引發質疑／疑問", "C2", 30, "DELE C2・U4 科學與研究", "La falta de transparencia suscitó serias dudas entre los investigadores.", "缺乏透明度在研究人員間引發了嚴重質疑。", "同義搭配：albergar dudas（心存疑慮）。"),
    ("a ciencia cierta", "loc.", "確切地；百分之百肯定地", "C2", 30, "DELE C2・U4 科學與研究", "Aún no sabemos a ciencia cierta qué desencadenó el fenómeno.", "我們至今仍無法確切得知是什麼觸發了這個現象。", "常與 no saber 連用。"),
    ("sin atisbo de duda", "loc.", "毫無疑問；毋庸置疑", "C2", 30, "DELE C2・U4 科學與研究", "Se trata, sin atisbo de duda, del avance médico más relevante de la década.", "這毫無疑問是近十年最重要的醫學突破。", "比 sin duda 更高級的 C2 強調副詞組。"),
    ("dejar cabos sueltos", "loc.", "留下未解漏洞／未處理細節", "C2", 30, "DELE C2・U4 科學與研究", "Un contrato tan complejo no puede dejar cabos sueltos.", "如此複雜的合約絕不能留下任何漏洞。", "談判與研究皆超好用。"),
    ("irse por la tangente", "loc.", "離題；顧左右而言他", "C2", 30, "DELE C2・U4 科學與研究", "Cuando le preguntaron por el presupuesto, el portavoz se fue por la tangente.", "被問及預算時，發言人開始顧左右而言他。", "Edelsa C2 經典慣用語。"),
    ("contrarrestar los efectos", "loc.", "抵消／抑制不良影響", "C2", 30, "DELE C2・U4 科學與研究", "El tratamiento busca contrarrestar los efectos secundarios de la terapia.", "這項療法旨在抵消治療的副作用。", "科學與政策評論高頻動詞。"),

    # Examen 5: Economía y desarrollo
    ("la economía sumergida", "f.", "地下經濟；黑市經濟", "C2", 31, "DELE C2・U5 經濟與發展", "Combatir la economía sumergida permite recaudar fondos para servicios públicos.", "打擊地下經濟有助籌措公共服務財源。", "常與 el paraíso fiscal（避稅天堂）、el fraude（詐欺）並記。"),
    ("la malversación de fondos", "f.", "挪用公款；貪污資金", "C2", 31, "DELE C2・U5 經濟與發展", "La auditoría destapó un grave caso de malversación de fondos públicos.", "審計揭發了一起嚴重的挪用公款案。", "司法與財經新聞必備詞。"),
    ("la deslocalización industrial", "f.", "產業外移；工廠外遷", "C2", 31, "DELE C2・U5 經濟與發展", "La deslocalización industrial provocó la pérdida de miles de empleos locales.", "產業外移導致當地數千個工作機會流失。", "全球化經濟核心議題詞。"),
    ("rescindir un contrato", "loc.", "終止／解除合約", "C2", 31, "DELE C2・U5 經濟與發展", "Ambas partes acordaron rescindir el contrato por incumplimiento reiterado.", "雙方因屢次違約協議解除合約。", "比 cancelar 更精準的法律商務用語。"),
    ("erradicar la pobreza", "loc.", "根除貧窮", "C2", 31, "DELE C2・U5 經濟與發展", "Invertir en educación pública es la herramienta más eficaz para erradicar la pobreza.", "投資公共教育是根除貧窮最有效的工具。", "高階社論必備動詞 erradicar（根除）。"),
    ("arrimar el hombro", "loc.", "齊心協力幫忙；搭把手", "C2", 31, "DELE C2・U5 經濟與發展", "En tiempos de crisis todos debemos arrimar el hombro para salir adelante.", "危機時刻大家都應齊心協力共渡難關。", "反義慣用語：escurrir el bulto（推卸責任逃避）。"),
    ("escurrir el bulto", "loc.", "臨陣脫逃；推卸責任", "C2", 31, "DELE C2・U5 經濟與發展", "Cuando surgen problemas difíciles, nunca conviene escurrir el bulto.", "遇到棘手難題時，絕不該推卸責任。", "Edelsa C2 職場精選慣用語。"),
    ("apretarse el cinturón", "loc.", "勒緊褲帶；節衣縮食", "C2", 31, "DELE C2・U5 經濟與發展", "En épocas de vacas flacas muchas familias tienen que apretarse el cinturón.", "在景氣蕭條的困難時期，許多家庭不得不勒緊褲帶過日子。", "對比 época de vacas gordas（經濟繁榮期）。"),
    ("despilfarrar", "v.", "揮霍浪費（資金資源）", "C2", 31, "DELE C2・U5 經濟與發展", "Los ciudadanos exigen rigor para no despilfarrar el presupuesto público.", "市民要求嚴謹把關，避免揮霍公帑。", "名詞為 el despilfarro。"),

    # Examen 6: El hombre y su entorno
    ("la biodiversidad", "f.", "生物多樣性", "C2", 31, "DELE C2・U6 人類與自然環境", "Proteger los humedales resulta esencial para conservar la biodiversidad.", "保護濕地對維護生物多樣性至關重要。", "生態永續核心詞。"),
    ("perecedero", "adj.", "易腐壞的（食品）；短暫的", "C2", 31, "DELE C2・U6 人類與自然環境", "Los bancos de alimentos solicitan productos no perecederos como arroz y legumbres.", "食物銀行募集米與豆類等不易腐壞的物資。", "食品與民生高頻形容詞。"),
    ("anegar", "v.", "淹沒；泛濫成災", "C2", 31, "DELE C2・U6 人類與自然環境", "Las lluvias torrenciales anegaron varias carreteras y campos de cultivo.", "暴雨淹沒了數條公路與農田。", "同組災害動詞：arrasar（摧毀夷平）、devastar（重創荒廢）。"),
    ("amainar", "v.", "（風暴／雨勢）減弱平息", "C2", 31, "DELE C2・U6 人類與自然環境", "Esperamos en el refugio hasta que amainó el temporal.", "我們在避難所等到暴風雨平息。", "反義詞為 arreciar（加劇、越下越大）。"),
    ("llover a cántaros", "loc.", "傾盆大雨（像水罐倒下來一樣）", "C2", 31, "DELE C2・U6 人類與自然環境", "Salimos sin paraguas y de repente empezó a llover a cántaros.", "我們沒帶傘出門，突然下起傾盆大雨。", "同義成語：caer chuzos de punta；毛毛雨為 lloviznar。"),
    ("hacerse la boca agua", "loc.", "垂涎欲滴；口水直流", "C2", 31, "DELE C2・U6 人類與自然環境", "Con solo oler el pan recién horneado se me hace la boca agua.", "光聞到剛出爐麵包的香氣就讓我垂涎欲滴。", "Edelsa C2 飲食單元生動表達。"),
    ("matar el gusanillo", "loc.", "墊墊肚子；解解饞", "C2", 31, "DELE C2・U6 人類與自然環境", "Tomamos unas aceitunas para matar el gusanillo antes de la cena.", "晚餐前我們先吃點橄欖墊墊肚子。", "西班牙餐桌極道地慣用語。"),
]

EXTRA_GRAMMAR_CARDS = [
    # A2 Textbook Grammar (A2-G14 ~ A2-G18)
    {"id": "A2-G14", "l": "A2", "c": "DELE A2 教材要點", "p": "doler（像 gustar 的身體疼痛句）", "m": "表達身體部位疼痛：主詞是「痛的部位」，單數用 duele、複數用 duelen，部位前用定冠詞 el/la", "k": "me/te/le + duele(n) + el/la/los/las + 身體部位", "es": "Me duele mucho la garganta y me duelen las piernas.", "zh": "我喉嚨很痛，而且雙腿痠痛。", "w": "6", "src": "DELE A2・U3"},
    {"id": "A2-G15", "l": "A2", "c": "DELE A2 教材要點", "p": "estar + 過去分詞（物品／房屋狀態）", "m": "描述動作完成後的現況（附家具、開著、關著、壞了），過去分詞須隨名詞變性數", "k": "estar + -ado/-ada/-idos/-idas", "es": "El piso está amueblado y la ventana está abierta.", "zh": "這間公寓附家具，而且窗戶是開著的。", "w": "5", "src": "DELE A2・U1"},
    {"id": "A2-G16", "l": "A2", "c": "DELE A2 教材要點", "p": "quedar bien/mal 與 sentar bien/mal", "m": "衣物合身好看用 quedar bien/mal；食物合胃口或衣物襯托人用 sentar bien/mal", "k": "me queda(n) grande/bien；me sentó mal", "es": "Esta cazadora te queda genial, pero esa salsa me sentó mal.", "zh": "這件夾克你穿超好看，但那道醬汁讓我胃不太舒服。", "w": "5", "src": "DELE A2・U2"},
    {"id": "A2-G17", "l": "A2", "c": "DELE A2 教材要點", "p": "llevar + 時間 + gerundio / 地點", "m": "表示某動作或狀態「已經持續多久」，DELE A2 自我介紹與職場高頻考點", "k": "llevar + 時間 + 現在分詞／地點", "es": "Llevo dos años estudiando español en esta academia.", "zh": "我在這間語言學校學西班牙文已經兩年了。", "w": "7", "src": "DELE A2・U4"},
    {"id": "A2-G18", "l": "A2", "c": "DELE A2 教材要點", "p": "soler + infinitivo（習慣做某事）", "m": "表達平日習慣「通常…」，動詞 soler 採 o→ue 變化（suelo, sueles, suele）", "k": "soler（現在式／未完成式）+ 原形動詞", "es": "Los domingos solemos almorzar en casa de mis abuelos.", "zh": "週日我們通常在祖父母家吃午飯。", "w": "8", "src": "DELE A2・U6"},

    # B1 Textbook Grammar (B1-G21 ~ B1-G26, straight from B1 Conciencia comunicativa!)
    {"id": "B1-G21", "l": "B1", "c": "DELE B1 語用考點", "p": "es normal que + 虛擬式 vs. es evidente que + 直陳式", "m": "DELE B1《La familia española》真題必考：主觀評價（es normal/lógico que）接虛擬式；客觀確定（es evidente/cierto que）接直陳式", "k": "es normal que + 虛擬式；es evidente que + 直陳式", "es": "Es normal que la familia esté cambiando, pero es evidente que sigue siendo esencial.", "zh": "家庭型態正在改變很正常，但顯然它依然至關重要。", "w": "13", "src": "DELE B1・U1"},
    {"id": "B1-G22", "l": "B1", "c": "DELE B1 語用考點", "p": "caer bien/mal vs. llevarse bien/mal con", "m": "DELE B1 口語辨析：caer 表「給人的第一印象／投緣」；llevarse con 表「雙方實際相處關係」", "k": "¿Cómo te cae Fernando? / ¿Qué tal te llevas con el jefe?", "es": "Marta me cae fenomenal y me llevo muy bien con todo el equipo.", "zh": "我對瑪塔印象超好，而且我和整個團隊都相處融洽。", "w": "9", "src": "DELE B1・U1"},
    {"id": "B1-G23", "l": "B1", "c": "DELE B1 語用考點", "p": "dar pena / dar rabia / dar vergüenza + que + 虛擬式", "m": "DELE B1 真題糾錯高頻陷阱：「令我難過／遺憾」必用動詞 dar（非 poner！），且後方接虛擬式", "k": "me da pena/rabia que + 虛擬式", "es": "Me da mucha pena que Gema todavía no encuentre trabajo.", "zh": "潔瑪還沒找到工作，讓我覺得非常遺憾。", "w": "11", "src": "DELE B1・U1"},
    {"id": "B1-G24", "l": "B1", "c": "DELE B1 語用考點", "p": "presentar a alguien vs. conocer a alguien", "m": "DELE B1 真題必考詞彙辨析：「介紹某人給你認識」必用 presentar（不能誤用 conocer！）", "k": "te presento a + 人；conocer a + 人", "es": "Ven, te quiero presentar a mi novio Lorenzo.", "zh": "過來，我想把我男友羅倫佐介紹給你認識。", "w": "10", "src": "DELE B1・U1"},
    {"id": "B1-G25", "l": "B1", "c": "DELE B1 語用考點", "p": "en general / por lo general / de la misma manera", "m": "B1 寫作與克漏字高頻結構固定搭配（注意：en general，不是 en generalmente！）", "k": "en general；de la misma manera；el resto de + 名詞", "es": "En general, el tamaño del hogar disminuye de la misma manera en toda Europa.", "zh": "總體而言，家庭規模在全歐洲以同樣方式縮小。", "w": "12", "src": "DELE B1・U1"},
    {"id": "B1-G26", "l": "B1", "c": "DELE B1 語用考點", "p": "sin + 複數名詞 vs. ningún + 單數名詞", "m": "「沒有孩子」說 sin hijos（複數不加冠詞）或 ningún hijo（單數陽性省略 -o）", "k": "sin + 名詞；ningún/ninguna + 單數名詞", "es": "Hoy hay muchas familias con un solo hijo o sin hijos.", "zh": "現今有許多只有獨生子女或沒有孩子的家庭。", "w": "14", "src": "DELE B1・U1"},

    # C2 Maestría Grammar (C2-G01 ~ C2-G10)
    {"id": "C2-G01", "l": "C2", "c": "C2 讓步與強調", "p": "重複動詞虛擬式（pase lo que pase / diga lo que diga）", "m": "DELE C2 最高頻讓步句型「無論發生什麼／無論他說什麼」，前後動詞皆用虛擬式", "k": "虛擬式 + lo que / donde / como + 同一動詞虛擬式", "es": "Digan lo que digan los críticos, mantendremos nuestros principios férreos.", "zh": "無論評論家怎麼說，我們都將堅守鐵一般的原則。", "w": "29", "src": "DELE C2・U3"},
    {"id": "C2-G02", "l": "C2", "c": "C2 讓步與強調", "p": "por más / por mucho que + 虛擬式", "m": "表達強烈讓步「無論再怎麼…」，C2 辯論與寫作極高分句型", "k": "por más/mucho que + 虛擬式；por muy + 形容詞 + que + 虛擬式", "es": "Por muy pormenorizado que sea el informe, no despeja todas las incógnitas.", "zh": "無論這份報告再怎麼鉅細靡遺，仍無法解開所有疑問。", "w": "29", "src": "DELE C2・U4"},
    {"id": "C2-G03", "l": "C2", "c": "C2 條件與假設", "p": "de + infinitivo / de haber + participio", "m": "高階書面條件句，以精煉的 de + 原形取代 si 子句，展現母語級簡潔度", "k": "De + 原形（= Si + 過去虛擬式）；De haber + 分詞（= Si hubiera...）", "es": "De haber cotejado los datos a tiempo, habrían evitado el error.", "zh": "如果當時及時核對數據，他們早就避免這個錯誤了。", "w": "30", "src": "DELE C2・U4"},
    {"id": "C2-G04", "l": "C2", "c": "C2 讓步與強調", "p": "ni que + 過去虛擬式", "m": "帶反諷或誇張語氣的感嘆句「好像…似的！／又不是…！」", "k": "¡Ni que + 過去虛擬式（-ara / -iera）!", "es": "¡Ni que fuéramos a despilfarrar todo el presupuesto en un solo proyecto!", "zh": "我們又不是要把整筆預算全揮霍在單一專案上！", "w": "30", "src": "DELE C2・U5"},
    {"id": "C2-G05", "l": "C2", "c": "C2 正式連接詞", "p": "en aras de / a tenor de / so pena de", "m": "C2 法律、新聞與學術高雅介詞組：en aras de（為了…的利益）、a tenor de（依據）、so pena de（否則將受罰）", "k": "en aras de + 名詞；a tenor de + 名詞；so pena de + 原形", "es": "A tenor de los resultados, conviene actuar con rigor en aras de la transparencia.", "zh": "依據結果所示，為了透明公正，宜嚴謹行事。", "w": "30", "src": "DELE C2・U1"},
    {"id": "C2-G06", "l": "C2", "c": "C2 讓步與強調", "p": "aun a riesgo de / mal que le pese", "m": "高階讓步成語：aun a riesgo de（即使冒著…的風險）、mal que le pese（儘管他心裡不痛快）", "k": "aun a riesgo de + 原形；mal que me/te/le pese", "es": "Defendió la reforma aun a riesgo de suscitar dudas en su propio partido.", "zh": "即便冒著在黨內引發質疑的風險，他仍捍衛這項改革。", "w": "31", "src": "DELE C2・U3"},
    {"id": "C2-G07", "l": "C2", "c": "C2 時間與倒裝", "p": "no bien / apenas ... cuando ...（一…就…）", "m": "文學與新聞高階緊接時間句，常搭配動詞倒裝，呈現優雅節奏感", "k": "No bien / Apenas + 過去式，(cuando) + 主句", "es": "Apenas amainó el temporal, los equipos salieron a evaluar los daños.", "zh": "暴風雨剛一平息，救援團隊便立刻出動評估災情。", "w": "31", "src": "DELE C2・U6"},
    {"id": "C2-G08", "l": "C2", "c": "C2 比例比較", "p": "cuanto más/menos ... (tanto) más/menos ...", "m": "精準比例句「越…就越…」，切忌在正式寫作中誤用 mientras más（西班牙標準為 cuanto más）", "k": "Cuanto más + 動詞，(tanto) más + 動詞", "es": "Cuanto más se invierte en prevención, menores son las pérdidas tras un desastre.", "zh": "在預防上投入越多，災後損失就越少。", "w": "31", "src": "DELE C2・U6"},
    {"id": "C2-G09", "l": "C2", "c": "C2 語態與轉述", "p": "futuro / condicional de concesión（讓步未來／條件式）", "m": "不靠 aunque，直接用未來式或條件式表「就算…但…」（Será muy caro, pero...）", "k": "未來式／條件式，pero + 轉折事實", "es": "Tendrá mucha erudición, pero le falta empatía para conectar con el público.", "zh": "他或許學問淵博，但缺乏與觀眾共鳴的同理心。", "w": "31", "src": "DELE C2・U2"},
    {"id": "C2-G10", "l": "C2", "c": "C2 關係與書面", "p": "lo cual / el cual / en virtud de lo cual", "m": "指代整個前句或搭配長介系詞（tras el cual / detrás de los cuales），DELE C2 閱讀《Azares del oficio》實戰必考", "k": "長介系詞 + el/la/los/las cual(es)；整句，lo cual + 動詞", "es": "Detectaron irregularidades graves, tras lo cual decidieron rescindir el contrato.", "zh": "他們查出重大違規，隨即決定終止合約。", "w": "31", "src": "DELE C2・U5"},
]

EXTRA_CLOZE = {
    "A2": [
        {"q": "Me （　） mucho las muelas desde ayer.", "hint": "我從昨天起臼齒痛得要命。", "a": "duelen", "g": "A2-G14"},
        {"q": "El apartamento ya está （　）（amueblar） y listo para entrar.", "hint": "這間公寓已經附好家具可以入住。", "a": "amueblado", "g": "A2-G15"},
        {"q": "Esa chaqueta azul te （　） fenomenal.", "hint": "那件藍色外套你穿起來超好看。", "a": "queda", "g": "A2-G16"},
        {"q": "（　） tres años trabajando en esta oficina.", "hint": "我在這間辦公室已經工作三年了。", "a": "Llevo", "g": "A2-G17"},
        {"q": "En verano （　） ir a la playa los fines de semana.", "hint": "夏天我們週末通常去海邊。", "a": "solemos", "g": "A2-G18"},
    ],
    "B1": [
        {"q": "Es normal que la familia （　） cambiando hoy en día.", "hint": "現今家庭型態正在改變是很正常的。（DELE B1 真題）", "a": "esté", "g": "B1-G21"},
        {"q": "Es evidente que la familia （　） una institución clave.", "hint": "顯然家庭仍是一項關鍵制度。（DELE B1 真題）", "a": "es", "g": "B1-G21"},
        {"q": "Me （　） mucha pena que no encuentres piso todavía.", "hint": "你還沒找到公寓讓我覺得很遺憾。（DELE B1 真題）", "a": "da", "g": "B1-G23"},
        {"q": "Ven, te quiero （　） a mi compañero de piso.", "hint": "過來，我想把我室友介紹給你認識。（DELE B1 真題）", "a": "presentar", "g": "B1-G24"},
        {"q": "En （　）, el tamaño de las familias está disminuyendo.", "hint": "總體而言，家庭規模正在縮小。（DELE B1 真題）", "a": "general", "g": "B1-G25"},
        {"q": "Muchas parejas jóvenes deciden vivir （　） hijos.", "hint": "許多情侶決定不生小孩。（DELE B1 真題）", "a": "sin", "g": "B1-G26"},
    ],
    "C2": [
        {"q": "（　） lo que pase, no dejaremos cabos sueltos.", "hint": "無論發生什麼，我們絕不留下任何漏洞。", "a": "Pase", "g": "C2-G01"},
        {"q": "Por muy riguroso que （　） el estudio, conviene cotejar los datos.", "hint": "無論研究再怎麼嚴謹，仍宜核對數據。", "a": "sea", "g": "C2-G02"},
        {"q": "De （　） sabido la verdad antes, habrían desmentido el rumor.", "hint": "如果早知道真相，他們早就闢謠了。", "a": "haber", "g": "C2-G03"},
        {"q": "¡Ni que （　）（ser） tan sencillo erradicar la economía sumergida!", "hint": "根除地下經濟哪有那麼簡單似的！", "a": "fuera", "g": "C2-G04"},
        {"q": "En （　） de la objetividad, consultamos a tres expertos independientes.", "hint": "為了客觀起見，我們諮詢了三位獨立專家。", "a": "aras", "g": "C2-G05"},
        {"q": "Aceptó el reto aun a （　） de sufrir críticas feroces.", "hint": "即便冒著遭受猛烈批評的風險，他仍接受了挑戰。", "a": "riesgo", "g": "C2-G06"},
        {"q": "（　） amainó la tormenta, los vecinos salieron a limpiar las calles.", "hint": "暴風雨剛一平息，鄰居們便出門清理街道。", "a": "Apenas", "g": "C2-G07"},
        {"q": "（　） más leemos entre líneas, mejor comprendemos la intención del autor.", "hint": "我們越懂得讀出弦外之音，就越理解作者意圖。", "a": "Cuanto", "g": "C2-G08"},
        {"q": "（　） muy famoso, pero su discurso carece de profundidad.", "hint": "他或許很有名，但演說缺乏深度。（讓步未來式）", "a": "Será", "g": "C2-G09"},
        {"q": "Se descubrió el fraude, tras lo （　） el gerente presentó su dimisión.", "hint": "詐欺案曝光，隨後經理便提出辭呈。", "a": "cual", "g": "C2-G10"},
    ],
}

C2_CONTRAST = [
    {"q": "Me （　） mucha pena que cerraran la librería del barrio.", "o": ["puso", "dio", "hizo", "tuvo"], "a": 1, "x": "DELE B1/B2/C2 經典考點：dar pena / lástima / rabia（絕不可誤用 poner pena）。"},
    {"q": "De （　） cotejado las fuentes, el rotativo habría evitado el bulo.", "o": ["han", "haber", "hubiera", "habiendo"], "a": 1, "x": "DELE C2 書面條件句：De + haber + 過去分詞 = Si hubiera + 過去分詞。"},
    {"q": "Por muy fidedignos que （　） los informes, debemos verificarlos.", "o": ["son", "sean", "serán", "fueron"], "a": 1, "x": "por muy + 形容詞 + que 表讓步時，標準高階西語搭配虛擬式 → sean。"},
    {"q": "El texto se apoya en datos （　） veracidad ha sido corroborada.", "o": ["cuyo", "cuya", "los cuales", "de que"], "a": 1, "x": "cuya 與後面的陰性單數名詞 veracidad 性數一致。"},
    {"q": "La editorial actuó （　） aras de preservar el rigor informativo.", "o": ["por", "con", "en", "para"], "a": 2, "x": "固定 C2 正式介詞組：en aras de（為了…的福祉／目標）。"},
    {"q": "Entraba a la papelería a mirar de （　） si quedaban ejemplares.", "o": ["soslayo", "tirón", "hito", "vuelo"], "a": 0, "x": "DELE C2 真題《Azares del oficio》：mirar de soslayo＝斜眼瞥看；mirar de hito en hito＝緊盯著看。"},
]

EXTRA_DELE_TASKS = [
    {
        "id": "A2-W1", "l": "A2", "part": "write", "src": "DELE A2・Examen 1",
        "type": "A2 個人郵件（搬家與新室友）",
        "title": "寫信告訴朋友你剛搬進合租公寓",
        "prompt": "【Edelsa DELE A2 Examen 1】你剛搬進一間新合租公寓。請寫一封 60–70 字的電子郵件給西語朋友：1) 說明你什麼時候搬家、住在哪一區；2) 描述公寓房間與設備；3) 介紹你的新室友；4) 邀請對方週末來玩。",
        "minWords": 55, "maxWords": 85, "mins": 20,
        "phrases": ["¡Hola!", "La semana pasada me mudé a", "El piso está amueblado y tiene", "Comparto piso con", "¿Quieres venir este sábado?"],
        "checklist": ["使用簡單過去式交代搬家時間（me mudé）", "正確使用 está amueblado / hay / tiene", "簡短描述室友性格", "字數落在 55–85 字"],
        "modelEs": "¡Hola, Carlos! ¿Qué tal estás? Te escribo para contarte que la semana pasada me mudé a un piso nuevo cerca del metro. El apartamento está amueblado, es muy luminoso y tiene tres dormitorios, salón y una terraza grande. Comparto piso con dos chicas muy simpáticas y ordenadas. El sábado vamos a hacer una pequeña cena en casa, ¿te apetece venir? Un abrazo fuerte, Lucía.",
        "modelZh": "嗨，卡洛斯！近來好嗎？寫信想告訴你我上週搬進地鐵附近的新公寓。這間房子附家具、採光很好，有三房一廳和大露台。我和兩位親切又愛整潔的女生合租。週六家裡要辦小型晚餐，想來玩嗎？抱抱，露西亞。"
    },
    {
        "id": "A2-S1", "l": "A2", "part": "speak", "src": "DELE A2・Examen 2",
        "type": "A2 口說獨白（購物與餐廳經驗）",
        "title": "介紹你最常去的商店與一次難忘的聚餐",
        "prompt": "【Edelsa DELE A2 Examen 2 Prueba 4】請在 2 分鐘內說說：1) 你平常都在哪裡買衣服和食物；2) 你偏好付現還是刷卡；3) 描述最近一次和家人或朋友去餐廳吃飯的經驗。",
        "prepMin": 2, "talkMin": 2,
        "phrases": ["Normalmente suelo comprar en", "Prefiero pagar con tarjeta porque", "El fin de semana pasado fui a", "De postre pedimos", "Lo pasamos genial."],
        "checklist": ["自然切換現在習慣（suelo）與過去經驗（fui / comimos）", "運用購物與餐廳詞彙（probador / talla / menú / cuenta）", "清楚表達喜好與評價", "語調輕鬆自然"],
        "modelEs": "Normalmente suelo comprar la comida en el mercado de mi barrio porque la fruta y las verduras son más frescas, pero para la ropa prefiero las tiendas del centro comercial donde puedo usar los probadores con tranquilidad. Casi siempre pago con tarjeta porque es más rápido y cómodo. El sábado pasado fui a cenar con mis amigos a un restaurante italiano cerca de la plaza. Pedimos ensalada, pasta fresca y tarta de chocolate de postre. El camarero fue muy amable, la comida estaba riquísima y lo pasamos genial.",
        "modelZh": "我通常在社區市場買菜，因為蔬果比較新鮮；買衣服則偏好商場，能悠閒試穿。我幾乎都刷卡因為快又方便。上週六我和朋友去廣場旁的義式餐廳吃晚餐，點了沙拉、新鮮義大利麵和巧克力塔，服務親切餐點又美味，我們玩得很開心。"
    },
    {
        "id": "B1-W1", "l": "B1", "part": "write", "src": "DELE B1・Examen 1",
        "type": "B1 經驗分享信（人際與文化）",
        "title": "向好友分享剛結交的新朋友與生活近況",
        "prompt": "【Edelsa DELE B1 Examen 1】你在新城市參加語言交換認識了一群好朋友。請寫一封 100–120 字的信給老朋友：1) 描述你們怎麼認識；2) 介紹其中一位最投緣的朋友的外貌與個性；3) 分享上週末一起做的活動；4) 約對方下個月來訪。",
        "minWords": 95, "maxWords": 130, "mins": 25,
        "phrases": ["Querido amigo:", "Al principio estaba un poco nervioso, pero", "Me cayó genial desde el primer momento", "Nos llevamos fenomenal", "Espero que puedas venir pronto"],
        "checklist": ["準確對比 indefinido（事件）與 imperfecto（背景描述）", "使用 B1 人際詞彙（caer bien / llevarse bien / pandilla）", "至少使用 1 句現在虛擬式表達期望（Espero que puedas...）", "字數落在 95–130 字"],
        "modelEs": "Querido Marcos: ¿Cómo va todo por allí? Hace tiempo que no te escribo porque estas semanas he estado muy ocupado adaptándome a mi nueva ciudad. Al principio estaba un poco nervioso, pero me apunté a un intercambio de idiomas y conocí a una pandilla estupenda. En especial me cayó genial Sergio, un chico alto, detallista y muy sociable con el que me llevo de maravilla. El domingo pasado hicimos una excursión a la montaña y comimos en un pueblo precioso. Me da un poco de pena que vivamos tan lejos ahora, así que espero que puedas venir a visitarme el próximo mes. ¡Un abrazo grande! David.",
        "modelZh": "親愛的馬可斯：那邊一切都好嗎？好陣子沒寫信，這幾週我忙著適應新城市。起初有點緊張，但參加語言交換認識了一群超棒的朋友，尤其和細心又外向的塞爾吉奧特別投緣。上週日我們一起去爬山並在美麗小鎮吃飯。很可惜現在住這麼遠，希望你下個月能來找我玩！大抱抱，大衛。"
    },
    {
        "id": "B1-S1", "l": "B1", "part": "speak", "src": "DELE B1・Examen 6",
        "type": "B1 口說獨白（旅遊與環保習慣）",
        "title": "分享一次難忘的旅行與日常環保做法",
        "prompt": "【Edelsa DELE B1 Examen 6】請進行 2–3 分鐘口說：1) 介紹一次令你難忘的旅行（交通方式、住宿、景點）；2) 當時有沒有遇到小插曲；3) 談談你平常如何保護環境與落實資源回收。",
        "prepMin": 2, "talkMin": 3,
        "phrases": ["Uno de los viajes que mejor recuerdo fue", "Viajamos en tren y nos alojamos en", "Aunque al principio hubo un problema,", "En mi vida diaria intento reciclar", "Creo que entre todos podemos"],
        "checklist": ["流暢運用過去三時態敘述旅遊故事", "運用交通與環保 B1 詞彙（andén / tarjeta de embarque / energía solar / reciclar）", "結尾提出具體個人觀點", "語速自然清晰"],
        "modelEs": "Uno de los viajes que mejor recuerdo fue una escapada de cinco días al sur de España el otoño pasado. Fuimos en tren de alta velocidad porque es muy cómodo y contamina mucho menos que el avión, y nos alojamos en una pequeña casa rural rodeada de montañas. Aunque el primer día casi perdemos el tren por un atasco camino a la estación, después todo fue sobre ruedas y disfrutamos de paisajes inolvidables. A raíz de ese viaje me interesé aún más por el medio ambiente. En mi vida diaria separo siempre los residuos en el contenedor de reciclaje, evito los plásticos de un solo uso y voy al trabajo en transporte público. Creo que pequeños gestos cotidianos ayudan mucho a conservar la naturaleza.",
        "modelZh": "我最難忘的旅行之一是去年秋天去西班牙南部的五日遊。我們搭高鐵，舒適又比飛機低碳，並住在群山環繞的鄉村旅宿。雖然第一天路上塞車差點錯過火車，之後一切都非常順利。那趟旅程後我更關注環保，平日落實垃圾分類、減少一次性塑膠並搭大眾運輸，深信日常小舉動能保護自然。"
    },
    {
        "id": "C2-W1", "l": "C2", "part": "write", "src": "DELE C2・Examen 1",
        "type": "C2 整合式深度評論（Prueba 2 Tarea 1）",
        "title": "數位時代的新聞真實性、演算法與媒體素養",
        "prompt": "【Edelsa DELE C2 Examen 1】結合媒體變革與假訊息氾濫現象，撰寫一篇 250–300 字深度評論文章：1) 剖析社群平台如何衝擊傳統媒體的查證與公信力；2) 評估數位落差與資訊過載對公民判斷力的影響；3) 提出兼具新聞自由與問責機制的長遠對策。",
        "minWords": 220, "maxWords": 320, "mins": 45,
        "phrases": ["A todas luces,", "No cabe albergar duda alguna de que", "En aras de la veracidad,", "Por muy veloz que sea la difusión,", "A tenor de lo expuesto,"],
        "checklist": ["展現 C2 母語級語體掌控與精準學術詞彙（veracidad / fidedigno / hacerse eco / leer entre líneas）", "至少運用 2 項 C2 語法結構（de + inf. / por muy... que + 虛擬式 / en aras de）", "論證結構嚴密、觀點深刻具批判性", "字數達 220–320 字"],
        "modelEs": "Rigor informativo frente al vértigo digital. A todas luces, la irrupción de las redes sociales ha transformado de raíz el ecosistema mediático contemporáneo. Si bien la inmediatez ha democratizado el acceso a la información, también ha propiciado la proliferación de bulos que corren como la pólvora antes de que nadie pueda cotejar su veracidad. A menudo, incluso cabeceras tradicionales se hacen eco de rumores infundados por temor a perder audiencia, sacrificando el análisis pormenorizado en aras del clic fácil. Por muy veloz que resulte la circulación de noticias, un periodismo que renuncia a fuentes fidedignas acaba tirando piedras sobre su propio tejado, pues erosiona su activo más valioso: la confianza pública. Asimismo, la brecha digital y los algoritmos de recomendación agravan el problema, encerrando a los ciudadanos en cámaras de eco que alimentan prejuicios muy enraizados y fomentan la apatía cívica. De haber impulsado antes una educación mediática sólida en las aulas, hoy contaríamos con lectores mucho más preparados para leer entre líneas y detectar contenidos tendenciosos. A tenor de lo expuesto, la solución no pasa por restringir la libertad de prensa, sino por fortalecer la independencia editorial, financiar el periodismo de investigación y fomentar el espíritu crítico desde edades tempranas. En definitiva, sin información veraz no hay democracia saludable posible.",
        "modelZh": "數位狂潮下的新聞嚴謹度。顯然社群媒體已徹底重塑當代媒體生態：即時性雖普及資訊，卻也讓未經查證的謠言肆虐，連傳統媒體有時也為流量而犧牲嚴謹查證，無異於自毀公信力。加以數位落差與演算法同溫層效應，更助長偏見與公民冷漠。若能及早落實校園媒體素養教育，讀者便更能讀出弦外之音、辨識偏頗報導。綜上所述，解方不在限制新聞自由，而在強化編輯獨立、支持調查報導與培養思辨力。"
    },
    {
        "id": "C2-S1", "l": "C2", "part": "speak", "src": "DELE C2・Examen 4 & 5",
        "type": "C2 高階口說論述（Prueba 3 學術演說）",
        "title": "科技研發倫理、經濟成長與生態極限的平衡",
        "prompt": "【Edelsa DELE C2 Examen 4 & 5】請進行 4–5 分鐘母語級水準口說闡述：1) 比較「無限成長論」與「永續轉型」兩種發展典範；2) 探討科學突破如何同時帶來機遇與倫理風險；3) 提出公部門、企業與公民三方如何「arrimar el hombro」共築長期福祉。",
        "prepMin": 3, "talkMin": 5,
        "phrases": ["Sin atisbo de duda,", "De ahí que resulte imperativo", "Mal que les pese a ciertos sectores,", "Aun a riesgo de parecer utópico,", "En resumidas cuentas,"],
        "checklist": ["展現 C2 流利度、自然停頓與修辭張力", "精準交錯使用學術詞彙與道地成語（corroborar / contrarrestar / arrimar el hombro / escurrir el bulto）", "展現多重視角思辨並預先回應可能反駁", "收尾有力深刻"],
        "modelEs": "Sin atisbo de duda, uno de los mayores dilemas del siglo veintiuno reside en conciliar el progreso científico y el bienestar económico con los límites ecológicos del planeta. Durante décadas prevaleció un modelo basado en el crecimiento ilimitado; ahora bien, la evidencia científica corrobora de manera contundente que despilfarrar recursos finitos tiene consecuencias nefastas para la biodiversidad y la estabilidad climática. La ciencia y la tecnología desempeñan un papel ambivalente: por un lado, ofrecen herramientas extraordinarias para contrarrestar los efectos del calentamiento global y erradicar enfermedades; por otro, suscitan legítimas dudas éticas cuando avanzan sin supervisión ni equidad. Mal que les pese a quienes defienden beneficios cortoplacistas, posponer la transición ecológica equivale a dejar cabos sueltos que pagarán las generaciones futuras. Aun a riesgo de sonar idealista, estoy convencido de que innovación y sostenibilidad no son fuerzas opuestas, sino complementarias. Para lograrlo, ni los gobiernos ni las empresas pueden escurrir el bulto: urge fijar marcos legales claros, incentivar las energías renovables y promover un consumo responsable. En resumidas cuentas, solo si instituciones, sector privado y ciudadanía arrimamos el hombro podremos garantizar una prosperidad verdaderamente duradera.",
        "modelZh": "毫無疑問，二十一世紀最大兩難之一在於如何兼顧科技經濟進步與地球生態極限。科學證據已確鑿印證，揮霍有限資源將對生物多樣性與氣候造成災難性衝擊。科技具雙面性，既能減緩暖化與消弭疾病，若缺乏倫理監管亦引發疑慮。不論短期逐利者是否樂見，拖延綠色轉型無異於將代價轉嫁後代。我深信創新與永續相輔相成，唯有政府、企業與公民齊心協力不推諉，方能締造真正長久的繁榮。"
    },
]

NEW_BOOKS_CATALOG = [
    {
        "id": "dele-a2",
        "level": "A2",
        "title": "Preparación al DELE Nivel A2",
        "author": "Mónica García-Viñó Sánchez（Edelsa）",
        "pages": 166,
        "summary": "CEFR A2 初級標準備考教材，完整涵蓋 6 大實用生活主題（人物住宅、購物外食、健康衛生、學習文化、職場、休閒旅遊），收錄每單元高頻詞彙卡、四科模擬試題與考場作答指引。",
        "vocabLink": "vocab.html#a2",
        "grammarLink": "grammar.html#a2",
        "deleLink": "dele.html#a2",
        "examLink": "exam.html#a2",
        "units": [
            {
                "id": "a2-u1", "no": "Examen 1", "title": "Las personas y la vivienda", "zh": "人物特徵、合租公寓與居家設備",
                "grammar": ["房屋狀態用 estar + 過去分詞（está amueblado / en buen estado）", "合租與鄰里表達：compartir piso、dejar un recado、el propietario"],
                "regional": "公寓樓層在西班牙常同時使用 piso 與 planta（segunda planta = segundo piso）。",
                "samples": [
                    {"es": "Busco un piso amueblado cerca de la universidad para compartir con otros dos estudiantes.", "zh": "我在找大學附近附家具的公寓，想和另外兩位學生合租。"},
                    {"es": "Si no estoy en casa cuando llegue el paquete, por favor déjale un recado al portero.", "zh": "如果包裹送來時我不在家，請留個口信給大樓管理員。"}
                ]
            },
            {
                "id": "a2-u2", "no": "Examen 2", "title": "Comprar, ir de compras y comer fuera", "zh": "商店購物、包裝量詞、付款與外食",
                "grammar": ["衣物合身與否用 quedar bien/mal（Esta camisa me queda grande）", "商店包裝與量詞：una lata de atún、una docena de huevos、medio kilo"],
                "regional": "夾克在西班牙稱 cazadora，在拉美常稱 campera（阿）或 chamarra（墨）。",
                "samples": [
                    {"es": "Perdone, ¿dónde están los probadores? Quiero probarme esta cazadora en una talla más pequeña.", "zh": "不好意思，請問試衣間在哪裡？我想試穿小一號的這件夾克。"},
                    {"es": "Póngame una docena de huevos y dos latas de atún; voy a pagar con tarjeta.", "zh": "請給我一打雞蛋和兩罐鮪魚罐頭，我要刷卡付款。"}
                ]
            },
            {
                "id": "a2-u3", "no": "Examen 3", "title": "La salud, la higiene y la alimentación", "zh": "看病症狀、個人衛生與日常食材",
                "grammar": ["身體疼痛句型 doler（Me duele la garganta / Me duelen las muelas）", "每日衛生反身動詞：ducharse、afeitarse、peinarse、lavarse los dientes"],
                "regional": "牙膏稱 pasta de dientes，看急診稱 ir a urgencias。",
                "samples": [
                    {"es": "Desde ayer me duele mucho la garganta y estoy un poco mareado.", "zh": "從昨天開始我喉嚨很痛，而且覺得有點頭暈。"},
                    {"es": "El médico del centro de salud me recetó un jarabe para la tos y reposo en casa.", "zh": "診所醫師開了一瓶止咳糖漿給我，並叮囑在家休養。"}
                ]
            },
            {
                "id": "a2-u4", "no": "Examen 4", "title": "Los estudios y la cultura", "zh": "語言學校報名、學科與藝文活動",
                "grammar": ["持續時間表達：llevar + 時間 + gerundio（Llevo dos años estudiando español）", "陰性名詞 el aula（單數用 el，複數用 las aulas）"],
                "regional": "作文稱 la redacción，註冊報名稱 matricularse。",
                "samples": [
                    {"es": "Llevo dos años estudiando español y siempre repaso el vocabulario antes de cada clase.", "zh": "我學西班牙文已經兩年了，每堂課前都會複習單字。"},
                    {"es": "El sábado visitamos una exposición de cuadros modernos y luego fuimos a un concierto de flamenco.", "zh": "週六我們參觀了一場現代畫展，之後去聽佛朗明哥音樂會。"}
                ]
            },
            {
                "id": "a2-u5", "no": "Examen 5", "title": "El trabajo", "zh": "求職面試、辦公事務與職場條件",
                "grammar": ["求職條件高頻表達：incorporación inmediata、trabajo en equipo、tener don de gentes", "商務日常動詞：preparar una factura、enviar el currículum、dirigir un negocio"],
                "regional": "個人辦公室或事務所常用 el despacho；代理代辦事務所稱 la gestoría。",
                "samples": [
                    {"es": "Buscamos un candidato con experiencia en atención al cliente, don de gentes e incorporación inmediata.", "zh": "誠徵具客服經驗、親切有親和力且可立即到職的候選人。"},
                    {"es": "Antes de aprobar el proyecto, el director revisó el presupuesto en su despacho.", "zh": "核准專案前，主管在辦公室裡審閱了預算表。"}
                ]
            },
            {
                "id": "a2-u6", "no": "Examen 6", "title": "El ocio, los viajes y las comunicaciones", "zh": "興趣休閒、旅遊規劃與網路通訊",
                "grammar": ["平日習慣句型：soler + 原形動詞（Suelo navegar por internet por la tarde）", "旅遊實用搭配：hacer las maletas、contratar un seguro de viaje、calle peatonal"],
                "regional": "電子郵件符號 @ 念作 arroba，底線／連字號稱 guion。",
                "samples": [
                    {"es": "Antes de hacer las maletas siempre contrato un seguro de viaje y confirmo la reserva del hotel.", "zh": "收拾行李前，我一定會先投保旅遊險並確認飯店預訂。"},
                    {"es": "Los fines de semana suelo pasear por el centro histórico o jugar al ajedrez con mis amigos.", "zh": "週末我通常會去歷史城區散步，或和朋友下西洋棋。"}
                ]
            }
        ]
    },
    {
        "id": "dele-b1",
        "level": "B1",
        "title": "Preparación al DELE Nivel B1",
        "author": "Mónica García-Viñó Sánchez（Edelsa）",
        "pages": 181,
        "summary": "CEFR B1 中級核心備考教材，收錄 8 大完整主題單元、專屬語用文法測驗（Prueba 4: Conciencia comunicativa）、地道西班牙慣用語與完整四科考題。",
        "vocabLink": "vocab.html#b1",
        "grammarLink": "grammar.html#b1",
        "deleLink": "dele.html#b1",
        "examLink": "exam.html#b1",
        "units": [
            {
                "id": "b1-u1", "no": "Examen 1", "title": "Las relaciones personales y el carácter", "zh": "親友關係、人際相處與性格對比",
                "grammar": ["Conciencia comunicativa 必考：caer bien/mal（印象）vs. llevarse bien/mal（相處）、dar pena（非 poner）、presentar（非 conocer）", "es normal que + 虛擬式 vs. es evidente que + 直陳式"],
                "regional": "經典慣用語：ser uña y carne（形影不離）、llevarse como el perro y el gato（水火不容）。",
                "samples": [
                    {"es": "Es normal que la familia esté cambiando, pero es evidente que sigue siendo un pilar esencial.", "zh": "家庭型態正在改變很正常，但顯然它依然是重要支柱。"},
                    {"es": "Desde el colegio somos uña y carne y me da mucha pena que ahora viva tan lejos.", "zh": "我們從求學時就形影不離，現在她住這麼遠讓我很捨不得。"}
                ]
            },
            {
                "id": "b1-u2", "no": "Examen 2", "title": "La vivienda", "zh": "租屋社區、家電格局與居住體驗",
                "grammar": ["房屋空間與衛浴：portal、ático、chalé adosado、vitrocerámica、mesilla de noche", "經典慣用語：tirar la casa por la ventana（一擲千金）、vivir en el quinto pino（住超偏遠）"],
                "regional": "西班牙公寓一樓地面層稱 el bajo，地下室稱 el sótano。",
                "samples": [
                    {"es": "El piso está muy bien comunicado, aunque al principio pensaba que quedaba en el quinto pino.", "zh": "這間公寓交通其實非常便利，雖然我起初以為它位在超偏遠的地方。"},
                    {"es": "Para celebrar que terminaron la reforma del salón, tiraron la casa por la ventana.", "zh": "為了慶祝客廳裝潢完工，他們盛大設宴慶祝。"}
                ]
            },
            {
                "id": "b1-u3", "no": "Examen 3", "title": "El mundo laboral y los estudios", "zh": "職涯分類、工時制度與升學進修",
                "grammar": ["職場關鍵區分：autónomo（自僱）、funcionario（公務員）、jornada intensiva / partida", "經典慣用語：estar pez（一竅不通）、tener enchufe（有關係走後門）"],
                "regional": "西班牙大學入學考試傳統稱 Selectividad（現行 EBAU）。",
                "samples": [
                    {"es": "En contabilidad estaba completamente pez, pero tras hacer un curso intensivo aprobé sin problemas.", "zh": "我原本對會計一竅不通，但上了密集班後順利及格。"},
                    {"es": "Consiguió el puesto por su experiencia y sin tener ningún enchufe en la empresa.", "zh": "他是憑實力與經驗拿到職位的，在公司裡完全沒走後門。"}
                ]
            },
            {
                "id": "b1-u4", "no": "Examen 4", "title": "Los bancos y las compras", "zh": "銀行帳務、衣物材質與折扣消費",
                "grammar": ["銀行高頻動詞：abrir una cuenta、ingresar dinero、sacar dinero、hacer una transferencia", "經典慣用語：estar por las nubes（貴翻天）、estar sin blanca（身無分文）"],
                "regional": "牛仔褲在西班牙稱 los vaqueros，在拉美常稱 los jeans。",
                "samples": [
                    {"es": "A final de mes casi siempre estoy sin blanca, así que espero a las rebajas para comprar ropa.", "zh": "到了月底我幾乎總是口袋空空，所以我都等折扣季再買衣服。"},
                    {"es": "Prefiero hacer una transferencia bancaria antes que llevar tanto dinero en metálico.", "zh": "與其帶那麼多現金在身上，我更喜歡用銀行轉帳。"}
                ]
            },
            {
                "id": "b1-u5", "no": "Examen 5", "title": "El cuerpo y la salud", "zh": "專科醫療、健康習慣與替代療法",
                "grammar": ["健康動詞與狀態：estar agotado / resfriado、ponerse enfermo、romperse un hueso", "經典慣用語：estar como un roble（身強體壯如橡樹）、tener salud de hierro"],
                "regional": "創可貼在西班牙稱 la tirita，在拉美常稱 la curita。",
                "samples": [
                    {"es": "Tuve que buscar una farmacia de guardia porque me puse enfermo durante el fin de semana.", "zh": "因為週末突然生病，我只好去找輪值藥局。"},
                    {"es": "A pesar de su edad, camina todos los días por el parque y está como un roble.", "zh": "雖然上了年紀，他每天在公園健走，身體硬朗得像橡樹一樣。"}
                ]
            },
            {
                "id": "b1-u6", "no": "Examen 6", "title": "Los viajes, la naturaleza y el medio ambiente", "zh": "鐵路航空、連假出遊與再生能源",
                "grammar": ["機場車站動詞：facturar、despegar、aterrizar；名詞 andén、puerta de embarque", "經典慣用語：ir sobre ruedas（非常順利）、todos los caminos llevan a Roma"],
                "regional": "西班牙連假（週四或週二放假連週末）稱為 hacer puente。",
                "samples": [
                    {"es": "El vuelo despegó puntual desde la puerta cinco y toda la excursión fue sobre ruedas.", "zh": "班機從五號登機門準時起飛，整趟出遊一切順利。"},
                    {"es": "Cada vez más regiones apuestan por la energía eólica y solar para proteger los parques naturales.", "zh": "越來越多地區投入風能與太陽能，以守護國家自然公園。"}
                ]
            },
            {
                "id": "b1-u7", "no": "Examen 7", "title": "La ciudad, los transportes y los medios", "zh": "都市設施、通勤問題與傳播媒體",
                "grammar": ["城市與通勤詞彙：casco antiguo、paso de peatones、trasbordo、atasco、inseguridad ciudadana", "經典慣用語：subirse al tren（搭上機會／趨勢）、estar en el quinto pino"],
                "regional": "西班牙語新聞常用 telebasura 指低俗灑狗血的電視節目。",
                "samples": [
                    {"es": "Para evitar los atascos de la hora punta prefiero hacer trasbordo en metro y caminar por el casco antiguo.", "zh": "為了避開尖峰塞車，我寧願搭地鐵轉乘再步行穿越老城區。"},
                    {"es": "Si surge una oportunidad laboral así, hay que subirse al tren sin dudarlo.", "zh": "如果出現這樣的職涯機會，就該毫不猶豫抓緊上車。"}
                ]
            },
            {
                "id": "b1-u8", "no": "Examen 8", "title": "El tiempo libre, la cultura y los deportes", "zh": "戲院藝文、原音放映與體壇競技",
                "grammar": ["觀影與排隊表達：mirar la cartelera、sacar las entradas、hacer cola、V.O.S.", "經典慣用語：pasarlo bomba（玩瘋了）、aburrirse como una ostra（無聊透頂）"],
                "regional": "西班牙戲院固定有「觀眾優惠日」（el día del espectador），多在週三。",
                "samples": [
                    {"es": "Hicimos cola para ver la película en versión original subtitulada y lo pasamos bomba.", "zh": "我們排隊看了原音字幕版電影，度過超開心的一晚。"},
                    {"es": "Me encanta el deporte, pero si el partido acaba sin goles me aburro como una ostra.", "zh": "我很愛看運動，但如果球賽踢成零比零我真的會無聊透頂。"}
                ]
            }
        ]
    },
    {
        "id": "dele-c2",
        "level": "C2",
        "title": "Preparación al DELE Nivel C2",
        "author": "Pilar Alzugaray, Paz Bartolomé（Edelsa）",
        "pages": 160,
        "summary": "CEFR C2 最高級「精通 Maestría」官方備考教材，涵蓋 6 大深度宏觀主題（媒體、歷史藝術、倫理心理、科研、經濟、自然環境）、三合一整合考試結構、極致精準詞彙與母語級成語。",
        "vocabLink": "vocab.html#c2",
        "grammarLink": "grammar.html#c2",
        "deleLink": "dele.html#c2",
        "examLink": "exam.html#c2",
        "units": [
            {
                "id": "c2-u1", "no": "Examen 1", "title": "Medios de comunicación", "zh": "新聞公信力、廣電廣告與網路輿論",
                "grammar": ["C2 評鑑結構：en aras de / a tenor de / sin atisbo de duda", "媒體高階慣用語：desmentir una noticia、hacerse eco de、hacer oídos sordos、leer entre líneas、a los cuatro vientos"],
                "regional": "C2 聽力明確涵蓋西班牙、阿根廷、墨西哥等多國母語者自然語速訪談。",
                "samples": [
                    {"es": "En aras de la veracidad, la redacción decidió cotejar el comunicado oficial antes de hacerse eco del rumor.", "zh": "為了求真，編輯部決定先核實官方聲明，再決定是否轉載這則傳聞。"},
                    {"es": "Un lector crítico debe aprender a leer entre líneas y desconfiar de titulares tendenciosos.", "zh": "具批判力的讀者必須學會讀出弦外之音，並對帶有偏見的標題保持警覺。"}
                ]
            },
            {
                "id": "c2-u2", "no": "Examen 2", "title": "Historia y artes", "zh": "建築都市、音樂藝評與歷史考古",
                "grammar": ["讓步未來式（Tendrá mucha erudición, pero...）與文學精準詞彙（anaquel / soslayo / transeúnte）", "高階成語：anunciar a bombo y platillo、dar la campanada、tirar piedras sobre su propio tejado、quedarse de piedra"],
                "regional": "包含西班牙佛朗明哥專有詞彙：bailaor、cantaor、tablao、palo、zarzuela。",
                "samples": [
                    {"es": "La joven directora dio la campanada en el certamen tras un estreno anunciado a bombo y platillo.", "zh": "這位年輕女導演在盛大宣傳的首映後，於競賽中一鳴驚人奪下大獎。"},
                    {"es": "Recortar el presupuesto de patrimonio histórico sería tirar piedras sobre nuestro propio tejado.", "zh": "削減歷史遺產預算無異於搬石頭砸自己的腳。"}
                ]
            },
            {
                "id": "c2-u3", "no": "Examen 3", "title": "Sentimientos, creencias y valores", "zh": "倫理道德、心理剖析與傳統信念",
                "grammar": ["重複動詞虛擬式（Digan lo que digan / Pase lo que pase）與 aun a riesgo de / mal que le pese", "心理倫理詞彙：ecuanimidad、empatía、apatía、prejuicio enraizado、carecer de escrúpulos、aguar la fiesta"],
                "regional": "西班牙傳統節慶術語：pregón（開幕致辭）、romería（朝聖聚會）、verbena（仲夏夜派對）。",
                "samples": [
                    {"es": "Digan lo que digan las encuestas, defendió la medida con ecuanimidad y principios férreos.", "zh": "無論民調怎麼說，她都以公正平允與堅定原則捍衛這項措施。"},
                    {"es": "No quiero aguar la fiesta, pero debemos abordar este debate sosegado sin caer en prejuicios enraizados.", "zh": "我不想掃興，但我們應以平和理性展開辯論，避免落入根深蒂固的偏見。"}
                ]
            },
            {
                "id": "c2-u4", "no": "Examen 4", "title": "Ciencia y tecnología", "zh": "科學研究方法、醫學實證與天文物理",
                "grammar": ["精煉條件句 De haber + 分詞 與讓步 Por muy + 形容詞 + que + 虛擬式", "學術實證搭配：corroborar、cotejar、rebatir una hipótesis、suscitar dudas、a ciencia cierta、dejar cabos sueltos、irse por la tangente"],
                "regional": "醫學術語注意區分 inocuo（無害）vs. nocivo（有害），以及 UCI（加護病房）。",
                "samples": [
                    {"es": "De haber cotejado las muestras antes, habrían corroborado la hipótesis sin atisbo de duda.", "zh": "如果當時更早比對樣本，他們早就毫無疑問地證實這項假說了。"},
                    {"es": "Por muy pormenorizado que sea el ensayo, el portavoz no debería irse por la tangente ante preguntas clave.", "zh": "無論試驗再怎麼詳盡，發言人面對關鍵提問時都不該顧左右而言他。"}
                ]
            },
            {
                "id": "c2-u5", "no": "Examen 5", "title": "Economía y desarrollo", "zh": "總體經濟、勞動權益與金融治理",
                "grammar": ["關係詞 tras lo cual / en virtud de lo cual 與反諷感嘆 ¡Ni que + 過去虛擬式!", "財經職場成語：arrimar el hombro、escurrir el bulto、apretarse el cinturón、época de vacas flacas、despilfarrar"],
                "regional": "西班牙稅制專詞：Agencia Tributaria（稅務局）、IRPF（個人所得稅）、Pyme（中小企業）。",
                "samples": [
                    {"es": "En épocas de vacas flacas todos debemos arrimar el hombro en lugar de escurrir el bulto.", "zh": "在景氣蕭條的困難時期，大家都應齊心協力而不是推卸責任。"},
                    {"es": "La auditoría detectó malversación de fondos, tras lo cual la junta decidió rescindir el contrato.", "zh": "審計查出挪用公款情事，董事會隨即決定解除合約。"}
                ]
            },
            {
                "id": "c2-u6", "no": "Examen 6 y pautas", "title": "El hombre y su entorno", "zh": "地理景觀、極端氣候與生態災害（附 C2 詳解指南）",
                "grammar": ["文學時間句 Apenas / No bien ... 與比例句 Cuanto más ... (tanto) más ...", "氣候與飲食成語：llover a cántaros、amainar el temporal、hacerse la boca agua、matar el gusanillo"],
                "regional": "西班牙地理農牧詞：dehesa（橡樹牧場）、jamón ibérico de bellota（橡果伊比利火腿）、denominación de origen（原產地認證）。",
                "samples": [
                    {"es": "Apenas amainó el vendaval, los técnicos comprobaron cuántas hectáreas había anegado el temporal.", "zh": "狂風剛一平息，技術人員便立刻勘查暴風雨淹沒了多少公頃土地。"},
                    {"es": "Cuanto más protegemos la biodiversidad, mejor resisten los ecosistemas ante los fenómenos extremos.", "zh": "我們越致力保護生物多樣性，生態系就越能抵禦極端氣候衝擊。"}
                ]
            }
        ]
    }
]
