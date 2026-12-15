// Generates fish-app/web/spanish/data/news.json (8 curated B1/B2 Spanish news broadcasts) & updates meta.json news stats.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const dataDir = path.resolve(__dirname, '..', '..', 'web', 'spanish', 'data');

const NEWS = [
  {
    d: '2026-12-15',
    l: 'B1',
    t: 'España amplía los abonos gratuitos de tren para fomentar el transporte sostenible',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '西班牙宣布延長近郊與中程火車免費／優惠月票政策，鼓勵通勤族少開私家車，過去一年已讓全國鐵路載客量成長逾兩成。',
    rp: 'Buenas noticias para los viajeros en España. El Ministerio de Transportes ha decidido ampliar los descuentos y abonos gratuitos en los trenes de cercanías y media distancia durante el próximo semestre. El objetivo principal es reducir el uso del coche particular en las grandes ciudades y ayudar a las familias frente al coste de la vida. Según los últimos datos oficiales, más de dos millones de usuarios han solicitado el abono este año, lo que ha evitado miles de toneladas de emisiones contaminantes. Sin embargo, varias asociaciones de pasajeros piden también mejorar la puntualidad y aumentar la frecuencia en las horas punta.',
    v: [
      { e: 'el abono', r: 'm.', m: '月票；定期票', j: 'B1' },
      { e: 'fomentar', r: 'v.', m: '推廣；鼓勵', j: 'B2' },
      { e: 'las cercanías', r: 'f.pl.', m: '近郊鐵路；市郊', j: 'B1' },
      { e: 'las emisiones', r: 'f.pl.', m: '排放量', j: 'B2' },
      { e: 'la puntualidad', r: 'f.', m: '準時；準點率', j: 'B1' },
      { e: 'la hora punta', r: 'f.', m: '尖峰時段', j: 'B1' }
    ],
    g: [
      { p: 'lo que + 動詞', ex: 'Más de dos millones de usuarios han solicitado el abono, lo que ha evitado miles de toneladas de emisiones.' },
      { p: 'pedir + inf.', ex: 'Varias asociaciones de pasajeros piden mejorar la puntualidad.' }
    ]
  },
  {
    d: '2026-12-15',
    l: 'B2',
    t: 'Universidades hispanohablantes crean una guía ética para el uso de la inteligencia artificial',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '多所西班牙與拉美大學聯合發布人工智慧教學倫理指南，不全面禁止 AI，而是要求學生透明標註輔助來源並強化口試評量。',
    rp: 'Un consorcio de cuarenta universidades de España y Latinoamérica ha presentado hoy una guía común sobre el uso responsable de la inteligencia artificial en la educación superior. En lugar de prohibir estas aplicaciones, el documento propone que los docentes enseñen a los estudiantes a verificar datos y detectar sesgos algorítmicos. Asimismo, se exigirá que cualquier trabajo académico indique con transparencia qué herramientas digitales se emplearon durante su elaboración. Cabe destacar que varias facultades ya están reforzando las presentaciones orales y los debates en clase para evaluar el pensamiento crítico auténtico del alumnado.',
    v: [
      { e: 'el consorcio', r: 'm.', m: '聯盟；聯合機構', j: 'B2' },
      { e: 'el docente', r: 'm.', m: '教師；授課者', j: 'B2' },
      { e: 'el sesgo', r: 'm.', m: '偏見；偏差', j: 'B2' },
      { e: 'la transparencia', r: 'f.', m: '透明度', j: 'B2' },
      { e: 'el pensamiento crítico', r: 'm.', m: '批判性思考', j: 'B2' },
      { e: 'el alumnado', r: 'm.', m: '全體學生', j: 'B2' }
    ],
    g: [
      { p: 'proponer que + 虛擬式', ex: 'El documento propone que los docentes enseñen a verificar datos.' },
      { p: 'Cabe destacar que', ex: 'Cabe destacar que varias facultades están reforzando las presentaciones orales.' }
    ]
  },
  {
    d: '2026-12-14',
    l: 'B1',
    t: 'Crece el interés por los cafés sin pantallas para desconectar del teléfono móvil',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '馬德里與巴塞隆納興起「無螢幕咖啡館」，週末限制使用筆電與手機，吸引想安靜看紙本書或與朋友專心聊天的民眾。',
    rp: 'En ciudades como Madrid y Barcelona están ganando popularidad las cafeterías libres de pantallas. En estos locales se invita a los clientes a guardar el teléfono móvil y el ordenador portátil durante el fin de semana para disfrutar de una conversación tranquila o leer un libro en papel. Los propietarios aseguran que al principio temían perder clientes, pero el resultado ha sido todo lo contrario: las mesas se llenan cada tarde. Muchos jóvenes explican que pasan toda la semana conectados por trabajo y necesitan un espacio acogedor donde descansar la vista y recuperar la calma.',
    v: [
      { e: 'la pantalla', r: 'f.', m: '螢幕', j: 'A2' },
      { e: 'desconectar', r: 'v.', m: '暫離數位；放鬆抽離', j: 'B1' },
      { e: 'el propietario', r: 'm.', m: '店主；所有人', j: 'B1' },
      { e: 'todo lo contrario', r: 'loc.', m: '恰恰相反', j: 'B1' },
      { e: 'acogedor', r: 'adj.', m: '溫馨舒適的', j: 'B1' },
      { e: 'la calma', r: 'f.', m: '平靜；冷靜', j: 'B1' }
    ],
    g: [
      { p: 'estar + gerundio（趨勢進行）', ex: 'Están ganando popularidad las cafeterías libres de pantallas.' },
      { p: 'se + 動詞（無人稱被動）', ex: 'En estos locales se invita a los clientes a guardar el teléfono.' }
    ]
  },
  {
    d: '2026-12-14',
    l: 'B2',
    t: 'La energía solar alcanza un récord histórico en la península ibérica',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '伊比利半島再生能源發電再創新高，太陽能與風能合計供應超過一半用電；專家指出下一步關鍵在於升級儲能電池與電網。',
    rp: 'La generación de electricidad mediante paneles solares ha batido un nuevo récord histórico en la península ibérica. Sumada a la energía eólica, las fuentes renovables han cubierto más del cincuenta y cinco por ciento de la demanda eléctrica nacional durante el último trimestre. No obstante, los expertos en transición energética advierten de que el principal reto ahora consiste en modernizar las redes de distribución e invertir en baterías de almacenamiento a gran escala. Solo así se podrá aprovechar la electricidad sobrante de los días soleados durante las noches de invierno.',
    v: [
      { e: 'batir un récord', r: 'loc.', m: '打破紀錄', j: 'B2' },
      { e: 'la energía eólica', r: 'f.', m: '風力發電', j: 'B2' },
      { e: 'la demanda', r: 'f.', m: '需求量', j: 'B2' },
      { e: 'advertir de que', r: 'v.', m: '警告；提醒', j: 'B2' },
      { e: 'el almacenamiento', r: 'm.', m: '儲存；儲能', j: 'B2' },
      { e: 'sobrante', r: 'adj.', m: '剩餘的；多出的', j: 'B2' }
    ],
    g: [
      { p: 'consistir en + inf.', ex: 'El principal reto consiste en modernizar las redes de distribución.' },
      { p: 'No obstante', ex: 'No obstante, los expertos advierten de que el reto es el almacenamiento.' }
    ]
  },
  {
    d: '2026-12-13',
    l: 'B1',
    t: 'Caminar treinta minutos al día reduce notablemente el estrés laboral',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '最新健康調查顯示，每天快走三十分鐘不只能改善睡眠與心血管健康，還能有效降低上班族的焦慮指數。',
    rp: 'Un estudio reciente realizado por médicos de familia confirma que caminar a paso ligero durante treinta minutos al día tiene efectos muy positivos sobre la salud física y mental. Las personas que mantienen este hábito sencillo duermen mejor, sienten menos ansiedad al terminar la jornada laboral y mejoran su capacidad de concentración. Los investigadores recomiendan aprovechar trayectos cotidianos, como bajarse una parada antes del metro o subir por las escaleras en lugar del ascensor. Además, caminar acompañado de un amigo o escuchando un pódcast hace que la rutina resulte mucho más agradable.',
    v: [
      { e: 'a paso ligero', r: 'loc.', m: '快步地', j: 'B1' },
      { e: 'la ansiedad', r: 'f.', m: '焦慮', j: 'B1' },
      { e: 'la jornada laboral', r: 'f.', m: '工作日；工時', j: 'B1' },
      { e: 'el trayecto', r: 'm.', m: '路程；通勤路線', j: 'B1' },
      { e: 'aprovechar', r: 'v.', m: '善加利用', j: 'B1' },
      { e: 'la rutina', r: 'f.', m: '日常作息', j: 'B1' }
    ],
    g: [
      { p: 'hacer que + 虛擬式', ex: 'Caminar escuchando un pódcast hace que la rutina resulte más agradable.' },
      { p: 'en lugar de', ex: 'Subir por las escaleras en lugar del ascensor.' }
    ]
  },
  {
    d: '2026-12-13',
    l: 'B2',
    t: 'El turismo rural bate marcas gracias a viajeros que buscan naturaleza y gastronomía local',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '避開擁擠大城市，越來越多旅客轉往鄉村慢旅並體驗在地農產與美食，為西班牙內陸小鎮帶來復甦與就業機會。',
    rp: 'Frente a la masificación de los destinos costeros tradicionales, el turismo rural vive su mejor momento en una década. Cada vez más viajeros prefieren alojarse en pequeños pueblos de montaña, practicar senderismo y degustar productos de kilómetro cero elaborados por artesanos locales. Este cambio de tendencia supone un impulso decisivo para la llamada España vaciada, ya que favorece la apertura de comercios y anima a emprendedores jóvenes a instalarse fuera de las capitales. Pese a este éxito, los alcaldes reclaman mejorar la conexión de internet de alta velocidad para consolidar el teletrabajo rural.',
    v: [
      { e: 'el turismo rural', r: 'm.', m: '鄉村旅遊', j: 'B1' },
      { e: 'el senderismo', r: 'm.', m: '健行；徒步旅行', j: 'B1' },
      { e: 'degustar', r: 'v.', m: '品嚐', j: 'B2' },
      { e: 'la tendencia', r: 'f.', m: '趨勢', j: 'B2' },
      { e: 'el emprendedor', r: 'm.', m: '創業者', j: 'B2' },
      { e: 'consolidar', r: 'v.', m: '鞏固；穩固', j: 'B2' }
    ],
    g: [
      { p: 'Frente a', ex: 'Frente a la masificación de la costa, el turismo rural vive su mejor momento.' },
      { p: 'Pese a', ex: 'Pese a este éxito, los alcaldes reclaman mejorar la conexión.' }
    ]
  },
  {
    d: '2026-12-12',
    l: 'B1',
    t: 'Las librerías independientes recuperan lectores jóvenes con clubes de lectura',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '獨立書店透過主題讀書會、作者見面會與社群推薦，成功吸引大量 20 歲世代回流購買紙本書。',
    rp: 'A pesar del auge de los libros electrónicos y las plataformas digitales, las librerías independientes de barrio han registrado un aumento constante de ventas entre lectores menores de treinta años. El secreto de su éxito reside en ofrecer algo que internet no puede imitar: recomendaciones personalizadas y un ambiente comunitario. Cada semana organizan clubes de lectura, presentaciones con autores locales y tardes de intercambio literario. Para muchos jóvenes lectores, visitar su librería favorita se ha convertido en un plan cultural imprescindible del fin de semana.',
    v: [
      { e: 'el auge', r: 'm.', m: '興起；熱潮', j: 'B2' },
      { e: 'la librería', r: 'f.', m: '書店（注意非圖書館！）', j: 'A2' },
      { e: 'residir en', r: 'v.', m: '在於；存在於', j: 'B2' },
      { e: 'el intercambio', r: 'm.', m: '交流；交換', j: 'B1' },
      { e: 'convertirse en', r: 'v.', m: '變成；成為', j: 'B1' },
      { e: 'imprescindible', r: 'adj.', m: '不可或缺的', j: 'B2' }
    ],
    g: [
      { p: 'A pesar de + 名詞', ex: 'A pesar del auge de los libros electrónicos, las librerías han crecido.' },
      { p: 'convertirse en', ex: 'Visitar la librería se ha convertido en un plan imprescindible.' }
    ]
  },
  {
    d: '2026-12-12',
    l: 'B2',
    t: 'México y España impulsan proyectos conjuntos de cine y series en español',
    u: 'https://spanish.todaiinews.com/news?hl=zh',
    s: '墨西哥與西班牙影視產業擴大合拍計畫，結合多國口音與跨文化劇本，帶動全球串流平台西語影劇熱潮。',
    rp: 'Productoras audiovisuales de México, España y Colombia han firmado un acuerdo de coproducción para impulsar películas y series originales en lengua española. Gracias a las plataformas internacionales de vídeo bajo demanda, las historias rodadas en español llegan hoy a cientos de millones de hogares en todo el mundo. Los directores destacan que mezclar actores de distintos países enriquece los diálogos y acerca la diversidad de acentos del mundo hispanohablante al público global. Asimismo, este fenómeno ha disparado el interés de estudiantes extranjeros que utilizan las series como herramienta cotidiana para mejorar su comprensión auditiva.',
    v: [
      { e: 'la coproducción', r: 'f.', m: '聯合製作；合拍', j: 'B2' },
      { e: 'rodar', r: 'v.', m: '拍攝（電影／劇集）', j: 'B2' },
      { e: 'enriquecer', r: 'v.', m: '豐富；使充實', j: 'B2' },
      { e: 'la diversidad', r: 'f.', m: '多樣性', j: 'B2' },
      { e: 'disparar', r: 'v.', m: '使暴增；大幅推升', j: 'B2' },
      { e: 'la comprensión auditiva', r: 'f.', m: '聽力理解', j: 'B1' }
    ],
    g: [
      { p: 'Gracias a', ex: 'Gracias a las plataformas, las historias en español llegan a todo el mundo.' },
      { p: 'Asimismo', ex: 'Asimismo, este fenómeno ha disparado el interés de los estudiantes.' }
    ]
  }
];

fs.writeFileSync(path.join(dataDir, 'news.json'), JSON.stringify(NEWS), 'utf8');
const metaPath = path.join(dataDir, 'meta.json');
const meta = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
const days = [...new Set(NEWS.map(a => a.d))].sort();
meta.news_days = days.length;
meta.news_words = NEWS.reduce((s, a) => s + a.v.length, 0);
meta.news_latest = days[days.length - 1] || '';
fs.writeFileSync(metaPath, JSON.stringify(meta), 'utf8');
console.log(`Generated news.json: ${NEWS.length} curated broadcasts (${meta.news_days} days, ${meta.news_words} vocab words), latest=${meta.news_latest}`);
