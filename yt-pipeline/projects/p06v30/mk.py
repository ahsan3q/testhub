import json
T = 'TIPOS DE ARROZ'
S = [
 dict(src=['TH@200-330', 'S1@0-28'], label=T, cap='',
      txt='Blanco, integral, basmati, jazmín, glutinoso, arborio, bomba, negro, rojo, salvaje, vaporizado, instantáneo e inflado. Y luego todo lo que se cocina con él: paella, risotto, sushi, chaufa, biryani, gallo pinto, arroz a la mexicana y arroz con leche. Hoy vamos a explicar todos los tipos de arroz, uno por uno, y de dónde salió cada uno.'),
 dict(src=['RJ@40-200', 'S14@0-28'], label=T, cap='9,000 AÑOS',
      txt='Empecemos por el principio. El arroz es la semilla de una hierba, Oryza sativa, y es el alimento básico de más de la mitad de la población del mundo. Fue domesticado en China hace unos nueve mil años, por pueblos neolíticos del valle del río Yangtsé. Desde ahí llegó a Corea, a Japón y, con las migraciones austronesias, a las islas del sudeste asiático y hasta Madagascar.'),
 dict(src=['TH@330-480', 'S20@0-28'], label=T, cap='800 MILLONES DE TONELADAS',
      txt='Existe además otra especie, el arroz africano, que fue domesticado de forma independiente en África hace unos tres mil años. El arroz llegó a América después de 1492. En 2023, el mundo produjo ochocientos millones de toneladas de arroz; China e India juntas sumaron el cincuenta y dos por ciento, y el noventa por ciento de toda la producción salió de Asia.'),
 dict(src=['RP@560-790', 'TH@480-620'], label=T, cap='CÁSCARA, SALVADO Y GERMEN',
      txt='Antes de seguir, una lección rápida. Cada grano de arroz tiene una cáscara que no se puede comer, y debajo, una capa de salvado y un germen. Según cuánto de eso se quite en el molino, obtenemos arroz integral o arroz blanco. Y la textura depende sobre todo de dos almidones: la amilosa, que deja los granos sueltos, y la amilopectina, que los vuelve pegajosos y cremosos.'),
 # 1 blanco
 dict(src=['RP@30-170', 'MR@0-30'], label='#1 ARROZ BLANCO', cap='SIN SALVADO NI GERMEN',
      txt='Número uno: el arroz blanco. Es el más común del mundo, y es simplemente el mismo grano al que se le quitó la cáscara, la capa de salvado y el germen. Eso lo vuelve más blanco, más suave y más rápido de cocinar, pero también le quita parte de sus nutrientes. Por eso el arroz blanco puede enriquecerse después para devolverle algunas vitaminas del grupo B.'),
 # 2 integral
 dict(src=['S8@0-28', 'RP@400-560'], label='#2 ARROZ INTEGRAL', cap='SOLO SIN CÁSCARA',
      txt='Número dos: el arroz integral. Es un grano entero al que solo se le quitó la cáscara exterior, que no es comestible. Conserva la capa de salvado y el germen, y por eso tiene ese color café claro. De hecho, el arroz rojo, el dorado y el negro también son arroces integrales, solo que con capas exteriores de otros colores.'),
 dict(src=['TH@620-760', 'S8@0-28'], label='#2 ARROZ INTEGRAL', cap='35 A 51 MINUTOS',
      txt='El precio de conservar el salvado es el tiempo. Un estudio de 2003 calculó que el arroz integral necesita entre treinta y cinco y cincuenta y un minutos de cocción. Además dura menos en la alacena, unos seis meses, aunque guardarlo bien cerrado, en el refrigerador o en el congelador alarga mucho su vida.'),
 # 3 basmati
 dict(src=['S3@0-28', 'TH@30-200'], label='#3 BASMATI', cap='"FRAGANCIA" EN SÁNSCRITO',
      txt='Número tres: el basmati. Es un arroz de grano largo, delgado y aromático, originario del subcontinente indio, sobre todo de regiones como Haryana y el Punyab, en India y Pakistán. Su nombre viene de dos raíces del sánscrito: vas, que significa fragancia, y mati, que significa que está presente o impregnada. Es decir, el arroz que lleva el aroma adentro.'),
 dict(src=['HK@560-700', 'S3@0-28'], label='#3 BASMATI', cap='INDIA 65% - PAKISTÁN 35%',
      txt='La primera mención escrita del basmati aparece en el poema épico Heer Ranjha, compuesto por el poeta punyabí Waris Shah en 1766. Hoy India produce más del setenta por ciento del basmati del mundo, y en el comercio internacional India tiene el sesenta y cinco por ciento y Pakistán el treinta y cinco. Además, en India un arroz solo puede llamarse basmati si cumple medidas mínimas de largo y ancho.'),
 # 4 jazmin
 dict(src=['S4@0-28', 'TH@760-890'], label='#4 ARROZ JAZMÍN', cap='TAILANDIA: HOM MALI',
      txt='Número cuatro: el arroz jazmín. Es otro grano largo y aromático, pero del sudeste asiático: se cultiva sobre todo en Tailandia, Camboya, Laos y el sur de Vietnam. Su perfume recuerda al pandan y a las palomitas de maíz, y viene de un compuesto natural llamado dos acetil uno pirrolina. Curiosamente, no tiene ninguna relación con la flor de jazmín.'),
 dict(src=['TH@200-330', 'S4@0-28'], label='#4 ARROZ JAZMÍN', cap='KHAO DAWK MALI 105',
      txt='Su origen se rastrea hasta un pueblo de la provincia tailandesa de Chonburi, donde se encontró la variedad original. A una muestra, la número ciento cinco, la eligieron por su grano largo, blanco como el jazmín, y su fragancia, y así nació el Khao Dawk Mali ciento cinco. Cocido es suave y un poco pegajoso: unas tres veces más pegajoso que el arroz largo estadounidense.'),
 # 5 glutinoso
 dict(src=['S7@0-28', 'TH@480-620'], label='#5 ARROZ GLUTINOSO', cap='SIN GLUTEN',
      txt='Número cinco: el arroz glutinoso, también llamado arroz pegajoso o arroz dulce. Su nombre engaña, porque no tiene nada de gluten, como ningún arroz. Se llama así porque, al cocinarse, se vuelve pegajoso como el pegamento. La razón es que casi no tiene amilosa: su almidón es prácticamente todo amilopectina, y por eso sus granos son opacos en lugar de translúcidos.'),
 dict(src=['TH@330-480', 'S7@0-28'], label='#5 ARROZ GLUTINOSO', cap='6,530 VARIEDADES',
      txt='Se cultiva en buena parte de Asia, desde Laos y Tailandia hasta Japón y Corea. Un estudio genético de 2002 encontró que la mutación que lo vuelve pegajoso tuvo un solo origen, probablemente en las tierras altas del sudeste asiático continental. Y hasta 2013, el banco genético internacional de arroz conservaba unas seis mil quinientas treinta variedades de arroz glutinoso de cinco continentes.'),
 # 6 arborio
 dict(src=['S2@0-28', 'HK@0-60'], label='#6 ARBORIO', cap='VALLE DEL PO, ITALIA',
      txt='Número seis: el arborio. Es un arroz italiano de grano medio que debe su nombre a Arborio, un municipio del valle del Po, en la región del Piamonte. Sus granos redondos tienen mucha amilopectina, así que al cocinarse quedan firmes, cremosos y masticables. Por eso es el arroz más famoso para el risotto, y también se usa para hacer arroz con leche.'),
 dict(src=['S5@0-28', 'S2@0-28'], label='#6 ARBORIO', cap='RISOTTO: SIN ENJUAGAR',
      txt='El risotto se cocina con caldo hasta que queda cremoso. En Italia también se usan otras variedades como el carnaroli, el vialone nano y el maratelli, que se consideran las mejores y las más caras. El secreto es que el arroz no se enjuaga ni se escurre, porque lavarlo le quitaría el almidón que le da esa textura cremosa. Y requiere atención constante.'),
 # 7 bomba
 dict(src=['S15@0-28', 'HK@560-700'], label='#7 BOMBA', cap='ARROZ DE VALENCIA',
      txt='Número siete: el bomba. Es un arroz de grano corto que se cultiva sobre todo en el este de España, y se usa en la paella y en otros platos de la cocina valenciana. A diferencia de otros granos cortos, tiene poca amilopectina, así que no se pega como el arroz de sushi ni espesa el caldo como el arborio.'),
 dict(src=['TH@620-760', 'S1@0-28'], label='#7 BOMBA', cap='ABSORBE 2 O 3 VECES SU VOLUMEN',
      txt='Su gran virtud es que absorbe dos o tres veces su volumen en agua sin reventarse, y los granos mantienen su forma. Por eso es uno de los arroces más caros de España. La paella, por cierto, toma su nombre del sartén ancho y poco profundo donde se cocina, y en su forma moderna nació a mediados del siglo diecinueve, alrededor de la laguna de la Albufera, junto a Valencia.'),
 dict(src=['S1@0-28', 'RJ@40-200'], label='#7 BOMBA', cap='CONEJO, POLLO Y CARACOLES',
      txt='Hay tres versiones principales: la paella valenciana, con conejo, pollo, pato y caracoles; la paella mixta, y la de mariscos. Pero los valencianos defienden que solo la valenciana es la paella verdadera. Y un detalle curioso: en España, la paella se incluye tradicionalmente en el menú de los restaurantes los jueves.'),
 # 8 sushi
 dict(src=['RJ@200-260', 'RP@30-170'], label='#8 ARROZ PARA SUSHI', cap='ARROZ CON VINAGRE',
      txt='Número ocho: el arroz para sushi. Lo que define al sushi no es el pescado crudo, sino el arroz: un arroz blanco de grano medio, sazonado con vinagre, azúcar y sal. La palabra sushi viene de un antiguo adjetivo japonés que significaba agrio, porque el plato original era pescado fermentado dentro de arroz, que después se tiraba.'),
 dict(src=['S18@0-28', 'RJ@40-200'], label='#8 ARROZ PARA SUSHI', cap='HANAYA YOHEI, 1824',
      txt='El nigiri, el sushi de pescado sobre una bolita de arroz prensado a mano, se le atribuye a Hanaya Yohei, alrededor de 1824, y en el periodo Edo era comida rápida. Y no hay que confundirlo con el onigiri, la bola de arroz japonesa envuelta en alga nori: el onigiri lleva arroz simple, a veces con un poco de sal, pero sin vinagre.'),
 # 9 negro
 dict(src=['S9@0-28', 'TH@30-200'], label='#9 ARROZ NEGRO', cap='EL "ARROZ PROHIBIDO"',
      txt='Número nueve: el arroz negro, también llamado arroz morado o arroz prohibido. Su capa de salvado tiene muchísimas antocianinas, unos pigmentos naturales, y al cocinarse se vuelve de un morado profundo. El nombre de arroz prohibido es sobre todo un recurso de mercadotecnia, basado en la idea de que alguna vez estuvo reservado a la realeza china.'),
 # 10 rojo
 dict(src=['S10@0-28', 'HK@360-420'], label='#10 ARROZ ROJO', cap='SABOR A NUEZ',
      txt='Número diez: el arroz rojo. También debe su color a las antocianinas, y normalmente se come sin pulir o parcialmente pulido, con su capa de salvado rojiza. Tiene un sabor parecido a la nuez, y entre los arroces que se comen con el salvado es el de mayor valor nutricional. Eso sí: según los estudios, pulirlo le quita parte de esa ventaja.'),
 # 11 salvaje
 dict(src=['HK@360-420', 'TH@330-480'], label='#11 ARROZ SALVAJE', cap='NO ES ARROZ',
      txt='Número once: el arroz salvaje, que en realidad no es arroz. Es el grano de cuatro especies de hierbas del género Zizania, parientes lejanas del arroz verdadero dentro de la misma tribu botánica. Crecen en el agua poco profunda de lagos pequeños y arroyos lentos, y su grano tiene una cubierta masticable y un sabor ligeramente vegetal. Tres de esas cuatro especies son nativas de Norteamérica.'),
 dict(src=['TH@760-890', 'HK@560-700'], label='#11 ARROZ SALVAJE', cap='MANOOMIN',
      txt='Para el pueblo ojibwe de Norteamérica es un alimento sagrado, y lo llaman manoomin. Tradicionalmente se cosecha desde una canoa: una persona rema mientras la otra dobla las espigas con dos palos de madera y las golpea para que los granos caigan dentro. En 2018, la nación ojibwe de White Earth llegó a reconocerle derechos propios al arroz salvaje, incluido el derecho a existir y prosperar.'),
 # 12 vaporizado
 dict(src=['RP@560-790', 'HK@0-60'], label='#12 ARROZ VAPORIZADO', cap='HERVIDO CON CÁSCARA',
      txt='Número doce: el arroz vaporizado, también llamado precocido o convertido. Es arroz que se hierve parcialmente con todo y cáscara, en tres pasos: remojo, vapor y secado. Ese proceso empuja los nutrientes, sobre todo la tiamina, del salvado hacia el interior del grano, así que el arroz vaporizado blanco termina pareciéndose al integral en nutrición. Además lo protege de los gorgojos.'),
 dict(src=['RP@400-560', 'TH@480-620'], label='#12 ARROZ VAPORIZADO', cap='UNCLE BEN\'S, 1943',
      txt='En los años diez, los químicos Erich Huzenlaub y Francis Heron Rogers inventaron un método industrial de vaporizado. Forrest Mars se interesó, y en 1942 nació en Houston la empresa Converted Rice, que vendía toda su producción a las fuerzas armadas, porque el arroz se podía lanzar en paracaídas sin riesgo de gorgojos. En 1943 salió al mercado como Uncle Ben\'s, y fue el arroz más vendido de Estados Unidos hasta los años noventa.'),
 # 13 instantaneo
 dict(src=['MR@0-58', 'MS@36-60'], label='#13 ARROZ INSTANTÁNEO', cap='MINUTE RICE, 1946',
      txt='Número trece: el arroz instantáneo. Es arroz blanco que se cocina parcialmente y luego se deshidrata, de modo que en casa queda listo en unos cinco minutos, en lugar de los veinte o treinta del arroz blanco normal. Lo inventó Ataullah Ozai-Durrani en 1939, y General Foods lo comercializó masivamente desde 1946 con el nombre de Minute Rice, que todavía se vende.'),
 dict(src=['MS@36-60', 'MR@0-58'], label='#13 ARROZ INSTANTÁNEO', cap='MÁS GRANOS ROTOS',
      txt='El truco es formar grietas o pequeños agujeros en el grano con agua caliente o vapor antes de secarlo, para que después el agua entre más rápido. Pero tiene sus costos: es más caro que el arroz blanco por el procesamiento, el agrietado deja más granos rotos en el paquete y, como todo arroz blanco, pierde nutrientes que sí tiene el integral.'),
 # 14 inflado
 dict(src=['RK@0-68', 'RP@30-170'], label='#14 ARROZ INFLADO', cap='DESDE 1904',
      txt='Número catorce: el arroz inflado. Se expande con calor y presión, y es parte de las cocinas tradicionales del sur, el este y el sudeste de Asia. En Occidente se produce comercialmente desde 1904, gracias al botánico estadounidense Alexander P. Anderson. En China, Corea y Japón todavía hay vendedores ambulantes que lo inflan en una cámara de acero, y el estruendo al liberar la presión les sirve de anuncio.'),
 dict(src=['RK@0-68', 'MR@0-30'], label='#14 ARROZ INFLADO', cap='RICE KRISPIES, 1928',
      txt='El arroz inflado más famoso de Occidente es Rice Krispies, que Kellogg lanzó en 1928. Al agregarle leche, los granos colapsan y hacen esos ruiditos que se volvieron su lema: snap, crackle and pop, ya usado desde 1929. En 1939, la marca hasta presumía que el cereal seguía flotando crujiente después de dos horas en la leche.'),
 # 15 frito
 dict(src=['HK@700-900', 'S13@0-28'], label='#15 ARROZ FRITO Y CHAUFA', cap='DINASTÍA SUI',
      txt='Número quince: el arroz frito. Es arroz ya cocido, salteado en wok o en sartén con huevo, verduras, carne o mariscos. El registro más antiguo es de la dinastía Sui, entre los años quinientos ochenta y nueve y seiscientos dieciocho, en la ciudad china de Yangzhou, como una forma práctica de aprovechar el arroz que sobraba. De hecho, con arroz recién hecho no sale tan bien.'),
 dict(src=['S13@0-28', 'HK@560-700'], label='#15 ARROZ FRITO Y CHAUFA', cap='PERÚ: CHIFA',
      txt='Y aquí entra Perú. A finales del siglo diecinueve y principios del veinte llegaron trabajadores de la provincia china de Cantón, que se establecieron sobre todo en Lima y en la costa. De su cocina mezclada con ingredientes peruanos nació el chifa, y de ahí el arroz chaufa, cuyo nombre viene del cantonés chaofan, que significa precisamente arroz frito.'),
 # 16 biryani
 dict(src=['S16@0-28', 'TH@30-200'], label='#16 BIRYANI', cap='AIN-I-AKBARI, 1589',
      txt='Número dieciséis: el biryani, un plato de arroz con carne, mariscos o verduras especiadas, cocinado lentamente. Ya existía en la India de los mogoles, aunque se discute si nació ahí, y probablemente desciende de un plato persa. El texto mogol Ain-i-Akbari, escrito entre 1589 y 1596 en tiempos del emperador Akbar, ya menciona dos platos de arroz: el pilau y el biryani. Su nombre viene del persa: birinj biryan, que significa justamente arroz frito o arroz tostado.'),
 # 17 arroz con pollo
 dict(src=['S12@0-28', 'HK@360-420'], label='#17 ARROZ CON POLLO', cap='¿ESPAÑA O PUERTO RICO?',
      txt='Número diecisiete: el arroz con pollo, un clásico de toda Latinoamérica. En República Dominicana lo llaman locrio de pollo. Se discute si nació en España o en Puerto Rico, y muchos puertorriqueños insisten en que no se puede hacer sin cerveza y aceite de achiote, ingredientes que casi no se usan en la cocina española, donde el color amarillo lo da el azafrán.'),
 # 18 gallo pinto
 dict(src=['S19@0-28', 'TH@620-760'], label='#18 GALLO PINTO', cap='NICARAGUA VS. COSTA RICA',
      txt='Número dieciocho: el gallo pinto, arroz con frijoles de Centroamérica. Tanto Nicaragua como Costa Rica lo consideran su plato nacional, y su origen exacto es motivo de disputa entre ambos países, aunque hay acuerdo general en que sus raíces son afrocaribeñas. Su nombre viene del aspecto moteado que le dan los frijoles negros o rojos al arroz.'),
 # 19 mexicana
 dict(src=['HK@700-900', 'S12@0-28'], label='#19 ARROZ A LA MEXICANA', cap='SOPA DE ARROZ',
      txt='Número diecinueve: el arroz a la mexicana, también llamado arroz rojo o sopa de arroz. Se prepara enjuagando y remojando arroz blanco de grano medio, dorándolo en manteca o aceite hasta que se vuelve translúcido, y luego agregando una salsa de jitomate, cebolla y ajo licuados con caldo de pollo. Los españoles llevaron el arroz a México desde el siglo dieciséis.'),
 dict(src=['RP@30-170', 'S1@0-28'], label='#19 ARROZ A LA MEXICANA', cap='EN EE.UU.: "SPANISH RICE"',
      txt='Es especialmente popular en el centro y el norte de México y en el suroeste de Estados Unidos, donde se le dice arroz español. Casi siempre acompaña a otro plato: mole, frijoles refritos, pollo rostizado o carne asada. Y es una de las preparaciones más comunes de toda la cocina mexicana.'),
 # 20 con leche
 dict(src=['S17@0-28', 'RP@30-170'], label='#20 ARROZ CON LECHE', cap='EN TODO EL MUNDO',
      txt='Número veinte: el arroz con leche. Existen versiones de este postre en casi todas las regiones del mundo, sobre todo en Asia, donde el arroz es el alimento básico. Las primeras recetas inglesas, llamadas whitepot, son de la época de los Tudor. Algunas versiones se espesan solo con el almidón del arroz y otras llevan huevo, y en muchos lugares se sirve con canela.'),
 # cierre
 dict(src=['TH@200-330', 'S1@0-28'], label=T, cap='',
      txt='Blanco, integral, basmati, jazmín, glutinoso, arborio, bomba, de sushi, negro, rojo, salvaje, vaporizado, instantáneo e inflado. Y con ellos, la paella, el risotto, el sushi, el chaufa, el biryani, el arroz con pollo, el gallo pinto, el arroz a la mexicana y el arroz con leche. Todo empezó con una hierba domesticada hace nueve mil años en China.'),
 dict(src=['RJ@40-200', 'S4@0-28'], label=T, cap='',
      txt='¿Cuál es tu favorito? ¿Eres de paella, de chaufa, de gallo pinto o de arroz con leche? ¿Y cuál faltó en la lista? Cuéntanos en los comentarios. Y si te gustó este video, suscríbete para descubrir todos los tipos de comida, explicados.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
