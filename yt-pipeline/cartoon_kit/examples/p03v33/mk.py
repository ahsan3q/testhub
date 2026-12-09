import json
L = "CARICATURAS DE 1974"
M = "EL MUNDO EN 1974"
D = "DEPATIE-FRELENG"
S = [
 dict(src=["DF@70-150", "GU@50-110"], label=L, cap="",
      txt="En 1974, un perro con traje elegante y sombrero blanco mandaba en los callejones de una ciudad de mentira. Sus ayudantes eran un bulldog enorme y un labrador que siempre quería quedar bien con el jefe. Y en el desierto, un sheriff bajito de lentes verdes terminaba sus últimas aventuras. ¿Lo recuerdas? Tal vez los viste de niño en la televisión, entre los cortos de la Pantera Rosa, sin saber cómo se llamaban."),
 dict(src=["GS@60-120", "HS@70-130"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1974. En el video anterior te presentamos al sheriff Hoot Kloot y sus primeros cortos de 1973. Este año, la serie del sheriff llegó a su fin, y el mismo estudio estrenó la que sería su última serie para el cine. Hoy veremos tres cortos de cada una. Pero primero, como siempre, un poco de contexto."),

 dict(src=["NX@270-360", "NX@30-120"], label=M, cap="WATERGATE",
      txt="1974 fue el año en que un presidente de Estados Unidos renunció por primera vez. Todo empezó dos años antes, el diecisiete de junio de 1972, cuando unos hombres ligados a la campaña de reelección de Richard Nixon fueron atrapados metiéndose a las oficinas del Partido Demócrata, en el edificio Watergate de Washington, para poner micrófonos ocultos. Los intentos de Nixon por ocultar la relación de su gobierno con ese robo terminaron llevándolo a un proceso de destitución."),
 dict(src=["NX@450-540", "NX@560-640"], label=M, cap="8 DE AGOSTO DE 1974",
      txt="El siete de agosto de 1974, tres importantes republicanos del Congreso visitaron a Nixon en la Oficina Oval. No le pidieron directamente que renunciara, pero le dijeron que no tenía suficiente apoyo para salvarse. Al día siguiente, el ocho de agosto, Nixon habló por televisión desde la Oficina Oval y anunció su renuncia, a partir del mediodía del día siguiente. Lo que ves son imágenes de ese discurso."),
 dict(src=["NX@700-790", "NX@820-900"], label=M, cap="GERALD FORD",
      txt="El nueve de agosto de 1974, Nixon dejó la Casa Blanca, y el vicepresidente Gerald Ford tomó su lugar. En total, sesenta y nueve personas fueron acusadas por el caso Watergate, entre ellas dos miembros del gabinete, y la mayoría se declaró culpable o fue condenada. Nixon, en cambio, recibió un perdón de su sucesor, Gerald Ford. Y mientras el país veía todo eso en las noticias, en los cines todavía se estrenaban caricaturas."),

 dict(src=["PE@60-120", "TT@60-120"], label=L, cap="EL ÚLTIMO AÑO DEL SHERIFF",
      txt="Empecemos con el sheriff. En 1974 se estrenaron sus últimos diez cortos. El primero del año fue Phony Express, el cuatro de enero, dirigido por Gerry Chiniquy, un juego de palabras con el Pony Express, el antiguo correo a caballo del oeste. Ese no entra en nuestra lista, pero sí tres de los que vinieron después. Recuerda: el sheriff era bajito, de lentes verdes, y su caballo Fester hablaba más que él."),
 dict(src=["GU@50-110", "GU@120-180"], label="#6 GIDDY UP WOE", cap="UN CABALLO EN VENTA",
      txt="Número seis. Giddy Up Woe, estrenada el nueve de enero de 1974. El título juega con giddy up y whoa, las dos palabras que se le gritan a un caballo para que arranque y para que se detenga. Solo que aquí whoa se escribe woe, que en inglés significa pena o desgracia. Y de eso trata el corto: el sheriff y su caballo Fester tienen problemas, y al final aparece Fester junto a un letrero que dice for sale, as is: se vende tal como está."),
 dict(src=["GU@180-240", "GU@250-330"], label="#6 GIDDY UP WOE", cap="EL CABALLO SALVAJE",
      txt="Lo que ves es un bandido vestido de negro que escapa con una bolsa de dinero, un establo de madera, un escenario con banderines, y un caballo rojizo y salvaje que el sheriff intenta domar con un lazo, en pleno desierto. Hay patadas, cuerdas que salen volando y un sheriff que termina arriba del techo del establo. No te voy a contar cómo termina, pero el pobre Fester no sale muy contento."),
 dict(src=["GU@330-370", "PE@60-120"], label="#6 GIDDY UP WOE", cap="SID MARCUS",
      txt="Este corto lo dirigió Sid Marcus, un veterano que había empezado en la animación en 1925, con las caricaturas de Mutt y Jeff. Después trabajó para los hermanos Fleischer, donde se puede ver su animación en Hot Dog, de 1930. Y ese mismo año, junto con su colega Dick Huemer, lo contrataron para hacer una serie para el estudio RKO: Toby the Pup."),
 dict(src=["PE@130-190", "GU@120-180"], label="#6 GIDDY UP WOE", cap="DE SCRAPPY AL SHERIFF",
      txt="Después de una temporada de Toby the Pup, el equipo creó para Columbia otra serie, Scrappy, y en 1933 Marcus se quedó como director de esos cortos. Pasó por Screen Gems, por Warner, por el estudio de Walter Lantz entre 1963 y 1966, y desde 1969 por DePatie-Freleng. Así que cuando dirigió este corto del sheriff, en 1974, llevaba casi cincuenta años haciendo caricaturas."),

 dict(src=["GS@60-120", "GS@130-190"], label="#5 GOLD STRUCK", cap="LA DILIGENCIA",
      txt="Número cinco. Gold Struck, estrenada también el nueve de enero de 1974, el mismo día que el corto anterior, y dirigida por Roy Morita. El título juega con starstruck, deslumbrado por las estrellas, pero cambia star por gold, oro. Empieza en el pueblo, con el sheriff y unos papeles tirados en el suelo, y después lo vemos con Fester junto a una diligencia roja, rumbo a un lugar desconocido."),
 dict(src=["GS@190-250", "GS@270-330"], label="#5 GOLD STRUCK", cap="UN PUEBLO FANTASMA",
      txt="Y ese lugar parece un pueblo fantasma: telarañas, puertas que rechinan, un personaje de capa y colmillos que aparece de la nada, un forajido enorme con cinturón de balas y una nube de humo donde el sheriff desaparece. Al final, aparece un viejo minero de barba blanca, y el sheriff termina con una lámpara en la mano, en plena oscuridad."),
 dict(src=["GS@330-370", "TT@60-120"], label="#5 GOLD STRUCK", cap="LOS COMENTARIOS",
      txt="Este corto tiene una curiosidad moderna. Cuando los diecisiete cortos del sheriff se publicaron en disco, varios vinieron con una pista de comentarios de historiadores de la animación. En el caso de Gold Struck, el comentario lo hizo Jerry Beck. Y en otro, The Badge and the Beautiful, lo hicieron Mark Arnold y Bob Balser, el director de ese corto. Que es justamente el siguiente de nuestra lista."),

 dict(src=["BB@50-110", "BB@120-180"], label="#4 THE BADGE AND THE BEAUTIFUL", cap="LA DAMA DEL SOMBRERO",
      txt="Número cuatro. The Badge and the Beautiful, estrenada el diecisiete de abril de 1974 y dirigida por Bob Balser. El título juega con el de una película famosa de 1952, The Bad and the Beautiful, pero cambia bad, malo, por badge, la placa del sheriff. Y aquí aparece una dama grandota, de sombrero azul enorme, que llega al pueblo y no deja en paz al pobre sheriff."),
 dict(src=["BB@160-220", "BB@230-300"], label="#4 THE BADGE AND THE BEAUTIFUL", cap="EN PIJAMA",
      txt="Hay un caballo que corre por las calles, un sheriff vestido de rosa que intenta escapar de noche, una recámara, una estufa de hierro, la puerta de una caja fuerte gigante y, al final, una escena con un anciano de barba blanca junto a una bandera, y un piano. No te cuento más, pero el pobre sheriff, con sus lentes verdes, no la pasa nada bien."),
 dict(src=["BB@300-380", "SR@60-120"], label="#4 THE BADGE AND THE BEAUTIFUL", cap="CUATRO EN UN DÍA",
      txt="El diecisiete de abril de 1974 se estrenaron cuatro cortos del sheriff al mismo tiempo: este, Big Beef at O.K. Corral, By Hoot or By Crook y Strange on the Range. Y el dieciséis de mayo de 1974 salieron los dos últimos, Mesa Trouble y Saddle Soap Opera. Así terminó la serie: diecisiete cortos en menos de año y medio, todos escritos por John W. Dunn."),

 dict(src=["SR@130-190", "TT@130-190"], label=D, cap="EL FIN DEL SHERIFF",
      txt="Ese mismo año también terminó otra serie del estudio, The Blue Racer, la de la serpiente azul, que había empezado en 1972. Para el cine, DePatie-Freleng ya solo tenía un proyecto nuevo: una serie de perros gánsteres. Sería la última serie de caricaturas para el cine que haría este estudio. Y con ella vamos a terminar nuestra lista. Los siguientes tres números son de esa serie."),

 dict(src=["HS@70-130", "HS@130-190"], label="#3 HEIST AND SEEK", cap="EL ROBO DE LAS JOYAS",
      txt="Número tres. Heist and Seek, estrenada el cuatro de octubre de 1974, dirigida por Gerry Chiniquy y con historia de Don Christensen. El título juega con hide and seek, el juego de las escondidas, pero cambia hide por heist, que significa robo o atraco. Dos gánsteres de la banda, el bulldog Pugg y otro llamado Rocky, salen a robar la joyería Ripley."),
 dict(src=["HS@190-250", "HS@260-320"], label="#3 HEIST AND SEEK", cap="LA CASA VIEJA",
      txt="Después del robo, se esconden en una casa vieja y abandonada. Pero los sigue un detective privado muy terco, Sam Spaniel, un perro de gabardina verde y sombrero. Mientras los ladrones intentan descansar, el detective les hace bromas a escondidas, para que Rocky crea que Pugg se quiere quedar con todas las joyas. Lo que ves es esa casa: escaleras rotas, un sillón rojo, un baúl y un Pugg vendado."),
 dict(src=["HS@330-400", "GG@130-190"], label="#3 HEIST AND SEEK", cap="SAM SPANIEL",
      txt="Y al final, el detective se hace pasar por otro criminal, para engañarlos y que terminen arrestados. Por eso, en las últimas escenas, aparece una camioneta de la policía en la puerta de la casa. Fíjate en el nombre del detective: Sam Spaniel, un juego con Sam Spade, el famoso detective de las novelas policiacas, y con spaniel, una raza de perro."),

 dict(src=["GG@60-120", "GG@130-190"], label="#2 THE GOOSE THAT LAID A GOLDEN EGG", cap="LA GANSA DE LOS HUEVOS DE ORO",
      txt="Número dos. The Goose That Laid a Golden Egg, la gansa de los huevos de oro, estrenada también el cuatro de octubre de 1974. La dirigió Hawley Pratt, y la historia la escribió nada menos que Friz Freleng, uno de los dueños del estudio. El jefe de la banda lee en el periódico sobre una gansa que puso un huevo de oro, y decide que tiene que ser suya."),
 dict(src=["GG@190-260", "GG@270-330"], label="#2 THE GOOSE THAT LAID A GOLDEN EGG", cap="EL GANSO EQUIVOCADO",
      txt="Así que él y Pugg secuestran a quien creen que es esa gansa. Pero en realidad se llevan a un ganso macho, y la verdadera gansa se queda callada, porque conoce el final del cuento original. Lo obligan a poner otro huevo en cinco minutos, y lo que ves es al pobre ganso, con su sombrero de paja, sentado en un nido en medio de una sala elegante."),
 dict(src=["GG@330-380", "DF@150-200"], label="#2 THE GOOSE THAT LAID A GOLDEN EGG", cap="EL PRIMER CUENTO",
      txt="El ganso intenta escapar una y otra vez, y no lo logra. Pero cuando el jefe está a punto de dispararle, el ganso se asusta tanto que pone un huevo de oro. Y hay un detalle curioso: la serie de las Fábulas de Esopo, del estudio de Paul Terry, se había estrenado en 1921 con un corto de casi el mismo nombre, The Goose That Laid the Golden Egg."),

 dict(src=["DF@70-150", "DF@190-250"], label="#1 THE DOGFATHER", cap="EL PADRINO PERRO",
      txt="Y el número uno. The Dogfather, estrenada el veintisiete de junio de 1974, dirigida por Hawley Pratt y con historia de Bob Ogle. Fue el primer corto de la serie del mismo nombre. The Dogfather es una parodia de la película El Padrino: una banda de perros gánsteres en el Nueva York de los años cuarenta, dirigida por el Dogfather, un cocker spaniel basado en Vito Corleone."),
 dict(src=["DF@250-320", "DF@330-390"], label="#1 THE DOGFATHER", cap="EL GATO CALLEJERO",
      txt="En este primer corto, un gato callejero se mete al territorio de Louie, el labrador. Así que el jefe manda a Louie y al bulldog Pugg a echarlo. Pero a Pugg lo ataca una y otra vez un gato salvaje que se escapó del zoológico, y Louie tiene que pelear él solo con el gato. Al final, como premio, el jefe le da a Louie el territorio de Pugg."),
 dict(src=["DF@150-200", "GG@130-190"], label="#1 THE DOGFATHER", cap="UNA OFERTA QUE NO PUEDES RECHAZAR",
      txt="Los créditos de la serie tienen una canción, An Offer You Can't Refuse, una oferta que no puedes rechazar, como la famosa frase de Vito Corleone. La letra es de John Bradford y la música de Dean Elliot, y la canta el propio Dogfather. Excepto en este primer corto, donde el jefe no canta la letra: la recita, hablando."),
 dict(src=["DF@70-150", "HS@90-150"], label="#1 THE DOGFATHER", cap="BOB HOLT OTRA VEZ",
      txt="¿Y quién le daba voz al Dogfather? Bob Holt, el mismo actor que hacía al sheriff Hoot Kloot y a su caballo Fester. En este corto, Holt imitaba a Marlon Brando en su papel de Vito Corleone, y también hacía a Pugg. Y la voz de Louie, el labrador, era de Daws Butler. Así que en 1974, Holt pasó de sheriff del desierto a jefe de la mafia en pocos meses."),

 dict(src=["HS@260-320", "DF@250-320"], label="#1 THE DOGFATHER", cap="LAS VOCES",
      txt="En la serie también trabajaron otras voces conocidas de la animación: Frank Welker, Joan Gerber, Hazel Shermet y Larry D. Mann, el mismo actor que hacía al lobo de los cortos del sheriff. Y la música estaba a cargo de John Bradford y Dean Elliot, los mismos autores de la canción de los créditos. Y los guiones los escribieron varios veteranos del estudio, como Bob Ogle, Dave Detiege, Don Christensen y John W. Dunn."),
 dict(src=["GG@190-250", "HS@130-190"], label=D, cap="LA ÚLTIMA SERIE",
      txt="The Dogfather tuvo diecisiete cortos, entre 1974 y 1976, distribuidos por United Artists. Fue la última serie de caricaturas para el cine que hizo DePatie-Freleng. Después, igual que el sheriff, llegó a la televisión, como parte del programa de los sábados por la mañana de NBC, The Pink Panther and Friends. Así que muchos la vimos en la tele sin saber que eran caricaturas de cine."),
 dict(src=["DF@250-320", "SR@200-260"], label=D, cap="DESPUÉS DEL CINE",
      txt="El estudio siguió trabajando, pero cada vez más para la televisión. En 1975 produjo dos series para los sábados: Return to the Planet of the Apes, en NBC, y The Oddball Couple, en ABC. Y siguió con los especiales del Dr. Seuss y de la Pantera Rosa. Hasta que en 1980, la editorial Marvel compró el estudio y le cambió el nombre a Marvel Productions."),
 dict(src=["TT@200-260", "PE@200-260"], label=D, cap="EL FIN DE UNA ÉPOCA",
      txt="Así que estos cortos de 1974 son parte del final de una época: la de las series de caricaturas hechas para verse en el cine antes de la película. El sheriff se despidió en mayo, los perros gánsteres llegaron en junio, y en agosto el país entero vio a un presidente renunciar por televisión. Todo en el mismo año."),

 dict(src=["DF@330-390", "GU@330-370"], label=L, cap="",
      txt="Seis caricaturas de 1974. El año de Watergate y de la renuncia de Nixon. El año del caballo en venta, del pueblo fantasma, de la dama del sombrero azul, del robo de las joyas, del ganso de los huevos de oro y del padrino perro. ¿Recordabas al Dogfather? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1975."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
