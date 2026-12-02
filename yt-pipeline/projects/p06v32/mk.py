import json, os
# each segment: (label, cap, preferred still key or None, [film ranges], text). If the still clip exists it replaces the first film range.
L = 'TODAS LAS SALSAS'
S = [
 (L,'',None,['MS@465-560','TM@435-500'],
  'Hay salsas que se preparan en un molcajete, salsas que tardan días en hacerse, salsas que nacieron en cocinas de reyes y salsas que se venden en botellitas en todo el mundo. Algunas tienen siglos, otras nacieron por accidente, y muchas tienen una leyenda que no es del todo cierta. Hoy vamos a recorrer todos los tipos de salsas, explicados.'),
 (L,'',None,['MS@555-650','TM@225-260'],
  'Lo que vas a ver son películas reales de otras épocas: cocinas de los años cincuenta, mercados y cocinas de México, Japón y Nueva York, y comerciales de televisión de entonces, junto con fotografías de cada salsa. Empezamos en Francia, en la cocina que convirtió las salsas en un sistema.'),
 # MOTHER SAUCES
 ('LAS SALSAS MADRE','ESCOFFIER, 1903','S1',['MS@650-750'],
  'En la cocina francesa existen las salsas madre, también llamadas grandes salsas, de las que se derivan muchas otras, las salsas hijas. La lista más usada hoy es de cinco: bechamel, española, tomate, velouté y holandesa. Esa clasificación se le atribuye al chef Auguste Escoffier, conocido en la prensa francesa como el rey de los cocineros y cocinero de los reyes.'),
 ('LAS SALSAS MADRE','UN ERROR DE TRADUCCIÓN',None,['MS@375-465','MS@700-760'],
  'Pero hay un detalle curioso. En su texto original en francés de 1903, Escoffier ponía entre las grandes salsas a la mayonesa, no a la holandesa. Fue la traducción al inglés de 1907 la que cambió una por otra. Y como la enseñanza culinaria británica y estadounidense se volvió tan influyente, la lista en inglés es la que terminó aceptándose en casi todo el mundo.'),
 ('LAS SALSAS MADRE','CARÊME, 1833',None,['MS@735-800','MS@855-895'],
  'Antes de Escoffier, en 1833, el chef Marie-Antoine Carême había descrito cuatro grandes salsas, y otros cocineros propusieron sus propias listas. Escoffier simplificó y modernizó el estilo elaborado de Carême, y su libro Le Guide Culinaire todavía se usa como obra de referencia, tanto como recetario como libro de texto.'),
 # BECHAMEL
 ('BECHAMEL','LA VARENNE, 1651','S1',['MS@465-520'],
  'La bechamel es una salsa blanca hecha con un roux de mantequilla y harina, cocido con leche o crema y sazonado con nuez moscada. La primera receta parecida aparece en 1651, en el libro de François Pierre de La Varenne, y la primera con ese nombre en 1733, en el libro de Vincent La Chapelle. Se cree que el nombre viene de Louis de Béchameil, mayordomo del rey Luis Catorce.'),
 ('BECHAMEL','¿CATALINA DE MÉDICI?',None,['MS@555-610','AW@390-450'],
  'En Italia se repite mucho que la salsa nació en la Toscana y que la llevó a Francia Catalina de Médici. Pero las investigaciones en archivos mostraron que no había cocineros italianos entre sus sirvientes. Hoy la bechamel está en la lasaña italiana, en los canelones catalanes y en la musaca griega, y con queso se convierte en otra salsa: la Mornay.'),
 # VELOUTE
 ('VELOUTÉ','ATERCIOPELADA',None,['MS@600-660','MS@675-735'],
  'La velouté, que en francés significa aterciopelada, se hace con un roux claro y un caldo ligero, es decir, de huesos que no se tostaron antes, como de ternera, pollo o pescado. Se sirve con aves y mariscos, y de ella salen muchas salsas hijas, como la alemana, con yema de huevo, crema y unas gotas de limón.'),
 # ESPAGNOLE
 ('SALSA ESPAÑOLA','¿POR QUÉ ESPAÑOLA?','S19',['MS@525-560','MS@615-645'],
  'La salsa española es una salsa oscura y de sabor fuerte, hecha con un roux muy tostado, caldo oscuro de res o ternera y tomate. Su nombre tiene varias explicaciones: una dice que se lo dieron por su color rojo, asociado con España. Otras historias hablan de cocineros españoles en la corte francesa, pero no hay registro de ellos, así que parecen inventadas.'),
 ('SALSA ESPAÑOLA','',None,['MS@765-830','MS@645-700'],
  'Una salsa española aparece en el libro de La Chapelle de 1733, como acompañamiento para el faisán. En 1815 Carême publicó una receta detallada, para mediados del siglo diecinueve ya era conocida en el mundo de habla inglesa, y en 1903 Escoffier la incluyó entre las cinco salsas madre de las que depende buena parte de la cocina francesa.'),
 # HOLLANDAISE
 ('HOLANDESA','HUEVOS BENEDICTINOS','S2',['MS@700-760'],
  'La salsa holandesa es una mezcla de yema de huevo, mantequilla derretida y jugo de limón, o una reducción de vino blanco o vinagre, sazonada con sal y pimienta blanca o cayena. Es el ingrediente clave de los huevos benedictinos, y también se sirve con espárragos. La lecitina del huevo funciona como emulsionante y mantiene unida la mezcla.'),
 ('HOLANDESA','UNA GUERRA Y UNA MANTEQUILLA',None,['MS@555-600','MS@855-895'],
  'Su primera receta documentada también es de La Varenne, en 1651, para unos espárragos con salsa aromática, y el nombre de salsa holandesa se le dio durante la guerra franco-holandesa. En el siglo diecinueve también se le llamó salsa Isigny, por la región francesa famosa por su mantequilla. Y en inglés, durante todo ese siglo, se le decía simplemente salsa holandesa traducida: Dutch sauce.'),
 ('BEARNESA','LA HIJA DE LA HOLANDESA','S20',['MS@615-660'],
  'De la holandesa nace la bearnesa, hecha con mantequilla clarificada, yema de huevo, vinagre de vino blanco y hierbas: chalota, pimienta negra y estragón. Según la explicación más común, la inventó por accidente el chef Jean-Louis-François Collinet en 1836, en la inauguración del restaurante Le Pavillon Henri IV, y su nombre honra a la región de Bearne, tierra del rey Enrique Cuarto.'),
 ('BEARNESA','',None,['MS@525-560','MS@765-800'],
  'Es la salsa tradicional para acompañar un filete. Y aunque es francesa, a finales del siglo veinte se volvió muy popular en los países nórdicos, donde se come con bistec y papas fritas, y hasta se usa en la pizza, horneada o como aderezo frío encima.'),
 # TOMATO
 ('SALSA DE TOMATE','TENOCHTITLAN',None,['TM@255-345','MV@760-880'],
  'Ahora, la salsa de tomate. Se cree que los pueblos de Mesoamérica y Sudamérica ya usaban salsas de tomate y de tomate verde desde la antigüedad. El fraile franciscano Bernardino de Sahagún, uno de los primeros europeos en escribir sobre ellas, las encontró a la venta en los mercados de Tenochtitlan, la actual Ciudad de México.'),
 ('SALSA DE TOMATE','LA SALSA A LA ESPAÑOLA, 1692',None,['CB@10-50','C3@1-45'],
  'La primera receta italiana de salsa de tomate la publicó el cocinero Antonio Latini en su libro Lo Scalco alla Moderna, en 1692, con el nombre de salsa de tomate a la española. Ahí aparece por primera vez el tomate mezclado con aceite de oliva, cebolla, ajo, chile y hierbas. Y la combinación con pasta aparece por primera vez en 1790, en un libro del cocinero romano Francesco Leonardi.'),
 ('SALSA DE TOMATE','EN LATA',None,['CB@25-60','MS@225-260'],
  'En el siglo veinte, la salsa de tomate llegó en lata. En estos comerciales de los años cincuenta se anunciaba salsa para espagueti con carne y con champiñones, lista para calentar y servir. Y la sopa de tomate en lata se usaba incluso como base para otras recetas, como se ve en esta película promocional de la época.'),
 # MAYONESA
 ('MAYONESA','MAHÓN, MENORCA','S3',['H1@1-19'],
  'La mayonesa es una emulsión de aceite, yema de huevo y un ácido, vinagre o jugo de limón. El nombre aparece por primera vez en francés en 1806, y su origen ha tenido explicaciones contradictorias. Pero la mayoría coincide en el lugar: Mahón, en la isla de Menorca, durante la ocupación francesa en la guerra de los Siete Años, cuando el duque de Richelieu tomó el puerto en 1756.'),
 ('MAYONESA','AIOLI BO, 1750',None,['H1@1-19','MS@525-560'],
  'En 1750, el fraile valenciano Francesc Roger Gomila publicó una receta parecida, a la que llamó aioli bo. Y hay leyendas de todo tipo sobre cómo el duque de Richelieu la probó por primera vez. Hoy la mayonesa es la base de muchas otras salsas, como la tártara, el aderezo ranch o la salsa golf, y en los años cincuenta ya se anunciaba en televisión en frasco.'),
 ('AIOLI','AJO Y ACEITE','S15',['AW@90-150'],
  'Su pariente cercano es el alioli, una salsa fría de ajo y aceite de oliva emulsionados. Su nombre significa precisamente ajo y aceite en catalán y en provenzal, y se come en el sureste de Francia y el este de España. Muchas recetas antiguas no llevan huevo, aunque hoy la yema es el emulsionante habitual. Y en Estados Unidos, desde alrededor de 1990, se le dice alioli a casi cualquier mayonesa con sabor.'),
 # PESTO
 ('PESTO','GÉNOVA','S4',['AW@390-450'],
  'El pesto genovés es una pasta de albahaca, aceite de oliva extra virgen, queso parmesano, piñones y ajo. Nació en Génova, y su nombre viene del verbo genovés que significa machacar: los ingredientes se muelen en un mortero de mármol con un mazo de madera.'),
 ('PESTO','LA ALBAHACA, 1850',None,['AW@420-460','MS@765-800'],
  'Los romanos ya comían una pasta parecida, de ajo, sal, queso, hierbas y aceite. Pero la albahaca, el ingrediente estrella, solo está documentada desde la década de 1850, y en 1863 el gastrónomo Giovanni Battista Ratto publicó una receta. En 1946 la revista Sunset publicó una receta de pesto en Estados Unidos, y el pesto se volvió popular en Norteamérica en los años ochenta y noventa.'),
 # CHIMICHURRI
 ('CHIMICHURRI','ARGENTINA','S5',['MV@300-400'],
  'En Argentina, Uruguay, Paraguay y Brasil, la carne asada se acompaña con chimichurri: una salsa cruda de perejil picado, chile, ajo, aceite de oliva, orégano y vinagre de vino tinto o limón. Hay versión verde y roja. Su nombre podría venir del vasco, de una palabra que significa mezcla de varias cosas sin orden, porque muchos vascos se establecieron en la región en el siglo diecinueve.'),
 ('CHIMICHURRI','EL MITO DE JIMMY',None,['MV@165-200','MX@120-195'],
  'Y hay una leyenda famosa que dice que el nombre viene de un inglés llamado Jimmy McCurry, o de la frase gimme curry, dame curry. Pero no se ha encontrado ningún documento de la época que respalde esas historias. Curiosamente, en República Dominicana un chimichurri es una hamburguesa, y en León, México, es un aderezo para pizza.'),
 # MEXICAN SALSAS
 ('SALSAS MEXICANAS','EL MERCADO DE SAHAGÚN',None,['TM@255-345','MV@820-880'],
  'En México, la palabra salsa abarca un mundo entero. Sahagún describió a vendedores en los mercados con salsas de chile, salsas de tomate grandes y pequeños, salsas de hongos, de calabaza y de aguacate. Hoy hay salsas crudas y cocidas, y se sirven en tacos, se mezclan en sopas y guisos, o van en el relleno de los tamales.'),
 ('PICO DE GALLO','SALSA BANDERA','S8',['TM@435-470'],
  'El pico de gallo, también llamado salsa mexicana, salsa fresca o salsa cruda, se hace con jitomate, cebolla y chile serrano picados, con sal, limón y cilantro. Como sus colores, rojo, blanco y verde, recuerdan a la bandera de México, también se le dice salsa bandera. Y en muchas regiones, pico de gallo también es una ensalada de fruta con limón y chile.'),
 ('PICO DE GALLO','¿POR QUÉ PICO DE GALLO?','S7',['TM@470-505'],
  'Sobre el nombre hay varias teorías: en Sonora se dice que es porque el chile serrano se parece al pico de un gallo; otra dice que se comía tomándolo con los dedos, como pellizcos. La salsa verde, en cambio, se hace con tomate verde cocido y es la base de los chilaquiles y las enchiladas. Y en 1992, en Estados Unidos, las ventas de salsa superaron en dinero a las del cátsup.'),
 # GUACAMOLE
 ('GUACAMOLE','SALSA DE AGUACATE','S9',['TM@225-260'],
  'El guacamole viene del náhuatl ahuacamolli, que significa literalmente salsa de aguacate. Las semillas de aguacate más antiguas se encontraron en el valle de Tehuacán, en México, con unos nueve a diez mil años de antigüedad. Y la primera descripción conocida de una receta la dejó en 1697 el corsario inglés William Dampier, que vio en Centroamérica cómo molían aguacate con azúcar y limón.'),
 ('GUACAMOLE','',None,['TM@435-470','MV@760-820'],
  'Tradicionalmente se hace machacando aguacate maduro con sal en un molcajete con su tejolote, y muchas recetas le agregan limón, cilantro, cebolla y chile. Se oscurece por una enzima del aguacate que reacciona con el oxígeno del aire. Y en Estados Unidos su popularidad ayudó a disparar la venta de aguacate, sobre todo el domingo del Super Bowl y el cinco de mayo.'),
 # MOLE
 ('MOLE','MOLLI','S6',['TM@435-505'],
  'Y llegamos al mole, del náhuatl molli, que significa salsa. En el México actual la palabra abarca unas cincuenta variedades. Casi todos llevan chiles, frutas, semillas y especias como pimienta negra, canela o comino. Dos estados se disputan su origen, Puebla y Oaxaca, y la versión clásica es una salsa de color rojo oscuro o café que se sirve sobre carne.'),
 ('MOLE','EL CONVENTO DE SANTA CLARA',None,['TM@265-300','MV@820-880'],
  'La leyenda más conocida ocurre en el convento de Santa Clara, en Puebla. Las monjas supieron que el arzobispo las visitaría y, como eran pobres, juntaron lo poco que tenían: nueces, chiles, especias, pan duro y un poco de chocolate, mataron un guajolote viejo y le pusieron la salsa encima. Al arzobispo le encantó. Pero el chocolate probablemente llegó después: los mexicas lo reservaban para bebidas.'),
 ('MOLE','UN DÍA DE MOLIENDA',None,['TM@435-470','TM@470-505'],
  'Algunos moles pueden llevar más de treinta ingredientes. Se tuestan y se muelen hasta hacer un polvo o una pasta, un proceso que a mano toma por lo menos un día. Tradicionalmente lo hacían juntas varias generaciones de mujeres de la familia, hasta que llegaron los molinos eléctricos. Y muchas familias tienen su propia receta, que se guarda para las fiestas.'),
 # SOYA
 ('SALSA DE SOYA','2.200 AÑOS','S10',['JF@255-345'],
  'Cruzamos a Asia con la salsa de soya, hecha de una pasta fermentada de soya, grano tostado, salmuera y moho koji. Se creó en su forma actual hace unos dos mil doscientos años, durante la dinastía Han occidental de China, y en sus orígenes servía para rendir la sal, que entonces era cara. Hoy es conocida por su sabor salado y su intenso umami.'),
 ('SALSA DE SOYA','DE JAPÓN A EUROPA',None,['JF@345-400','JF@520-545'],
  'Los budistas la llevaron de China a Japón en el siglo siete, junto con otros productos de soya. Los registros de la Compañía Holandesa de las Indias Orientales muestran un envío de setenta y cinco barriles desde Japón en 1737. Y los europeos no podían fabricarla, porque no tenían el hongo que se usa para fermentarla.'),
 # WORCESTERSHIRE
 ('SALSA INGLESA','LEA & PERRINS','S11',['AW@128-160'],
  'La salsa Worcestershire, o salsa inglesa, la inventaron los farmacéuticos John Lea y William Perrins en Worcester, Inglaterra. La empresa decía que un tal Lord Sandys, exgobernador de Bengala, les pidió recrear una receta que había probado en la India. Pero ningún Lord Sandys fue gobernador de Bengala, y no hay registro de que alguno haya visitado la India.'),
 ('SALSA INGLESA','EL BARRIL OLVIDADO',None,['MS@615-645','AW@660-720'],
  'Según la leyenda de la compañía, la primera mezcla quedó tan fuerte que la consideraron incomible y abandonaron el barril en el sótano. Unos dieciocho meses después, al hacer espacio, la probaron y descubrieron que se había suavizado. En 1838 salieron a la venta las primeras botellas, y en 1876 un tribunal decidió que nadie era dueño del nombre Worcestershire.'),
 # TABASCO
 ('TABASCO','AVERY ISLAND, 1868','S12',['MS@525-560'],
  'La salsa Tabasco se hace con vinagre, chile tabasco y sal. Según la historia oficial, la creó en 1868 Edmund McIlhenny en Avery Island, Luisiana, y para envasarla usó botellas de colonia sin usar. Pero un libro sostiene que el político Maunsel White ya hacía una salsa de chile tabasco dos décadas antes, y que le pudo haber dado la receta a McIlhenny.'),
 ('TABASCO','EN BARRILES',None,['MS@765-830','MV@300-345'],
  'El puré de chile se deja añejar en barriles en Avery Island. Al principio todos los chiles se cultivaban en la isla; hoy ahí se producen las semillas, y los chiles se cultivan sobre todo en Centro y Sudamérica y en África. Tabasco se vende en más de ciento noventa y cinco países y territorios, con etiquetas en treinta y seis idiomas y dialectos.'),
 # KETCHUP
 ('CÁTSUP','UNA PALABRA CHINA','S18',['CB@1-30'],
  'El origen de la palabra cátsup no está claro. Una teoría dice que viene del hokkien, del sur de China, de una palabra que significaba salmuera de pescado o mariscos en conserva. El término aparece en inglés en 1682, y las primeras recetas no llevaban tomate: había cátsup de champiñones, de ostiones, de mejillones y hasta de nueces.'),
 ('CÁTSUP','1812',None,['MS@225-260','C3@20-60'],
  'La primera receta conocida de cátsup de tomate la publicó James Mease en 1812, y Jonas Yerkes es considerado el primer estadounidense en venderla en botella. A principios del siglo veinte llegó un debate sobre un conservador, el benzoato de sodio. Empresarios como Henry Heinz buscaron una receta sin él, con tomates maduros y más vinagre y azúcar, y así nació el cátsup moderno.'),
 # BBQ
 ('SALSA BARBECUE','','S14',['MS@765-800'],
  'La salsa barbecue empezó con vinagre, sal y pimienta. El azúcar, el cátsup y la salsa inglesa llegaron en los años veinte. La Georgia Barbecue Sauce Company de Atlanta anunció una de las primeras salsas comerciales en 1909, Heinz fue la primera gran compañía en venderla embotellada en 1940, y Kraft entró al mercado alrededor de 1960 y, con mucha publicidad, se volvió líder.'),
 # SRIRACHA
 ('SRIRACHA','SI RACHA, 1932','S13',['JF@255-290'],
  'La sriracha es una salsa picante de chile, vinagre, ajo encurtido, azúcar y sal. Su producción comercial empezó en 1932, cuando La-Orr Suwanprasop, originaria de Si Racha, en Tailandia, empezó a vender su propia salsa de chile, que ganó una medalla de oro en un concurso. Y quizá se basó en una salsa cantonesa de ajo y chile que ya se vendía en la región desde hacía décadas.'),
 # TZATZIKI
 ('TZATZIKI','YOGUR Y PEPINO','S16',['AW@660-720'],
  'Y del Mediterráneo oriental viene el tzatziki, también llamado cacık: yogur colado con pepino, ajo, sal, aceite de oliva y hierbas como eneldo o menta. Se sirve como entrada o como salsa para el gyros y el souvlaki. Su nombre en griego viene del turco cacık, que aparece impreso por primera vez en 1844, en el primer libro de cocina otomano, como yogur con pepino y ajo.'),
 # OUTRO
 (L,'',None,['MS@855-895','TM@435-505'],
  'Bechamel, velouté, española, holandesa y bearnesa, salsa de tomate, mayonesa y alioli, pesto, chimichurri, pico de gallo, guacamole, mole, soya, salsa inglesa, Tabasco, cátsup, barbecue, sriracha y tzatziki. Cada una lleva siglos de historia, y casi todas tienen una leyenda que no siempre resulta cierta.'),
 (L,'',None,['MS@555-650','MV@760-880'],
  '¿Cuál es tu salsa favorita? ¿Eres más de mole, de chimichurri o de cátsup con todo? ¿Y cuál no puede faltar en tu mesa? Cuéntanos en los comentarios. Y si te gustó este recorrido, suscríbete, porque en el próximo video vamos a explicar todos los tipos de otro de tus alimentos favoritos.'),
]
out=[]
for lab,cap,st,films,txt in S:
    src=list(films)
    if st and os.path.exists(f'src/{st}_still.mp4'): src=[f'{st}@0-29']+src
    elif len(src)==1:  # pad with a second film range
        src=src+['MS@465-560']
    out.append(dict(src=src,label=lab,cap=cap,txt=txt))
json.dump(out,open('script.json','w'),ensure_ascii=False,indent=1)
print(len(out),sum(len(s['txt'].split()) for s in out),'stills used',sorted({s['src'][0].split('@')[0] for s in out if s['src'][0].startswith('S')}))
