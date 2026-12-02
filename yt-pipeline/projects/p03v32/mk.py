import json
L = "CARICATURAS DE 1973"
M = "EL MUNDO EN 1973"
H = "HOOT KLOOT"
S = [
 dict(src=["KK@60-130", "TM@60-130"], label=L, cap="",
      txt="En 1973, un sheriff bajito, de sombrero enorme y lentes verdes, perseguía a un lobo ladrón de ovejas por todo el desierto. Su caballo hablaba más que él, y casi siempre tenía más razón. Lo perseguía a caballo, en un carro sin caballo y hasta disfrazado de cactus. ¿Lo recuerdas? Tal vez lo viste de niño en la televisión, entre los cortos de la Pantera Rosa, sin saber cómo se llamaba."),
 dict(src=["SW@50-120", "PB@45-110"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1973. En el video anterior te contamos cómo cerró para siempre el estudio de Walter Lantz, el del pájaro loco. Este año, las caricaturas nuevas para el cine casi habían desaparecido. Pero un estudio seguía de pie, y estrenó una serie completamente nueva del viejo oeste. Hoy veremos seis cortos de esa serie. Pero primero, como siempre, un poco de contexto."),

 dict(src=["SK@150-230", "SK@235-300"], label=M, cap="SKYLAB",
      txt="El catorce de mayo de 1973 despegó Skylab, la primera estación espacial de Estados Unidos. Subió sin tripulación, en un cohete Saturno cinco modificado. Fue el último vuelo de ese cohete, el mismo que había llevado a los astronautas a la Luna. Y la propia estación estaba hecha con la tercera etapa de un Saturno cinco, convertida en un taller habitable. Era la segunda estación espacial del mundo, después de la soviética Salyut uno."),
 dict(src=["SK@330-410", "SK@420-500"], label=M, cap="UNA ESTACIÓN DAÑADA",
      txt="Pero algo salió mal durante el despegue. El escudo que protegía la estación de los micrometeoritos se desprendió, y se llevó con él uno de los paneles solares principales. El otro quedó atascado por los restos. La estación se quedó con muy poca energía, y empezó a calentarse peligrosamente. La primera tripulación tuvo que resolverlo: desde adentro, por una pequeña escotilla, desplegaron una especie de sombrilla para tapar el sol y bajar la temperatura."),
 dict(src=["SK@620-700", "SK@760-840"], label=M, cap="84 DÍAS EN ÓRBITA",
      txt="Después llegaron dos tripulaciones más, el veintiocho de julio y el dieciséis de noviembre de 1973. Pasaron cincuenta y nueve y ochenta y cuatro días en órbita. Esos ochenta y cuatro días fueron un récord: el anterior era de veintitrés días, de los cosmonautas del Soyuz once. Skylab estuvo habitada unas veinticuatro semanas en total. Y en julio de 1979 cayó a la Tierra, sobre el océano Índico y el oeste de Australia."),

 dict(src=["TM@60-130", "TM@140-200"], label="#6 TEN MILES TO THE GALLOP", cap="UN SHERIFF EN AUTO",
      txt="Número seis. Ten Miles to the Gallop, estrenada el quince de octubre de 1973. El título es un juego de palabras con ten miles to the gallon, diez millas por galón, la forma en que en Estados Unidos se mide cuánto gasta un auto. Solo que aquí, en lugar de galón, dice galope. Y tiene sentido: en este corto, el sheriff persigue al lobo en un automóvil."),
 dict(src=["TM@150-220", "TM@230-300"], label="#6 TEN MILES TO THE GALLOP", cap="LA PERSECUCIÓN",
      txt="Lo que ves es una persecución por el desierto: el lobo escapa en una motocicleta, dejando una nube de polvo, y el sheriff lo sigue en un pequeño auto blanco. Hay una gasolinera en medio de la nada, un caballo que mira todo con cara de no estar de acuerdo, y un final en el que el auto, como era de esperarse, no sale muy bien parado."),
 dict(src=["TM@300-365", "KK@140-200"], label="#6 TEN MILES TO THE GALLOP", cap="ARTHUR LEONARDI",
      txt="Este corto lo dirigió Arthur Leonardi, que además era el diseñador de los títulos de toda la serie. Por eso todas empiezan igual: con las puertas batientes de una cantina del oeste, en rosa y morado, que se abren para mostrar el nombre del corto. Y si te fijas en el sheriff, notarás que se parece mucho a los personajes de la Pantera Rosa. No es casualidad: venían del mismo estudio."),

 dict(src=["PB@45-110", "PB@120-180"], label="#5 PAY YOUR BUFFALO BILL", cap="EL LOBO VENDEDOR",
      txt="Número cinco. Pay Your Buffalo Bill, estrenada el nueve de octubre de 1973 y dirigida por Gerry Chiniquy. Otro juego de palabras: pay your bill es paga tu cuenta, y Buffalo Bill era el famoso explorador del viejo oeste. En este corto, el lobo, al que llaman Crazywolf, aparece de sombrero de copa y traje, con unas botellitas en la mano, como un vendedor de pueblo."),
 dict(src=["PB@190-250", "PB@260-320"], label="#5 PAY YOUR BUFFALO BILL", cap="CUARENTENA",
      txt="Hay un vaquero gigante del que solo vemos las botas y los pantalones, un caballo que se pone redondo como un globo, un carrito de tónicos con el nombre del lobo, un escenario de teatro y, al final, un letrero en la puerta que dice quarantined: en cuarentena. Al lobo le daba voz Larry D. Mann, un actor canadiense."),
 dict(src=["PB@330-360", "SH@60-120"], label="#5 PAY YOUR BUFFALO BILL", cap="GERRY CHINIQUY",
      txt="Gerry Chiniquy fue el director que más cortos del sheriff hizo en 1973: tres de los siete de ese año. Chiniquy llevaba décadas al lado de Friz Freleng. Se unió a su equipo en Warner a principios de los años cuarenta, y su trabajo se nota sobre todo en los números de baile que tanto le gustaban a Freleng."),

 dict(src=["SG@210-270", "PB@120-180"], label="#5 PAY YOUR BUFFALO BILL", cap="EL HERRERO CHINIQUY",
      txt="En esa época, los animadores de Warner casi nunca aparecían en los créditos, así que a veces escondían sus nombres en los fondos de las caricaturas. En Bugs Bunny Rides Again, de 1948, en un techo se lee G. Chiniquy, herrero. Cuando Freleng dejó Warner en 1962, Chiniquy pasó a ser director, y después lo siguió a su nuevo estudio, donde dirigió muchos cortos de la Pantera Rosa, del Inspector, del oso hormiguero y del sheriff."),
 dict(src=["SH@60-120", "SH@130-190"], label="#4 STIRRUPS AND HICCUPS", cap="SE BUSCA AYUDANTE",
      txt="Número cuatro. Stirrups and Hiccups, estribos e hipo, estrenada el quince de octubre de 1973. Empieza con un cartel de se busca, de un forajido llamado Wild Bill Hiccup, y otro que dice deputy wanted: se busca ayudante. El sheriff necesita ayuda, y el que aparece para el puesto es un vaquero flacucho, con pañuelo azul y un sombrero que casi le tapa la cara."),
 dict(src=["SH@200-260", "SH@270-330"], label="#4 STIRRUPS AND HICCUPS", cap="TRAJES DE CACTUS",
      txt="Hay una caja de madera que dice trajes oficiales de cactus para agentes de la ley, y el sheriff y su caballo terminan escondidos dentro de esos trajes, en pleno desierto. Y hay un chiste que el propio corto explica con un dibujo, como una suma: el ayudante, más un hipo, es igual al forajido del cartel. No te voy a contar cómo termina."),
 dict(src=["SH@330-370", "SG@70-130"], label="#4 STIRRUPS AND HICCUPS", cap="BOB HOLT",
      txt="La voz del sheriff y la de su caballo, Fester, las hacía el mismo actor: Bob Holt. Así que en muchas escenas, Holt discutía consigo mismo. El sheriff llamaba al caballo simplemente caballo, y el caballo era su amigo más fiel y honesto, siempre con algún consejo sencillo de sabiduría popular."),

 dict(src=["SW@120-180", "KK@210-270"], label="#4 STIRRUPS AND HICCUPS", cap="LA VOZ DEL DR. SEUSS",
      txt="Bob Holt es más conocido por sus voces en los especiales de televisión del Dr. Seuss, como The Lorax, de 1972, y Dr. Seuss on the Loose, de 1973, que justamente hizo este mismo estudio. También fue la voz de Homer Zuckerman en la versión animada de La telaraña de Charlotte, y años después, en 1982, el protagonista de la serie animada de El Increíble Hulk."),
 dict(src=["SG@70-130", "SG@140-200"], label="#3 THE SHOE MUST GO ON", cap="LA HERRADURA",
      txt="Número tres. The Shoe Must Go On, estrenada el dieciséis de junio de 1973, de nuevo con Gerry Chiniquy como director. El título juega con la frase the show must go on, el espectáculo debe continuar, pero cambia show por shoe, que en inglés también significa herradura. Y de eso trata el corto: el caballo del sheriff y sus herraduras."),
 dict(src=["SG@210-270", "SG@280-340"], label="#3 THE SHOE MUST GO ON", cap="LA HERRERÍA",
      txt="Al principio vemos una fila de bandidos con las manos arriba, un prisionero en la cárcel y un viejo minero de barba blanca. Después, casi todo pasa en una herrería: un yunque, un imán gigante, herraduras que salen volando y un caballo que da patadas como bailarín. Y al final, el sheriff termina sentado en medio del desierto, mareado, con un remolino en el cielo."),
 dict(src=["SG@280-340", "PB@260-320"], label="#3 THE SHOE MUST GO ON", cap="EL LOBO DE RODOLFO",
      txt="Volvamos a la voz del lobo, Larry D. Mann. Nació en Toronto en 1922. Antes de actuar fue locutor de radio. Su papel más recordado es una voz navideña: Yukon Cornelius, el buscador de oro del especial Rodolfo, el reno de la nariz roja. Y apareció en más de veinte películas, entre ellas En el calor de la noche, Bullitt y El golpe, y en series como Get Smart, Gunsmoke y Hechizada."),
 dict(src=["SG@210-360", "KK@200-260"], label="#3 THE SHOE MUST GO ON", cap="JOHN W. DUNN",
      txt="Todos los cortos del sheriff los escribió John W. Dunn, un guionista que había trabajado en Disney y en Warner. Dunn fue el creador de casi todas las series de este estudio: la del oso hormiguero y la hormiga, la de los sapos de Tijuana, la de Roland y Rattfink, que vimos en esta serie, y la del sheriff."),

 dict(src=["SW@50-110", "SW@120-180"], label="#2 A SELF-WINDING SIDEWINDER", cap="LA REELECCIÓN",
      txt="Número dos. A Self-Winding Sidewinder, estrenada el nueve de octubre de 1973 y dirigida por Roy Morita. El título une dos cosas: un reloj de cuerda automática, en inglés self-winding, y la serpiente de cascabel del desierto, el sidewinder. Y la historia es una campaña electoral: el sheriff quiere que lo reelijan, y su caballo carga un tambor que dice vote por el sheriff Kloot."),
 dict(src=["SW@190-235", "SW@255-315"], label="#2 A SELF-WINDING SIDEWINDER", cap="LOBO CANDIDATO",
      txt="Pero aparece un rival: el lobo, con sombrero de copa, que pone sus propios carteles de vote por Crazywolf. Hay discursos en una tarima con banderas, un estudio de televisión con cámaras y reflectores, una multitud que no sabe a quién aplaudir y, al final, un sheriff con un tambor que ahora dice good luck, sheriff: buena suerte, sheriff."),
 dict(src=["SW@345-370", "TM@200-260"], label="#2 A SELF-WINDING SIDEWINDER", cap="SIETE CORTOS EN 1973",
      txt="Este fue uno de los siete cortos del sheriff que se estrenaron en 1973. En total, la serie tuvo diecisiete cortos, todos entre 1973 y 1974. Los produjeron David H. DePatie y Friz Freleng, y la música la dirigió Doug Goodwin, con un pequeño grupo de músicos: piano, violín, guitarra, flauta, saxofón y bajo."),

 dict(src=["KK@60-130", "KK@140-200"], label="#1 KLOOT'S KOUNTY", cap="EL PRIMERO",
      txt="Y el número uno. Kloot's Kounty, el condado de Kloot, estrenada el diecinueve de enero de 1973 y dirigida por Hawley Pratt. Fue el primer corto de la serie, el que presentó al sheriff Hoot Kloot, a su caballo Fester y al lobo. Y empieza, justamente, con un cartel de se busca del lobo, de frente y de perfil, como en las fotos de la policía."),
 dict(src=["KK@210-270", "KK@280-330"], label="#1 KLOOT'S KOUNTY", cap="EL LADRÓN DE OVEJAS",
      txt="El lobo se dedica a robar ovejas, y el sheriff lo persigue por todo el condado: a caballo, con un lazo, detrás de una letrina azul en medio del desierto, junto a un río y entre cactus. Hay una dama elegante de vestido rosa, con sus ovejas atadas a una correa, una carta gigante de as de corazones y una mina que termina en una nube de polvo."),
 dict(src=["KK@330-370", "PB@200-250"], label="#1 KLOOT'S KOUNTY", cap="HAWLEY PRATT",
      txt="Hawley Pratt, el director de este primer corto, nació en Seattle en 1911. En 1933 entró a Disney, donde animó, en Fantasía, las flores que giran y bailan en la Suite del Cascanueces. Después pasó a Warner, donde fue la mano derecha de Friz Freleng: dibujaba los fondos y las poses de los personajes. Trabajó en Tweetie Pie, la caricatura ganadora del Óscar que juntó por primera vez a Silvestre y Piolín."),

 dict(src=["KK@140-200", "SW@50-110"], label="#1 KLOOT'S KOUNTY", cap="EL PADRE DE LA PANTERA",
      txt="Y en DePatie-Freleng, Pratt fue uno de los creadores de la Pantera Rosa. Así que el sheriff Hoot Kloot nació de las mismas manos que el famoso felino rosa. En 1973, Pratt dirigió dos cortos del sheriff: este y Apache on the County Seat, que no incluimos en esta lista."),
 dict(src=["KK@1-40", "SG@200-260"], label="DEPATIE-FRELENG", cap="DESPUÉS DE WARNER",
      txt="¿Y de dónde salió este estudio? DePatie-Freleng lo fundaron dos ex empleados de Warner Brothers: el director y compositor Friz Freleng y el ejecutivo David H. DePatie. Warner había cerrado su estudio de animación en mayo de 1963. Gracias a un gesto generoso de un ejecutivo de Warner, los dos pudieron rentar el viejo estudio de caricaturas, en la calle California de Burbank, con todo y equipo, a un precio muy bajo."),
 dict(src=["SW@120-180", "TM@300-360"], label="DEPATIE-FRELENG", cap="LA PANTERA ROSA",
      txt="Al principio hacían comerciales y películas industriales. Pero en 1963 hicieron los títulos animados de la película La Pantera Rosa, y el personaje tuvo tanto éxito que firmaron con United Artists para hacer una serie de cortos. Hicieron más de cien, para el cine y la televisión, hasta 1980. Fíjate en el inicio del primer corto del sheriff: aparece el logotipo de United Artists."),
 dict(src=["SH@130-190", "TM@230-290"], label="DEPATIE-FRELENG", cap="DE SEUSS A STAR WARS",
      txt="Y el estudio hizo mucho más que caricaturas para el cine. Entre 1971 y 1982 produjo los especiales de televisión del Dr. Seuss, entre ellos The Cat in the Hat y distintas versiones del Grinch. Y en 1977 hizo los efectos de los sables de luz en la primera película de La guerra de las galaxias. Todo eso, desde el viejo edificio de caricaturas de Warner en Burbank."),
 dict(src=["PB@260-320", "SH@200-260"], label="DEPATIE-FRELENG", cap="DEL CINE A LA TELE",
      txt="El sheriff llegó después a la televisión, como parte del programa de los sábados por la mañana de la cadena NBC, The Pink Panther and Friends. Y ese mismo 1973, el estudio estrenó en televisión un especial navideño, The Bear Who Slept Through Christmas, el oso que durmió toda la Navidad, con la voz de Tommy Smothers. En 2017, Kino Lorber publicó los diecisiete cortos del sheriff en DVD y Blu-ray."),

 dict(src=["TM@60-120", "KK@280-330"], label=L, cap="",
      txt="Seis caricaturas de 1973. El año de Skylab, de la sombrilla en el espacio y de los ochenta y cuatro días en órbita. El año del sheriff en auto, del lobo vendedor, del ayudante con hipo, de las herraduras voladoras, de la reelección y del primer cartel de se busca. ¿Recordabas al sheriff Hoot Kloot? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1974."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
