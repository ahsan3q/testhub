import json
T = 'DE VUELTA A 1972'
S = [
 dict(src=['CK@1-26', 'OC@7-33'], label=T, cap='',
      txt='Imagina que es 1972. La gasolina cuesta unos treinta y seis centavos de dólar el galón, la familia se reúne frente a un solo televisor en la sala y, a principios de los setenta, por primera vez, los televisores a color empiezan a venderse más que los de blanco y negro. Para cambiar de canal, casi siempre alguien tiene que levantarse del sillón.'),
 dict(src=['LT@1-26', 'GN@20-120'], label=T, cap='LA AMÉRICA QUE RECORDAMOS',
      txt='Fue un año enorme. En febrero, el presidente Richard Nixon viajó a China. En diciembre, la misión Apolo diecisiete dejó las últimas huellas humanas en la Luna. Ese mismo año se estrenó El Padrino, nació el canal HBO y una pequeña empresa llamada Atari puso en los bares una máquina con dos rayitas y una pelota: Pong.'),
 dict(src=['WP@1-54', 'CH@1-26'], label=T, cap='COMERCIALES REALES',
      txt='Pero entre programa y programa, lo que de verdad marcaba el ritmo de la casa eran los comerciales. Hoy vamos a ver anuncios reales de 1972, rescatados de viejas cintas y rollos de película: autos con defensas de acero, una lavadora con rueditas, un cereal rosa, un muñeco de masa y un hombre que comía piñas de pino. Vámonos de vuelta a 1972.'),
 dict(src=['OD@7-32', 'SN@3-30'], label=T, cap='SIN CIGARRILLOS',
      txt='Y hay algo que ya no vas a ver en esta lista. Desde el dos de enero de 1971, una ley federal prohibió los anuncios de cigarrillos en la radio y la televisión de Estados Unidos. Así que 1972 fue el primer año completo sin vaqueros fumando entre programa y programa. Los anunciantes que quedaron fueron los autos, la comida y los productos para el hogar.'),
 # Wesson
 dict(src=['WO@1-16', 'WO@1-26'], label='WESSON · 1972', cap='ACEITE WESSON',
      txt='Empezamos en la cocina, con el aceite Wesson. En este anuncio, una familia se sienta a la mesa frente a una montaña de pollo frito, y un niño pelirrojo no deja de comer. El mensaje final aparece sobre la botella: cocina tan ligero como se ve. En 1972, la ligereza ya era un argumento de venta.'),
 dict(src=['WO@1-26', 'WP@12-40'], label='WESSON', cap='DAVID WESSON',
      txt='La marca lleva el nombre de David Wesson, un químico estadounidense que a finales del siglo diecinueve encontró la manera de quitarle el olor y el sabor fuerte al aceite de semilla de algodón. Antes de eso, en muchas cocinas se freía con manteca de cerdo. Su aceite vegetal, claro y sin olor, cambió la manera de cocinar de millones de familias.'),
 # Lipton
 dict(src=['LT@1-15', 'LT@1-26'], label='LIPTON · 1972', cap='EL SILBATO DE LIPTON',
      txt='El siguiente es el té Lipton. En 1972, la campaña hablaba del silbato de Lipton, como el de una tetera a punto de hervir. Vemos parejas jóvenes, velas encendidas y tazas humeantes. El té caliente se vendía como un momento romántico y tranquilo, lejos del ruido de los años setenta.'),
 dict(src=['LT@1-26', 'GN@130-260'], label='THOMAS LIPTON', cap='DE GLASGOW A CEILÁN',
      txt='Detrás de la marca hay un personaje de novela: Thomas Lipton, un comerciante escocés que abrió su primera tienda de abarrotes en Glasgow en 1871. Para surtir sus tiendas compró plantaciones de té, y en 1890 viajó a Ceilán, hoy Sri Lanka, para cerrar negocios con los cultivadores. Y además, entre 1899 y 1930 desafió cinco veces la Copa América de vela, sin ganarla nunca.'),
 # Whirlpool
 dict(src=['WP@1-20', 'WP@21-54'], label='WHIRLPOOL · 1972', cap='SOBRE RUEDITAS',
      txt='Ahora, uno de los anuncios más graciosos del año: la lavadora Whirlpool que se mueve sobre rueditas. Un hombre con cara de resignación empuja la máquina de un lado a otro del departamento. Es una lavadora portátil, pensada para casas pequeñas, que se conecta a la llave del fregadero y luego se guarda en un rincón.'),
 dict(src=['WP@29-54', 'WP@2-30'], label='WHIRLPOOL', cap='FÁCIL DE EMPUJAR',
      txt='El remate aparece al final, junto al logotipo: con Whirlpool, somos fáciles de empujar. La compañía nació en 1911 en Benton Harbor, Michigan, con el nombre de Upton Machine Company, y durante años sus lavadoras se vendieron en las tiendas Sears bajo otra marca. En los setenta, sus anuncios usaban el humor para vender algo tan poco emocionante como lavar la ropa.'),
 # Pillsbury
 dict(src=['PB@1-25', 'PB@1-25'], label='PILLSBURY · 1972', cap='POPPIN FRESH',
      txt='Pasamos a un personaje que todos reconocen: el muñequito de masa de Pillsbury. En este comercial de 1972, sale de una lata de masa refrigerada, la que se abre con un golpe y un estallido, y aparece en la mesa entre panecillos recién horneados. Se llama Poppin Fresh, aunque casi todos lo conocen como el Doughboy.'),
 dict(src=['PB@1-25', 'SN@1-30'], label='EL DOUGHBOY', cap='HOO HOO',
      txt='Fue creado en 1965 por Rudy Perz, de la agencia Leo Burnett, la misma agencia del Hombre Marlboro y del tigre Toño. Lo animaban cuadro por cuadro, con la técnica de animación stop motion. Y tenía una costumbre que lo hizo famoso: cuando alguien le picaba la panza con el dedo, soltaba una risita. Esa risita sigue siendo su sello.'),
 # Snackin Cake
 dict(src=['SN@1-30', 'SN@2-30'], label='SNACKIN CAKE · BETTY CROCKER', cap='SIN NADA QUE LAVAR',
      txt='De la masa pasamos al pastel. Este anuncio de Betty Crocker presenta el Snackin Cake, una mezcla para pastel que se revolvía y se horneaba en el mismo molde. El texto del anuncio lo dice todo: algo especial para comer, y casi nada que lavar. Para una época en que más mujeres trabajaban fuera de casa, la idea era irresistible.'),
 dict(src=['SN@5-30', 'WO@1-26'], label='BETTY CROCKER', cap='UNA MUJER QUE NUNCA EXISTIÓ',
      txt='Y un dato que sorprende a mucha gente: Betty Crocker nunca existió. Fue un personaje inventado en 1921 por la empresa Washburn Crosby, que después formó parte de General Mills, para firmar las respuestas a las cartas de los clientes. Con los años, le dieron un rostro pintado, un programa de radio y su propio libro de cocina.'),
 # Jewel
 dict(src=['JW@1-26', 'JW@1-26'], label='JEWEL FOOD STORES · 1972', cap='MIDNIGHT JEWEL',
      txt='Ahora viajamos a Chicago, con un comercial local de los supermercados Jewel. Según el Museo de la Televisión Clásica de Chicago, este anuncio se transmitió el veintiocho de julio de 1972. Anunciaba el Midnight Jewel: más de setenta tiendas abiertas hasta la medianoche, los siete días de la semana, algo que en esos años era toda una novedad.'),
 dict(src=['JW@1-26', 'GN@260-330'], label='JEWEL', cap='DEL CAFÉ A DOMICILIO',
      txt='Jewel tiene una historia curiosa. Nació en Chicago en 1899, cuando Frank Vernon Skiff empezó a vender café de puerta en puerta, con entrega a domicilio. En 1902 el negocio tomó el nombre de Jewel Tea Company. Con los años se convirtió en una de las grandes cadenas de supermercados del Medio Oeste, y en Chicago mucha gente todavía la llama simplemente Jewels.'),
 dict(src=['JW@1-26', 'JW@1-20'], label='JEWEL', cap='CORN FLAKES A MEDIANOCHE',
      txt='El anuncio cuenta tres historias: un hombre al que se le acabó la comida en plena fiesta, una mujer que trabaja todo el día y solo puede comprar de noche, y una joven que busca hojuelas de maíz porque, dice, su papá es insoportable si no tiene su cereal en la mañana. Y al fondo se ven papas fritas vendidas en cajas de cartón.'),
 # Cheerios
 dict(src=['CH@1-26', 'CH@1-26'], label='CHEERIOS · 1972', cap='GET UP AND GO',
      txt='Siguiente: Cheerios, con el lema levántate y ponte en marcha con Cheerios. Este anuncio de 1972 tiene todo lo que se asociaba con la juventud de los setenta: una playa, olas, un surfista, una pareja tomada de la mano al atardecer. El cereal ya no se vendía solo como desayuno de niños, sino como combustible para una vida activa.'),
 dict(src=['CH@1-26', 'PP@1-15'], label='CHEERIOS', cap='CHEERIOATS',
      txt='Cheerios salió a la venta en 1941, pero no con ese nombre. General Mills lo lanzó como CheeriOats, un cereal de avena inflada con forma de pequeños aros. En 1945 le cambió el nombre a Cheerios, después de que la competencia, Quaker Oats, reclamara los derechos sobre la palabra oats, avena en inglés.'),
 # Pink Panther Flakes
 dict(src=['PP@1-27', 'PP@2-27'], label='PINK PANTHER FLAKES · POST', cap='EL CEREAL ROSA',
      txt='Y del cereal más clásico pasamos al más extraño: Pink Panther Flakes, de Post. Eran hojuelas de maíz azucaradas de color rosa, con la Pantera Rosa en la caja. El anuncio animado muestra a la Pantera Rosa con su estilo de siempre, sin decir una sola palabra. Y como las hojuelas eran rosas, al servir el plato la leche también se pintaba de rosa.'),
 dict(src=['PP@2-27', 'CH@1-26'], label='LA PANTERA ROSA', cap='DE LOS CRÉDITOS AL DESAYUNO',
      txt='La Pantera Rosa nació en los créditos animados de la película La Pantera Rosa, de 1963, creados por el estudio DePatie Freleng. El personaje gustó tanto que recibió sus propias caricaturas y, más tarde, su programa en la televisión de los sábados. El cereal, en cambio, no duró mucho en los supermercados, y hoy pocos lo recuerdan.'),
 # Plymouth Duster
 dict(src=['PD@10-35', 'PD@11-36'], label='PLYMOUTH GOLD DUSTER', cap='ARTHUR GODFREY',
      txt='Es hora de hablar de autos. Este comercial de principios de los setenta presenta el Plymouth Gold Duster, y el anfitrión es Arthur Godfrey, una de las voces más famosas de la radio y la televisión estadounidense de los años cuarenta y cincuenta. Godfrey camina alrededor del auto, en un estudio completamente blanco, como si fuera una joya en un aparador.'),
 dict(src=['PD@10-34', 'PD@11-36'], label='ARTHUR GODFREY', cap='EL DEL UKULELE',
      txt='Godfrey cantaba, tocaba el ukulele y leía los anuncios con un tono burlón que el público adoraba. Por cierto, uno de los patrocinadores con los que más se le identificaba era el té Lipton. Y 1972 fue un año de despedida para él: en abril terminó su programa diario en la radio CBS, el último gran programa diario de entretenimiento de la radio nacional.'),
 dict(src=['PD@11-36', 'OD@7-32'], label='PLYMOUTH DUSTER', cap='EL COMPACTO DE CHRYSLER',
      txt='El Duster apareció a finales de 1969, como modelo 1970: un cupé compacto de Plymouth, la marca económica de Chrysler, construido sobre la base del Valiant. El Gold Duster era un paquete de lujo con emblemas y franjas doradas, alfombra de pared a pared, asientos de vinil plisado, llantas de cara blanca y techo de vinil. Se ofreció hasta 1975.'),
 # Cutlass
 dict(src=['OC@7-33', 'OC@7-33'], label='OLDSMOBILE CUTLASS SUPREME · 1972', cap='SI TUS AMIGOS TE VIERAN',
      txt='El siguiente es el Oldsmobile Cutlass Supreme. En este comercial, un hombre con un puro en la boca, interpretado por el actor James Hampton, se presenta con su Cutlass color vino frente a la estación de bomberos, y hasta el jefe de bomberos se queda impresionado. El lema del anuncio: si tus amigos pudieran verte ahora.'),
 dict(src=['OC@8-33', 'PD@10-34'], label='JAMES HAMPTON', cap='EL AUTO MÁS VENDIDO',
      txt='James Hampton era conocido por la comedia F Troop, y años después interpretó al papá de Michael J. Fox en la película Teen Wolf. El Cutlass, por su parte, estaba a punto de vivir su mejor época: en 1976 se convirtió en el auto más vendido de Estados Unidos, y mantuvo ese título hasta 1981. Al final del anuncio aparece un consejo que hoy parece obvio: abróchate el cinturón.'),
 # Delta 88
 dict(src=['OD@7-32', 'OD@7-32'], label='OLDSMOBILE DELTA 88 · 1972', cap='DEFENSAS DE ACERO',
      txt='Y otro Oldsmobile, el Delta ochenta y ocho, con un lema muy de la época: no es solo otro auto bonito. Este comercial muestra algo poco común en los anuncios de autos: una demostración de las defensas. La cámara enseña los soportes de acero de resorte que sostienen el parachoques, y el auto recibe golpes a baja velocidad.'),
 dict(src=['OD@7-32', 'OC@8-30'], label='OLDSMOBILE DELTA 88', cap='LA NUEVA LEY',
      txt='No era casualidad. El gobierno de Estados Unidos había aprobado una nueva norma de seguridad: a partir de los modelos de 1973, las defensas delanteras debían resistir un choque a cinco millas por hora sin dañar las luces ni otros elementos de seguridad. Los fabricantes empezaron a presumir sus defensas reforzadas antes de que la ley entrara en vigor.'),
 # Coca-Cola
 dict(src=['CK@1-26', 'CK@1-26'], label='COCA-COLA · 1972', cap='LA BOTELLA',
      txt='Llegamos a la bebida que no podía faltar: Coca-Cola. En este anuncio de 1972 vemos la vida diaria de la ciudad: un letrero que dice coma aquí, un taxista que toma su refresco en el auto, jóvenes riendo en una cafetería. Y al final, la botella sola, con el lema en inglés: it is the real thing, es lo auténtico.'),
 dict(src=['CK@1-26', 'LT@1-26'], label='COCA-COLA', cap='IT IS THE REAL THING',
      txt='Ese lema llegó en 1969 y acompañó a Coca-Cola durante los primeros años setenta. Fue la época del famoso anuncio de la colina, en el que jóvenes de todo el mundo cantaban que querían comprarle al mundo una Coca-Cola. Este comercial es más sencillo, pero tiene el mismo mensaje: un refresco presente en cada momento del día.'),
 # Grape-Nuts / Euell Gibbons
 dict(src=['GN@20-200', 'GN@200-400'], label='GRAPE-NUTS · EUELL GIBBONS', cap='CÓMO SE HACÍA UN COMERCIAL',
      txt='Y para terminar, algo muy especial: no un comercial, sino la película que muestra cómo se hacía uno. Se llama Stalking the Wild Cranberry y sigue la filmación de un anuncio del cereal Grape-Nuts de Post. La produjo George Gage Productions, la casa que filmó el comercial para la agencia Benton and Bowles, con discusiones, ensayos y tomas falsas.'),
 dict(src=['GN@400-600', 'GN@600-820'], label='EUELL GIBBONS', cap='EL HOMBRE DE LA NATURALEZA',
      txt='La estrella era Euell Gibbons, un naturalista famoso por su libro Stalking the Wild Asparagus, sobre plantas silvestres que se pueden comer. A principios de los setenta, Post lo convirtió en la cara de Grape-Nuts, el cereal del regreso a la naturaleza. Caminaba por el bosque, hablaba de plantas silvestres y soltó una frase que se volvió chiste nacional: ¿has comido alguna vez un pino? Muchas partes son comestibles.'),
 dict(src=['GN@100-300', 'GN@500-800'], label='GRAPE-NUTS', cap='NI UVAS NI NUECES',
      txt='Por cierto, Grape-Nuts no tiene ni uvas ni nueces. El cereal lo creó Charles William Post en 1897. Una explicación es que Post creía que al hornear el cereal se formaba azúcar de uva, es decir, glucosa, y como además sabía a nuez, juntó las dos ideas. Otra dice que los granitos parecían semillas de uva. Euell Gibbons murió en 1975, pero su frase del pino sigue en la memoria de toda una generación.'),
 dict(src=['WP@2-54', 'CK@1-26'], label=T, cap='',
      txt='Aceite, té, una lavadora con rueditas, un muñeco de masa, un pastel en su propio molde, supermercados abiertos a medianoche, cereales en la playa y de color rosa, autos con defensas de acero y una botella de Coca-Cola. Así se veía la televisión en 1972: inocente, colorida y, a veces, un poco ridícula.'),
 dict(src=['PP@2-27', 'PB@1-25'], label=T, cap='',
      txt='¿Cuál de estos comerciales recuerdas tú, o cuál te contaron tus papás o tus abuelos? ¿Probaste alguna vez el cereal rosa de la Pantera Rosa o le picaste la panza al muñeco de Pillsbury? Cuéntanos en los comentarios. Y si te gustó este viaje a 1972, suscríbete para más recuerdos de los días dorados de América.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
