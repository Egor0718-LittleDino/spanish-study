# 既有 B1/B2 單字的例句："單字|西文例句|中文翻譯|補充說明（可省略）"
EX = {}
def ex(s):
  for x in s.strip().split("\n"):
    x = x.strip()
    if not x: continue
    p = x.split("|")
    EX[p[0]] = (p[1], p[2], p[3] if len(p) > 3 else "")

ex("""
el carácter|Mi hermana tiene muy buen carácter.|我姊姊脾氣很好。|複數是 los caracteres（重音位置改變）。
amable|El recepcionista fue muy amable con nosotros.|櫃台人員對我們很親切。
egoísta|No seas egoísta y comparte el pastel.|別自私，蛋糕分大家吃。|陰陽性同形：un chico egoísta / una chica egoísta。
tímido|De niño era muy tímido en clase.|我小時候在課堂上很害羞。
sincero|Te voy a ser sincero: no me gusta.|跟你說實話：我不喜歡。
orgulloso|Estoy muy orgulloso de mi hija.|我非常以女兒為傲。|estar orgulloso de ＝以…為傲；ser orgulloso ＝個性驕傲。
la confianza|Tengo plena confianza en mi médico.|我完全信任我的醫生。
el estado civil|Escriba su estado civil en el formulario.|請在表格上填寫您的婚姻狀況。
soltero|Mi primo sigue soltero a los cuarenta.|我表哥四十歲還單身。
casado|Mis abuelos llevan cincuenta años casados.|我爺爺奶奶結婚五十年了。|用 estar casado（狀態）；casarse con ＝和…結婚。
divorciado|Sus padres están divorciados desde hace años.|他父母離婚好幾年了。
la pareja|Vino a la fiesta con su pareja.|他帶伴侶來參加派對。|指另一半時不分男女都用 la pareja。
el apellido|En España se usan dos apellidos.|在西班牙人有兩個姓。
nacer|Nací en Taichung en 1996.|我 1996 年在台中出生。|nacer 在第一人稱現在式是 nazco。
crecer|Crecí en un pueblo pequeño.|我在一個小鎮長大。
la infancia|Tuve una infancia muy feliz.|我有個很快樂的童年。
llevarse bien con|Me llevo muy bien con mis compañeros.|我和同事處得很好。|反義：llevarse mal con。
parecerse a|Te pareces mucho a tu madre.|你長得很像你媽媽。|反身動詞：me parezco, te pareces…
los parientes|En Navidad vienen todos los parientes.|聖誕節所有親戚都會來。|parientes ＝親戚；padres 才是父母。
el suegro|Mi suegro cocina una paella buenísima.|我岳父煮的海鮮飯超好吃。
el cuñado|Mi cuñado trabaja en un banco.|我姊夫在銀行上班。
el sobrino|Mi sobrino cumple cinco años hoy.|我姪子今天滿五歲。
el nieto|La abuela juega con sus nietos.|奶奶和孫子們玩。
la boda|La boda será en junio.|婚禮會在六月舉行。
el compromiso|Tengo un compromiso esta noche.|我今晚有約。|也可指「承諾」或「訂婚」。
la amistad|Nuestra amistad empezó en la universidad.|我們的友誼從大學開始。
el vecino|Mi vecino toca el piano por las noches.|我鄰居晚上會彈鋼琴。
discutir|Discutimos el plan durante horas.|我們討論計畫好幾個小時。|可指「爭吵」也可指「討論」，看上下文。
enfadarse|No te enfades conmigo, por favor.|拜託別生我的氣。|拉美常用 enojarse。
pedir perdón|Le pedí perdón por llegar tarde.|我為遲到向他道歉。
echar de menos|Echo de menos a mi familia.|我想念我的家人。|拉美多說 extrañar。
la vivienda|El precio de la vivienda sigue subiendo.|房價持續上漲。
el piso|Vivimos en un piso del centro.|我們住在市中心的公寓。|西班牙說 piso，拉美多說 departamento／apartamento；piso 也指「樓層」。
el alquiler|El alquiler incluye el agua.|房租包含水費。
alquilar|Queremos alquilar un coche para el fin de semana.|我們想週末租一台車。
el inquilino|El inquilino paga el primer día del mes.|房客每月一號付錢。
el dueño|El dueño del bar es muy simpático.|酒吧老闆人很好。
el barrio|Es un barrio tranquilo y con muchos parques.|這是一個安靜、有很多公園的社區。
las afueras|Viven en las afueras de Madrid.|他們住在馬德里郊區。
la calefacción|Pon la calefacción, que hace frío.|開暖氣吧，好冷。
el ascensor|El ascensor no funciona hoy.|電梯今天壞了。
amueblado|Busco un piso amueblado cerca de la universidad.|我在找大學附近附家具的公寓。
la mudanza|La mudanza fue agotadora.|搬家累死人了。
mudarse|Nos mudamos a Valencia el mes pasado.|我們上個月搬到瓦倫西亞。|反身動詞：mudarse a ＋地點。
la factura|Todavía no he pagado la factura de la luz.|我還沒繳電費帳單。
compartir piso|Comparto piso con dos estudiantes.|我和兩個學生合租公寓。
la rutina|Mi rutina empieza a las siete.|我的日常從七點開始。
madrugar|Los lunes tengo que madrugar.|星期一我得早起。
acostarse|Normalmente me acuesto a las once.|我通常十一點睡。|o → ue 變化：me acuesto。
las tareas domésticas|Compartimos las tareas domésticas.|我們分攤家事。
fregar los platos|Hoy te toca fregar los platos.|今天輪到你洗碗。|fregar 是 e → ie 變化：friego。
barrer|Barre la cocina antes de cenar.|晚餐前把廚房掃一掃。
planchar|Odio planchar camisas.|我很討厭燙襯衫。
la lavadora|Pon la lavadora con la ropa blanca.|把白衣服放進洗衣機洗。
tender la ropa|Voy a tender la ropa en el balcón.|我要把衣服晾在陽台。
la basura|¿Puedes sacar la basura?|你可以把垃圾拿出去嗎？
reciclar|En casa reciclamos el plástico y el papel.|我們家會回收塑膠和紙。
ahorrar|Estoy ahorrando para un viaje.|我在存錢去旅行。|也可指「節省」：ahorrar agua。
el menú del día|El menú del día cuesta doce euros.|今日套餐十二歐元。|西班牙平日午餐常見：前菜＋主菜＋甜點或咖啡。
el primer plato|De primer plato, quiero una ensalada.|前菜我要沙拉。
el postre|¿Qué hay de postre?|甜點有什麼？
la receta|Esta receta es de mi abuela.|這食譜是我奶奶的。|也可指「處方箋」。
cocinar|Mi padre cocina los domingos.|我爸星期天下廚。
hervir|Hierve el agua y añade la pasta.|把水煮滾再加麵。|e → ie：hierve。
freír|Fríe las patatas en aceite de oliva.|用橄欖油炸馬鈴薯。|過去分詞常用 frito。
asado|Pedimos pollo asado.|我們點了烤雞。
picante|Esta salsa es demasiado picante.|這醬太辣了。
soso|La sopa está un poco sosa.|湯有點淡。
la propina|En España la propina no es obligatoria.|在西班牙小費不是必須的。
reservar una mesa|Quería reservar una mesa para cuatro.|我想訂四人桌。
la cuenta|La cuenta, por favor.|請給我帳單。
probar|¿Has probado el gazpacho?|你吃過西班牙冷湯嗎？|o → ue：pruebo。也有「試試看」的意思。
la dieta equilibrada|Una dieta equilibrada es clave para la salud.|均衡飲食是健康的關鍵。
el escaparate|Vi unos zapatos en el escaparate.|我在櫥窗看到一雙鞋。
las rebajas|Las rebajas empiezan en enero.|折扣季一月開始。
el descuento|Hay un veinte por ciento de descuento.|打八折（折扣 20%）。
la talla|¿Tiene esta camisa en una talla más grande?|這件襯衫有大一號的嗎？|鞋子尺寸用 el número。
probarse|¿Puedo probarme estos pantalones?|我可以試穿這條褲子嗎？|probar 是嚐；probarse 是試穿。
el probador|Los probadores están al fondo.|試衣間在最裡面。
devolver|Quiero devolver este abrigo.|我想退這件大衣。|o → ue：devuelvo。
el recibo|Guarde el recibo para cualquier cambio.|請保留收據以便換貨。
pagar en efectivo|¿Puedo pagar en efectivo?|我可以付現金嗎？
la tarjeta de crédito|Aceptamos tarjeta de crédito.|我們接受信用卡。
el plazo|Lo pagué a plazos.|我用分期付款買的。|a plazos ＝分期；也可指期限。
la oferta|Este móvil está de oferta.|這支手機在特價。
caro|Madrid es una ciudad cara.|馬德里是個物價高的城市。
barato|Comer aquí es bastante barato.|在這裡吃飯相當便宜。
la salud|Lo más importante es la salud.|最重要的是健康。
el síntoma|¿Qué síntomas tiene?|您有哪些症狀？
la fiebre|Tengo fiebre desde ayer.|我從昨天開始發燒。
la tos|Esta tos no me deja dormir.|這咳嗽害我睡不著。
el resfriado|He cogido un resfriado.|我感冒了。
doler|Me duele la cabeza.|我頭痛。|用法同 gustar：me duelen los pies。
marearse|Me mareo en los barcos.|我坐船會暈。
la herida|La herida ya está curada.|傷口已經好了。
la pastilla|Tómese una pastilla cada ocho horas.|每八小時吃一顆藥。
la receta médica|Este medicamento necesita receta médica.|這個藥需要處方箋。
el centro de salud|Fui al centro de salud por la mañana.|我早上去了衛生所。
pedir cita|Tengo que pedir cita con el dentista.|我得跟牙醫預約。
recuperarse|Espero que te recuperes pronto.|希望你早日康復。
estar embarazada|Mi hermana está embarazada de cinco meses.|我姊姊懷孕五個月了。|小心：embarazada 不是「尷尬」。
el ocio|El ocio es importante para desconectar.|休閒活動對放鬆很重要。
el tiempo libre|¿Qué haces en tu tiempo libre?|你空閒時間做什麼？
la afición|Su gran afición es la fotografía.|他最大的嗜好是攝影。
entrenar|Entreno tres veces por semana.|我一週練三次。
el gimnasio|Voy al gimnasio después del trabajo.|我下班後去健身房。
el partido|¿Viste el partido de anoche?|你有看昨晚的比賽嗎？|也可指「政黨」。
el equipo|Mi equipo favorito es el Real Madrid.|我最喜歡的隊是皇家馬德里。
ganar|Ganamos tres a uno.|我們以三比一獲勝。|也可指「賺（錢）」。
perder|Perdí las llaves otra vez.|我又把鑰匙弄丟了。|e → ie：pierdo。也可指「輸」或「錯過」。
el aficionado|Los aficionados llenaron el estadio.|球迷擠滿了球場。
hacer senderismo|Los domingos hacemos senderismo en la sierra.|週日我們去山區健行。
pasarlo bien|¡Que lo paséis bien!|祝你們玩得開心！
aburrirse|Me aburro en las reuniones largas.|冗長的會議讓我很無聊。|aburrirse ＝覺得無聊；ser aburrido ＝很無趣。
el viaje|¡Buen viaje!|一路順風！
el alojamiento|El precio incluye alojamiento y desayuno.|價格包含住宿和早餐。
el albergue|Dormimos en un albergue juvenil.|我們住青年旅館。
la estancia|Disfrute de su estancia.|祝您住宿愉快。
el equipaje|Solo llevo equipaje de mano.|我只帶手提行李。
facturar|Tengo que facturar la maleta.|我得托運行李箱。
la tarjeta de embarque|Enseñe su tarjeta de embarque, por favor.|請出示登機證。
el retraso|El vuelo sale con una hora de retraso.|班機延誤一小時起飛。
perder el tren|Corre, que vamos a perder el tren.|快跑，我們要趕不上火車了。
el billete de ida y vuelta|Un billete de ida y vuelta a Sevilla, por favor.|請給我一張到塞維亞的來回票。|拉美說 boleto。
el horario|¿Cuál es el horario del museo?|博物館的開放時間是？
el atasco|Había un atasco enorme en la autopista.|高速公路大塞車。
el destino|Nuestro próximo destino es Granada.|我們下一個目的地是格拉納達。|也可指「命運」。
la frontera|Cruzamos la frontera con Portugal.|我們越過了葡萄牙邊境。
el turismo|El turismo es clave para la economía española.|觀光業對西班牙經濟很重要。
""")

ex("""
el clima|Canarias tiene un clima suave todo el año.|加那利群島一年四季氣候溫和。
el pronóstico|Según el pronóstico, mañana lloverá.|根據天氣預報，明天會下雨。
la tormenta|Anoche hubo una tormenta muy fuerte.|昨晚有很強的暴風雨。
el trueno|Los truenos asustan a mi perro.|打雷會嚇到我的狗。
la niebla|Hay mucha niebla en la carretera.|公路上起了大霧。
nublado|Hoy está nublado.|今天陰天。
húmedo|El verano en Taiwán es muy húmedo.|台灣的夏天很潮濕。
la ola de calor|La ola de calor durará toda la semana.|熱浪會持續一整週。
el paisaje|El paisaje de Asturias es precioso.|阿斯圖里亞斯的風景很美。
la costa|Pasamos el verano en la costa.|我們在海邊度過夏天。
el río|El río Tajo pasa por Toledo.|塔霍河流經托雷多。
el bosque|Paseamos por el bosque.|我們在森林裡散步。
la montaña|Prefiero la montaña a la playa.|比起海灘我比較喜歡山。
la asignatura|Mi asignatura favorita es Historia.|我最喜歡的科目是歷史。
la nota|Saqué buena nota en el examen.|我考試拿了好成績。|sacar una nota ＝拿到分數。
aprobar|Por fin aprobé el examen de conducir.|我終於考過駕照了。|o → ue：apruebo。
suspender|Suspendí Matemáticas.|我數學被當了。|拉美常說 reprobar。
el examen|El examen es el viernes.|考試在星期五。|複數 exámenes 有重音。
la beca|Me han dado una beca para estudiar en Salamanca.|我拿到去薩拉曼卡讀書的獎學金。
matricularse|Me he matriculado en un curso de español.|我報名了一個西班牙文課程。
la carrera|Estudió la carrera de Derecho.|他讀的是法律系。|也指「賽跑」或「職涯」。
licenciarse|Se licenció en Biología en 2020.|他 2020 年拿到生物學士學位。
el bachillerato|Terminé el bachillerato a los dieciocho.|我十八歲高中畢業。|西班牙的高中最後兩年。
la formación|La empresa ofrece formación a los empleados.|公司提供員工培訓。
el apunte|¿Me dejas tus apuntes?|你的筆記可以借我嗎？|多用複數 los apuntes。
repasar|Esta noche voy a repasar el vocabulario.|今晚我要複習單字。
la biblioteca|Estudio en la biblioteca por las tardes.|我下午在圖書館讀書。|小心：librería 是書店。
el puesto de trabajo|Hay un puesto de trabajo libre en ventas.|業務部有一個職缺。
el empleo|Es difícil encontrar empleo en verano.|夏天很難找工作。
el paro|Mi vecino está en el paro.|我鄰居失業了。|西班牙口語：estar en el paro ＝失業中。
el sueldo|Me han subido el sueldo.|我加薪了。
el contrato|Firmé un contrato de un año.|我簽了一年的合約。
la entrevista|Mañana tengo una entrevista de trabajo.|我明天有工作面試。
el currículum|Envíe su currículum por correo electrónico.|請以電子郵件寄履歷。
la experiencia laboral|Piden dos años de experiencia laboral.|要求兩年工作經驗。
el jefe|Mi jefe es muy exigente.|我老闆要求很高。
el compañero de trabajo|Como con mis compañeros de trabajo.|我和同事一起吃飯。
la jornada|Tengo jornada completa.|我是全職。|jornada completa／media jornada ＝全職／半職。
las vacaciones|Este año nos vamos de vacaciones a Italia.|今年我們要去義大利度假。|永遠用複數。
jubilarse|Mi padre se jubila el año que viene.|我爸明年退休。
despedir|La empresa despidió a veinte personas.|公司裁了二十個人。|despedirse de ＝跟…道別。
el ordenador|Se me ha estropeado el ordenador.|我的電腦壞了。|拉美說 la computadora。
el portátil|Llevo el portátil a clase.|我帶筆電去上課。
la pantalla|La pantalla del móvil está rota.|手機螢幕破了。
descargar|Puedes descargar la aplicación gratis.|你可以免費下載這個應用程式。
la contraseña|He olvidado mi contraseña.|我忘了密碼。
la red social|Paso demasiado tiempo en las redes sociales.|我花太多時間在社群媒體上。
el correo electrónico|Te mando los datos por correo electrónico.|我用電子郵件把資料寄給你。
adjuntar|Le adjunto el documento.|附上文件給您。|正式信件常用。
el mensaje|Te dejé un mensaje en el contestador.|我在答錄機留言給你了。
la aplicación|Esta aplicación sirve para aprender idiomas.|這個應用程式是用來學語言的。
cargar el móvil|Necesito cargar el móvil.|我需要幫手機充電。
la batería|Me queda poca batería.|我快沒電了。
conectarse|No puedo conectarme a internet.|我連不上網路。
la noticia|¿Has oído la noticia?|你聽到那個消息了嗎？
el periódico|Leo el periódico en el tren.|我在火車上看報紙。
la revista|Compré una revista de cocina.|我買了一本料理雜誌。
el titular|El titular de hoy habla de las elecciones.|今天的頭條在講選舉。
el periodista|La periodista entrevistó al ministro.|那位記者訪問了部長。|陰陽同形：el/la periodista。
la emisora|Escucho una emisora de música clásica.|我聽古典音樂電台。
el anuncio|Pusieron un anuncio en el periódico.|他們在報紙上登了廣告。
la encuesta|Según la última encuesta, el paro ha bajado.|根據最新調查，失業率下降了。
la portada|La noticia salió en portada.|這則新聞上了頭版。
informar|El ayuntamiento informa de los cortes de agua.|市政府公告停水資訊。
según|Según los expertos, el problema es grave.|據專家說，問題很嚴重。|介系詞，後面接名詞或代名詞主格：según tú。
la fuente|Hay que comprobar la fuente de la información.|必須確認資訊來源。|也可指「噴泉」。
la alegría|¡Qué alegría verte!|見到你真開心！
la tristeza|Sintió una gran tristeza al irse.|離開時他感到很難過。
el miedo|Tengo miedo a las arañas.|我怕蜘蛛。|tener miedo a/de ＝害怕。
la vergüenza|Me da vergüenza hablar en público.|在大家面前講話讓我覺得丟臉。
los celos|Tiene celos de su hermano.|他嫉妒他哥哥。
preocuparse|No te preocupes por nada.|什麼都別擔心。
agobiado|Estoy agobiado con tanto trabajo.|這麼多工作讓我喘不過氣。
emocionado|Estoy muy emocionado por el viaje.|我對這趟旅行非常興奮。
harto|Estoy harto del ruido.|我受夠噪音了。|estar harto de ＝受夠了。
sorprenderse|Me sorprendí al verla allí.|在那裡看到她讓我很驚訝。
alegrarse de|Me alegro de verte.|很高興見到你。|主詞不同時：me alegro de que estés aquí（虛擬式）。
molestar|¿Te molesta si abro la ventana?|我開窗你介意嗎？
dar igual|Me da igual ir hoy o mañana.|今天或明天去我都無所謂。
opinar|¿Qué opinas del proyecto?|你對這個計畫有什麼看法？
el punto de vista|Desde mi punto de vista, es un error.|依我看，這是個錯誤。
estar de acuerdo|Estoy de acuerdo contigo.|我同意你。
la ventaja|Vivir en el centro tiene muchas ventajas.|住市中心有很多好處。
el inconveniente|El único inconveniente es el precio.|唯一的缺點是價格。|也用於 ¿Hay algún inconveniente? ＝有任何不便嗎？
la desventaja|Una desventaja del teletrabajo es la soledad.|遠距工作的一個缺點是孤單。
por un lado|Por un lado, es barato; por otro lado, está lejos.|一方面便宜；另一方面很遠。
por otro lado|Por otro lado, hay que pensar en el coste.|另一方面，也得考慮成本。
sin embargo|Es caro; sin embargo, merece la pena.|很貴；不過很值得。
además|Es barato y, además, está cerca.|它很便宜，而且很近。
en cambio|Yo soy tranquilo; mi hermano, en cambio, es muy nervioso.|我個性冷靜；相反地，我弟很容易緊張。
convencer|Al final me convenció para ir.|最後他說服我去了。
la exposición|Hay una exposición de Picasso en el museo.|博物館有畢卡索的展覽。
el museo|El Museo del Prado está en Madrid.|普拉多美術館在馬德里。
la obra|Es la obra más famosa de Velázquez.|這是委拉斯奎茲最有名的作品。|也指「工程」：estar en obras ＝施工中。
el cuadro|Este cuadro es de Goya.|這幅畫是哥雅畫的。
el escritor|Cervantes es el escritor más conocido de España.|塞萬提斯是西班牙最有名的作家。
la novela|Estoy leyendo una novela policíaca.|我在讀一本偵探小說。
la película|¿Vamos a ver una película esta noche?|我們今晚去看電影好嗎？
el estreno|El estreno de la película es el viernes.|電影星期五首映。
la entrada|Ya he comprado las entradas para el concierto.|我已經買好演唱會門票了。|也指「入口」。
el espectáculo|El espectáculo de flamenco fue increíble.|佛朗明哥表演太精彩了。
la costumbre|En España es costumbre cenar tarde.|在西班牙晚餐吃得晚是習慣。
la fiesta tradicional|Las Fallas son una fiesta tradicional de Valencia.|法雅節是瓦倫西亞的傳統節慶。
el trámite|Los trámites para el visado tardan semanas.|簽證手續要好幾週。
rellenar un formulario|Rellene este formulario, por favor.|請填寫這張表格。
el documento|Traiga un documento de identidad.|請帶身分證件。
el pasaporte|Mi pasaporte caduca en marzo.|我的護照三月到期。
caducar|La leche caduca mañana.|牛奶明天過期。
renovar|Tengo que renovar el carné de conducir.|我得更新駕照。|o → ue：renuevo。
la ventanilla|Pregunte en la ventanilla número tres.|請到三號窗口詢問。
hacer cola|Hicimos cola durante una hora.|我們排隊排了一小時。
la reclamación|Quiero poner una reclamación.|我要投訴。
el seguro|¿El seguro cubre los gastos médicos?|保險有包醫療費嗎？
la sucursal|El banco tiene una sucursal en mi barrio.|這家銀行在我家附近有分行。
el plazo de entrega|El plazo de entrega es de cinco días.|交貨期是五天。
darse cuenta de|No me di cuenta del error.|我沒發現那個錯誤。|和 realizar 不同，「意識到」要用 darse cuenta。
tener en cuenta|Ten en cuenta que cierran a las ocho.|要考慮到他們八點關門。
hacer falta|No hace falta que vengas.|你不必來。|hace falta que ＋虛擬式。
valer la pena|Vale la pena visitar Toledo.|托雷多很值得一去。
ponerse de acuerdo|No conseguimos ponernos de acuerdo.|我們一直沒辦法達成共識。
tener ganas de|Tengo ganas de ir a la playa.|我好想去海邊。
acabar de + inf.|Acabo de llegar.|我剛到。
volver a + inf.|Volví a llamarla, pero no contestó.|我又打給她，但她沒接。
dejar de + inf.|He dejado de fumar.|我戒菸了。
soler + inf.|Suelo desayunar café con tostadas.|我早餐通常吃咖啡配吐司。|o → ue：suelo, sueles…
ponerse a + inf.|Se puso a llorar.|他突然哭了起來。
llevar + 時間 + gerundio|Llevo dos años estudiando español.|我學西班牙文兩年了。
aunque|Aunque estoy cansado, voy a salir.|雖然我累了，我還是要出門。|接直述式＝事實；接虛擬式＝假設（就算）。
mientras|Escucho música mientras cocino.|我一邊煮飯一邊聽音樂。
en cuanto|En cuanto llegue, te aviso.|我一到就通知你。|指未來時接虛擬式。
por eso|Estaba enfermo; por eso no vine.|我生病了，所以沒來。
así que|Hace frío, así que ponte el abrigo.|天冷了，所以穿上大衣。
ya que|Ya que estás aquí, ayúdame.|既然你在這裡，就幫我一下。
a pesar de|A pesar de la lluvia, salimos.|儘管下雨，我們還是出門了。
de repente|De repente se fue la luz.|突然停電了。
a menudo|Voy a menudo a ese restaurante.|我常去那家餐廳。
casi nunca|Casi nunca veo la televisión.|我幾乎不看電視。
todavía|Todavía no he terminado.|我還沒做完。|todavía no ＝還沒；ya ＝已經。
ya no|Ya no vivo en Madrid.|我已經不住馬德里了。
""")

ex("""
el medio ambiente|Tenemos que proteger el medio ambiente.|我們必須保護環境。
el cambio climático|El cambio climático afecta a todos los países.|氣候變遷影響所有國家。
la contaminación|La contaminación del aire es un problema en las grandes ciudades.|空氣污染是大城市的問題。
las emisiones|Hay que reducir las emisiones de CO2.|必須減少二氧化碳排放。
la sequía|La sequía ha afectado a las cosechas.|乾旱影響了收成。
la inundación|Las inundaciones causaron graves daños.|水災造成嚴重損失。
los recursos naturales|El agua es uno de los recursos naturales más valiosos.|水是最珍貴的自然資源之一。
la energía renovable|España invierte mucho en energía renovable.|西班牙大量投資再生能源。
sostenible|Buscamos un modelo de turismo sostenible.|我們在尋找永續的觀光模式。
el residuo|Los residuos plásticos llegan al mar.|塑膠廢棄物流進海裡。
malgastar|No malgastes el agua.|別浪費水。
la huella de carbono|Viajar en avión aumenta tu huella de carbono.|搭飛機會增加你的碳足跡。
el calentamiento global|El calentamiento global está derritiendo los glaciares.|全球暖化正在融化冰川。
concienciar|Hay que concienciar a la población sobre el reciclaje.|必須提高民眾的回收意識。
la desigualdad|La desigualdad social ha aumentado.|社會不平等加劇了。
la pobreza|Millones de personas viven en la pobreza.|數百萬人生活在貧窮中。
la vivienda asequible|Faltan viviendas asequibles para los jóvenes.|年輕人缺乏負擔得起的住宅。
el desempleo juvenil|El desempleo juvenil supera el veinte por ciento.|青年失業率超過百分之二十。
la inmigración|La inmigración ha cambiado la sociedad española.|移民改變了西班牙社會。
integrarse|Le costó integrarse en el nuevo país.|他很難融入新國家。
la discriminación|La ley prohíbe la discriminación por género.|法律禁止性別歧視。
el envejecimiento|El envejecimiento de la población es un reto.|人口老化是一大挑戰。
la natalidad|La tasa de natalidad sigue bajando.|出生率持續下降。
la conciliación|La conciliación familiar es difícil con estos horarios.|這種工時很難兼顧家庭。
el voluntariado|Hace voluntariado en un comedor social.|他在社區食堂當志工。
la ONG|Trabaja para una ONG de ayuda al refugiado.|他在一個援助難民的非政府組織工作。|讀作 o-ene-ge。
el gobierno|El gobierno ha aprobado nuevas medidas.|政府通過了新措施。
las elecciones|Las elecciones generales serán en otoño.|大選將在秋天舉行。
votar|¿A quién vas a votar?|你要投給誰？
el ciudadano|Los ciudadanos tienen derecho a protestar.|公民有權抗議。
la ley|La nueva ley entra en vigor en enero.|新法一月生效。
el impuesto|Han subido los impuestos sobre el tabaco.|菸稅提高了。
la crisis|La crisis de 2008 afectó mucho a España.|2008 年的危機對西班牙衝擊很大。|單複數同形：las crisis。
la inflación|La inflación ha subido este año.|今年通膨上升了。
el presupuesto|No tenemos presupuesto para eso.|我們沒有那個預算。
la empresa|Trabajo en una empresa de tecnología.|我在一家科技公司上班。
el beneficio|La empresa obtuvo grandes beneficios.|公司獲得了大量利潤。|也可指「好處」。
invertir|Quiere invertir en bolsa.|他想投資股市。|e → ie：invierto。
la deuda|Tiene muchas deudas.|他負債累累。
el consumo|El consumo de carne ha bajado.|肉類消費下降了。
la investigación|La investigación duró tres años.|這項研究進行了三年。|也可指警方「調查」。
el investigador|Un grupo de investigadores ha descubierto una nueva especie.|一群研究人員發現了一個新物種。
el hallazgo|Es un hallazgo muy importante.|這是非常重要的發現。
el avance|La medicina ha hecho grandes avances.|醫學有了很大的進展。
el experimento|El experimento salió bien.|實驗成功了。
el estudio|Según un estudio reciente, dormir poco es peligroso.|根據最近一項研究，睡太少很危險。
demostrar|El estudio demuestra que el ejercicio mejora la memoria.|研究證明運動能改善記憶力。|o → ue：demuestra。
la hipótesis|Los datos confirman la hipótesis.|資料證實了這個假說。
los datos|Necesitamos más datos para sacar conclusiones.|我們需要更多數據才能下結論。
la muestra|La muestra incluye a mil personas.|樣本包含一千人。|也可指「樣品」。
el ensayo clínico|El medicamento está en fase de ensayo clínico.|這個藥正在臨床試驗階段。
la vacuna|La vacuna es gratuita para los mayores.|疫苗對老年人免費。
la inteligencia artificial|La inteligencia artificial está cambiando el trabajo.|人工智慧正在改變工作。
el sistema sanitario|El sistema sanitario español es universal.|西班牙的醫療體系是全民的。
la sanidad pública|Defendemos la sanidad pública.|我們支持公共醫療。
el tratamiento|El tratamiento dura seis meses.|治療為期六個月。
el diagnóstico|El diagnóstico temprano salva vidas.|及早診斷能救命。
la enfermedad crónica|La diabetes es una enfermedad crónica.|糖尿病是慢性病。
el efecto secundario|Este medicamento tiene pocos efectos secundarios.|這個藥副作用很少。
la prevención|La prevención es mejor que la cura.|預防勝於治療。
el sedentarismo|El sedentarismo aumenta el riesgo de enfermedades.|久坐不動會增加疾病風險。
la salud mental|Hay que hablar más de la salud mental.|應該多談談心理健康。
el estrés|El estrés afecta al sueño.|壓力會影響睡眠。
la lista de espera|Hay meses de lista de espera para operarse.|開刀要排好幾個月。
ingresar en el hospital|Lo ingresaron en el hospital anoche.|他昨晚被送進醫院住院。|也可指「存（錢）」：ingresar dinero。
la plantilla|La empresa tiene una plantilla de cien personas.|公司有一百名員工。|也可指「鞋墊」或「範本」。
el teletrabajo|El teletrabajo se generalizó con la pandemia.|疫情期間遠距工作普及了。
la productividad|El teletrabajo puede aumentar la productividad.|遠距工作可能提高生產力。
el ascenso|Le han dado un ascenso.|他升職了。
el despido|El despido fue injusto.|這次解雇是不公平的。
la precariedad laboral|La precariedad laboral afecta sobre todo a los jóvenes.|工作不穩定主要影響年輕人。
el autónomo|Trabajo como autónomo desde hace dos años.|我當自由工作者兩年了。
el emprendedor|Es un joven emprendedor con mucho talento.|他是很有才華的年輕創業家。
la huelga|Mañana hay huelga de transportes.|明天交通罷工。
el sindicato|Los sindicatos convocaron una manifestación.|工會發起了一場遊行。
la conciliación laboral|Las empresas deben facilitar la conciliación laboral.|企業應協助員工兼顧工作與生活。
rendir|Cuando duermo poco, no rindo en el trabajo.|我睡不夠時工作表現就不好。|e → i：rindo。
el sistema educativo|El sistema educativo ha cambiado varias veces.|教育體系已經改了好幾次。
el fracaso escolar|El fracaso escolar es un problema grave.|學業失敗是嚴重的問題。
la enseñanza|Se dedica a la enseñanza de idiomas.|他從事語言教學。
el alumnado|El alumnado participó en la encuesta.|全體學生都參與了調查。
el profesorado|El profesorado pide más recursos.|教師們要求更多資源。
la educación a distancia|La educación a distancia permite estudiar desde casa.|遠距教育讓人在家就能學習。
el aprendizaje|El aprendizaje de idiomas requiere constancia.|學語言需要持之以恆。
la competencia|Hay mucha competencia en este sector.|這個產業競爭激烈。|也指「能力」：competencias digitales。
la evaluación|La evaluación es continua.|評量是持續性的。
el intercambio|Hice un intercambio en Barcelona.|我去巴塞隆納交換過。
la titulación|Se requiere una titulación universitaria.|需要大學學歷。
la desinformación|La desinformación se extiende rápido en internet.|假訊息在網路上傳得很快。
el bulo|Ese mensaje es un bulo; no lo compartas.|那則訊息是謠言，別轉傳。
la privacidad|Me preocupa la privacidad de mis datos.|我擔心我的資料隱私。
los datos personales|No des tus datos personales a desconocidos.|別把個人資料給陌生人。
el algoritmo|El algoritmo decide qué vídeos ves.|演算法決定你看到哪些影片。
el influencer|Muchos influencers hacen publicidad encubierta.|很多網紅做業配不揭露。
viralizarse|El vídeo se viralizó en pocas horas.|影片幾小時內就爆紅了。
el usuario|La red tiene millones de usuarios.|這個平台有數百萬使用者。
la brecha digital|La brecha digital afecta a las personas mayores.|數位落差影響長者。
la libertad de expresión|La libertad de expresión es un derecho fundamental.|言論自由是基本權利。
la censura|El documental sufrió censura.|那部紀錄片遭到審查。
el ciberacoso|El ciberacoso afecta a muchos adolescentes.|網路霸凌影響許多青少年。
el patrimonio|La Alhambra es patrimonio de la humanidad.|阿爾罕布拉宮是世界遺產。
la herencia cultural|La herencia cultural árabe se nota en Andalucía.|在安達魯西亞能看到阿拉伯文化的傳承。
la crítica|La película recibió buenas críticas.|這部電影獲得好評。
el argumento|El argumento de la novela es muy original.|這本小說的情節很新穎。|也指「論點」。
el personaje|El personaje principal es una detective.|主角是一位女偵探。
el protagonista|El protagonista ganó un premio Goya.|主角得了哥雅獎。
la trama|La trama tiene muchos giros.|情節有很多轉折。
el guion|El guion está basado en hechos reales.|劇本改編自真實事件。
la puesta en escena|La puesta en escena fue espectacular.|舞台呈現非常壯觀。
el éxito de taquilla|La película fue un éxito de taquilla.|這部電影票房大賣。
conmovedor|Fue un discurso muy conmovedor.|那是一場非常感人的演講。
el derecho|Todos tenemos derecho a la educación.|我們都有受教育的權利。|estudiar Derecho ＝讀法律。
el deber|Votar es un derecho y un deber.|投票是權利也是義務。
la denuncia|Fue a la policía a poner una denuncia.|他去警局報案。
el juicio|El juicio empieza el lunes.|審判星期一開始。|perder el juicio ＝失去理智。
el juez|El juez dictó sentencia.|法官作出了判決。
el delito|Robar es un delito.|偷竊是犯罪。
la multa|Me pusieron una multa por aparcar mal.|我因違規停車被罰款。
prohibir|Está prohibido fumar aquí.|這裡禁止吸菸。
la normativa|La nueva normativa obliga a reciclar.|新規定要求回收。
cumplir|Hay que cumplir la ley.|必須遵守法律。|cumplir años ＝過生日；cumplir una promesa ＝履行承諾。
el consumidor|Los consumidores tienen derecho a reclamar.|消費者有權申訴。
cabe destacar que|Cabe destacar que el paro ha bajado.|值得一提的是失業率下降了。
en primer lugar|En primer lugar, quiero dar las gracias a todos.|首先，我要感謝大家。
en definitiva|En definitiva, es una buena propuesta.|總之，這是個好提案。
por consiguiente|No hubo acuerdo; por consiguiente, se canceló la reunión.|沒有達成共識，因此會議取消了。
no obstante|Es caro. No obstante, lo compraré.|很貴。不過我還是會買。
es decir|Llegará pasado mañana, es decir, el jueves.|他後天到，也就是星期四。
en cuanto a|En cuanto al precio, es razonable.|至於價格，算合理。
a raíz de|A raíz de la crisis, muchos jóvenes emigraron.|由於那場危機，許多年輕人移居國外。
con respecto a|Con respecto a su pregunta, le responderé mañana.|關於您的問題，我明天回覆。
dado que|Dado que no hay tiempo, lo dejamos para mañana.|鑒於時間不夠，我們留到明天。
por lo tanto|No estudió; por lo tanto, suspendió.|他沒讀書，因此被當了。
cabe señalar|Cabe señalar que los datos son provisionales.|應指出這些數據是暫定的。
estar a favor de|Estoy a favor de reducir la jornada laboral.|我贊成縮短工時。
estar en contra de|Muchos están en contra de la nueva ley.|很多人反對新法。
plantear|El artículo plantea una pregunta interesante.|這篇文章提出一個有趣的問題。
abordar|Hoy vamos a abordar el tema de la vivienda.|今天我們要探討住房議題。
defender|Defiende sus ideas con pasión.|他熱情地捍衛自己的想法。|e → ie：defiendo。
rechazar|Rechazaron nuestra propuesta.|他們拒絕了我們的提案。
reconocer|Reconozco que me equivoqué.|我承認我錯了。|第一人稱：reconozco。
cuestionar|Los expertos cuestionan los resultados.|專家質疑這些結果。
sostener|El autor sostiene que la educación es clave.|作者主張教育是關鍵。|變化同 tener：sostengo。
destacar|Quiero destacar la labor de los voluntarios.|我想特別強調志工的付出。
suponer|El cambio supone un gran esfuerzo.|這個改變意味著很大的努力。|變化同 poner：supongo。
implicar|Este trabajo implica viajar mucho.|這份工作需要常出差。
la empatía|La empatía es clave en la profesión médica.|同理心在醫療業很重要。
el rencor|No le guardo rencor.|我不記恨他。
la decepción|Fue una gran decepción.|那真是令人大失所望。
el agradecimiento|Quiero expresar mi agradecimiento.|我想表達謝意。
la soledad|La soledad afecta a muchas personas mayores.|孤獨影響許多長者。
superar|Ha superado muchas dificultades.|他克服了許多困難。
desahogarse|Necesitaba desahogarme con alguien.|我需要找人發洩一下。
reprochar|Me reprochó que no lo hubiera llamado.|他責怪我沒打給他。
confiar en|Confío en ti.|我信任你。|confiar 重音：confío, confías。
apoyar|Mis padres siempre me han apoyado.|我父母一直支持我。
estar dispuesto a|Estoy dispuesto a ayudarte.|我願意幫你。
meter la pata|Metí la pata al mencionar a su ex.|我提到他前任，說錯話了。
estar en las nubes|Hoy estás en las nubes.|你今天心不在焉。
costar un ojo de la cara|Ese coche cuesta un ojo de la cara.|那台車貴得要命。
ser pan comido|El examen fue pan comido.|考試簡單得很。
tomar el pelo|¿Me estás tomando el pelo?|你在捉弄我嗎？
no tener pelos en la lengua|Mi abuela no tiene pelos en la lengua.|我奶奶說話很直。
echar una mano|¿Me echas una mano con la mudanza?|你可以幫我搬家嗎？
ponerse las pilas|Si quieres aprobar, ponte las pilas.|如果想及格就加把勁。
estar hasta las narices|Estoy hasta las narices de este ruido.|我受夠這噪音了。
dar la vuelta a la tortilla|El equipo dio la vuelta a la tortilla en el segundo tiempo.|那支隊伍在下半場扭轉局勢。
a lo mejor|A lo mejor vengo mañana.|也許我明天來。|後面接直述式。
de buenas a primeras|De buenas a primeras, decidió dejar el trabajo.|他突然就決定辭職了。
actual|El gobierno actual ha subido los impuestos.|現任政府調高了稅。|「實際的」是 real。
realizar|La empresa realizará una encuesta.|公司將進行一項調查。|「意識到」是 darse cuenta。
embarazada|Está embarazada de su segundo hijo.|她懷了第二胎。|「尷尬」是 avergonzado。
la librería|Compré el diccionario en una librería.|我在書店買了字典。
constipado|Estoy constipado y no puedo respirar bien.|我感冒了，呼吸不順。|「便秘」是 estreñido。
asistir a|Asistieron a la reunión más de cien personas.|超過一百人出席了會議。|「協助」用 ayudar。
la carpeta|Guarda los documentos en la carpeta azul.|把文件放進藍色資料夾。
sensible|Es una persona muy sensible.|他是很敏感的人。|「明智」是 sensato。
éxito|La obra tuvo mucho éxito.|這齣戲非常成功。|「出口」是 salida。
recordar|Recuérdame que compre pan.|提醒我買麵包。|o → ue：recuerdo。
""")
