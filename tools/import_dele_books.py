"""Idempotently imports all 6 graded DELE textbooks (A1, A2, B1, B2, C1, C2) into the Spanish platform datasets:
- data/books.json  (complete graded 6-book syllabus, regional notes, strategy & playable audio examples)
- data/vocab.json  (deduplicated A1..C2 book vocabulary + natural example sentences + book tags)
- data/grammar.json (A1..C2 grammar cards, cloze & B2/C1/C2 contrast)
- data/dele.json   (graded A1..C2 Writing & Speaking exam workbench tasks with model audio)
- data/meta.json   (recalculated live counts across A1..C2 + exams)
"""
import json
import pathlib
import unicodedata

from book_data_a1_b2 import A1_B2_DELE_TASKS, A1_BOOK_CLOZE, A1_BOOK_GRAMMAR, A1_BOOK_VOCAB, B2_BOOK_VOCAB
from book_data_c1 import C1_BOOK_CLOZE, C1_BOOK_GRAMMAR, C1_BOOK_VOCAB, C1_CONTRAST, C1_DELE_TASKS
from book_data_a2_b1_c2 import (
    A2_BOOK_VOCAB,
    B1_BOOK_VOCAB,
    C2_BOOK_VOCAB,
    C2_CONTRAST,
    EXTRA_CLOZE,
    EXTRA_DELE_TASKS,
    EXTRA_GRAMMAR_CARDS,
    NEW_BOOKS_CATALOG,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "web" / "spanish" / "data"


def norm_head(s: str) -> str:
    s = str(s or "").strip().lower()
    for art in ("el ", "la ", "los ", "las ", "un ", "una "):
        if s.startswith(art):
            s = s[len(art):]
            break
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return " ".join(s.split())


BOOKS_CATALOG = [
    {
        "id": "dele-a1",
        "level": "A1",
        "title": "Preparación al DELE Nivel A1",
        "author": "Andrea Fabiana Hidalgo（Edelsa）",
        "pages": 127,
        "summary": "CEFR A1 入門標準官方題型教材，包含 7 大日常生活主題單元，每單元附主題詞彙表（含阿根廷／墨西哥區域用語對照）、APUNTES DE GRAMÁTICA 文法筆記、四科模擬試題與考場指南。",
        "vocabLink": "vocab.html#a1",
        "grammarLink": "grammar.html#a1",
        "deleLink": "dele.html#a1",
        "examLink": "exam.html#a1",
        "units": [
            {
                "id": "a1-u1", "no": "Examen 1", "title": "Las personas: relaciones, físico y carácter", "zh": "人物關係、外貌、性格與婚姻狀態",
                "grammar": ["姓名與國籍用 ser / llamarse；年齡用 tener（Tengo 28 años）", "外貌髮色眼睛用 tener；眼鏡、鬍子用 llevar / tener", "婚姻狀態（soltero / casado / divorciado）搭配 estar"],
                "regional": "阿根廷常用 lindo/a（= guapo/a）、lentes（= gafas）、lacio（= liso）、enrulado（= rizado）。",
                "samples": [
                    {"es": "Mi hermano es alto, moreno y muy simpático; además lleva gafas y barba.", "zh": "我哥哥高大、黑髮又很友善，而且戴眼鏡留鬍子。"},
                    {"es": "Mi prima está soltera, tiene el pelo largo y liso y es muy optimista.", "zh": "我表妹單身，留著長直髮，性格非常樂觀。"}
                ]
            },
            {
                "id": "a1-u2", "no": "Examen 2", "title": "La alimentación: en casa y en el restaurante", "zh": "三餐食材、飲品餐具與餐廳點餐",
                "grammar": ["存在句用 hay（En la nevera hay leche y queso）", "詢價用 ¿Cuánto cuesta? / ¿Cuánto es?；表達喜好用 gustar / preferir", "雙重否定：No me gusta la carne ni el pescado."],
                "regional": "阿根廷與墨西哥：durazno（= melocotón）、papa（= patata）、jugo（= zumo）；阿根廷：banana（= plátano）、fideos（= macarrones）。",
                "samples": [
                    {"es": "Camarero, de primer plato quiero ensalada de lechuga y tomate, y de segundo pollo asado.", "zh": "服務生，前菜我要生菜番茄沙拉，主菜要烤雞。"},
                    {"es": "Por favor, póngame un café cortado y la cuenta cuando pueda.", "zh": "麻煩給我一杯瑪奇朵，方便時請幫我結帳。"}
                ]
            },
            {
                "id": "a1-u3", "no": "Examen 3", "title": "La vivienda", "zh": "住宅類型、家具家電、序數與地址縮寫",
                "grammar": ["描述房屋四動詞分工：ser（性質）、tener（設備）、estar（位置）、haber（室內有何物）", "表達需求與義務：querer + inf. / tener que + inf.", "地址常見縮寫：c/（Calle）、plza.（Plaza）、avda.（Avenida）、C.P.（郵遞區號）"],
                "regional": "阿根廷常用 departamento（= apartamento）、lavarropas（= lavadora）、heladera（= nevera）、computadora（= ordenador）。",
                "samples": [
                    {"es": "Busco un apartamento amplio y luminoso en el tercer piso con ascensor y calefacción.", "zh": "我在找三樓寬敞明亮、附電梯與暖氣的公寓。"},
                    {"es": "El salón-comedor es muy cómodo y tiene salida directa a una terraza soleada.", "zh": "客餐廳非常舒適，還可直接通往陽光露台。"}
                ]
            },
            {
                "id": "a1-u4", "no": "Examen 4", "title": "La educación y el trabajo", "zh": "學科職業、職場作息與求職徵才",
                "grammar": ["原因用 porque；目的用 para + 原形（Estudio español para trabajar en México）", "時間區間：de ocho a cinco（不加冠詞）vs. desde las ocho hasta las cinco（必加冠詞）", "技能表達用 saber + 原形（Sé hablar español e inglés）"],
                "regional": "阿根廷稱服務生為 mesero/a（= camarero/a）、原子筆為 lapicera（= bolígrafo）。",
                "samples": [
                    {"es": "Estudio ingeniería por la mañana y trabajo a tiempo parcial desde las tres hasta las siete.", "zh": "我上午念工程系，下午三點到七點兼職工作。"},
                    {"es": "Necesitamos un recepcionista responsable con buen nivel de idiomas y contrato indefinido.", "zh": "我們誠徵有責任感、外語流利的櫃台接待，提供正職合約。"}
                ]
            },
            {
                "id": "a1-u5", "no": "Examen 5", "title": "La ciudad y los transportes", "zh": "城市設施、問路指路與大眾運輸",
                "grammar": ["禮貌引起注意：Perdón / Perdone, ¿sabe dónde hay una farmacia?", "位置描述用 estar + al lado de / junto a / enfrente de / cerca de", "指示距離遠近：aquí / ahí / allí；este / ese / aquel"],
                "regional": "阿根廷稱公車為 colectivo（= autobús）、地鐵為 subte / subterráneo（= metro）、這裡為 acá、那裡為 allá。",
                "samples": [
                    {"es": "Perdone, ¿sabe dónde está la estación de metro más cercana?", "zh": "不好意思，請問您知道最近的地鐵站在哪裡嗎？"},
                    {"es": "Siga todo recto hasta la plaza y gire a la derecha; el banco está al lado de la farmacia.", "zh": "一直直走到廣場向右轉，銀行就在藥局旁邊。"}
                ]
            },
            {
                "id": "a1-u6", "no": "Examen 6", "title": "Los viajes, el clima y la ropa", "zh": "旅遊票券、住宿方案、四季天氣與服飾",
                "grammar": ["未來計畫用 ir + a + 原形（En vacaciones voy a viajar a Córdoba）", "天氣用 hacer + 名詞（hace sol / calor / frío / viento）或 llover / nevar", "交通方式統一用 en（en tren / en avión），唯獨步行用 ir a pie"],
                "regional": "阿根廷稱襪子為 zoquetes（= calcetines）、裙子為 pollera（= falda）、毛衣為 pulóver（= jersey）、涼鞋／拖鞋為 ojotas。",
                "samples": [
                    {"es": "En verano hace mucho calor, así que llevo ropa fresca, sandalias y bañador en la maleta.", "zh": "夏天很熱，所以我在行李箱裝了透氣衣物、涼鞋和泳衣。"},
                    {"es": "Quiero reservar una habitación doble en media pensión y un billete de ida y vuelta en tren.", "zh": "我想預訂一泊二食的雙人房，以及一張火車來回票。"}
                ]
            },
            {
                "id": "a1-u7", "no": "Examen 7", "title": "El tiempo libre y los deportes", "zh": "藝文展覽、週末邀約與運動表達",
                "grammar": ["邀約句型：¿Quieres ir al cine? — Sí, gracias. / No, gracias, es que...", "表達同意與保留：Sí, es muy interesante, pero es un poco caro.", "詢問對方看法：Yo creo que la película es excelente, ¿y tú?"],
                "regional": "阿根廷稱籃球為 básquet（= baloncesto）、報紙為 diario（= periódico）。",
                "samples": [
                    {"es": "¿Quieres ir conmigo el sábado a una exposición de arte y después al teatro?", "zh": "週六你想跟我一起去看藝術展，之後再去看舞台劇嗎？"},
                    {"es": "Me encanta jugar al tenis y nadar porque me ayudan a descansar después del trabajo.", "zh": "我很喜歡打網球和游泳，因為下班後能幫我放鬆。"}
                ]
            }
        ]
    },
    {
        "id": "dele-b2",
        "level": "B2",
        "title": "Preparación al DELE Nivel B2 (Nueva edición)",
        "author": "Pilar Alzugaray, María José Barrios, Paz Bartolomé（Edelsa）",
        "pages": 178,
        "summary": "最經典的 Edelsa 新版 DELE B2 備考聖經，收錄 7 大主題模組、高密度 B2 詞彙與慣用語表（Verbos y expresiones）、正式書信文體規格（Carta al director / Instancia / Reclamación）與四科考場指南。",
        "vocabLink": "vocab.html#b2",
        "grammarLink": "grammar.html#b2",
        "deleLink": "dele.html#b2",
        "examLink": "exam.html#b2",
        "units": [
            {
                "id": "b2-u1", "no": "Examen 1", "title": "Individuo, alimentación, salud e higiene", "zh": "個人身心、健康醫療與飲食習慣",
                "grammar": ["Carta al director 報社投書寫作要訣：真實性、簡潔條理、客觀不謾罵、具時事性", "高分身體與健康慣用語：tener una salud de hierro、estar agobiado、reponer fuerzas、sentar bien/mal"],
                "regional": "內含西班牙與拉美多口音訪談素材，建議切換上方西／拉美聲線對照聆聽。",
                "samples": [
                    {"es": "A pesar del ritmo frenético de la ciudad, intenta cuidar su dieta con legumbres y frutos secos para reponer fuerzas.", "zh": "儘管都市步調緊湊，他仍透過豆類與堅果維持飲食以恢復元氣。"},
                    {"es": "Tras hacerse un esguince de tobillo, el especialista le recetó un antiinflamatorio y una semana de reposo.", "zh": "腳踝扭傷後，專科醫師開了消炎藥並叮囑休養一週。"}
                ]
            },
            {
                "id": "b2-u2", "no": "Examen 2", "title": "Trabajo, vivienda, economía e industria", "zh": "職場合約、居家修繕與金融理財",
                "grammar": ["Instancia al ayuntamiento 市政請願書規範：客觀陳述＋具體佐證＋正式結尾＋可行方案", "經濟與職場核心表達：cotizar a la Seguridad Social、estar por las nubes、pagar a plazos / al contado"],
                "regional": "留意西班牙常用 la nómina（薪資單）、estar en el paro（失業）、dar de alta/baja（開通／取消服務）。",
                "samples": [
                    {"es": "Aunque el precio de la vivienda está por las nubes, por fin consiguieron un contrato indefinido y un piso acogedor.", "zh": "雖然房價貴得離譜，他們總算拿到正職合約並找到溫馨公寓。"},
                    {"es": "Antes de reformar el ático, pidieron tres presupuestos y valoraron si convenía solicitar un préstamo bancario.", "zh": "翻修頂樓公寓前，他們請了三家估價並評估是否申請銀行貸款。"}
                ]
            },
            {
                "id": "b2-u3", "no": "Examen 3", "title": "Educación, ciencia y tecnología", "zh": "高教獎學金、科學研究與數位科技",
                "grammar": ["Carta de solicitud de beca 申請信四步驟：引起閱讀興趣 → 展現成績與亮點 → 促成面試 → 規範結尾標點", "結尾標點考點：第一人稱結尾加句號；無動詞結尾（Atentamente,）加逗號"],
                "regional": "西班牙學制：Bachillerato（高中）、Formación Profesional（技職 FP）、catear / suspender（不及格）。",
                "samples": [
                    {"es": "La falta de becas y contratos estables en los laboratorios explica la creciente fuga de cerebros hacia el extranjero.", "zh": "實驗室缺乏獎學金與穩定合約，正是人才加速外流的主因。"},
                    {"es": "A veces los nervios hacen que nos quedemos en blanco, pero una preparación constante garantiza buenos resultados.", "zh": "緊張偶爾會讓人腦袋空白，但持之以恆的準備能確保佳績。"}
                ]
            },
            {
                "id": "b2-u4", "no": "Examen 4", "title": "Ocio, compras y actividades artísticas", "zh": "影視演出、藝術文學、消費權益與運動",
                "grammar": ["正式電子郵件 vs. 傳統信函：結構相同且同採正式敬語，唯電郵上方免寫地點與日期", "消費與休閒慣用語：poner una reclamación、pasárselo en grande、estar pasado de moda、saltarse las reglas"],
                "regional": "櫥窗在西班牙稱 el escaparate，在拉美常稱 la vidriera。",
                "samples": [
                    {"es": "El estreno de la obra tuvo una banda sonora brillante y amplía enormemente el bagaje cultural del público.", "zh": "這齣戲的首演配樂精彩絕倫，大大豐富了觀眾的文化底蘊。"},
                    {"es": "Si un comercio incumple la garantía prometida, el consumidor tiene todo el derecho a poner una reclamación.", "zh": "若商家未履行保固承諾，消費者完全有權提出正式申訴。"}
                ]
            },
            {
                "id": "b2-u5", "no": "Examen 5", "title": "Información, medios de comunicación y sociedad", "zh": "新聞媒體、廣告行銷與網路通訊",
                "grammar": ["Reclamación por fallo en el servicio 服務申訴信三大要點：檢附證據、精確交代時間人名、立場堅定而有禮", "必背開場與收尾：El motivo de la presente carta es... / Les agradecería que me respondieran con la mayor brevedad posible."],
                "regional": "點擊連結在西班牙常用 pinchar en un enlace，拉美常用 hacer clic en un enlace。",
                "samples": [
                    {"es": "La libertad de prensa permite contrastar los datos y distinguir la información fiable de la prensa sensacionalista.", "zh": "新聞自由讓人們得以查證數據，區分可靠報導與煽情小報。"},
                    {"es": "Le adjunto el recibo y solicito que restablezcan la línea telefónica con la mayor brevedad posible.", "zh": "隨信附上收據，懇請貴公司儘速恢復我的電話線路。"}
                ]
            },
            {
                "id": "b2-u6", "no": "Examen 6", "title": "Política, temas sociales, religión y filosofía", "zh": "民主政治、司法正義與社會多元共處",
                "grammar": ["Carta de presentación 求職自薦信原則：針對每間單位客製、篇幅不超過一頁、段落精練、不手寫、結尾親簽", "公民與社會關鍵詞：convivencia、solidaridad、marginación、separación de poderes、dictar sentencia"],
                "regional": "西語世界重大文化節慶參考：Sanfermines（奔牛節）、romerías（朝聖慶典）。",
                "samples": [
                    {"es": "Una sociedad plural se fortalece cuando la convivencia se apoya en la tolerancia, la solidaridad y la igualdad ante la ley.", "zh": "當社會共處奠基於寬容、互助與法律平等時，多元社會就會更加穩固。"},
                    {"es": "Tras meses de deliberación, el tribunal dictó una sentencia firme que refuerza la protección de los derechos laborales.", "zh": "歷經數月審理，法院作出定讞判決以強化勞工權益保障。"}
                ]
            },
            {
                "id": "b2-u7", "no": "Examen 7 y pautas", "title": "Viajes, transportes, geografía y medio ambiente", "zh": "旅遊交通、自然地理與環境永續（附完整考場指南）",
                "grammar": ["Prueba 3 官方標準（150–180 字／80 分鐘）：強調連接詞、代名詞銜接與委婉禮貌策略（atenuación）", "環境永續核心詞：calentamiento global、efecto invernadero、placas fotovoltaicas、sequía、sobrepesca"],
                "regional": "西班牙公路區分免費快速道 autovía 與收費高速 autopista；圓環為 rotonda（拉美常稱 glorieta）。",
                "samples": [
                    {"es": "La instalación de placas fotovoltaicas y el ahorro energético resultan clave para frenar el calentamiento global.", "zh": "安裝太陽能板與節能減碳是遏止全球暖化的關鍵。"},
                    {"es": "Aunque la aerolínea extravió nuestro equipaje al facturar, disfrutamos de un itinerario inolvidable por la costa.", "zh": "雖然航空公司在托運時弄丟了我們的行李，我們仍在海岸線度過難忘旅程。"}
                ]
            }
        ]
    },
    {
        "id": "dele-c1",
        "level": "C1",
        "title": "NUEVO DELE C1: Modelos completos del examen",
        "author": "Ramón Díez Galán",
        "pages": 174,
        "summary": "高階 C1 精熟備考全書，涵蓋 C1 應試策略、8 大類高階論證連接詞、14 項 C1/C2 核心語法、4 回完整模擬考（每回附專屬 C1 詞彙定義與動詞實戰練習）、總詞彙表及推薦信高分範文。",
        "vocabLink": "vocab.html#c1",
        "grammarLink": "grammar.html#c1",
        "deleLink": "dele.html#c1",
        "examLink": "exam.html#c1",
        "units": [
            {
                "id": "c1-m0", "no": "Consejos C1", "title": "Estrategias, conectores y gramática clave", "zh": "C1 應試總攻略、八大連接詞與四維口說評分",
                "grammar": ["口說四維評分：Coherencia（連貫組織）、Fluidez（流暢自然）、Corrección（全時態精準）、Alcance（高階詞彙與慣用語廣度）", "八大類 C1 連接詞：Aditivos（más aún）、Consecutivos（de ahí que + 虛擬式）、Contraargumentativos（ahora bien）、Justificativos（en virtud de）、Recapitulativos（en resumidas cuentas）", "兩欄式口說大綱法：左欄列關鍵詞，右欄列急救連接詞（¿Y por qué digo esto? / A modo de conclusión）"],
                "regional": "C1 容許視語境自然運用慣用語（la mar de divertido / la tira de grande），但須嚴格區分正式書信與部落格語體。",
                "samples": [
                    {"es": "El proyecto cuenta con un respaldo amplio; ahora bien, conviene evaluar su viabilidad financiera a largo plazo.", "zh": "這項計畫獲得廣泛支持；然而話雖如此，仍須評估其長期財務可行性。"},
                    {"es": "En resumidas cuentas, la fluidez y la precisión léxica se consolidan leyendo prensa y debatiendo sobre temas complejos.", "zh": "簡而言之，唯有透過閱讀報刊與思辨複雜議題，才能扎實建立流暢度與詞彙精準度。"}
                ]
            },
            {
                "id": "c1-m1", "no": "Modelo 1", "title": "Sociedad, educación, cine y brecha académica", "zh": "醫學說明、科學報導、影評／推薦信與學術性別落差",
                "grammar": ["高階動詞實戰：convalidar（學歷認證）、sancionar（處分）、oponerse a（反對）、catar（品鑑）、tiritar（發抖）", "正式推薦信結構（p.168 範文）：介紹雙方關係 → 專業與語言亮點 → 共事評價 → 主動提供聯繫"],
                "regional": "包含西班牙與美洲多國合作錄音背景，適合雙口音切換訓練。",
                "samples": [
                    {"es": "Estoy convencido de que encajaría a la perfección en su empresa, puesto que actúa siempre con rigor y diligencia.", "zh": "我深信他能完美融入貴公司，因為他行事向來嚴謹且勤勉盡責。"},
                    {"es": "Si el funcionario hubiera sellado correctamente el documento, no habrían rechazado nuestra solicitud por negligencia.", "zh": "如果承辦人員當時正確蓋了章，我們的申請就不會因疏忽遭到退回。"}
                ]
            },
            {
                "id": "c1-m2", "no": "Modelo 2", "title": "Trabajo, medios, consumo vegetal y migración", "zh": "職場權益、數據趨勢、婚禮申訴信與 Tapachula 移民危機",
                "grammar": ["C1 職場高頻詞：asalariado、precario、ostentar un cargo、excedencia、subsidio、prórroga、retribución", "數據評析句型：Tal y como nos muestran los datos del estudio... / desempeñar un papel fundamental"],
                "regional": "Modelo 2 口說報導聚焦墨西哥南部邊境 Tapachula，展現拉美當代社會新聞語彙。",
                "samples": [
                    {"es": "La nueva medida agilizará todo el proceso administrativo y permitirá desempeñar las tareas con mayor eficiencia.", "zh": "這項新措施將加速整個行政流程，讓團隊更有效率地履行職責。"},
                    {"es": "El factor emocional desempeña un papel fundamental durante los debates públicos sobre políticas migratorias.", "zh": "在針對移民政策的公共辯論中，情緒因素往往扮演著關鍵角色。"}
                ]
            },
            {
                "id": "c1-m3", "no": "Modelo 3", "title": "Justicia, salud clínica y sostenibilidad", "zh": "司法實務、臨床醫療、航空市場分析與地中海永續燈塔",
                "grammar": ["醫療與司法高階詞：recaída、inflamación、prótesis、antecedentes、aval、vertedero、autosuficiencia", "C1 虛擬式實戰：No creo que desembolsen esa suma / Nos alegró que la medicina aliviara su sufrimiento"],
                "regional": "Modelo 3 聚焦西班牙穆爾西亞海岸光電與海水淡化實踐，富含環保科技術語。",
                "samples": [
                    {"es": "Este proyecto aspira a convertirse en un faro de sostenibilidad mediante la autosuficiencia energética e hídrica.", "zh": "這項計畫致力透過能源與水資源自給自足，成為永續發展的燈塔。"},
                    {"es": "Nos alegró muchísimo que el nuevo tratamiento aliviara sus síntomas sin provocar ninguna recaída.", "zh": "新療程緩解了他的症狀且未引發復發，令我們欣慰不已。"}
                ]
            },
            {
                "id": "c1-m4", "no": "Modelo 4 + Glosario", "title": "Empresa, finanzas, geopolítica y glosario C1", "zh": "交通企業金融、托兒所抗議信、尼羅河大壩衝突與 C1 總詞庫",
                "grammar": ["Glosario General 六大核心域：自然災害、科技、社會問題、健康醫療、民調研究、總體經濟", "C1 財經法律動詞：infringir la ley、devaluarse、difundir rumores、cosechar resultados、dimitir"],
                "regional": "涵蓋地緣政治與跨國水資源協商語彙，全方位鍛鍊 C1 宏觀論述力。",
                "samples": [
                    {"es": "Le advertí varias veces de que no infringiera la normativa, de ahí que ahora deba afrontar una sanción severa.", "zh": "我多次警告他不要違規，正因如此他現在必須面臨嚴厲處分。"},
                    {"es": "El envejecimiento de la población y la brecha salarial exigen reformas valientes respaldadas por datos verídicos.", "zh": "人口老化與薪資落差需要以真實數據為基礎的大膽改革。"}
                ]
            }
        ]
    }
]


def main():
    lv_order = {"A1": 0, "A2": 1, "B1": 2, "B2": 3, "C1": 4, "C2": 5}
    all_books = sorted(BOOKS_CATALOG + NEW_BOOKS_CATALOG, key=lambda b: lv_order.get(b["level"], 9))

    # 1. Write books.json
    books_path = DATA_DIR / "books.json"
    books_path.write_text(json.dumps(all_books, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # 2. Merge vocabulary into vocab.json (deduplicating cleanly, preserving all existing entries)
    vocab_path = DATA_DIR / "vocab.json"
    vocab = json.loads(vocab_path.read_text(encoding="utf-8"))
    by_norm = {norm_head(w["e"]): w for w in vocab}

    added_counts = {"A1": 0, "A2": 0, "B1": 0, "B2": 0, "C1": 0, "C2": 0}
    tagged_existing = 0
    for src_list in (A1_BOOK_VOCAB, A2_BOOK_VOCAB, B1_BOOK_VOCAB, B2_BOOK_VOCAB, C1_BOOK_VOCAB, C2_BOOK_VOCAB):
        for es, pos, zh, lv, wk, cat, ex, exz, note in src_list:
            k = norm_head(es)
            bk_tag = cat.split(" ")[0] + " " + cat.split(" ")[1] if " " in cat else cat
            if k in by_norm:
                if not by_norm[k].get("bk"):
                    by_norm[k]["bk"] = bk_tag
                    tagged_existing += 1
                continue
            entry = {
                "e": es,
                "r": pos,
                "m": zh,
                "l": lv,
                "w": wk,
                "c": cat,
                "bk": bk_tag,
                "x": ex,
                "xz": exz,
                "n": note,
            }
            vocab.append(entry)
            by_norm[k] = entry
            added_counts[lv] = added_counts.get(lv, 0) + 1

    vocab_path.write_text(json.dumps(vocab, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # 3. Merge grammar into grammar.json
    gram_path = DATA_DIR / "grammar.json"
    gram = json.loads(gram_path.read_text(encoding="utf-8"))
    existing_gids = {g["id"] for g in gram["cards"]}
    added_g = 0
    for g in A1_BOOK_GRAMMAR + C1_BOOK_GRAMMAR + EXTRA_GRAMMAR_CARDS:
        if g["id"] not in existing_gids:
            gram["cards"].append(g)
            existing_gids.add(g["id"])
            added_g += 1

    gram.setdefault("cloze", {})
    for lv_k in ("A1", "A2", "B1", "B2", "C1", "C2"):
        gram["cloze"].setdefault(lv_k, [])

    cloze_batches = [("A1", A1_BOOK_CLOZE), ("C1", C1_BOOK_CLOZE)] + list(EXTRA_CLOZE.items())
    for lv_k, items in cloze_batches:
        seen_q = {x["q"] for x in gram["cloze"][lv_k]}
        for q in items:
            if q["q"] not in seen_q:
                gram["cloze"][lv_k].append(q)
                seen_q.add(q["q"])

    con_q = {x["q"] for x in gram.get("contrast", [])}
    for c in C1_CONTRAST + C2_CONTRAST:
        if c["q"] not in con_q:
            gram["contrast"].append(c)
            con_q.add(c["q"])

    gram_path.write_text(json.dumps(gram, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # 4. Merge graded A1..C2 exam tasks into dele.json
    dele_path = DATA_DIR / "dele.json"
    dele = json.loads(dele_path.read_text(encoding="utf-8"))
    for t in dele["tasks"]:
        if not t.get("l"):
            t["l"] = "B2"
        if not t.get("src"):
            t["src"] = "DELE B2・核心題庫"
    existing_tids = {t["id"] for t in dele["tasks"]}
    added_t = 0
    for t in A1_B2_DELE_TASKS + C1_DELE_TASKS + EXTRA_DELE_TASKS:
        if t["id"] not in existing_tids:
            dele["tasks"].append(t)
            existing_tids.add(t["id"])
            added_t += 1
    part_order = {"write": 0, "speak": 1}
    dele["tasks"].sort(key=lambda t: (lv_order.get(t.get("l", "B2"), 9), part_order.get(t.get("part", "write"), 9), t["id"]))
    dele_path.write_text(json.dumps(dele, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # 5. Recalculate meta.json
    meta_path = DATA_DIR / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    v_counts = {lv: sum(1 for w in vocab if w.get("l") == lv) for lv in ("A1", "A2", "B1", "B2", "C1", "C2")}
    g_counts = {lv: sum(1 for g in gram["cards"] if g.get("l") == lv) for lv in ("A1", "A2", "B1", "B2", "C1", "C2")}
    meta["vocab"] = v_counts
    meta["grammar"] = g_counts
    meta["cloze"] = sum(len(arr) for arr in gram["cloze"].values())
    meta["contrast"] = len(gram["contrast"])
    meta["books"] = len(all_books)
    meta["book_units"] = sum(len(b["units"]) for b in all_books)
    meta["dele_tasks"] = len(dele["tasks"])
    exams_path = DATA_DIR / "exams.json"
    if exams_path.exists():
        exams_data = json.loads(exams_path.read_text(encoding="utf-8"))
        ex_list = exams_data.get("exams", []) if isinstance(exams_data, dict) else exams_data
        meta["exams"] = len(ex_list)
        meta["exam_questions"] = sum(len(e.get("questions", [])) for e in ex_list)
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    print("Imported all 6 DELE textbooks (A1–C2) successfully!")
    print("  New vocab added   :", added_counts, f"(tagged {tagged_existing} existing)")
    print("  Total vocab by lv :", v_counts, "sum =", sum(v_counts.values()))
    print("  Total gram by lv  :", g_counts, "sum =", sum(g_counts.values()), "cloze =", meta["cloze"], "contrast =", meta["contrast"])
    print("  Total DELE tasks  :", meta["dele_tasks"], f"(+{added_t} new)")
    print("  Books catalog     :", meta["books"], "books /", meta["book_units"], "units")
    if "exams" in meta:
        print("  Exams catalog     :", meta["exams"], "sets /", meta["exam_questions"], "questions")


if __name__ == "__main__":
    main()
