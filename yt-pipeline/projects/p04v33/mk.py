import json
L = "CUBBY BEAR · 1933"
S = [
 dict(src=["OP@80-150", "LL@120-190"], label=L, cap="",
      txt="Era un osito negro de orejas redondas, ojos grandes y pantalones cortos. Tocaba el piano, repartía el correo en la nieve, navegaba en barcos piratas y hasta voló hasta las nubes. Nació para competir con el ratón más famoso del mundo. Y en poco más de un año, desapareció. Se llamaba Cubby Bear, el osito Cubby, y hoy casi nadie lo recuerda."),
 dict(src=["LM@60-130", "GK@60-130"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre Cubby Bear. Vas a conocer al ratón que tuvo que reemplazar, la serie de fábulas donde nació, los creadores de otro personaje famoso que trabajaron para él, la caricatura que se terminó y nunca se estrenó, los nombres falsos que le pusieron después y el pleito por un sindicato que acabó con todo."),
 dict(src=["BT@37-100", "PI@200-260"], label="UN POCO DE CONTEXTO", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Las caricaturas que ves en este video las hizo el estudio Van Beuren, de Nueva York, entre 1933 y 1934, el mismo estudio de los otros Tom y Jerry y del Pequeño Rey, de los que ya te hablamos en este canal. Son en blanco y negro, con música y efectos de sonido, y hoy se pueden ver gratis en Internet Archive."),

 dict(src=["OP@160-230", "LL@140-200"], label="EL RIVAL DE MICKEY", cap="#10",
      txt="Número diez. Nació para competir con Mickey Mouse. En 1933, el estudio Van Beuren presentó a Cubby como el protagonista de su serie de caricaturas, para competir con Mickey Mouse, con Oswald el conejo afortunado y con Bosko, la estrella de los primeros Looney Tunes. Amedee Van Beuren sabía que las caricaturas que tenían éxito solían tener una estrella animada, y les pedía a sus artistas que inventaran personajes nuevos."),
 dict(src=["LL@200-260", "MM@40-110"], label="EL RIVAL DE MICKEY", cap="ADIÓS, MILTON",
      txt="Y Cubby tenía otra tarea: reemplazar a los personajes anteriores del estudio, una pareja de ratones llamados Milton y Rita. Así que el estudio pasó de un ratón a un oso. Fíjate en el diseño de Cubby: orejas redondas, cuerpo negro, ojos grandes, pantalones cortos. El estilo de la época."),

 dict(src=["OP@1-30", "OP@160-230"], label="OPENING NIGHT", cap="#9",
      txt="Número nueve. Debutó en una noche de estreno. La primera caricatura de Cubby se llamó Opening Night, noche de estreno, y se estrenó el diez de febrero de 1933. La dirigió Mannie Davis. En la tarjeta del título se lee Aesop's Fables, Opening Night, featuring Cubby the Bear: las fábulas de Esopo, presentando a Cubby el oso."),
 dict(src=["OP@180-250", "OP@280-350"], label="OPENING NIGHT", cap="UN TEATRO LLENO",
      txt="Lo que ves es un gran teatro lleno de público: una fila de espectadores que llega hasta la calle, músicos de orquesta, una arpista, un hipopótamo en las butacas y una cantante gordita de vestido blanco en el escenario. Y Cubby, en medio de todo, corriendo de un lado a otro. Al final aparece la tarjeta de The End, de la Van Beuren Corporation, distribuida por RKO."),

 dict(src=["NF@190-260", "LM@210-280"], label="OPENING NIGHT", cap="MANNIE DAVIS",
      txt="Mannie Davis fue el director que más caricaturas de Cubby hizo en 1933. Además de Opening Night, dirigió The Last Mail, Bubbles and Troubles, Barking Dogs y The Nut Factory. Y codirigió Love's Labor Won con John Foster, y Fresh Ham con Steve Muffati. Más adelante, Davis fue quien contó cómo era la vida dentro del estudio, y cómo eran sus famosas moralejas."),
 dict(src=["LM@60-130", "LM@140-200"], label="LAS FÁBULAS DE ESOPO", cap="#8",
      txt="Número ocho. Era la última estrella de las Fábulas de Esopo. Cubby no tenía su propia serie: aparecía dentro de Aesop's Fables, una serie de caricaturas creada por Paul Terry. La serie empezó el diecinueve de junio de 1921 con La gansa de los huevos de oro. La idea se la dio a Terry un joven escritor, Howard Estabrook, que le sugirió hacer caricaturas basadas en las fábulas de Esopo."),
 dict(src=["LM@210-280", "LM@290-350"], label="LAS FÁBULAS DE ESOPO", cap="MORALEJAS RARAS",
      txt="Solo las primeras eran adaptaciones de las fábulas de verdad. Y cada corto terminaba con una moraleja que casi nunca tenía nada que ver con la historia. Por ejemplo: el matrimonio es una buena institución, pero ¿quién quiere vivir en una institución? En la serie había gatos, ratones y el granjero Al Falfa, del que te hablamos en este canal. Y al final de todo, llegó Cubby."),
 dict(src=["LM@140-200", "LM@60-130"], label="LAS FÁBULAS DE ESOPO", cap="EL CARTERO DE LA NIEVE",
      txt="En The Last Mail, el último correo, estrenada el veinticuatro de marzo de 1933 y también dirigida por Mannie Davis, Cubby trabaja en la oficina de correos de un pueblo nevado. Lo que ves es la tienda y la oficina postal, un villano de bigote dentro de la oficina, un trineo y una persecución entre los árboles sin hojas. Y al final, Cubby y su novia sentados sobre la bolsa del correo."),

 dict(src=["LM@290-350", "OP@180-250"], label="LAS FÁBULAS DE ESOPO", cap="DE TERRY A VAN BEUREN",
      txt="¿Y cómo llegó la serie a manos de Van Beuren? En 1928, el productor Amedee Van Beuren compró una parte del estudio de Paul Terry. Terry no quería hacer caricaturas con sonido, pero terminó haciéndolas. En 1929, Terry se fue y fundó su propio estudio, Terrytoons, y la serie quedó en manos de John Foster, bajo la Van Beuren Corporation. Cuatro años después, nacería Cubby."),
 dict(src=["BT@60-130", "BT@140-210"], label="DISNEY QUERÍA SER COMO ELLOS", cap="#7",
      txt="Número siete. Walt Disney quería ser como ellos. La serie de las Fábulas de Esopo fue enormemente popular en los años veinte. Y el propio Walt Disney admitió que su primera ambición había sido hacer caricaturas tan buenas como las de Paul Terry. Incluso en 1930, Disney quería que sus caricaturas fueran tan graciosas como las de esa serie."),
 dict(src=["BT@230-300", "BT@330-380"], label="DISNEY QUERÍA SER COMO ELLOS", cap="BURBUJAS Y PROBLEMAS",
      txt="En Bubbles and Troubles, burbujas y problemas, estrenada el veintiocho de abril de 1933, Cubby y su novia lavan ropa en una tina junto al mar. Y de pronto aparece un barco pirata, con bandera de calavera y huesos cruzados. Hay cuerdas, cañones, un timón gigante y una burbuja de jabón gigante con un personaje atrapado adentro."),
 dict(src=["BT@160-220", "OP@380-410"], label="DISNEY QUERÍA SER COMO ELLOS", cap="EL PRIMER SONIDO",
      txt="Y hay otro dato curioso sobre esta serie: el estudio de las Fábulas de Esopo estrenó Dinner Time, la primera caricatura con sonido sincronizado que se mostró al público, el catorce de octubre de 1928. Un mes después llegó Steamboat Willie, de Disney, y se quedó con toda la fama. Cubby, en cambio, ya nació en plena época del cine sonoro."),

 dict(src=["PI@200-260", "PI@270-330"], label="LOS PADRES DE BOSKO", cap="#6",
      txt="Número seis. Los creadores de Bosko trabajaron para Cubby. Hugh Harman y Rudolf Ising habían creado a Bosko y hecho los primeros Looney Tunes y Merrie Melodies para Warner. Pero en 1933 se pelearon con su productor, Leon Schlesinger, por dinero: querían más presupuesto por caricatura, y Warner estaba reduciendo los adelantos. Su contrato terminó en agosto de 1933."),
 dict(src=["SF@40-110", "PI@330-390"], label="LOS PADRES DE BOSKO", cap="TRES CORTOS",
      txt="Así que Van Beuren les encargó tres caricaturas de Cubby. Una de ellas, Cubby's World Flight, el vuelo alrededor del mundo de Cubby, se estrenó el veinticinco de agosto de 1933. Otra, The Gay Gaucho, salió en noviembre. Y la tercera nunca se estrenó en los cines. Poco después, en febrero de 1934, Harman e Ising firmaron un contrato con Metro-Goldwyn-Mayer."),
 dict(src=["SF@60-130", "PI@270-330"], label="LOS PADRES DE BOSKO", cap="NACE OTRO ESTUDIO",
      txt="¿Y qué pasó con Warner cuando se fueron Harman e Ising? Cuando su contrato terminó, Leon Schlesinger abrió su propio estudio, que se convertiría en el famoso estudio de caricaturas de Warner Bros., el de Bugs Bunny y el Pato Lucas. Mientras tanto, Harman e Ising trabajaron como subcontratistas en varias caricaturas para el estudio Van Beuren, en Nueva York."),
 dict(src=["PI@200-260", "MM@140-200"], label="LOS PADRES DE BOSKO", cap="UN ÓSCAR DESPUÉS",
      txt="Y en MGM, Rudolf Ising llegó muy lejos. Creó a otro oso, Barney Bear, en parte basado en él mismo, y con su propia voz. Y su corto The Milky Way, de 1940, fue la primera película que no era de Disney en ganar el Óscar al mejor cortometraje animado. Así que uno de los hombres que hicieron a Cubby terminó ganando un Óscar con otra caricatura."),

 dict(src=["MM@40-110", "MM@130-200"], label="LA CARICATURA PERDIDA", cap="#5",
      txt="Número cinco. Hay una caricatura que se terminó y nunca se estrenó. Se llama Mischievous Mice, ratones traviesos, y era la tercera de Harman e Ising. Se canceló después de terminada la animación, por razones que no se conocen. Lo que ves es una cocina llena de ratones, un queso gigante, un teléfono, una ventana, un sillón y un piano."),
 dict(src=["MM@210-280", "MM@290-340"], label="LA CARICATURA PERDIDA", cap="MUDA Y CON SONIDO",
      txt="Años después, a finales de los años cuarenta, Hugh Harman se quedó con los derechos de esa caricatura y la llevó a la televisión, como una película muda a la que le agregaron una banda sonora. Así que la última caricatura de Cubby hecha por los creadores de Bosko llegó al público más de una década tarde, y por la pantalla chica."),

 dict(src=["PI@40-100", "PI@330-390"], label="LOS NOMBRES FALSOS", cap="#4",
      txt="Número cuatro. Le cambiaron los nombres. Muchos años después, la distribuidora Official Films vendió estas caricaturas para verse en casa, en proyectores de película, y les cambió los títulos. Cubby's Picnic, el picnic de Cubby, se convirtió en Picnic Problems. Goode Knight se convirtió en Robin Hood Rides Again. Y How's Crops se convirtió en Brownie's Victory Garden."),
 dict(src=["GK@60-130", "GK@160-220"], label="LOS NOMBRES FALSOS", cap="¿CUBBY O BROWNIE?",
      txt="Y otra se llamó Brownie Bucks the Jungle. ¿Brownie? Así es: en dos de esos títulos nuevos el nombre de Cubby desaparece y aparece el de Brownie. Por eso, si alguien vio estas caricaturas en casa en aquellos años, quizás nunca supo que el osito se llamaba Cubby. Lo que ves es Goode Knight, de 1934, con un rey, un castillo y un cartel de recompensa por la captura de Robin Hood."),
 dict(src=["GK@260-330", "GK@340-410"], label="LOS NOMBRES FALSOS", cap="ROBIN HOOD",
      txt="Goode Knight se estrenó el veintitrés de febrero de 1934, y la dirigió Vernon Stallings. Hay arqueros, flechas que vuelan por el castillo, un puesto de feria con banderas y, al final, un personaje que sale volando colgado de una flecha."),

 dict(src=["FF@140-200", "FF@180-240"], label="EN COLORES", cap="#3",
      txt="Número tres. Una de sus caricaturas fue coloreada. Sinister Stuff, estrenada el veintiséis de enero de 1934, también recibió un título nuevo de Official Films: The Villain Pursues Her, el villano la persigue, para verse en casa y en televisión. Y en los años setenta, esa versión fue coloreada, décadas después de que se hiciera en blanco y negro."),
 dict(src=["SF@60-130", "SF@160-230"], label="EN COLORES", cap="EL VUELO A LA ESTRATOSFERA",
      txt="Mientras tanto, Cubby seguía con sus aventuras. En Cubby's Stratosphere Flight, estrenada el veinte de abril de 1934, Cubby pesca junto a una tina, sube hasta las nubes, se encuentra con un viento enorme con cara y llega a un lugar helado, con letreros de alto, nieve y un guardarropa. Y ahí lo esperan unas morsas con corbata de moño que cantan juntas."),
 dict(src=["SF@260-330", "SF@340-400"], label="EN COLORES", cap="PINGÜINOS Y MORSAS",
      txt="Fíjate en el grupo de morsas: están vestidas como un coro elegante. Y al final, aparecen unos pingüinos y un trineo que se desliza por la nieve. En la tarjeta del título de este corto se lee el nombre de su director, Stallings, y el de su música, Winston Sharples, que había sido ayudante del director musical Gene Rodemich y después lo sucedió en el estudio."),

 dict(src=["GK@160-220", "LL@40-110"], label="EN COLORES", cap="CAMBIOS EN EL ESTUDIO",
      txt="Mientras Cubby vivía sus aventuras, el estudio estaba en problemas. A principios de 1933, el director John Foster fue reemplazado por el director musical Gene Rodemich. Y RKO, la distribuidora, puso a su propio gerente dentro del estudio, porque no le gustaban las caricaturas tan raras que hacían. Después, Rodemich renunció y lo reemplazó George Stallings."),
 dict(src=["FF@40-110", "FF@200-260"], label="EL SINDICATO", cap="#2",
      txt="Número dos. Un sindicato acabó con él. En 1934, los animadores veteranos del estudio estaban cansados de las horas extra sin paga que les imponía Van Beuren, y decidieron organizarse en un sindicato. Las reuniones las dirigía el animador Harry Bailey, que había conocido las ideas socialistas a través de Otto Soglow, el creador del Pequeño Rey."),
 dict(src=["FF@260-330", "FF@340-400"], label="EL SINDICATO", cap="LA TRAICIÓN",
      txt="Pero uno de los animadores principales del estudio, Vernon Stallings, denunció a sus compañeros ante Van Beuren, a cambio de quedarse con el control del estudio. Y como represalia, Van Beuren despidió a todos los que habían ido a las reuniones del sindicato, excepto al director musical, Gene Rodemich. La serie de Cubby se terminó de golpe."),
 dict(src=["FF@380-420", "FF@135-175"], label="EL SINDICATO", cap="FIDDLIN' FUN",
      txt="La última caricatura de las Fábulas de Esopo que se estrenó fue Fiddlin' Fun, el quince de junio de 1934, con Cubby como protagonista. Lo que ves es un teatro, un cerdo que toca el violín, un carro romano, un arquero y un ejército de soldaditos. También se cancelaron otras series que estaban en producción, como una adaptación animada de Amos 'n' Andy."),

 dict(src=["NF@190-260", "NF@280-330"], label="SOLO VEINTE", cap="#1",
      txt="Número uno. Solo existen veinte caricaturas de Cubby. Si cuentas las caricaturas de la lista de las Fábulas de Esopo, Cubby aparece en trece en 1933 y en seis en 1934. Diecinueve en total, más Mischievous Mice, la que nunca se estrenó en los cines. Veinte caricaturas en poco más de un año, de febrero de 1933 a junio de 1934."),
 dict(src=["NF@330-400", "LL@240-300"], label="SOLO VEINTE", cap="LA FÁBRICA DE NUECES",
      txt="Entre ellas está The Nut Factory, la fábrica de nueces, estrenada el once de agosto de 1933 y dirigida por Mannie Davis. Lo que ves es una máquina enorme llena de tubos, ruedas y bandas, llena de nueces, y al final una multitud que baila. Y en Love's Labor Won, de marzo de 1933, Cubby toca el piano para su novia, y unas ranas cantan en el estanque."),
 dict(src=["LL@40-110", "OP@280-350"], label="SOLO VEINTE", cap="DOMINIO PÚBLICO",
      txt="¿Y qué pasó con todas estas caricaturas? En los años cuarenta y cincuenta, la biblioteca de películas de Van Beuren pasó por las manos de varias distribuidoras para televisión, cines y películas caseras. Con el tiempo, quedó en el dominio público. Por eso hoy puedes ver las veinte caricaturas de Cubby, gratis, en Internet Archive."),

 dict(src=["GK@380-430", "SF@380-410"], label="UN FINAL TRISTE", cap="EL ÚLTIMO INTENTO",
      txt="Después de Cubby, Van Beuren hizo un último intento por competir con Disney, con caricaturas a color. Pero su distribuidora, RKO, aceptó estrenar las nuevas caricaturas en Technicolor de Walt Disney, y ya no necesitó las de Van Beuren. En julio de 1938, Van Beuren sufrió un derrame cerebral, cerró su estudio y murió el doce de noviembre de 1938."),
 dict(src=["OP@80-150", "BT@330-385"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre Cubby Bear. Un osito que nació para competir con Mickey, que fue la última estrella de las Fábulas de Esopo, que trabajó con los creadores de Bosko, que tuvo una caricatura perdida y nombres falsos, y que desapareció por un pleito con su sindicato. ¿Lo conocías? Cuéntanos en los comentarios, y suscríbete para más secretos de la animación clásica."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
