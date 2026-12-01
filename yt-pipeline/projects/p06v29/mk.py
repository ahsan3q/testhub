import json
T = 'TIPOS DE CHOCOLATE'
S = [
 dict(src=['GA@400-700', 'S10@0-28'], label=T, cap='',
      txt='Negro, con leche, blanco, rubí, rubio, de cobertura, para hornear, en polvo, en trufas, en pralinés, en chispas, en bebida espesa con masa de maíz o en barras granulosas hechas en frío. Todo esto es chocolate, y todo sale de la misma semilla. Hoy vamos a explicar todos los tipos de chocolate, uno por uno, y de dónde salió cada uno.'),
 dict(src=['S6@0-28', 'BB@180-460'], label=T, cap='5,300 AÑOS DE HISTORIA',
      txt='Empecemos por el principio. El cacao fue domesticado hace al menos cinco mil trescientos años por la cultura Mayo-Chinchipe, en lo que hoy es el sureste de Ecuador. Desde ahí llegó a Mesoamérica, donde en la costa de Chiapas el pueblo mokaya ya tomaba bebidas amargas y espumosas de cacao hacia el año mil novecientos antes de Cristo.'),
 dict(src=['GA@400-700', 'BB@180-460'], label=T, cap='MAYAS Y AZTECAS',
      txt='Para los mayas y los aztecas, el cacao era una bebida de élite. Hacia el año mil cuatrocientos, la bebida de chocolate ya era parte esencial de la cultura azteca, y era picante y amarga, nada parecida a la versión dulce de hoy. Los conquistadores españoles encontraron el cacao en 1519 y lo llevaron a España, donde al principio se usaba como medicina.'),
 # 1 cacao
 dict(src=['S12@0-28', 'S10@0-28'], label='EL CACAO', cap='20 A 60 SEMILLAS',
      txt='Todo empieza con el fruto del árbol Theobroma cacao, una mazorca ovalada que madura de amarillo a naranja. Dentro tiene entre veinte y sesenta semillas, que todos llamamos granos de cacao, envueltas en una pulpa blanca. Esas semillas se fermentan y se secan, y solo entonces se convierten en el grano que se usa para hacer chocolate.'),
 dict(src=['BB@460-640', 'GA@700-950'], label='EL CACAO', cap='COSTA DE MARFIL: 38%',
      txt='Aunque el árbol es nativo de los trópicos de América, hoy casi todo el cacao del mundo se cultiva en otro continente. África Occidental produce cerca del ochenta y uno por ciento de la cosecha mundial. En 2024, la producción global llegó a cinco punto ocho millones de toneladas, y Costa de Marfil fue el mayor productor, con el treinta y ocho por ciento del total, seguida de Ghana e Indonesia.'),
 # 2 licor
 dict(src=['BB@830-1000', 'MF@0-240'], label='#1 PASTA DE CACAO', cap='LICOR DE CACAO',
      txt='Número uno: la pasta de cacao, también llamada licor de cacao o masa de cacao. A pesar del nombre, no tiene nada de alcohol. Es simplemente el grano tostado y molido hasta formar una pasta espesa, que contiene en partes más o menos iguales los sólidos del cacao y su grasa natural, la manteca de cacao.'),
 dict(src=['MF@280-559', 'GA@1000-1150'], label='#1 PASTA DE CACAO', cap='LA BASE DE TODO',
      txt='Esta pasta es la base de casi todos los chocolates que vas a ver hoy. Cuando un empaque dice setenta por ciento de cacao, se refiere a la suma de todo lo que viene del grano: la pasta, la manteca y el cacao en polvo. El resto suele ser azúcar, leche y otros ingredientes. Por eso, cuanto más alto el porcentaje, normalmente menos dulce es el chocolate.'),
 # 3 manteca
 dict(src=['S18@0-28', 'GA@1000-1150'], label='#2 MANTECA DE CACAO', cap='SE DERRITE EN LA BOCA',
      txt='Número dos: la manteca de cacao, una grasa comestible de color amarillo pálido que se extrae del grano. Tiene una propiedad casi mágica: su punto de fusión está apenas por debajo de la temperatura del cuerpo humano. Por eso una barra de buen chocolate se mantiene sólida en el empaque, pero se derrite suavemente en la boca.'),
 # 4 polvo
 dict(src=['MF@0-240', 'BB@830-1000'], label='#3 CACAO EN POLVO', cap='VAN HOUTEN, 1828',
      txt='Número tres: el cacao en polvo. En 1828, el holandés Coenraad Johannes van Houten patentó un proceso para separar la manteca de cacao del licor de cacao. Lo que quedaba, ya sin buena parte de la grasa, era la base del cacao en polvo. Curiosamente, su invento tardó en cambiar la forma de comer chocolate: las variedades secas y tradicionales siguieron siendo populares hasta principios del siglo veinte.'),
 dict(src=['NL@3-58', 'GA@1150-1300'], label='#3 CACAO EN POLVO', cap='EL CACAO HOLANDÉS',
      txt='Y luego está el cacao alcalinizado, también llamado cacao holandés. Se trata con un agente alcalino, casi siempre carbonato de potasio mezclado con agua, para reducir la acidez natural del cacao. El resultado es un polvo más oscuro y menos amargo que el cacao natural. Eso sí, el proceso también reduce mucho algunos de los compuestos vegetales naturales del cacao.'),
 # 5 hornear
 dict(src=['BK@3-75', 'MF@280-559'], label='#4 CHOCOLATE PARA HORNEAR', cap='SIN AZÚCAR',
      txt='Número cuatro: el chocolate para hornear. En su versión más pura es simplemente licor de cacao solidificado, sin una gota de azúcar, y si lo pruebas solo es intensamente amargo. Por eso las recetas que lo usan llevan bastante azúcar. Este comercial de 1955 de Baker\'s Chocolate muestra cómo se derretía para cubrir pasteles.'),
 dict(src=['BK@3-75', 'S1@0-28'], label='#4 CHOCOLATE PARA HORNEAR', cap='35% DE LICOR',
      txt='Hoy se vende en varias versiones: sin azúcar, amargo, semiamargo y dulce, según cuánta azúcar lleve. En Estados Unidos, el chocolate amargo para hornear debe contener al menos un treinta y cinco por ciento de licor de cacao, y el chocolate dulce, al menos un quince por ciento.'),
 # 6 negro
 dict(src=['S1@0-28', 'BB@1200-1300'], label='#5 CHOCOLATE NEGRO', cap='70% A 100%',
      txt='Número cinco: el chocolate negro, también llamado chocolate amargo. Se hace con licor de cacao, manteca de cacao y azúcar, sin leche. Muchas marcas imprimen el porcentaje de cacao en el empaque, y las barras para cocinar suelen ir del setenta al cien por ciento. En la Unión Europea, el chocolate negro debe tener por lo menos un treinta y cinco por ciento de sólidos de cacao.'),
 dict(src=['NT@1-25', 'GA@1150-1300'], label='#5 CHOCOLATE NEGRO', cap='DOS AÑOS DE VIDA',
      txt='Un dato curioso: el chocolate negro dura más que el de leche. Los antioxidantes de los sólidos de cacao lo conservan, así que puede durar unos dos años, mientras que el chocolate con leche tiene menos antioxidantes y además grasa de leche, que se echa a perder. Y en Estados Unidos, la moda del porcentaje y el origen del grano creció después de 1984, cuando llegó la marca francesa Valrhona.'),
 # 7 leche
 dict(src=['GA@0-200', 'NT@1-25'], label='#6 CHOCOLATE CON LECHE', cap='DANIEL PETER, 1875',
      txt='Número seis: el chocolate con leche. Durante años nadie lograba hacerlo, porque el agua de la leche no se mezclaba con la manteca de cacao, y el resultado era un desastre aceitoso. Hasta que en 1875, en Vevey, Suiza, el chocolatero Daniel Peter logró combinar el cacao con leche condensada, un invento reciente de su vecino y amigo Henri Nestlé.'),
 dict(src=['GA@1300-1450', 'CK@30-300'], label='#6 CHOCOLATE CON LECHE', cap='GALA PETER, 1887',
      txt='En 1887 salió a la venta la primera marca de chocolate con leche para comer, Gala Peter, llamada así por la palabra griega para leche. La receta se filtró a otros fabricantes cercanos, y Suiza pronto dominó el mercado. A principios del siglo veinte llegaron Milka, Cadbury Dairy Milk y la barra Hershey, y el consumo mundial de cacao se disparó.'),
 dict(src=['GA@0-200', 'GA@1300-1450'], label='#6 CHOCOLATE CON LECHE', cap='MENOS PASTA DE CACAO',
      txt='Comparado con el negro, el chocolate con leche tiene menos pasta de cacao y, además, sólidos de leche. Aunque es rico en manteca de cacao, su sabor a cacao es más suave. Estas imágenes vienen de una película sobre la fábrica de Hershey, en Pensilvania, que muestra el viaje del cacao desde la plantación tropical hasta la barra envuelta.'),
 # 8 blanco
 dict(src=['S18@0-28', 'NT@1-25'], label='#7 CHOCOLATE BLANCO', cap='NESTLÉ, 1936',
      txt='Número siete: el chocolate blanco, hecho solo con manteca de cacao, azúcar y sólidos de leche. No lleva sólidos de cacao, por eso es color marfil. Nestlé lo vendió por primera vez en tableta en 1936, y según la empresa, nació por accidente: fabricaban un recubrimiento para un producto de vitaminas y le agregaron manteca de cacao. Aunque el término ya aparecía en 1917 en la revista Scientific American, que lo describía como un producto de manteca de cacao y azúcar que comía el ejército suizo. La tableta de Nestlé se llamó Galak, y en el Reino Unido, Milkybar.'),
 dict(src=['NL@3-58', 'S3@0-28'], label='#7 CHOCOLATE BLANCO', cap='MÍNIMO 20% DE MANTECA',
      txt='En Estados Unidos, durante años, no se podía vender como chocolate sin un permiso especial. Después de una década de presión de los fabricantes, en 2002 la FDA creó por primera vez una norma para el chocolate blanco, que entró en vigor en 2004 y exige que tenga al menos un veinte por ciento de manteca de cacao.'),
 # 9 rubi
 dict(src=['S4@0-28', 'BB@460-640'], label='#8 CHOCOLATE RUBÍ', cap='BARRY CALLEBAUT, 2017',
      txt='Número ocho: el chocolate rubí, de color rosa o morado. La empresa belga y suiza Barry Callebaut lo presentó el 5 de septiembre de 2017, después de empezar a desarrollarlo en 2004, y lo anunció como el cuarto tipo natural de chocolate, junto al negro, al de leche y al blanco.'),
 dict(src=['S4@0-28', 'S10@0-28'], label='#8 CHOCOLATE RUBÍ', cap='¿EL CUARTO CHOCOLATE?',
      txt='El método exacto es un secreto comercial. En la industria se especula que se hace con granos de cacao sin fermentar, que pueden tener un color rojizo natural. Y no todos están convencidos de que sea realmente un tipo nuevo: algunos expertos dicen que es más una estrategia de marketing, en plena moda del rosa en las redes sociales.'),
 # 10 rubio
 dict(src=['S3@0-28', 'GA@1150-1300'], label='#9 CHOCOLATE RUBIO', cap='UN ACCIDENTE',
      txt='Número nueve: el chocolate rubio. Se inventó alrededor de 2005 de forma accidental, cuando alguien dejó chocolate blanco en un baño maría durante varios días. El calor lento lo tostó y le dio un color dorado y un sabor a caramelo. La marca francesa Valrhona lo vende desde 2012.'),
 # 11 cobertura
 dict(src=['BB@1000-1200', 'S1@0-28'], label='#10 CHOCOLATE DE COBERTURA', cap='32% A 39% DE MANTECA',
      txt='Número diez: el chocolate de cobertura. Tiene más manteca de cacao que el chocolate normal, entre un treinta y dos y un treinta y nueve por ciento. Esa grasa extra, combinada con un templado preciso, le da más brillo, un chasquido más firme al romperlo y una textura más cremosa.'),
 dict(src=['MF@280-559', 'BB@830-1000'], label='#10 CHOCOLATE DE COBERTURA', cap='TEMPLADO PRECISO',
      txt='Y para llamarse cobertura hay reglas: el chocolate negro de cobertura debe tener al menos un treinta y cinco por ciento de sólidos de cacao, incluyendo un mínimo de treinta y uno por ciento de manteca. El chocolate con leche de cobertura, por su parte, debe tener al menos un veinticinco por ciento de sólidos de cacao. Estas reglas son las que separan a una cobertura profesional de una barra común.'),
 # 12 gianduja
 dict(src=['S7@0-28', 'GA@1300-1450'], label='#11 GIANDUJA', cap='TURÍN, ERA NAPOLEÓNICA',
      txt='Número once: el gianduja, una mezcla de chocolate con alrededor de un treinta por ciento de pasta de avellana, inventada en Turín durante la época de Napoleón. Cuando en 1806 Napoleón impuso el bloqueo continental contra los productos británicos, el cacao escaseó en los puertos bajo control francés, y en el Piamonte abundaban las avellanas.'),
 dict(src=['S7@0-28', 'BB@1200-1300'], label='#11 GIANDUJA', cap='GIANDUIOTTO, 1852',
      txt='En 1852, el fabricante turinés Caffarel inventó el gianduiotto, un pequeño lingote de gianduja con forma de bote volteado. El nombre viene de Gianduja, un personaje del carnaval y de las marionetas que representa al piamontés típico. Y como el aceite de avellana es líquido a temperatura ambiente, el gianduja es más suave que el chocolate normal.'),
 # 13 trufas
 dict(src=['S9@0-28', 'S3@0-28'], label='#12 TRUFAS', cap='CHAMBÉRY, NAVIDAD DE 1895',
      txt='Número doce: las trufas de chocolate. Las creó el pastelero Louis Dufour en la ciudad francesa de Chambéry el día de Navidad de 1895. Tienen un centro de ganache, una mezcla de chocolate y crema, cubierto con cacao en polvo, coco o nueces picadas. Y su nombre viene de su parecido con las trufas, el famoso hongo subterráneo.'),
 dict(src=['S9@0-28', 'GA@1300-1450'], label='#12 TRUFAS', cap='CALIFORNIA, 1973',
      txt='Hay versiones suizas, belgas y estadounidenses. En Estados Unidos, la moda de las trufas se le atribuye en gran parte a Alice Medrich, que en 1973, después de probarlas en Francia, empezó a hacer en Berkeley unas trufas más grandes e irregulares. En 1977 abrió su propia tienda, Cocolat, que pronto se convirtió en una cadena.'),
 # 14 pralines
 dict(src=['S3@0-28', 'S9@0-28'], label='#13 PRALINÉS', cap='TRES SIGNIFICADOS',
      txt='Número trece: los pralinés, una palabra que significa cosas distintas según dónde estés. En Francia, el praliné es una mezcla firme de almendras o avellanas con azúcar caramelizada. En Nueva Orleans, es un dulce suave y cremoso de jarabe con nueces pecanas y leche o crema, parecido a un dulce de leche.'),
 dict(src=['S3@0-28', 'CK@300-620'], label='#13 PRALINÉS', cap='EL BOMBÓN BELGA',
      txt='Y en Bélgica, praliné es el nombre del clásico bombón: una pieza de chocolate negro o de leche rellena de ganache, crema de mantequilla o pasta de frutos secos. Así que si en Bruselas pides una caja de pralinés, no te van a dar almendras caramelizadas, sino una caja de bombones como esta.'),
 # 15 chispas
 dict(src=['S17@0-28', 'BB@1300-1600'], label='#14 CHISPAS DE CHOCOLATE', cap='TOLL HOUSE, 1938',
      txt='Número catorce: las chispas de chocolate. Nacieron en 1938, cuando Ruth Graves Wakefield, del Toll House Inn en Whitman, Massachusetts, agregó trozos de una barra de chocolate semiamargo de Nestlé a una receta de galletas. Las galletas fueron un éxito enorme, y así nació la galleta con chispas de chocolate. De hecho, la marca Toll House de Nestlé lleva el nombre de aquella posada.'),
 dict(src=['S17@0-28', 'CK@30-300'], label='#14 CHISPAS DE CHOCOLATE', cap='PAGO: CHOCOLATE GRATIS',
      txt='En 1939, Wakefield llegó a un acuerdo con Nestlé para imprimir su receta en el empaque de la barra, a cambio de chocolate gratis de por vida. Al principio, Nestlé incluía una pequeña herramienta para cortar la barra en trocitos. Y en 1941, Nestlé y al menos un competidor empezaron a vender el chocolate directamente en forma de chispas.'),
 # 16 champurrado
 dict(src=['S14@0-28', 'GA@400-700'], label='#15 CHAMPURRADO', cap='ATOLE DE CHOCOLATE',
      txt='Número quince: el champurrado, un atole de chocolate, una bebida caliente y espesa de México hecha con masa de maíz. Es muy popular en Día de Muertos y en las posadas de la temporada navideña, cuando se sirve junto a los tamales, pero también se toma en desayunos y cenas durante todo el año.'),
 dict(src=['S14@0-28', 'GA@400-700'], label='#15 CHAMPURRADO', cap='EL MOLINILLO',
      txt='Para preparar estas bebidas se crearon herramientas especiales como el molinillo, el batidor de madera tradicional, que hoy también se usa para el chocolate caliente tradicional en muchos países que fueron colonias españolas. Es una tradición que conecta directamente con aquellas bebidas espumosas de los pueblos antiguos.'),
 # 17 modica
 dict(src=['S15@0-28', 'MF@0-240'], label='#16 CHOCOLATE DE MÓDICA', cap='SICILIA, HECHO EN FRÍO',
      txt='Número dieciséis: el chocolate de Módica, de Sicilia, Italia, una especialidad con indicación geográfica protegida. Se hace en frío, siguiendo una receta tradicional: el cacao se muele a mano y no pasa por el conchado, el largo batido que hace suave a la mayoría de los chocolates. Por eso el azúcar no se disuelve del todo y la barra tiene una textura granulosa.'),
 dict(src=['S15@0-28', 'S10@0-28'], label='#16 CHOCOLATE DE MÓDICA', cap='HERENCIA ESPAÑOLA',
      txt='La receta llegó con los españoles, durante su dominio en el sur de Italia, y probablemente aprendieron de los aztecas la técnica de moler el cacao en metate. La gran diferencia es que el chocolate de Módica lleva azúcar, un ingrediente que los aztecas no tenían. Es como probar un pedacito de la historia del chocolate en una sola barra.'),
 # 18 brigadeiro
 dict(src=['GA@1150-1300', 'NL@3-58'], label='#17 BRIGADEIRO', cap='BRASIL, 1945',
      txt='Número diecisiete: el brigadeiro, el dulce de chocolate de Brasil. Se hace con leche condensada, cacao en polvo y mantequilla, y se cubre con chispitas de chocolate para que no se pegue. Lo creó la confitera Heloísa Nabuco de Oliveira para promover la candidatura presidencial del brigadier Eduardo Gomes en 1945, y de ahí viene su nombre.'),
 dict(src=['BB@1000-1200', 'S3@0-28'], label='#17 BRIGADEIRO', cap='UN DULCE DE CAMPAÑA',
      txt='Así que el brigadeiro es, literalmente, un dulce que nació como propaganda política, con el nombre de un militar candidato a la presidencia. Con los años se volvió un clásico de la repostería brasileña, y gracias a la migración de brasileños a otros países, hoy se puede encontrar en muchas partes del mundo.'),
 # 19 chocolate caliente
 dict(src=['S14@0-28', 'GA@1000-1150'], label='#18 CHOCOLATE CALIENTE', cap='ESPESO O LIGERO',
      txt='Y número dieciocho: el chocolate caliente, que cambia según el país. En América Latina se toma especiado; en Italia y en España, muy espeso; y en Estados Unidos, el cacao caliente suele ser más ligero. El chocolate caliente hecho con chocolate derretido es menos dulce y más espeso que el que se prepara solo con cacao en polvo.'),
 dict(src=['GA@400-700', 'S6@0-28'], label='#18 CHOCOLATE CALIENTE', cap='DE VUELTA AL ORIGEN',
      txt='En cierto modo, el chocolate caliente es volver al origen. A finales del siglo dieciséis, el jesuita español José de Acosta, que vivió en Perú y en México, describió aquella bebida como algo repugnante para quien no estaba acostumbrado a ella. Durante la mayor parte de su historia, el chocolate no se comía: se bebía. Las barras, los bombones y las chispas son inventos muy recientes comparados con aquellas bebidas amargas y espumosas que los pueblos de Mesoamérica preparaban mucho antes de que llegaran los europeos.'),
 dict(src=['BB@1200-1300', 'S1@0-28'], label=T, cap='',
      txt='Pasta de cacao, manteca, cacao en polvo, chocolate para hornear, negro, con leche, blanco, rubí, rubio, de cobertura, gianduja, trufas, pralinés, chispas, champurrado, chocolate de Módica, brigadeiros y chocolate caliente. Todos salen de las mismas semillas de una mazorca tropical.'),
 dict(src=['GA@1300-1450', 'S4@0-28'], label=T, cap='',
      txt='¿Cuál es tu favorito? ¿Eres de chocolate negro, de leche o de blanco? ¿Y has probado el rubí o el champurrado? Cuéntanos en los comentarios. Y si te gustó este video, suscríbete para descubrir todos los tipos de comida, explicados.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
