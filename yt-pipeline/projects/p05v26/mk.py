import json
T = 'COMERCIALES NAVIDEÑOS DE LOS 60'
S = [
 dict(src=['CH@1-16', 'CB@10-40'], label=T, cap='',
      txt='Diciembre en los años sesenta. La familia se sentaba frente a un televisor de bulbos, casi siempre en blanco y negro, y entre programa y programa aparecían los anuncios de la temporada: autos nuevos bajo el árbol, muñecas que hablaban, regalos envueltos con moño y, sí, hasta cartones de cigarrillos con tarjeta de felicitación.'),
 dict(src=['CC@1-30', 'KC@2-27'], label=T, cap='12 COMERCIALES',
      txt='Hoy repasamos doce comerciales reales de la temporada navideña de los años sesenta. Algunos venden juguetes que todavía existen. Otros venden cosas que, por ley o por costumbre, ya nunca verás en la televisión. Todos son anuncios auténticos de la época. Empezamos con el número doce.'),
 dict(src=['CH@17-60', 'T6@1-80'], label=T, cap='LA TELE DE LOS SESENTA',
      txt='En esos años, un mismo patrocinador podía ser dueño de un programa completo. Las marcas pagaban especiales navideños, ponían su nombre en la pantalla y hasta pedían a los actores del programa que presentaran el producto. La frontera entre el programa y el anuncio era muy delgada, y los niños de la casa veían absolutamente todo.'),
 # 12 Chevrolet
 dict(src=['CH@1-30', 'CH@33-60'], label='CHEVROLET · 1961', cap='#12',
      txt='Número doce: Chevrolet y sus compras de Navidad. En este anuncio de finales de 1960, un presentador camina por un estudio decorado con árboles de Navidad, muñecos de nieve y casitas de cartón, y nos presenta los modelos de 1961 como si fueran regalos esperando bajo el árbol.'),
 dict(src=['CH@53-96', 'CH@57-104'], label='CORVAIR LAKEWOOD · 1961', cap='',
      txt='Uno de los protagonistas es el Corvair, el compacto de Chevrolet con motor trasero, de seis cilindros y enfriado por aire. Para 1961 llegó la versión camioneta, la Lakewood. Como el motor iba atrás, la cajuela estaba adelante, y el anuncio lo presume: el presentador abre el cofre y ahí aparece el espacio para los regalos.'),
 dict(src=['CH@71-118', 'CH@33-80'], label='CORVAIR · 1961', cap='',
      txt='La historia del Corvair no terminó bien. En 1965, Ralph Nader publicó el libro Unsafe at Any Speed, inseguro a cualquier velocidad, y su primer capítulo atacaba la suspensión trasera del Corvair. Un estudio del gobierno de 1972 concluyó después que no era más peligroso que otros autos similares, pero las ventas ya se habían desplomado. Chevrolet dejó de fabricarlo en 1969.'),
 # 11 Tammy
 dict(src=['TM@1-24', 'TM@12-40'], label='TAMMY · IDEAL', cap='#11',
      txt='Número once: Tammy, de Ideal Toy Company. Este anuncio empieza en un estadio lleno de gente que forma su nombre letra por letra, como si Tammy fuera una estrella de cine. Ideal la presentó en la Feria Internacional del Juguete de 1962, con doce pulgadas de alto, para competir directamente con Barbie.'),
 dict(src=['TM@30-58', 'TM@38-66'], label='TAMMY · 1962', cap='',
      txt='La diferencia estaba en la imagen. Barbie era una modelo sofisticada; Tammy era la muchacha de al lado, una adolescente sencilla, con ropa de escuela y su perrito. El lema la vendía como la muñeca que te encanta vestir. Durante un par de años le quitó ventas a Barbie, pero a mediados de la década su popularidad cayó, y para 1966 Ideal ya la había retirado.'),
 # 10 Trik-Trak
 dict(src=['TT@1-22', 'TT@15-40'], label='TRIK-TRAK · TRANSOGRAM', cap='#10',
      txt='Número diez: Trik-Trak, de Transogram. Era una pista para un carrito de pilas, pero con una idea curiosa: no hacían falta tramos rectos. Las paredes de cada curva guiaban al auto, así que podías armar el circuito por toda la habitación. Su lema lo decía todo: el truco está en la pista.'),
 dict(src=['TT@32-57', 'TT@5-30'], label='DARE DEVIL TRIK-TRAK', cap='',
      txt='Esta es la versión Dare Devil, la temeraria, con obstáculos: un sube y baja, troncos que el carrito atravesaba, una casa que se desarmaba con el golpe y una rampa en escalones donde el auto daba una voltereta. Transogram era una empresa famosa por sus juegos de mesa, y a principios de los setenta ya había cerrado. Trik-Trak se quedó como recuerdo de una sola generación.'),
 # 9 Slinky
 dict(src=['T6@1-30', 'T6@1-49'], label='SLINKY · JAMES INDUSTRIES', cap='#9',
      txt='Número nueve: Slinky. El resorte que baja las escaleras solito nació por accidente. En 1943, el ingeniero Richard James trabajaba en un astillero de Filadelfia, buscando cómo estabilizar instrumentos en los barcos, cuando un resorte se le cayó y siguió avanzando por sí mismo. Ahí vio un juguete.'),
 dict(src=['T6@1-28', 'T6@1-49'], label='SLINKY · PERRO Y TREN', cap='',
      txt='El veintisiete de noviembre de 1945 lo presentó en la tienda Gimbels de Filadelfia, a un dólar cada uno, y en noventa minutos vendió los cuatrocientos que llevaba. En este anuncio ya aparecen sus parientes: el perrito Slinky y un tren con ruedas de resorte. Décadas después, ese perrito volvió a ser famoso gracias a la película Toy Story, en 1995.'),
 # 8 Spirograph
 dict(src=['SP@29-56', 'SP@39-66'], label='SPIROGRAPH · KENNER', cap='#8',
      txt='Número ocho: Spirograph. Lo inventó el ingeniero británico Denys Fisher, que lo mostró en la Feria del Juguete de Núremberg en 1965. Eran ruedas y anillos de plástico con dientes y agujeritos: metías la punta del bolígrafo, girabas, y aparecían figuras geométricas perfectas que parecían imposibles de dibujar a mano.'),
 dict(src=['SP@8-34', 'SP@13-40'], label='KENNER · 1966', cap='',
      txt='En Estados Unidos lo distribuyó Kenner a partir de 1966, y este comercial lo presenta con el sello de la marca y su avestruz de caricatura. En Inglaterra fue nombrado juguete del año en 1967. Y lo mejor es que nunca desapareció: hoy todavía se vende, y sigue siendo uno de los regalos más baratos y entretenidos para un niño curioso.'),
 # 7 Scripto
 dict(src=['SC@1-20', 'SC@31-56'], label='SCRIPTO · ENCENDEDORES', cap='#7',
      txt='Número siete: los encendedores Scripto para Navidad. Scripto era una compañía de Atlanta, fundada en los años veinte por Monie Ferst, que se hizo famosa por sus lápices mecánicos y bolígrafos. En 1955 empezó a vender encendedores recargables, y en los sesenta los anunciaba como el regalo perfecto.'),
 dict(src=['SC@15-40', 'SC@31-56'], label='SCRIPTO · REGALO', cap='',
      txt='En este anuncio, todos abren su regalo: el abuelo, la abuela, el joven, la muchacha. Todos encuentran un encendedor y alguien lo estrena prendiendo un cigarrillo frente a la cámara. Al final aparecen los estuches de regalo con plumas y encendedores, desde un dólar con noventa y cinco hasta doce con noventa y cinco. Regalarle un encendedor a toda la familia era lo más normal del mundo.'),
 # 6 Hot Wheels
 dict(src=['T6@38-222', 'T6@48-232'], label='HOT WHEELS · MATTEL', cap='#6',
      txt='Número seis: Hot Wheels. Mattel lanzó sus carritos en 1968, con dieciséis modelos iniciales que los coleccionistas llaman los dieciséis originales, entre ellos el Custom Camaro. Su ventaja eran las ruedas de baja fricción, que los hacían mucho más rápidos que otros carritos de metal de la época.'),
 dict(src=['T6@31-215', 'T6@48-232'], label='HOT WHEELS · PISTAS', cap='',
      txt='Este anuncio vende las pistas: el set de acrobacias, el set de carreras y el gran premio, con el aviso de que las pilas se venden por separado. Hoy, un Hot Wheels original de 1968 en buen estado vale mucho dinero, y uno de los prototipos más raros, un Camaro blanco, llega a cotizarse en más de cien mil dólares.'),
 # 5 Chatty Cathy
 dict(src=['CC@1-24', 'CC@15-40'], label='CHATTY CATHY · MATTEL', cap='#5',
      txt='Número cinco: Chatty Cathy, de Mattel. Llegó a las tiendas en 1960 y fue toda una sensación, porque hablaba. Tenía una argolla en la espalda: tirabas de ella y un pequeño disco dentro de la muñeca reproducía una frase al azar, como te quiero, o me lastimé.'),
 dict(src=['CC@25-50', 'CC@30-55'], label='CHATTY CATHY · 1960', cap='',
      txt='Al principio decía once frases, y en 1963 le agregaron siete más. La voz era de June Foray, la misma actriz que dio voz a Rocky, la ardilla voladora de Rocky y Bullwinkle. En este anuncio la vemos con sus vestidos de invierno junto a un muñeco de nieve. Mattel la fabricó hasta 1965.'),
 # 4 G.I. Joe
 dict(src=['GJ@12-60', 'GJ@61-100'], label='G.I. JOE · HASBRO', cap='#4',
      txt='Número cuatro: G.I. Joe, de Hasbro. Salió en 1964 con figuras de doce pulgadas y cuatro presentaciones: soldado, marinero, piloto e infante de marina. Hasbro tenía un problema: en esos años, un niño no quería que lo vieran jugando con muñecas. La solución fue cambiarle el nombre.'),
 dict(src=['GJ@200-260', 'GJ@300-360'], label='G.I. JOE · 1964', cap='',
      txt='El ejecutivo Don Levine insistió en que G.I. Joe no era una muñeca, sino una figura de acción, y así nació un término que hoy usa toda la industria. En estos comerciales lo ves con jeep, cápsula espacial, traje de buzo y una montaña de accesorios. Ese era el negocio: el muñeco era el principio; los accesorios eran la colección.'),
 # 3 Kent
 dict(src=['KC@1-16', 'KC@2-27'], label='KENT · NAVIDAD', cap='#3',
      txt='Número tres, y este sí que ya no lo verás: cigarrillos Kent en cartón de regalo. En este anuncio, Dick Van Dyke aparece junto a un Santa Claus de cartón que dice felices fiestas, llévate a casa Kent en cartones de regalo. Kent, de la tabacalera Lorillard, fue patrocinador de The Dick Van Dyke Show desde su segunda temporada.'),
 dict(src=['KC@2-27', 'KC@1-16'], label='KENT · LORILLARD', cap='',
      txt='En esos años, los actores del programa grababan los anuncios del patrocinador, muchas veces fumando frente a la cámara. Todo cambió con la ley que firmó el presidente Nixon el primero de abril de 1970. Desde el dos de enero de 1971 quedaron prohibidos los anuncios de cigarrillos en la televisión y la radio de Estados Unidos.'),
 dict(src=['KC@2-27', 'SC@5-30'], label='EL ÚLTIMO ANUNCIO', cap='',
      txt='El último comercial de cigarrillos se transmitió la noche del primero de enero de 1971, durante el programa de Johnny Carson. Era de Virginia Slims. Y la fecha no fue casualidad: los senadores de estados tabacaleros lograron retrasar la prohibición un día para que las tabacaleras pudieran anunciarse en los partidos de fútbol americano de Año Nuevo.'),
 # 2 Barbie
 dict(src=['BK@1-24', 'BK@15-40'], label='BARBIE Y KEN · 1961', cap='#2',
      txt='Número dos: Barbie y Ken. Barbie se presentó el nueve de marzo de 1959 en la Feria Internacional del Juguete de Nueva York. La creó Ruth Handler, cofundadora de Mattel, y le puso el nombre de su hija Barbara. Dos años después, en 1961, llegó Ken, que lleva el nombre de su hijo Kenneth.'),
 dict(src=['BK@30-55', 'BK@30-55'], label='KEN · 1961', cap='',
      txt='Este es el primer comercial de Barbie y Ken juntos. Los vemos de gala, en la playa, de paseo, y al final con vestido de novia y esmoquin. Cada atuendo se vendía por separado, igual que con G.I. Joe años después. Mattel entendió muy pronto que la muñeca era la puerta de entrada y la ropa era el verdadero negocio.'),
 dict(src=['BD@1-30', 'BD@25-50'], label='DREAM HOUSE · 1962', cap='',
      txt='Y en 1962 Barbie tuvo su primera casa: la Dream House, la casa de los sueños. Era de cartón, se doblaba como un maletín y los muebles se armaban en casa. Tenía cama, sillón, tocadiscos y un clóset lleno de vestidos. Desde entonces, Mattel ha lanzado decenas de versiones de esa casa.'),
 # 1 Coca-Cola Charlie Brown
 dict(src=['CB@1-16', 'CB@1-28'], label='COCA-COLA · CHARLIE BROWN', cap='#1',
      txt='Y el número uno: la Navidad de Charlie Brown, presentada por Coca-Cola. En 1965, la agencia de publicidad de Coca-Cola, McCann-Erickson, buscaba un especial navideño para su cliente. Llamaron al productor Lee Mendelson, que trabajaba con Charles Schulz, el creador de Peanuts. Así nació A Charlie Brown Christmas.'),
 dict(src=['CB@1-28', 'CB@18-48'], label='CBS · 9 DE DICIEMBRE DE 1965', cap='',
      txt='Se estrenó en CBS el nueve de diciembre de 1965. En la transmisión original, la marca aparecía dentro de la historia: al patinar, Linus choca contra un letrero que dice traído a ustedes por la gente de tu ciudad que embotella Coca-Cola. Y al final, mientras los niños cantan, aparecía un saludo de Navidad de parte de los embotelladores.'),
 dict(src=['CB@49-76', 'CB@10-40'], label='A CHARLIE BROWN CHRISTMAS', cap='',
      txt='Al especial le fue mejor de lo que nadie esperaba. Ganó un premio Emmy y un premio Peabody, y la música de jazz de Vince Guaraldi se volvió un clásico navideño. Cuando Coca-Cola dejó de patrocinarlo, esas referencias se quitaron de las transmisiones posteriores. Por eso este final, con el logotipo de Coca-Cola, ya no lo verás en la tele.'),
 dict(src=['CH@71-118', 'BD@32-57'], label=T, cap='',
      txt='Doce comerciales, doce maneras de vender la Navidad: un auto con la cajuela adelante, una muñeca que hablaba, un resorte que bajaba escaleras, una figura de acción que no era muñeca y unos cigarrillos con moño. Muchos de esos productos ya no existen, y algunos de esos anuncios nunca podrían volver a salir al aire.'),
 dict(src=['CB@46-76', 'CC@25-50'], label=T, cap='',
      txt='¿Cuál de estos comerciales recuerdas, o cuál te contaron tus papás o tus abuelos? ¿Qué regalo de los años sesenta te hubiera gustado encontrar bajo el árbol? Cuéntanos en los comentarios. Y si te gustó este viaje a las Navidades de los sesenta, suscríbete para más recuerdos de los días dorados de América.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
