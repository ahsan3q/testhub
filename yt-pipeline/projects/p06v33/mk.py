import json, os
# each segment: (label, cap, preferred still key or None, [film ranges], text). If the still clip exists it replaces the first film range.
L = 'TODAS LAS SOPAS'
S = [
 (L,'',None,['MS@100-190','DP@100-190'],
  'Hay sopas que se comen heladas en pleno verano, sopas que tardan horas en hervir, sopas que nacieron en barcos de pescadores y sopas que se venden en latas en todo el mundo. Algunas son comida de todos los días y otras se sirven solo en fiestas. Hoy vamos a recorrer todos los tipos de sopas, explicados.'),
 (L,'',None,['JF@100-190','AW@100-190'],
  'Lo que vas a ver son películas reales de otras épocas: cocinas de los años cuarenta y cincuenta, mercados y hogares de Japón, México y Nueva York, y comerciales de entonces, junto con fotografías libres de Wikimedia Commons. Pero primero, una pregunta sencilla: ¿qué es una sopa?'),
 # WHAT IS SOUP
 ('¿QUÉ ES UNA SOPA?','',None,['MS@190-280','DP@190-280'],
  'Según el Oxford Companion to Food, sopa es el término general para los platos salados y líquidos, e incluye al caldo, la crema, el consomé y muchos más. Se sirve casi siempre caliente, aunque a veces fría, y se hace cocinando carne o verduras en caldo, leche o agua. Su consistencia va de muy ligera a tan espesa que casi es un guiso.'),
 ('¿QUÉ ES UNA SOPA?','PAN REMOJADO',None,['DP@280-370','MS@280-370'],
  'La palabra tiene una historia curiosa. Viene de una raíz germánica relacionada con remojar, y pasó al francés antiguo como un pedazo de pan remojado en líquido, y después, como el caldo que se vertía sobre el pan. Por eso la unión del pan y la sopa sigue viva: en los crutones, y en el pan con queso que flota en la sopa de cebolla francesa.'),
 ('¿QUÉ ES UNA SOPA?','DESDE LA PREHISTORIA',None,['AW@190-280','JF@190-280'],
  'Algunos autores fechan la sopa en el Paleolítico superior, hace entre cincuenta mil y doce mil años, y algunos arqueólogos creen que los primeros humanos hervían líquidos en pieles y cestas impermeables. Según un estudio del académico Garritt Van Dyk, la primera sopa pudo hacerla el hombre de Neandertal, hirviendo huesos y bebiendo el caldo.'),
 # GAZPACHO
 ('GAZPACHO','ANDALUCÍA','S1',['TM@100-160'],
  'Empecemos por una sopa fría: el gazpacho, una sopa y bebida de verduras crudas licuadas, originaria del sur de la península ibérica. Se come mucho en España y Portugal, sobre todo en verano, porque es fresca. La mayoría lleva pan duro, tomate, pepino, pimiento, ajo, aceite de oliva, vinagre de vino, agua y sal.'),
 ('GAZPACHO','EL TOMATE LLEGÓ DESPUÉS',None,['TM@160-250','AW@280-370'],
  'Pero el gazpacho original no era rojo. Se hacía con pan duro, ajo, aceite, sal y vinagre, parecido al ajoblanco. El gazpacho rojo nació en el siglo diecinueve, cuando se le agregó tomate. Tradicionalmente se machacaba en un mortero, y antes de la refrigeración se dejaba en una olla de barro sin esmaltar para que se enfriara.'),
 ('GAZPACHO','SUS PRIMOS',None,['TM@250-300','AW@340-400'],
  'El gazpacho tiene parientes cercanos, como el ajoblanco, el salmorejo, la pipirrana o la porra antequerana, que se parece más a una sopa de pan. Y hoy existen versiones modernas con aguacate, pepino, perejil, fresas, sandía, uvas, caldo de carne o mariscos, en lugar del tomate y el pan.'),
 # MINESTRONE
 ('MINESTRONE','ITALIA','S2',['AW@370-430'],
  'El minestrone es una sopa espesa de verduras de origen italiano: cebolla, zanahoria, apio, papa, col, tomate, calabacita y, muchas veces, frijoles, garbanzos o habas, y a veces pasta o arroz. Tradicionalmente se hace sin carne, pero no tiene una receta fija, y cambia mucho de una región a otra y de una estación a otra.'),
 ('MINESTRONE','LA GRAN SOPA',None,['AW@430-520','DP@370-460'],
  'Su nombre es el aumentativo de minestra, sopa, que viene de minestrare, servir. En italiano moderno hay tres palabras para la sopa: zuppa, para la sopa de tomate o de pescado; minestra, para una sopa más sustanciosa; y minestrone, una sopa muy grande y abundante, aunque hoy el nombre se asocia con este plato.'),
 ('MINESTRONE','LA COMIDA DE ROMA',None,['DP@460-520','AW@520-580'],
  'Sus raíces son muy antiguas. Antes de que Roma creciera, la dieta local era vegetariana por necesidad: cebolla, lentejas, col, ajo, habas, hongos, zanahoria, espárragos y nabos. El plato principal era la pulte, una papilla sencilla de harina de espelta cocida en agua con sal, a la que se le agregaban las verduras que hubiera.'),
 # FRENCH ONION
 ('SOPA DE CEBOLLA','FRANCIA','S3',['DP@460-520'],
  'La sopa de cebolla francesa lleva cebollas salteadas y cocidas en caldo de carne, y se sirve gratinada, con crutones o un pan cubierto de queso flotando encima. Las sopas de cebolla se conocen en Francia desde la Edad Media, pero la versión que conocemos hoy es de mediados del siglo diecinueve.'),
 ('SOPA DE CEBOLLA','LES HALLES',None,['DP@520-610','MS@370-460'],
  'Nació en Les Halles, el gran mercado de comida y flores de París, donde los restaurantes la servían con mucho queso rallado, gratinada bajo el fuego. El queso suele ser gruyère, comté o emmental. Y llegó a Estados Unidos en 1861, en el restaurante de Henri Mouquin en Nueva York.'),
 ('SOPA DE CEBOLLA','UN REY EN UNA POSADA',None,['DP@610-700','AW@520-610'],
  'Hay también una leyenda que cuenta Alejandro Dumas: la sopa de cebolla llegó a la corte de Versalles en el siglo dieciocho, después de que el rey Estanislao de Polonia, suegro de Luis quince, la probó en una posada e insistió en aprender la receta. Y en el París de la década de 1810 hubo un club de cenas cuyos veinte miembros empezaban cada reunión con sopa de cebolla.'),
 # BORSCHT
 ('BORSCHT','UCRANIA','S7',['DP@700-760'],
  'El borscht es una sopa agria hecha con caldo de carne, verduras y condimentos, común en Europa del Este. La versión más famosa es la de Ucrania, con betabel, que le da su color rojo intenso. Además del betabel suele llevar col, zanahoria, cebolla, papa y tomate, y se sirve con crema agria o smetana.'),
 ('BORSCHT','UNA PLANTA SILVESTRE',None,['DP@760-850','MS@460-550'],
  'Su nombre viene de una planta: el borscht antiguo se cocinaba con tallos y hojas fermentadas de la branca ursina, una hierba de los prados húmedos. Hay borscht verde de acedera, borscht blanco de centeno y borscht de col. Y en 2022, la UNESCO reconoció la cultura de la cocina del borscht ucraniano como patrimonio que necesita salvaguardia urgente.'),
 ('BORSCHT','DE VIAJE POR EL MUNDO',None,['AW@580-670','DP@850-890'],
  'Su popularidad se extendió por Europa del Este y, con la migración desde el Imperio ruso, llegó a otros continentes. En Norteamérica, el borscht se asocia a menudo con los judíos o con los menonitas, los grupos que lo trajeron primero desde Europa. Puede llevar carne o pescado, o ser vegetariano, y se sirve caliente o frío.'),
 # GOULASH
 ('GULASH','HUNGRÍA','S14',['NE@100-160'],
  'El gulash es un plato de carne y verduras sazonado con pimentón, originario de Hungría, y uno de sus platos nacionales. Su origen se remonta hasta el siglo diez, a los guisos de los pastores húngaros. Su nombre viene de gulyás, que en húngaro significa pastor de ganado, y en Hungría hoy el gulyás se conoce como sopa.'),
 ('GULASH','SIN PIMENTÓN',None,['NE@160-250','DP@100-150'],
  'Curiosamente, las primeras versiones no llevaban pimentón, porque el chile no llegó a Europa hasta el siglo dieciséis. Desde la Edad Media hasta el siglo diecinueve, las llanuras de la Puszta tenían enormes manadas de ganado que se vendían en mercados de Viena, Núremberg y Venecia, y los pastores cocinaban en el camino a las vacas sacrificadas.'),
 # BOUILLABAISSE
 ('BOUILLABAISSE','MARSELLA','S16',['NE@250-310'],
  'La bouillabaisse es una sopa de pescado tradicional de Marsella. Su nombre une dos verbos provenzales: hervir y bajar el fuego. Al principio era un plato de los pescadores de Marsella, que usaban pescados de roca llenos de espinas que no podían vender a los restaurantes ni en los mercados.'),
 ('BOUILLABAISSE','LA ROUILLE',None,['NE@310-400','NE@400-490'],
  'Lleva al menos tres tipos de pescado, como el rascacio rojo, el rubio y el congrio, y a veces mariscos. Se sirve con rouille, una mayonesa de aceite de oliva, ajo, azafrán y pimienta de cayena, sobre pan tostado. En Marsella primero se sirve el caldo en un plato hondo, y después el pescado aparte, en una gran fuente.'),
 # CLAM CHOWDER
 ('CLAM CHOWDER','BLANCO, ROJO Y CLARO','S9',['NE@490-550'],
  'Cruzamos el Atlántico. El clam chowder es una sopa de almejas del noreste de Estados Unidos, con papas, tocino salado y cebolla, y se sirve con galletas saladas. Hay tres versiones famosas: la de Nueva Inglaterra, blanca, con leche o crema; la de Manhattan, roja, con tomate; y la de Rhode Island, clara, sin ninguna de las dos.'),
 ('CLAM CHOWDER','NUEVA INGLATERRA',None,['NE@550-640','NE@640-730'],
  'Los primeros chowders documentados no llevaban leche, y se espesaban con galletas o pan duro. La primera receta del chowder de Manhattan, con tomate y sin leche, se publicó antes de 1919, y el nombre aparece en 1934. Lo que ves es Nueva Inglaterra en una película de 1938.'),
 # GUMBO
 ('GUMBO','LUISIANA','S8',['NE@730-790'],
  'El gumbo es el plato oficial de Luisiana. Lleva un caldo de sabor intenso, carne o mariscos, un espesante y la llamada santísima trinidad criolla: apio, pimiento y cebolla. En Nueva Orleans se prefiere con un roux oscuro, casi color chocolate, y se sirve con arroz. Hierve por lo menos tres horas.'),
 ('GUMBO','QUIMBOMBÓ Y FILÉ',None,['NE@790-880','AW@610-700'],
  'Mezcla tradiciones de África, Francia, Alemania, España y del pueblo choctaw, y se describió por primera vez en 1802. Su nombre probablemente viene de África: en bambara, gombo significa quimbombó, la okra. Y el filé, polvo de hojas secas de sasafrás, lo usaba el pueblo choctaw para espesar sus sopas.'),
 # CAMPBELL
 ('LA SOPA DE LATA','CAMPBELL’S, 1897',None,['CS@5-30','MS@550-640'],
  'Y en Estados Unidos, la sopa también se volvió industria. En 1897 la compañía Campbell’s presentó las sopas condensadas en lata, que se diluían con agua para obtener el doble de volumen. La sopa de tomate no era popular ni en Estados Unidos ni en Gran Bretaña hasta que Campbell’s empezó a venderla.'),
 ('LA SOPA DE LATA','EL ESTANTE MÁGICO',None,['CS@30-62','MS@640-730'],
  'En los años sesenta, las sopas condensadas ya estaban en casi todas las casas de clase media de Estados Unidos, como comida práctica. Lo que ves es un comercial de 1961 y una película de la época, The Magic Shelf, el estante mágico, una película de cocina de 1952 de la propia compañía Campbell’s, que muestra todas las recetas que se podían inventar con sus sopas.'),
 # CHICKEN SOUP
 ('SOPA DE POLLO','LA SOPA DE LA ABUELA','S18',['MS@730-790'],
  'La sopa de pollo es quizá la más universal. Es un caldo claro con trozos de pollo o verduras, y a veces fideos, pasta, bolas de masa, papa, arroz o cebada. Se considera una comida reconfortante. Las sopas de pollo se cocinaban en Asia oriental hace más de cinco mil años, y se consideraban terapéuticas en el Egipto de los faraones, en Roma, en Persia y en el antiguo Israel.'),
 ('SOPA DE POLLO','',None,['MS@790-880','DP@150-240'],
  'La sopa de pollo estadounidense moderna, con zanahoria, cebolla, poro y apio, era un plato básico del norte de Europa y la llevaron los inmigrantes. Cuando lleva fideos se llama chicken noodle soup. Y para hacerla bien, se lleva a hervor despacio y luego se cocina tapada, a fuego muy bajo, de una a tres horas.'),
 # MISO
 ('SOPA DE MISO','JAPÓN','S6',['JF@280-340'],
  'Ahora vamos a Japón. La sopa de miso es miso disuelto en dashi, un caldo que puede ser de sardinitas secas, alga kombu, katsuobushi, que son hojuelas de bonito seco y ahumado, o setas shiitake secas. Puede llevar alga wakame, tofu, cebollín o setas, y es una de las dos sopas básicas de la cocina japonesa.'),
 ('SOPA DE MISO','TODOS LOS DÍAS',None,['JF@340-430','JF@430-520'],
  'Más del ochenta por ciento de la producción anual de miso en Japón se usa en sopa de miso, y el setenta y cinco por ciento de los japoneses la toman por lo menos una vez al día. Se sirve con arroz y otros platos, y se dice que es el desayuno tradicional en casa y el final tradicional de un banquete formal.'),
 # RAMEN
 ('RAMEN','YOKOHAMA','S5',['JF@520-580'],
  'El ramen es un plato de fideos de origen chino y japonés, en caldo caliente de soya o de miso, con alga nori, brotes de bambú fermentados y cebollín. Sus orígenes están en el barrio chino de Yokohama a finales del siglo diecinueve, y la primera tienda especializada en ramen la fundó Kan’ichi Ozaki en 1910, en Asakusa, Tokio.'),
 ('RAMEN','MOMOFUKU ANDO, 1958',None,['JF@580-670','JF@670-760'],
  'Pero no se volvió popular en todo Japón hasta después de la Segunda Guerra Mundial. Y en 1958 Momofuku Ando inventó los fideos instantáneos, el Chikin Ramen de Nissin. Hoy cada región tiene su versión: el ramen de miso de Sapporo, el de sal de Hakodate y el caldo cremoso de hueso de cerdo, tonkotsu, de Hakata.'),
 # PHO
 ('PHO','VIETNAM','S4',['JF@760-820'],
  'El pho es una sopa vietnamita de caldo, fideos de arroz, hierbas y carne, casi siempre de res. Apareció por escrito a principios del siglo veinte, en el norte de Vietnam, y su forma moderna surgió entre 1900 y 1907 en la provincia de Nam Định. Su origen exacto se sigue debatiendo, con influencias francesas y chinas.'),
 ('PHO','EL DÍA DEL PHO',None,['JF@820-895','AW@640-722'],
  'El pho de Hanói y el de Saigón son distintos en el ancho del fideo, lo dulce del caldo y las hierbas: el del sur se sirve con albahaca y germinado de soya. Después de la guerra de Vietnam, los refugiados lo llevaron a todo el mundo. Y en 2017 Vietnam declaró el 12 de diciembre como el Día del Pho.'),
 # TOM YUM
 ('TOM YUM','TAILANDIA','S15',['AW@100-160'],
  'El tom yum es una familia de sopas tailandesas agrias y picantes. Tom significa hervir, y yam, mezclado. Se perfuma con hierba limón, hojas de lima kaffir, galanga y chiles, que se machacan y se hierven para sacarles el sabor. Las más populares son el tom yum cremoso y el tom yum claro, con camarones, cerdo, pollo o mariscos.'),
 # POZOLE
 ('POZOLE','MÉXICO','S10',['TM@250-310'],
  'Y llegamos a México. El pozole es una sopa de maíz pozolero, con carne de pollo o de cerdo, y se adorna con lechuga o col, chile, cebolla, rábano, aguacate y limón. Se conoce en Mesoamérica desde antes de la llegada de los españoles, y lo menciona el Códice Florentino de Sahagún, del siglo dieciséis.'),
 ('POZOLE','BLANCO, VERDE Y ROJO',None,['TM@310-400','TM@400-490'],
  'Hay tres tipos principales: el blanco, sin salsa; el verde, con salsa de tomatillo, epazote, cilantro, chiles verdes o pepitas; y el rojo, con chiles secos como guajillo o ancho. Como el maíz era sagrado para los mexicas, el pozole se comía en ocasiones especiales, y en México se acostumbra servirlo en las fiestas y en la noche de Año Nuevo.'),
 # TORTILLA SOUP
 ('SOPA DE TORTILLA','CIUDAD DE MÉXICO','S11',['TM@490-550'],
  'La sopa de tortilla es muy común en la Ciudad de México, aunque su origen exacto se desconoce. Lleva tortillas de maíz cortadas en tiras y fritas, sumergidas en un caldo de tomate, ajo, cebolla y epazote. Se sirve con chile pasilla, chicharrón, aguacate, queso panela, limón y crema.'),
 # AJIACO
 ('AJIACO','BOGOTÁ','S12',['TM@550-610'],
  'Bajamos a Sudamérica. El ajiaco se come en Colombia, Cuba y Perú. En Bogotá, el ajiaco santafereño se hace con pollo, tres variedades de papa y una hierba llamada guasca. Se adorna con alcaparras, aguacate, mazorca o crema. En Cuba se prepara como guiso, y su nombre podría venir de ají, la palabra taína para el chile.'),
 # SANCOCHO
 ('SANCOCHO','EL CARIBE','S13',['TM@610-670'],
  'El sancocho, del verbo sancochar, que significa cocer a medias, es un guiso caldoso del Caribe y de América Latina, con trozos grandes de carne, tubérculos y verduras. Es plato nacional en varios países. En Panamá se llama sancocho de gallina, y lleva pollo, ñame y culantro, que le da su sabor y su tono verdoso.'),
 ('SANCOCHO','CON ARROZ BLANCO',None,['TM@670-760','TM@760-850'],
  'En Colombia se hace con muchas carnes, como pollo, gallina, costilla de cerdo o de res, pescado o cola de res, con plátano, papa, yuca y mazorca, según la región. Se sirve con aguacate y un plato de arroz blanco, que muchos meten en el caldo con cada cucharada.'),
 # epilogue
 (L,'UNA SOPA PARA CADA LUGAR',None,['MS@730-800','JF@100-190'],
  'Gazpacho, minestrone, sopa de cebolla, borscht, gulash, bouillabaisse, clam chowder, gumbo, la sopa de lata, la sopa de pollo, el miso, el ramen, el pho, el tom yum, el pozole, la sopa de tortilla, el ajiaco y el sancocho. En casi cada rincón del mundo hay una olla hirviendo con algo dentro.'),
 (L,'',None,['DP@800-890','AW@280-340'],
  'Y en tiempos difíciles, la sopa ha sido el alimento principal de los pobres en muchos lugares: los comedores populares, en inglés soup kitchens, han dado de comer a los hambrientos. Por eso la sopa se ha servido igual en banquetes que en las casas más humildes.'),
 (L,'',None,['TM@850-891','MS@100-160'],
  '¿Cuál es tu sopa favorita? ¿Cuál te preparaba tu mamá o tu abuela cuando estabas enfermo? Cuéntanos en los comentarios. Y si te gustó este recorrido por todos los tipos de sopas, suscríbete para no perderte el próximo.'),
]
out=[]
for lab,cap,st,films,txt in S:
    src=list(films)
    if st and os.path.exists(f'src/{st}_still.mp4'): src=[f'{st}@0-29']+src
    elif len(src)==1:  # pad with a second film range
        src=src+['MS@370-460']
    out.append(dict(src=src,label=lab,cap=cap,txt=txt))
json.dump(out,open('script.json','w'),ensure_ascii=False,indent=1)
print(len(out),sum(len(s['txt'].split()) for s in out),'stills used',sorted({s['src'][0].split('@')[0] for s in out if s['src'][0].startswith('S')}))
