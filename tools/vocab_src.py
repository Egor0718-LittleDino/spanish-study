# 每個主題：(級數, 週次, 主題名, "西文|詞性|中文" 多行)
T = []
def t(l, w, name, s): T.append((l, w, name, [x.strip() for x in s.strip().split("\n") if x.strip()]))

t("B1",9,"個人資料與性格","""
el carácter|m.|性格、個性
amable|adj.|親切的、和藹的
egoísta|adj.|自私的
tímido|adj.|害羞的
sincero|adj.|真誠的
orgulloso|adj.|驕傲的；自豪的
la confianza|f.|信任；自信
el estado civil|m.|婚姻狀況
soltero|adj.|單身的
casado|adj.|已婚的
divorciado|adj.|離婚的
la pareja|f.|伴侶、一對
el apellido|m.|姓氏
nacer|v.|出生
crecer|v.|長大、成長
la infancia|f.|童年
llevarse bien con|loc.|和…處得好
parecerse a|v.|長得像…
""")
t("B1",9,"家庭與人際","""
los parientes|m.pl.|親戚
el suegro|m.|岳父、公公
el cuñado|m.|姊夫、妹夫、小叔
el sobrino|m.|姪子、外甥
el nieto|m.|孫子
la boda|f.|婚禮
el compromiso|m.|承諾；訂婚
la amistad|f.|友誼
el vecino|m.|鄰居
discutir|v.|爭吵；討論
enfadarse|v.|生氣
pedir perdón|loc.|道歉
echar de menos|loc.|想念
""")
t("B1",9,"住宅與城市","""
la vivienda|f.|住宅、住房
el piso|m.|公寓（西班牙）；樓層
el alquiler|m.|租金；租賃
alquilar|v.|租
el inquilino|m.|房客
el dueño|m.|主人、屋主
el barrio|m.|街區、社區
las afueras|f.pl.|郊區
la calefacción|f.|暖氣
el ascensor|m.|電梯
amueblado|adj.|附家具的
la mudanza|f.|搬家
mudarse|v.|搬家
la factura|f.|帳單、發票
compartir piso|loc.|合租公寓
""")
t("B1",9,"日常生活與家務","""
la rutina|f.|例行公事、日常
madrugar|v.|早起
acostarse|v.|上床睡覺
las tareas domésticas|f.pl.|家務
fregar los platos|loc.|洗碗
barrer|v.|掃地
planchar|v.|燙衣服
la lavadora|f.|洗衣機
tender la ropa|loc.|晾衣服
la basura|f.|垃圾
reciclar|v.|回收
ahorrar|v.|節省；存錢
""")
t("B1",10,"飲食與餐廳","""
el menú del día|m.|今日套餐
el primer plato|m.|前菜（第一道）
el postre|m.|甜點
la receta|f.|食譜；處方
cocinar|v.|烹調
hervir|v.|煮沸
freír|v.|油炸、煎
asado|adj.|烤的
picante|adj.|辣的
soso|adj.|淡而無味的
la propina|f.|小費
reservar una mesa|loc.|訂位
la cuenta|f.|帳單；帳戶
probar|v.|嚐；試
la dieta equilibrada|f.|均衡飲食
""")
t("B1",10,"購物與消費","""
el escaparate|m.|櫥窗
las rebajas|f.pl.|折扣季、特價
el descuento|m.|折扣
la talla|f.|（衣服）尺寸
probarse|v.|試穿
el probador|m.|試衣間
devolver|v.|退還、歸還
el recibo|m.|收據
pagar en efectivo|loc.|付現金
la tarjeta de crédito|f.|信用卡
el plazo|m.|期限；分期
la oferta|f.|特價；供給；提議
caro|adj.|貴的
barato|adj.|便宜的
""")
t("B1",11,"健康與身體","""
la salud|f.|健康
el síntoma|m.|症狀
la fiebre|f.|發燒
la tos|f.|咳嗽
el resfriado|m.|感冒
doler|v.|疼痛
marearse|v.|頭暈；暈車
la herida|f.|傷口
la pastilla|f.|藥片
la receta médica|f.|處方箋
el centro de salud|m.|衛生所、診所
pedir cita|loc.|預約（看診）
recuperarse|v.|康復
estar embarazada|loc.|懷孕
""")
t("B1",11,"運動與休閒","""
el ocio|m.|休閒
el tiempo libre|m.|空閒時間
la afición|f.|嗜好、愛好
entrenar|v.|訓練
el gimnasio|m.|健身房
el partido|m.|比賽；政黨
el equipo|m.|隊伍；設備
ganar|v.|贏；賺
perder|v.|輸；遺失
el aficionado|m.|愛好者、球迷
hacer senderismo|loc.|健行
pasarlo bien|loc.|玩得愉快
aburrirse|v.|感到無聊
""")
t("B1",12,"旅遊與交通","""
el viaje|m.|旅行
el alojamiento|m.|住宿
el albergue|m.|青年旅館
la estancia|f.|停留期間
el equipaje|m.|行李
facturar|v.|托運（行李）
la tarjeta de embarque|f.|登機證
el retraso|m.|延誤
perder el tren|loc.|錯過火車
el billete de ida y vuelta|m.|來回票
el horario|m.|時刻表；時間表
el atasco|m.|塞車
el destino|m.|目的地；命運
la frontera|f.|國界、邊境
el turismo|m.|觀光
""")
t("B1",12,"天氣與自然","""
el clima|m.|氣候
el pronóstico|m.|預報
la tormenta|f.|暴風雨
el trueno|m.|雷聲
la niebla|f.|霧
nublado|adj.|多雲的
húmedo|adj.|潮濕的
la ola de calor|f.|熱浪
el paisaje|m.|風景
la costa|f.|海岸
el río|m.|河流
el bosque|m.|森林
la montaña|f.|山
""")
t("B1",13,"學校與教育","""
la asignatura|f.|科目
la nota|f.|成績；筆記
aprobar|v.|及格；批准
suspender|v.|不及格；暫停
el examen|m.|考試
la beca|f.|獎學金
matricularse|v.|註冊（入學）
la carrera|f.|大學科系；職涯；賽跑
licenciarse|v.|大學畢業
el bachillerato|m.|高中（課程）
la formación|f.|培訓；教育
el apunte|m.|（上課）筆記
repasar|v.|複習
la biblioteca|f.|圖書館
""")
t("B1",13,"工作與職場","""
el puesto de trabajo|m.|職位
el empleo|m.|工作、就業
el paro|m.|失業
el sueldo|m.|薪水
el contrato|m.|合約
la entrevista|f.|面試；訪談
el currículum|m.|履歷
la experiencia laboral|f.|工作經驗
el jefe|m.|上司、老闆
el compañero de trabajo|m.|同事
la jornada|f.|工作日；工時
las vacaciones|f.pl.|假期
jubilarse|v.|退休
despedir|v.|解僱；送別
""")
t("B1",13,"科技與通訊","""
el ordenador|m.|電腦（西班牙）
el portátil|m.|筆電
la pantalla|f.|螢幕
descargar|v.|下載
la contraseña|f.|密碼
la red social|f.|社群網路
el correo electrónico|m.|電子郵件
adjuntar|v.|附加（檔案）
el mensaje|m.|訊息
la aplicación|f.|應用程式
cargar el móvil|loc.|幫手機充電
la batería|f.|電池；鼓
conectarse|v.|連線
""")
t("B1",13,"媒體與新聞","""
la noticia|f.|新聞、消息
el periódico|m.|報紙
la revista|f.|雜誌
el titular|m.|標題、頭條
el periodista|m.|記者
la emisora|f.|電台
el anuncio|m.|廣告；公告
la encuesta|f.|民調、問卷
la portada|f.|封面、頭版
informar|v.|報導、通知
según|prep.|根據
la fuente|f.|來源；噴泉
""")
t("B1",14,"情緒與感受","""
la alegría|f.|喜悅
la tristeza|f.|悲傷
el miedo|m.|害怕
la vergüenza|f.|羞恥；丟臉
los celos|m.pl.|嫉妒
preocuparse|v.|擔心
agobiado|adj.|壓力大的、喘不過氣的
emocionado|adj.|激動的、興奮的
harto|adj.|受夠了的
sorprenderse|v.|驚訝
alegrarse de|v.|為…高興
molestar|v.|打擾；使煩
dar igual|loc.|無所謂
""")
t("B1",14,"意見與討論","""
opinar|v.|認為、發表意見
el punto de vista|m.|觀點
estar de acuerdo|loc.|同意
la ventaja|f.|優點
el inconveniente|m.|缺點、不便
la desventaja|f.|缺點
por un lado|loc.|一方面
por otro lado|loc.|另一方面
sin embargo|conj.|然而
además|adv.|此外
en cambio|loc.|相反地
convencer|v.|說服
""")
t("B1",15,"文化與藝術","""
la exposición|f.|展覽
el museo|m.|博物館
la obra|f.|作品；工程
el cuadro|m.|畫作
el escritor|m.|作家
la novela|f.|小說
la película|f.|電影
el estreno|m.|首映
la entrada|f.|門票；入口
el espectáculo|m.|表演
la costumbre|f.|習俗、習慣
la fiesta tradicional|f.|傳統節慶
""")
t("B1",15,"服務與手續","""
el trámite|m.|手續
rellenar un formulario|loc.|填寫表格
el documento|m.|文件
el pasaporte|m.|護照
caducar|v.|過期
renovar|v.|更新、續辦
la ventanilla|f.|窗口
hacer cola|loc.|排隊
la reclamación|f.|申訴、投訴
el seguro|m.|保險
la sucursal|f.|分行、分店
el plazo de entrega|m.|交件期限
""")
t("B1",16,"常用動詞片語","""
darse cuenta de|loc.|察覺、意識到
tener en cuenta|loc.|考慮到
hacer falta|loc.|需要
valer la pena|loc.|值得
ponerse de acuerdo|loc.|達成共識
tener ganas de|loc.|想要…
acabar de + inf.|loc.|剛剛…
volver a + inf.|loc.|再次…
dejar de + inf.|loc.|停止…
soler + inf.|v.|通常…
ponerse a + inf.|loc.|開始…
llevar + 時間 + gerundio|loc.|已經…了（持續）
""")
t("B1",16,"連接詞與副詞","""
aunque|conj.|雖然、即使
mientras|conj.|當…的時候；而
en cuanto|conj.|一…就…
por eso|loc.|因此
así que|conj.|所以
ya que|conj.|既然、因為
a pesar de|loc.|儘管
de repente|loc.|突然
a menudo|adv.|經常
casi nunca|adv.|幾乎從不
todavía|adv.|仍然、還
ya no|adv.|不再
""")
# ---------- B2 ----------
t("B2",17,"環境與永續","""
el medio ambiente|m.|環境
el cambio climático|m.|氣候變遷
la contaminación|f.|污染
las emisiones|f.pl.|排放
la sequía|f.|乾旱
la inundación|f.|洪水
los recursos naturales|m.pl.|自然資源
la energía renovable|f.|再生能源
sostenible|adj.|永續的
el residuo|m.|廢棄物
malgastar|v.|浪費
la huella de carbono|f.|碳足跡
el calentamiento global|m.|全球暖化
concienciar|v.|喚起意識
""")
t("B2",17,"社會議題","""
la desigualdad|f.|不平等
la pobreza|f.|貧窮
la vivienda asequible|f.|可負擔住宅
el desempleo juvenil|m.|青年失業
la inmigración|f.|移民（入境）
integrarse|v.|融入
la discriminación|f.|歧視
el envejecimiento|m.|老化
la natalidad|f.|出生率
la conciliación|f.|（工作與家庭）兼顧
el voluntariado|m.|志工活動
la ONG|f.|非政府組織
""")
t("B2",18,"政治與經濟","""
el gobierno|m.|政府
las elecciones|f.pl.|選舉
votar|v.|投票
el ciudadano|m.|公民
la ley|f.|法律
el impuesto|m.|稅
la crisis|f.|危機
la inflación|f.|通貨膨脹
el presupuesto|m.|預算
la empresa|f.|公司
el beneficio|m.|利潤；好處
invertir|v.|投資
la deuda|f.|債務
el consumo|m.|消費
""")
t("B2",18,"科學與研究","""
la investigación|f.|研究
el investigador|m.|研究員
el hallazgo|m.|發現
el avance|m.|進展
el experimento|m.|實驗
el estudio|m.|研究；工作室
demostrar|v.|證明
la hipótesis|f.|假說
los datos|m.pl.|數據
la muestra|f.|樣本
el ensayo clínico|m.|臨床試驗
la vacuna|f.|疫苗
la inteligencia artificial|f.|人工智慧
""")
t("B2",19,"醫療與健康（進階）","""
el sistema sanitario|m.|醫療體系
la sanidad pública|f.|公共醫療
el tratamiento|m.|治療
el diagnóstico|m.|診斷
la enfermedad crónica|f.|慢性病
el efecto secundario|m.|副作用
la prevención|f.|預防
el sedentarismo|m.|久坐不動的生活方式
la salud mental|f.|心理健康
el estrés|m.|壓力
la lista de espera|f.|候診名單
ingresar en el hospital|loc.|住院
""")
t("B2",19,"工作（進階）","""
la plantilla|f.|全體員工；模板
el teletrabajo|m.|遠距工作
la productividad|f.|生產力
el ascenso|m.|升遷
el despido|m.|解僱
la precariedad laboral|f.|就業不穩定
el autónomo|m.|自營工作者
el emprendedor|m.|創業者
la huelga|f.|罷工
el sindicato|m.|工會
la conciliación laboral|f.|工作與生活平衡
rendir|v.|表現、產出
""")
t("B2",20,"教育（進階）","""
el sistema educativo|m.|教育體系
el fracaso escolar|m.|學業失敗、輟學
la enseñanza|f.|教學
el alumnado|m.|全體學生
el profesorado|m.|全體教師
la educación a distancia|f.|遠距教育
el aprendizaje|m.|學習
la competencia|f.|能力；競爭
la evaluación|f.|評量
el intercambio|m.|交換
la titulación|f.|學位、文憑
""")
t("B2",21,"媒體與網路（進階）","""
la desinformación|f.|假訊息
el bulo|m.|謠言、假新聞
la privacidad|f.|隱私
los datos personales|m.pl.|個人資料
el algoritmo|m.|演算法
el influencer|m.|網紅
viralizarse|v.|爆紅、瘋傳
el usuario|m.|使用者
la brecha digital|f.|數位落差
la libertad de expresión|f.|言論自由
la censura|f.|審查
el ciberacoso|m.|網路霸凌
""")
t("B2",21,"文化與藝術（進階）","""
el patrimonio|m.|遺產（文化）
la herencia cultural|f.|文化傳承
la crítica|f.|評論；批評
el argumento|m.|情節；論點
el personaje|m.|角色
el protagonista|m.|主角
la trama|f.|情節
el guion|m.|劇本
la puesta en escena|f.|舞台演出
el éxito de taquilla|m.|賣座片
conmovedor|adj.|感人的
""")
t("B2",22,"法律與權利","""
el derecho|m.|權利；法律（學科）
el deber|m.|義務
la denuncia|f.|檢舉、報案
el juicio|m.|審判；判斷
el juez|m.|法官
el delito|m.|罪行
la multa|f.|罰款
prohibir|v.|禁止
la normativa|f.|規範、法規
cumplir|v.|遵守；實現；滿（歲）
el consumidor|m.|消費者
""")
t("B2",22,"論述用語","""
cabe destacar que|loc.|值得一提的是
en primer lugar|loc.|首先
en definitiva|loc.|總之
por consiguiente|loc.|因此
no obstante|loc.|然而
es decir|loc.|也就是說
en cuanto a|loc.|至於
a raíz de|loc.|由於、自…以來
con respecto a|loc.|關於
dado que|conj.|鑒於
por lo tanto|loc.|因此
cabe señalar|loc.|應指出
""")
t("B2",23,"表達意見與立場","""
estar a favor de|loc.|贊成
estar en contra de|loc.|反對
plantear|v.|提出（問題）
abordar|v.|處理、探討
defender|v.|辯護；捍衛
rechazar|v.|拒絕
reconocer|v.|承認；認出
cuestionar|v.|質疑
sostener|v.|主張；支撐
destacar|v.|強調；突出
suponer|v.|意味著；假設
implicar|v.|牽涉；意味
""")
t("B2",23,"情感與人際（進階）","""
la empatía|f.|同理心
el rencor|m.|怨恨
la decepción|f.|失望
el agradecimiento|m.|感謝
la soledad|f.|孤獨
superar|v.|克服；超越
desahogarse|v.|發洩情緒
reprochar|v.|責備
confiar en|v.|信任
apoyar|v.|支持
estar dispuesto a|loc.|願意…
""")
t("B2",24,"慣用語","""
meter la pata|loc.|說錯話、出糗
estar en las nubes|loc.|心不在焉
costar un ojo de la cara|loc.|非常昂貴
ser pan comido|loc.|非常簡單
tomar el pelo|loc.|開玩笑、捉弄
no tener pelos en la lengua|loc.|說話直率
echar una mano|loc.|幫忙
ponerse las pilas|loc.|打起精神、加把勁
estar hasta las narices|loc.|受夠了
dar la vuelta a la tortilla|loc.|扭轉局勢
a lo mejor|loc.|也許
de buenas a primeras|loc.|突然、一開始
""")
t("B2",24,"易混字","""
actual|adj.|目前的（非「實際的」）
realizar|v.|進行、實行（非「意識到」）
embarazada|adj.|懷孕的（非「尷尬的」）
la librería|f.|書店（圖書館是 biblioteca）
constipado|adj.|感冒的（非「便秘」）
asistir a|v.|出席（非「協助」）
la carpeta|f.|資料夾（地毯是 alfombra）
sensible|adj.|敏感的（明智是 sensato）
éxito|m.|成功（出口是 salida）
recordar|v.|記得、提醒（錄音是 grabar）
""")
