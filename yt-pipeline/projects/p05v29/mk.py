import json
T = 'NAVIDAD EN LOS AÑOS 50'
S = [
 dict(src=['CH@30-200', 'VP@0-160'], label=T, cap='',
      txt='Cierra los ojos por un momento e imagina una sala de estar en la Navidad de los años cincuenta. Un árbol cargado de escarcha brillante, luces que burbujean, un tren eléctrico dando vueltas en el piso y una familia entera frente a una cámara de cine casera. Muchas de esas cosas ya no existen. Hoy vamos a recordarlas una por una.'),
 dict(src=['GR@20-250', 'CH@200-400'], label=T, cap='PELÍCULAS CASERAS REALES',
      txt='Casi todo lo que vas a ver en este video son películas caseras auténticas, filmadas por familias estadounidenses de la época y conservadas hoy en archivos públicos. No son actores. Son niños de verdad abriendo regalos de verdad, en salas de estar que ya no existen, y en mañanas de Navidad que alguien quiso guardar para siempre.'),
 dict(src=['TG@150-420', 'HM@270-430'], label=T, cap='1950: FROSTY',
      txt='Para ponernos en ambiente, un dato musical. En 1950, el cantante vaquero Gene Autry grabó Frosty the Snowman, una canción escrita por Jack Rollins y Steve Nelson. La escribieron justamente después del enorme éxito que Autry había tenido el año anterior con Rudolph, el reno de la nariz roja. Así sonaba la Navidad en esos años. Ahora sí, empecemos.'),
 # 1 aluminio
 dict(src=['VP@160-420', 'CH@400-600'], label='#1 EL ÁRBOL DE ALUMINIO', cap='1958 - MEDIADOS DE LOS 60',
      txt='Número uno: el árbol de Navidad de aluminio. Fue popular en Estados Unidos desde 1958 hasta mediados de los años sesenta. Tenía agujas de papel metálico plateado y no se iluminaba con luces colgadas en las ramas, sino desde abajo, con una rueda de colores giratoria que lo pintaba de rojo, azul, verde y amarillo.'),
 dict(src=['CH@600-860', 'VP@420-680'], label='#1 EL ÁRBOL DE ALUMINIO', cap='EVERGLEAM: 25 DÓLARES',
      txt='Los primeros se fabricaron alrededor de 1955 en Chicago, pero entre 1959 y 1969 casi todos salieron de una sola ciudad: Manitowoc, en Wisconsin, donde la Aluminum Specialty Company produjo más de un millón de árboles en esa década. Su modelo estrella, el Evergleam, se vendía en las tiendas a veinticinco dólares, y hasta aparecía en el catálogo de Sears.'),
 dict(src=['GR@380-600', 'VP@0-160'], label='#1 EL ÁRBOL DE ALUMINIO', cap='1965: CHARLIE BROWN',
      txt='¿Qué lo mató? Un especial de televisión. En 1965, A Charlie Brown Christmas usó el árbol de aluminio como símbolo de una Navidad demasiado comercial, y a ese programa se le atribuye el final de su época. Para 1967, la moda ya casi había terminado. En 1989 se vendían por veinticinco centavos en ventas de garaje, y en 2005 un raro árbol rosa se vendió por internet en tres mil seiscientos dólares.'),
 # 2 burbuja
 dict(src=['WH@5-90', 'TG@150-420'], label='#2 LAS LUCES DE BURBUJA', cap='NOMA, 1946',
      txt='Número dos: las luces de burbuja. Eran pequeños tubos de vidrio con un líquido de color que, al calentarse con un foco, empezaba a hervir y a burbujear sin parar. Las patentó en Estados Unidos Carl W. Otis en 1944, y en 1946 las lanzó NOMA, uno de los mayores fabricantes de luces navideñas del país.'),
 dict(src=['CH@200-400', 'WH@5-90'], label='#2 LAS LUCES DE BURBUJA', cap='HIERVE A 39.6 °C',
      txt='El truco estaba en el líquido: casi siempre cloruro de metileno, un solvente tóxico que hierve a solo treinta y nueve grados y medio. Por eso iba sellado dentro del vidrio. Las primeras versiones usaban aceite ligero o alcanfor, y a veces se veía un trocito blanco flotando arriba del tubo hasta que el calor lo disolvía y comenzaban las burbujas.'),
 dict(src=['GR@20-250', 'TG@150-420'], label='#2 LAS LUCES DE BURBUJA', cap='OCHO EN SERIE',
      txt='Las originales venían en series de ocho, conectadas una tras otra, a quince voltios cada una. Fueron muy populares desde los años cuarenta hasta los setenta, cuando las pequeñas lucecitas miniatura terminaron reemplazándolas. Este comercial en vivo de Westinghouse, de 1952, muestra lo importante que era entonces elegir bien los focos del árbol.'),
 # 3 escarcha
 dict(src=['CH@30-200', 'GR@20-250'], label='#3 LA ESCARCHA DE PLOMO', cap='MÁS QUE LAS LUCES',
      txt='Número tres: la escarcha plateada, esas tiras finitas y brillantes que caían de cada rama como si fueran carámbanos. En los años cincuenta era tan popular que muchas familias usaban más escarcha que luces, en parte porque era menos peligrosa en los árboles de aluminio, algunos de los cuales estaban hechos de papel aluminizado que podía arder.'),
 dict(src=['VP@420-680', 'CH@400-600'], label='#3 LA ESCARCHA DE PLOMO', cap='NO SE OSCURECÍA',
      txt='Durante varias décadas, la mejor escarcha se fabricó con lámina de plomo. A diferencia de la plata, el plomo no se oscurecía con el tiempo, así que conservaba su brillo año tras año. Y caía pesada y recta, colgando de las ramas de una forma que las versiones de plástico nunca lograron imitar del todo.'),
 dict(src=['TG@150-420', 'HM@270-430'], label='#3 LA ESCARCHA DE PLOMO', cap='FDA, 1971',
      txt='El problema, claro, era el plomo. Por la preocupación de que los niños se intoxicaran, en agosto de 1971 la FDA concluyó que la escarcha de plomo era un riesgo innecesario y convenció a fabricantes e importadores de dejar de producirla y traerla a partir del primero de enero de 1972. Curiosamente, nunca la prohibió formalmente. Simplemente desapareció de las tiendas.'),
 # 4 glass wax
 dict(src=['GW@3-58', 'CH@600-860'], label='#4 LAS PLANTILLAS DE GLASS WAX', cap='GOLD SEAL, 1945',
      txt='Número cuatro: decorar las ventanas con Glass Wax. Era un limpiador de vidrios creado en 1945 por la Gold Seal Company, la pequeña empresa de Harold Schafer en Dakota del Norte, que había empezado escribiendo a máquina sus etiquetas y pegándolas a mano en latas viejas en el sótano de su casa.'),
 dict(src=['GW@3-58', 'VP@160-420'], label='#4 LAS PLANTILLAS DE GLASS WAX', cap='1948: TODO EL PAÍS',
      txt='En 1948, Glass Wax se empezó a vender en todo el país y las ventas se dispararon. Y en Navidad tenía un uso especial: como ves en este comercial, se vendía con plantillas navideñas para pintar en las ventanas campanas, estrellas, el trineo de Santa y la frase Merry Christmas. Al terminar las fiestas, se limpiaba el vidrio y listo.'),
 # 5 sears
 dict(src=['CH@30-200', 'TG@150-420'], label='#5 EL CATÁLOGO DE LOS DESEOS', cap='SEARS WISH BOOK, 1933',
      txt='Número cinco: el catálogo de los deseos de Sears. El primer Wish Book se publicó en 1933 y llegaba a las casas en agosto o septiembre, lleno de juguetes y regalos navideños. Para muchos niños, ese libro grueso y lleno de fotos era la forma de armar su lista de regalos para Santa, página por página, mucho antes de que existieran las tiendas en internet.'),
 dict(src=['GR@20-250', 'CH@400-600'], label='#5 EL CATÁLOGO DE LOS DESEOS', cap='1993: FIN DEL GRAN CATÁLOGO',
      txt='Sears llegó a ofrecer de todo por correo, desde ropa hasta árboles de aluminio. Pero en 1993 dejó de publicar sus grandes catálogos en Estados Unidos, y el Wish Book empezó a encogerse año tras año. Hoy la lista de regalos se hace en una pantalla, y aquel catálogo de papel quedó como un recuerdo de otra época.'),
 # 6 lionel
 dict(src=['LN@0-200', 'TG@150-420'], label='#6 EL TREN LIONEL', cap='FUNDADA EN 1900',
      txt='Número seis: el tren eléctrico bajo el árbol. La compañía Lionel fue fundada en Nueva York en 1900 por Joshua Lionel Cowen y Harry C. Grant, y durante décadas su nombre fue sinónimo de trenes de juguete. Durante la Segunda Guerra Mundial su producción de trenes se detuvo, y al terminar la guerra, la Navidad de muchas familias volvió a girar alrededor de una vía circular.'),
 dict(src=['LN@200-400', 'CH@200-400'], label='#6 EL TREN LIONEL', cap='MAGNE-TRACTION',
      txt='En comerciales como este, Lionel presumía de su tracción magnética, llamada Magne-Traction, y anunciaba trenes desde diecinueve dólares con noventa y cinco. En muchas casas, la vía se armaba alrededor del árbol, y la locomotora con sus vagones daba vuelta tras vuelta bajo las ramas, como en estas imágenes.'),
 dict(src=['LN@0-200', 'GR@380-600'], label='#6 EL TREN LIONEL', cap='LA TELEVISIÓN GANÓ',
      txt='Pero los gustos cambiaron. La televisión afectó el éxito de la compañía, que entró en declive después de que la familia Cowen dejó la empresa, y en 1969 la línea de trenes pasó a manos de General Mills. Los trenes Lionel se siguen fabricando hoy, pero ya no son el regalo obligado de cada Navidad.'),
 # 7 potato head
 dict(src=['TD@3-68', 'CH@600-860'], label='#7 MR. POTATO HEAD', cap='1952: CON PAPA DE VERDAD',
      txt='Número siete: Mr. Potato Head, pero el original. Lo inventó en 1949 el juguetero de Brooklyn George Lerner, y Hasbro, que entonces se llamaba Hassenfeld Brothers, comenzó a distribuirlo en 1952. Y aquí está la sorpresa: la caja no traía ninguna papa. Solo traía ojos, nariz, boca, sombrero y una pipa con puntas para clavar en una papa de verdad o en otra verdura.'),
 dict(src=['TD@3-68', 'VP@420-680'], label='#7 MR. POTATO HEAD', cap='PRIMER JUGUETE EN TV',
      txt='Fue el primer juguete anunciado en la televisión, y en su primer año se vendieron más de un millón de juegos. Antes, la idea casi terminó como premio dentro de cajas de cereal, porque Post había comprado los derechos, pero Lerner y los Hassenfeld los recuperaron pocos meses después. Este comercial de muñecas de 1954 muestra cómo se vendían los juguetes en aquella televisión en vivo.'),
 dict(src=['GR@20-250', 'TG@150-420'], label='#7 MR. POTATO HEAD', cap='1964: CUERPO DE PLÁSTICO',
      txt='¿Por qué cambió? Por las quejas de verduras podridas olvidadas en los cuartos de los niños y por nuevas reglas de seguridad del gobierno. En 1964, Hasbro empezó a incluir una papa de plástico en la caja y a hacer las piezas menos puntiagudas. Y la famosa pipa acompañó al personaje hasta 1987.'),
 # 8 hula hoop
 dict(src=['HM@20-58', 'VP@160-420'], label='#8 LA FIEBRE DEL HULA HOOP', cap='WHAM-O, 1958',
      txt='Número ocho: la fiebre del hula hoop. La compañía californiana Wham-O lanzó su aro de plástico en 1958, a menos de dos dólares. La locura empezó en julio de ese año, y en menos de cuatro meses se vendieron veinticinco millones de aros. En dos años, las ventas superaron los cien millones.'),
 dict(src=['HM@20-58', 'GR@380-600'], label='#8 LA FIEBRE DEL HULA HOOP', cap='100 MILLONES EN 2 AÑOS',
      txt='La idea venía de Australia, donde los niños jugaban con aros de bambú, y donde la empresa Toltoys ya había vendido cuatrocientos mil aros de plástico en 1957. Pero fue en Estados Unidos donde se convirtió en una verdadera fiebre nacional, gracias a regalos promocionales, publicidad en todo el país y su venta en tiendas de cada ciudad.'),
 # 9 conad
 dict(src=['RT@100-200', 'CH@30-200'], label='#9 LA LÍNEA DE SANTA', cap='DICIEMBRE DE 1955',
      txt='Número nueve: la llamada a Santa por teléfono. Según la historia que se cuenta, en diciembre de 1955 un anuncio de Sears publicó un número de teléfono para que los niños hablaran con Santa, pero el número tenía un error: estaba a un solo dígito del centro del Comando de Defensa Aérea Continental, CONAD, en Colorado Springs.'),
 dict(src=['RT@560-626', 'TG@150-420'], label='#9 LA LÍNEA DE SANTA', cap='CORONEL HARRY SHOUP',
      txt='De acuerdo con entrevistas, una niña llamó y contestó el coronel Harry Shoup. Ella le preguntó si era Santa Claus. Shoup, un hombre serio, pensó primero que era una broma y respondió con brusquedad. Pero en Nochebuena, alguien de su equipo colocó una imagen de Santa en el tablero que se usaba para seguir aviones no identificados, y Shoup vio la oportunidad.'),
 dict(src=['RT@100-200', 'GR@20-250'], label='#9 LA LÍNEA DE SANTA', cap='HOY: NORAD',
      txt='Fue la primera vez que las fuerzas armadas de Estados Unidos emitieron un comunicado sobre el rastreo del trineo de Santa, aunque en ese momento no se repitió en los años siguientes. Con el tiempo, el NORAD convirtió la idea en una tradición anual. Lo que desapareció fue el origen: un anuncio de periódico con un número equivocado.'),
 # 10 santa / desfiles
 dict(src=['SQ@700-1000', 'DP@10-75'], label='#10 EL SANTA DE LOS ANUNCIOS', cap='SUNDBLOM, 1931',
      txt='Número diez: el Santa de las tiendas y de los anuncios. Desde 1931, el artista Haddon Sundblom pintó a Santa Claus para los anuncios de Coca-Cola, con traje rojo y aspecto cálido y regordete, y lo siguió haciendo durante los siguientes treinta y tres años. Su primer modelo fue un amigo suyo, Lou Prentice. Muchos creen que él inventó la imagen moderna de Santa, pero no es así.'),
 dict(src=['DP@10-75', 'RT@100-200'], label='#10 EL SANTA DE LOS ANUNCIOS', cap='DESFILES NAVIDEÑOS',
      txt='Las tiendas también tenían sus propios desfiles. El de Toronto lo inició la tienda Eaton en 1905, y el desfile de Macy en Nueva York comenzó en 1924, inspirado en él. Lo que ves aquí es una película casera de 1958 que, según el archivo, muestra el desfile navideño de Disneyland, con familias enteras llenando las aceras para verlo pasar.'),
 dict(src=['SQ@100-700', 'DL@130-210'], label='#10 EL SANTA DE LOS ANUNCIOS', cap='1949: SANTA Y LA REINA',
      txt='Y para los niños que no podían ir a la ciudad, existían películas como esta: Santa and the Fairy Snow Queen, de 1949, una fantasía navideña en colores inspirada libremente en El Cascanueces, con soldados de juguete, muñecas que bailan y un Santa de barba enorme. Así de sencillo era el espectáculo de Navidad en aquellos años.'),
 # 11 amahl
 dict(src=['KD@3-55', 'TG@150-420'], label='#11 ÓPERA EN VIVO EN NOCHEBUENA', cap='NBC, 24 DIC 1951',
      txt='Número once: una ópera en vivo por televisión en Nochebuena. El 24 de diciembre de 1951, la cadena NBC transmitió en directo desde el Estudio 8H del Rockefeller Center Amahl y los visitantes nocturnos, del compositor Gian Carlo Menotti. Fue la primera ópera escrita especialmente para la televisión en Estados Unidos, y el debut del programa Hallmark Hall of Fame.'),
 dict(src=['WH@5-90', 'CH@600-860'], label='#11 ÓPERA EN VIVO EN NOCHEBUENA', cap='"LO MEJOR QUE HAS HECHO"',
      txt='A pocos días de la transmisión, Menotti todavía no había terminado la partitura. Pero después del ensayo general, el famoso director Arturo Toscanini le dijo: esto es lo mejor que has hecho. Imagina a una familia de los años cincuenta reunida frente a un televisor en blanco y negro, escuchando una ópera nueva en vivo. Algo así hoy sería casi impensable.'),
 # 12 peliculas caseras
 dict(src=['KD@3-55', 'CH@30-200'], label='#12 LAS PELÍCULAS CASERAS', cap='KODAK, 1959',
      txt='Y número doce: filmar la Navidad en película. En diciembre de 1959, Kodak pedía en este comercial una Navidad de dar y recibir, con cámaras y rollos de película como regalo. Las películas caseras que has visto en este video existen gracias a eso: alguien compró una cámara, la cargó con película y filmó a sus hijos frente al árbol.'),
 dict(src=['HM@270-430', 'CH@30-200'], label='#12 LAS PELÍCULAS CASERAS', cap='CALIFORNIA, 1956',
      txt='Esta, por ejemplo, fue filmada por una familia de Modesto, en California, en 1956. Y esta otra muestra las Navidades de una familia entre 1951 y 1954. Después había que mandar a revelar el rollo, esperar días y armar el proyector en la sala para verlo todos juntos. Hoy grabamos todo con el teléfono en un segundo, y esa espera ya no existe.'),
 dict(src=['CH@400-600', 'VP@0-160'], label=T, cap='',
      txt='Árboles de aluminio, luces que burbujeaban, escarcha de plomo, ventanas pintadas con Glass Wax, el catálogo de los deseos, trenes eléctricos, papas con cara, aros de plástico, un número equivocado y una ópera en vivo. Así era la Navidad de los años cincuenta, y casi todo eso ya desapareció.'),
 dict(src=['GR@20-250', 'CH@600-860'], label=T, cap='',
      txt='¿Cuál de estas cosas había en tu casa, o en la de tus abuelos? ¿Tuvieron un árbol de aluminio o un tren eléctrico? Cuéntanos en los comentarios. Y si te gustó este viaje a la Navidad de los años cincuenta, suscríbete para más recuerdos de los días dorados de América.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
