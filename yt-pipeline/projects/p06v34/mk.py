import json, os
# (label, cap, preferred still key or None, [film ranges], text). If still exists it is prepended.
L = 'TODOS LOS TÉS'
S = [
 (L,'','S1',['SC@40-130','AT@20-110'],
  'Hay tés que se beben hirviendo y tés que se sirven con hielo, tés que se guardan años como un buen vino, tés que se baten con un pincel de bambú y tés que llevan perlas de tapioca. Después del agua, es la bebida más consumida del mundo. Hoy vamos a recorrer todos los tipos de té, explicados.'),
 (L,'',None,['DJ@20-110','KY@30-120'],
  'Lo que vas a ver son películas reales de otras épocas: plantaciones de Darjeeling en 1930, la isla de Ceilán en los años treinta y cincuenta, casas de té de Kioto en 1946 y comerciales de té de los años sesenta, junto con fotografías libres de Wikimedia Commons. Pero primero, una pregunta: ¿qué es el té?'),
 # WHAT IS TEA
 ('¿QUÉ ES EL TÉ?','CAMELLIA SINENSIS',None,['DJ@110-200','SC@130-220'],
  'El té de verdad se prepara con las hojas de un solo arbusto: la Camellia sinensis, una planta de hoja perenne originaria de la frontera entre el suroeste de China, el noreste de la India y el norte de Birmania. Tiene un efecto estimulante, sobre todo por su cafeína. Y hay dos variedades principales: la china, de hoja pequeña, y la de Assam, de hoja grande.'),
 ('¿QUÉ ES EL TÉ?','LA LEYENDA DE SHENNONG',None,['SC@220-310','KY@120-210'],
  'Las leyendas chinas atribuyen la invención del té al mítico emperador Shennong, en el año 2737 antes de Cristo. Pero la prueba física más antigua se encontró en 2016, en la tumba del emperador Jing de Han, en Xi’an: los emperadores Han ya bebían té en el siglo segundo antes de Cristo. Y un médico llamado Hua Tuo escribió sobre él en el siglo tercero.'),
 ('¿QUÉ ES EL TÉ?','SEIS TIPOS',None,['DJ@230-320','SC@310-400'],
  'Todos los tés vienen de la misma planta. Lo que los hace distintos es cómo se procesan las hojas después de cortarlas. Hay por lo menos seis tipos: el verde, que no se marchita ni se oxida; el amarillo; el blanco; el oolong, parcialmente oxidado; el negro, totalmente oxidado; y el oscuro, que además se fermenta. Vamos uno por uno.'),
 # BLACK
 ('TÉ NEGRO','EL TÉ ROJO','S1',['SC@400-490','DJ@240-330'],
  'Empezamos con el té negro, el más oxidado de todos y, por lo general, el de sabor más fuerte. En China no se llama negro, sino hong cha, té rojo, por el color de las hojas oxidadas. Y mientras el té verde pierde su sabor en un año, el negro lo conserva por años. Por eso fue siempre una mercancía perfecta para el comercio.'),
 ('TÉ NEGRO','LADRILLOS DE TÉ',None,['SC@490-580','CE@30-120'],
  'Tan perfecta, que en Mongolia, el Tíbet y Siberia los ladrillos de té negro prensado funcionaron como una especie de moneda hasta bien entrado el siglo diecinueve. Muchos tés negros llevan el nombre de la región donde se cultivan, como el Keemun, de la provincia china de Anhui, o el Lapsang souchong, que se seca sobre fuego de pino y tiene un fuerte sabor ahumado.'),
 ('TÉ DE ASSAM','LA REGIÓN MÁS GRANDE','S15',['CE@120-210','SC@580-670'],
  'El té de Assam es un té negro de la región de Assam, en la India, hecho con la variedad de hoja grande. Assam es la región productora de té más grande del mundo, a ambos lados del río Brahmaputra, con lluvias torrenciales y un calor que crea un clima de invernadero. De ahí su sabor malteado y fuerte, y por eso se usa en los tés de desayuno.'),
 ('TÉ DE DARJEELING','AL PIE DEL HIMALAYA','S14',['DJ@400-490','DJ@20-110'],
  'Y del otro extremo de la India viene el Darjeeling. En 1841, Archibald Campbell llevó semillas de té chino de la región de Kumaon y experimentó plantándolas en Darjeeling. El jardín de té de Alubari se abrió en 1856, y así empezó la producción. Desde 2004, el nombre Darjeeling es una indicación geográfica registrada.'),
 ('TÉ DE DARJEELING','LAS COSECHAS',None,['DJ@110-200','CE@210-300'],
  'Las hojas se cosechan de marzo a noviembre, arrancando solo las dos hojas de arriba y el brote. La primera cosecha da un té ligero y floral. Y la segunda tiene un aroma a uva moscatel, que aparece después de que la planta es atacada por pequeños insectos. Estas imágenes, por cierto, se filmaron en Darjeeling en 1930.'),
 # GREEN
 ('TÉ VERDE','SIN OXIDAR','S2',['KY@210-300','SC@670-760'],
  'El té verde se hace con hojas que no pasan por el marchitado ni la oxidación que crean el oolong y el té negro. Se originó en China a finales del primer milenio antes de Cristo. Un libro escrito por Lu Yu durante la dinastía Tang, El clásico del té, se considera fundamental en su historia. Y en 1211 el monje zen Eisai escribió en Japón sobre el té y la salud.'),
 ('TÉ VERDE','80 POR CIENTO',None,['KY@300-390','SD@30-120'],
  'Si se deja reposar demasiado tiempo o en agua demasiado caliente, suelta taninos y se vuelve amargo. En 2013 se produjeron en el mundo alrededor de un millón setecientas mil toneladas de té verde, y para 2015 China tenía el ochenta por ciento del mercado mundial. Ese año, Estados Unidos fue el mayor importador de té verde chino.'),
 ('MATCHA','EL TÉ EN POLVO','S6',['KY@390-480','AT@110-200'],
  'El matcha es té verde molido en un polvo finísimo, hecho con hojas cultivadas a la sombra, lo que le da su verde brillante y su sabor umami. Durante la dinastía Song, en China, el té se molía y se batía con agua caliente, y ese método lo llevó a Japón el monje Eisai alrededor de 1191. Mientras en China la costumbre se fue perdiendo, en Japón siguió creciendo.'),
 ('MATCHA','LA CEREMONIA DEL TÉ','S17',['KY@480-570','KY@570-660'],
  'En el siglo dieciséis, los agricultores japoneses perfeccionaron el cultivo a la sombra. Y el maestro Sen no Rikyū convirtió la ceremonia del té en un arte: redefinió la casa de té, el jardín, los utensilios y hasta los tazones, rústicos e imperfectos. Sus bisnietos fundaron las escuelas Omotesenke, Urasenke y Mushakōjisenke, que existen hasta hoy.'),
 ('MATCHA','KIOTO, 1946',None,['KY@660-750','KY@750-840'],
  'Estas imágenes de Kioto se filmaron en 1946, e incluyen casas de té de la ciudad y a una familia en su comida, con el padre tomando té. Hoy el matcha se usa también para dar sabor y color a mochis, fideos soba, helados y lattes, y desde 2018 China ha impulsado su producción en masa en la provincia de Guizhou.'),
 # OOLONG
 ('OOLONG','EL DRAGÓN NEGRO','S3',['SC@760-850','SD@120-210'],
  'El oolong es un té chino semioxidado. Sus hojas se marchitan bajo el sol fuerte y se dejan oxidar un poco antes de enrollarlas, y esa oxidación puede ir del ocho al ochenta y cinco por ciento según la variedad. Su nombre significa dragón negro. Por eso puede saber dulce y afrutado, tostado y espeso, o fresco y floral.'),
 ('OOLONG','LA GRAN TÚNICA ROJA',None,['SD@210-300','CE@300-390'],
  'Los oolong más famosos y caros vienen de las montañas Wuyi, en la provincia de Fujian, como el Da Hong Pao, la gran túnica roja. Otro muy conocido es el Tieguanyin, la diosa de hierro de la misericordia. Y en Fujian se prepara con la ceremonia gongfu, que suele usar teteras pequeñas de barro de Yixing.'),
 # WHITE
 ('TÉ BLANCO','LOS PELITOS PLATEADOS','S4',['SD@300-390','DJ@230-320'],
  'El té blanco es el más cercano al estado natural de la planta: no se enrolla ni se oxida. A pesar de su nombre, una vez preparado es amarillo pálido. El nombre viene de los finos pelitos blancos y plateados de los brotes sin abrir. Se produce sobre todo en la provincia china de Fujian, y es posible que apareciera publicado en inglés por primera vez en 1876.'),
 # PU'ER
 ('PU’ER','EL TÉ QUE SE FERMENTA','S5',['SD@390-480','CE@390-480'],
  'El pu’er es un té fermentado de la provincia de Yunnan. Casi todos los tés que llamamos fermentados en realidad solo se oxidan por sus propias enzimas, pero el pu’er sí fermenta de verdad, gracias a mohos, bacterias y levaduras. Muchas veces se prensa en tortas o ladrillos, y se puede guardar y dejar madurar con los años, como el vino.'),
 ('PU’ER','CRUDO Y MADURO',None,['SD@480-570','SC@40-130'],
  'Hay dos estilos: el crudo, que se deja envejecer lentamente, y el maduro, que pasa por una fermentación acelerada. Ese proceso lo desarrolló en 1973 la fábrica de té de Kunming, y luego lo adoptó la de Menghai. Algunos tradicionalistas todavía discuten si el pu’er maduro es tan legítimo como el que se añeja durante años.'),
 # EARL GREY
 ('EARL GREY','LA BERGAMOTA','S7',['AT@200-290','SD@570-660'],
  'El Earl Grey es una mezcla de té negro aromatizada con aceite de bergamota, un cítrico. La referencia más antigua al té con bergamota es de 1824, y en esa época se usaba para mejorar tés de baja calidad. En 1837 incluso se acusó a una empresa de añadir bergamota en secreto para vender su té como si fuera de primera.'),
 ('EARL GREY','¿Y EL CONDE?',None,['AT@290-380','SC@130-220'],
  'Se dice que el nombre viene de Charles Grey, segundo conde Grey, primer ministro británico en la década de 1830. Una leyenda cuenta que un mandarín chino se lo regaló en 1803 porque uno de sus hombres salvó a su hijo de ahogarse. Pero la historia parece inventada: Lord Grey nunca viajó a China, y allá no se aromatizaba el té con bergamota.'),
 # MASALA CHAI
 ('MASALA CHAI','CHA, TÉ Y CHAI',None,['CE@480-570','DJ@240-330'],
  'Casi todas las palabras para té en el mundo vienen del chino, en tres grupos: te, cha y chai. Cha llegó al inglés con los portugueses en la década de 1590, y tea, con los holandeses en el siglo diecisiete. Chai viajó por la Ruta de la Seda hasta Persia. Y el masala chai es té negro hervido con leche, azúcar y especias aromáticas.'),
 ('MASALA CHAI','EL PLAN BRITÁNICO',None,['CE@570-660','SC@220-310'],
  'En la India el té silvestre crecía en Assam desde la antigüedad, pero se usaba como medicina. En los años treinta del siglo diecinueve, los británicos quisieron romper el monopolio chino. En 1870 más del noventa por ciento del té que se bebía en Gran Bretaña era chino; para 1900 era apenas el diez por ciento, y la mayor parte venía de la India y de Ceilán.'),
 ('MASALA CHAI','EL CHAIWALA',None,['CE@660-750','CE@750-840'],
  'Pero los indios casi no tomaban té. A principios del siglo veinte, la Asociación India del Té lanzó una campaña para que fábricas, minas y talleres dieran descansos para el té a sus trabajadores, y apoyó a los vendedores independientes, los chaiwalas, en las estaciones de tren. Así el té se volvió la bebida de todos los días.'),
 # CEYLON film
 ('CEILÁN','SONG OF CEYLON, 1934',None,['SC@310-400','SC@490-580'],
  'Ceilán, la actual Sri Lanka, se volvió otra gran región del té. Estas imágenes son de Song of Ceylon, una película británica de 1934. Hoy los cuatro mayores productores de té del mundo son China, India, Kenia y Sri Lanka, y juntos hacen el ochenta y uno por ciento de todo el té.'),
 # EUROPE
 ('EL TÉ EN EUROPA','DE MACAO A LONDRES','S18',['AT@380-460','SC@580-670'],
  'Los portugueses llevaron el té a Europa en el siglo dieciséis, y el primer cargamento europeo registrado fue holandés, en 1607. En Londres se vendía en una cafetería en 1657, y Samuel Pepys lo probó en 1660. Y cuando Catalina de Braganza se casó con Carlos II en 1662, llevó la costumbre de tomar té a la corte inglesa.'),
 ('EL TÉ EN EUROPA','CON LECHE',None,['AT@20-110','SD@660-750'],
  'La primera mención de echarle leche al té en Europa es de 1680, de la escritora francesa Madame de Sévigné. Los tés que se toman con leche suelen ser negros y fuertes, como el Assam. Y hoy Irlanda es, después de Turquía, el país que más té toma por persona: entre dos punto siete y cuatro kilos al año.'),
 ('EL MOTÍN DEL TÉ','BOSTON, 1773',None,['SD@750-840','AT@110-200'],
  'El té incluso ayudó a empezar una revolución. El 16 de diciembre de 1773, en Boston, miembros de los Hijos de la Libertad, disfrazados de indígenas, abordaron un barco y tiraron al puerto unos trescientos cuarenta cofres de té de la Compañía Británica de las Indias Orientales, en protesta contra la Ley del Té. Menos de dos años después empezó la guerra de independencia.'),
 # ICED TEA
 ('TÉ HELADO','1904','S13',['SL@5-58','LP@3-57'],
  'En Estados Unidos, el té helado es el ochenta y cinco por ciento de todo el té que se toma. Empezó a aparecer en la década de 1860, en los setenta ya era común, y su popularidad se disparó cuando Richard Blechynden lo presentó en la Feria Mundial de San Luis, en 1904. Y estos son comerciales de té de aquellos años: Salada, de 1960, y el té instantáneo de Lipton, de 1964.'),
 ('TÉ DULCE','EL SUR','S13',['LP@3-57','SL@5-58'],
  'En el sur de Estados Unidos se toma el sweet tea, té negro muy endulzado y casi siempre helado, que puede llegar a tener el doble de azúcar que una Coca-Cola. La receta más antigua conocida está en el libro Housekeeping in Old Virginia, de Marion Cabell Tyree, de finales de la década de 1870, y curiosamente usaba té verde.'),
 ('TÉ HELADO','ARNOLD PALMER',None,['LP@3-57','AT@200-290'],
  'Y desde finales de los sesenta se popularizó una mezcla de té helado con limonada, que el golfista Arnold Palmer pidió en Palm Beach, Florida. Por eso hoy se llama Arnold Palmer, aunque él mismo prefería dos partes de té por una de limonada. El té embotellado, por cierto, lo lanzó en 1969 una empresa de Indonesia.'),
 # TEA BAG
 ('LA BOLSITA DE TÉ','1903','S19',['AT@290-380','LP@3-57'],
  'Y no podía faltar la bolsita de té. En 1903, Roberta Lawson y Mary McLaren, de Milwaukee, obtuvieron una patente para un porta hojas de té. Hacia 1908, el importador neoyorquino Thomas Sullivan enviaba su té en bolsitas de seda por todo el mundo. Una leyenda dice que la idea era que los clientes sacaran el té, pero les resultó más fácil prepararlo con la bolsa. La primera máquina empaquetadora llegó en 1929.'),
 # BUBBLE TEA
 ('TÉ DE BURBUJAS','TAIWÁN, AÑOS 80','S12',['SL@5-58','CE@840-895'],
  'El té de burbujas, o boba, es un té con leche y perlas de tapioca masticables. Nació en Taiwán en los años ochenta, y dos casas de té se disputan su invención: Chun Shui Tang, en Taichung, en 1987, y Hanlin, en Tainan, en 1986. Pelearon en los tribunales, y en 2019 un fallo decidió que el té de burbujas no se podía patentar.'),
 ('TÉ DE BURBUJAS','BOBA',None,['AT@380-460','SD@840-895'],
  'Los dos sabores más populares son el té negro y el té verde con leche y perlas. Llegó a Estados Unidos en los años noventa, donde se le llama boba, y en la década de 2010 se volvió un símbolo de identidad para la comunidad asiático-estadounidense. Eso sí, suele tener mucha azúcar y muchas calorías.'),
 # HERBAL
 ('LAS TISANAS','NO SON TÉ','S9',['DJ@400-490','KY@840-895'],
  'Y ahora, las bebidas que llamamos té pero que técnicamente no lo son: las tisanas o infusiones de hierbas. No se hacen con la Camellia sinensis, sino con hierbas, especias, flores u otras plantas, y casi ninguna tiene cafeína. La más famosa es la manzanilla, de la familia de las margaritas, cuyo nombre viene del griego a través del latín y el francés.'),
 ('LAS TISANAS','ROOIBOS','S11',['SC@670-760','DJ@20-110'],
  'El rooibos, que en afrikáans significa arbusto rojo, crece en la región montañosa de Cederberg, al norte de Ciudad del Cabo, en Sudáfrica, y es el único lugar donde se cultiva. Sus hojas se oxidan al sol, y eso le da su color rojizo. No tiene cafeína, y desde principios de este siglo se volvió popular en todo el mundo.'),
 ('YERBA MATE','LA HIERBA DEL MATE','S10',['SC@760-850','CE@30-120'],
  'La yerba mate es una planta de Sudamérica, de la familia del acebo. Los guaraníes y algunos pueblos tupíes ya la cultivaban y la bebían antes de la llegada de los europeos, y los jesuitas la convirtieron en un gran negocio. La palabra mate viene del quechua, y significa recipiente para beber: es la calabaza en la que se sirve.'),
 ('YERBA MATE','MATE Y TERERÉ',None,['SD@30-120','KY@30-120'],
  'Se toma sobre todo en Paraguay, Argentina, Uruguay, el sur de Brasil y el sur de Chile. Caliente se llama mate, y frío, tereré. Y gracias a los inmigrantes sirios que llegaron a Argentina en el siglo diecinueve, también se volvió popular en partes de Siria y el Líbano, donde se importa desde Paraguay y Argentina.'),
 ('TÉ DE MENTA','MAGREB','S16',['SD@120-210','AT@20-110'],
  'Y en el norte de África se toma el té de menta magrebí: té verde gunpowder con hojas de hierbabuena y azúcar. Los británicos llevaron el té gunpowder a Marruecos y Argelia en los siglos dieciocho y diecinueve. Allí es el centro de la vida social: se ofrece a los invitados como señal de hospitalidad, y casi siempre se sirven por lo menos tres vasos.'),
 # epilogue
 (L,'','S1',['SC@850-895','DJ@420-505'],
  'Negro, Assam, Darjeeling, verde, matcha, oolong, blanco, pu’er, Earl Grey, masala chai, té con leche, té helado, té dulce, la bolsita, el té de burbujas, la manzanilla, el rooibos, el mate y el té de menta. Todo empezó con las hojas de un arbusto en las montañas de Asia, y hoy se bebe en cada rincón del planeta.'),
 (L,'',None,['KY@570-660','AT@380-460'],
  '¿Cuál es tu té favorito? ¿Lo tomas caliente, helado, con leche o con limón? ¿Y eres más de té o de café? Cuéntanos en los comentarios. Y si te gustó este recorrido por todos los tipos de té, suscríbete para no perderte el próximo.'),
]
out=[]
for lab,cap,st,films,txt in S:
    src=list(films)
    if st and os.path.exists(f'src/{st}_still.mp4'): src=[f'{st}@0-29']+src
    out.append(dict(src=src,label=lab,cap=cap,txt=txt))
json.dump(out,open('script.json','w'),ensure_ascii=False,indent=1)
print(len(out),sum(len(s['txt'].split()) for s in out),'stills used',sorted({s['src'][0].split('@')[0] for s in out if s['src'][0].startswith('S') and '_' not in s['src'][0] and s['src'][0][1].isdigit()}))
