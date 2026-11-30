import json
L = "KOKO EL PAYASO · 1918"
S = [
 dict(src=["TF@20-110", "EC@20-110"], label=L, cap="",
      txt="Salía de un tintero, se burlaba de su propio dibujante y una vez hasta se quedó con el control del planeta entero. Antes de Mickey Mouse, antes de Betty Boop y antes de Popeye, el personaje más moderno de la animación estadounidense era un payaso flaco, vestido de negro, con tres botones blancos en el pecho. Se llamaba Koko, y casi nadie recuerda su nombre."),
 dict(src=["BT@20-110", "TM@20-110"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre Koko el Payaso, la estrella de Out of the Inkwell, que en español sería algo así como Fuera del tintero. Vas a conocer el invento patentado que le dio vida, el hermano que se disfrazó de payaso para que pudieran dibujarlo, el perro que acabó convertido en otro personaje famoso, y cómo los hermanos Fleischer perdieron a su propia creación. Y al final te cuento por qué hoy cualquiera puede ver sus cortos, gratis y legalmente."),
 dict(src=["TF@110-215", "FI@30-120"], label="LOS FLEISCHER", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Max Fleischer era un dibujante de Nueva York, y su hermano menor, Dave, trabajaba con él. Años después, su estudio sería el gran rival de Walt Disney y crearía a Betty Boop, a Popeye y la versión animada de Superman. Pero todo eso empezó mucho antes, con unos cortos en blanco y negro, sin sonido, en los que un payaso de tinta salía a jugar al mundo real. Eran los años de las películas mudas, cuando las caricaturas se proyectaban antes de la película principal, con música en vivo tocada en la sala. Y en ese mundo, un payaso que salía del papel era toda una novedad."),

 dict(src="CP@135-200", label="EL PAYASO ERA SU HERMANO", cap="#10",
      txt="Número diez. El payaso era, en realidad, Dave Fleischer."),
 dict(src=["CP@140-210", "TF@40-130"], label="EL PAYASO ERA SU HERMANO", cap="CONEY ISLAND",
      txt="Dave Fleischer había trabajado como payaso en Coney Island, el famoso parque de diversiones de Nueva York. Así que, cuando Max necesitó un personaje para probar su nueva técnica, le pidió a su hermano que se pusiera un disfraz de payaso y se moviera frente a una cámara. Después, Max calcó esa película, cuadro por cuadro, sobre papel."),
 dict(src=["CP@200-280", "TF@130-215"], label="EL PAYASO ERA SU HERMANO", cap="2,500 DIBUJOS",
      txt="El resultado fueron unos dos mil quinientos dibujos y cerca de un año de trabajo, según la historia del personaje. Por eso el payaso de los primeros cortos se mueve de una manera tan suave y tan humana para su época: cada gesto, cada paso y cada vuelta eran los movimientos reales de Dave. Cuando ves a Koko bailar, en el fondo estás viendo bailar a Dave Fleischer. Y Dave no solo se puso el disfraz: también dirigía las escenas con actores, hacía de modelo para el rotoscopio y ayudaba con la animación y con los calcos."),

 dict(src="TF@20-110", label="EL INVENTO PATENTADO", cap="#9",
      txt="Número nueve. Koko nació gracias a un invento con patente."),
 dict(src=["TF@40-140", "CP@150-260"], label="EL INVENTO PATENTADO", cap="EL ROTOSCOPIO",
      txt="El invento se llamaba rotoscopio. Era un proyector de cine conectado a un caballete con un vidrio. La película se proyectaba sobre el vidrio, el dibujante calcaba la imagen, avanzaba un cuadro, y volvía a calcar. Max Fleischer lo inventó en 1915, y entre 1914 y 1916 hizo tres películas experimentales para demostrar que funcionaba."),
 dict(src=["TF@100-200", "FI@100-200"], label="EL INVENTO PATENTADO", cap="PATENTE 1,242,674",
      txt="El nueve de octubre de 1917, Max recibió la patente número un millón doscientos cuarenta y dos mil seiscientos setenta y cuatro de Estados Unidos, por un método para producir caricaturas de cine. En los créditos de los primeros cortos, la técnica aparecía simplemente como el proceso Fleischer, y durante varios años fue prácticamente exclusiva de su estudio. La patente venció hacia 1934, y después hasta Disney la usó en Blancanieves."),
 dict(src=["BT@240-340", "TF@60-160"], label="EL INVENTO PATENTADO", cap="DE BETTY BOOP A SUPERMAN",
      txt="Los Fleischer dejaron de depender del rotoscopio hacia 1924, pero nunca lo abandonaron del todo. En los años treinta lo usaron como referencia para los bailes más complicados de Betty Boop y de Popeye. Lo usaron para el protagonista de Los viajes de Gulliver, de 1939, y para los humanos de su última película, Mr. Bug Goes to Town, de 1941. Y su uso más efectivo, según los historiadores de la técnica, fue en las caricaturas de Superman. Todo eso empezó con un payaso."),

 dict(src="BT@20-90", label="UN DISFRAZ CONOCIDO", cap="#8",
      txt="Número ocho. El disfraz de Koko no era del todo original."),
 dict(src=["BT@40-140", "TM@60-150"], label="UN DISFRAZ CONOCIDO", cap="EL YAMA YAMA MAN",
      txt="El traje de Dave se parecía mucho al que usaba Bessie McCoy, una actriz y cantante famosa por una canción llamada The Yama Yama Man. Los Fleischer le hicieron algunos cambios: un cuello negro con volantes en lugar del moño blanco, tres botones con pompones en el pecho y un gorro en forma de cono, también con pompones. La cara blanca con ojos rasgados era un diseño común entre los payasos de circo alemanes."),
 dict(src=["BT@140-240", "KQ@40-130"], label="UN DISFRAZ CONOCIDO", cap="EL NUEVO PAYASO YAMA YAMA",
      txt="Y la conexión no era ningún secreto. En una partitura de 1922 aparece un dibujo de Koko con una frase que lo presenta como el nuevo payaso Yama Yama, de Out of the Inkwell. O sea, el personaje más moderno de la animación de su tiempo se había inspirado en un traje de teatro que el público ya conocía. Y esa mezcla funcionó: un payaso familiar por fuera, pero con un movimiento que nadie había visto antes en una caricatura."),

 dict(src="FI@20-100", label="SALÍA DEL TINTERO", cap="#7",
      txt="Número siete. Koko vivía entre dos mundos."),
 dict(src=["FI@30-130", "TF@50-150"], label="SALÍA DEL TINTERO", cap="BRAY Y PARAMOUNT",
      txt="Por sus películas de prueba, Max fue contratado como jefe de producción en el estudio de John R. Bray. Allí, en 1918, empezó Out of the Inkwell, como parte de una revista de cine llamada Bray Pictograph, que distribuía Paramount. Entre 1919 y 1921, la distribuidora fue Goldwyn. Max escribía y animaba los cortos con Roland Crandall, y Dave dirigía las escenas filmadas con actores."),
 dict(src=["FI@140-260", "BT@20-120"], label="SALÍA DEL TINTERO", cap="EL JEFE",
      txt="La idea era genial. En cada corto, Max aparecía en persona, sentado frente a su mesa de dibujo. Dibujaba al payaso, y el payaso cobraba vida. A veces se escapaba de la hoja, a veces le hacía bromas a su creador, al que llamaban el Jefe, y al final casi siempre volvía a meterse en el tintero. En Fishing, de 1921, por ejemplo, el payaso termina metido en un viaje de pesca con Max y un amigo. Y en The Tantalizing Fly, de 1919, una mosca no deja en paz al payaso ni al dibujante, hasta que la persecución se sale de la hoja."),

 dict(src="TM@20-100", label="UN PAYASO SIN NOMBRE", cap="#6",
      txt="Número seis. Durante años, el payaso no tuvo nombre."),
 dict(src=["TM@30-140", "BT@240-340"], label="UN PAYASO SIN NOMBRE", cap="EL PAYASO DEL TINTERO",
      txt="En los primeros cortos solo era el payaso, o el payaso del tintero. En 1921, Max y Dave fundaron su propio estudio, Out of the Inkwell Films, y distribuyeron sus cortos con varias compañías, entre ellas Warner Brothers, Winkler, Standard y, por último, Red Seal Pictures. Y aun así, el personaje principal seguía sin nombre. Este es Bed Time, de 1923: Max, ya en bata y listo para dormir, dibuja al payaso de noche, y el payaso aprovecha para irse de aventura a montañas, cuevas y un mundo de gigantes."),
 dict(src=["TM@140-260", "KQ@100-200"], label="UN PAYASO SIN NOMBRE", cap="KO-KO",
      txt="El nombre llegó a mediados de los años veinte, en 1924 o en 1925, según la fuente. Se lo puso Dick Huemer, el nuevo supervisor de animación del estudio, y al principio se escribía con guion: Ko, guion, Ko. Este es Trip to Mars, un viaje a Marte de 1924, también conocido como El primer hombre en la Luna, en el que el payaso termina disparado hacia el espacio. Allá arriba se encuentra con marcianos extrañísimos, una estación de metro marciana y hasta una máquina con patas que camina sola."),

 dict(src="KQ@20-100", label="EL PERRO QUE SE VOLVIÓ BIMBO", cap="#5",
      txt="Número cinco. El compañero de Koko se convirtió en otro personaje famoso."),
 dict(src=["KQ@40-150", "HD@20-110"], label="EL PERRO QUE SE VOLVIÓ BIMBO", cap="DICK HUEMER",
      txt="Dick Huemer llegó al estudio después de animar durante ocho años la serie Mutt and Jeff. Rediseñó al payaso para que fuera más fácil de animar, y con eso los Fleischer dejaron de depender tanto del rotoscopio. Además, le dio a la serie el estilo de dibujo que la hizo inconfundible, parecido al de una tira cómica de periódico. Con Huemer, las historias también se volvieron más locas: el payaso ya no solo se escapaba de la hoja, ahora viajaba a otros planetas, peleaba con gigantes y hasta se paseaba por los edificios de una ciudad de verdad."),
 dict(src=["HD@110-230", "KQ@150-250"], label="EL PERRO QUE SE VOLVIÓ BIMBO", cap="FITZ",
      txt="Huemer también creó a Fitz, un perrito blanco que se volvió el compañero de aventuras de Koko, y que no era precisamente el más listo. Años después, con la llegada del sonido, Fitz evolucionó hasta convertirse en Bimbo, el perro que acompañaba a Betty Boop. Este es Koko's Hot Dog, de 1928, con un puesto de salchichas y un letrero que dice: cachorros calientes."),

 dict(src="EC@20-100", label="EL FIN DEL MUNDO", cap="#4",
      txt="Número cuatro. Koko una vez acabó con el mundo."),
 dict(src=["EC@40-150", "EC@150-240"], label="EL FIN DEL MUNDO", cap="KOKO'S EARTH CONTROL",
      txt="En Koko's Earth Control, de 1928, una mano dibuja el planeta, y Koko y Fitz viajan hasta el borde del mundo, donde encuentran la sala de control de la Tierra. Hay palancas para el sol, la lluvia, la nieve y las estaciones. Koko se divierte cambiando el día por la noche, mientras Fitz se acerca a una palanca con un letrero que dice: peligro, si jalas esta palanca, el mundo se acabará."),
 dict(src=["EC@240-340", "EC@60-160"], label="EL FIN DEL MUNDO", cap="REGISTRO NACIONAL",
      txt="Ya te imaginarás lo que pasa. Fitz jala la palanca, y el planeta empieza a deshacerse: el sol se derrite, el suelo se abre y todo sale volando. Y lo mejor es que el desastre no se queda en el dibujo: al final, la ciudad filmada de verdad se inclina y se derrumba. En 2024, la Biblioteca del Congreso de Estados Unidos eligió Koko's Earth Control para su Registro Nacional de Cine, por ser cultural, histórica o estéticamente importante."),

 dict(src="KQ@200-290", label="UN GUION MENOS", cap="#3",
      txt="Número tres. Koko perdió un guion por culpa de una quiebra."),
 dict(src=["KQ@200-300", "KQ@300-400"], label="UN GUION MENOS", cap="RED SEAL",
      txt="Entre 1924 y 1927, el nombre se escribía Ko, guion, Ko. Pero la compañía Red Seal Pictures, socia de los Fleischer, quebró, y por problemas legales relacionados con esa quiebra le quitaron el guion: desde entonces fue Koko, todo junto. Este es Ko-Ko's Queen, de 1926, en el que aparece un jurado, un trono y una reina. Y fíjate en algo: en varios cortos de esta época, las figuras de tinta se mezclan con fondos, objetos y personas de verdad, algo que pocos estudios se atrevían a intentar."),
 dict(src=["HD@230-350", "EC@20-120"], label="UN GUION MENOS", cap="139 CORTOS",
      txt="A mediados de 1927, Alfred Weiss les consiguió a los Fleischer un contrato nuevo con Paramount, y la serie cambió de nombre a The Inkwell Imps, algo así como Los diablillos del tintero. En total, en once años se hicieron ochenta y siete cortos de Out of the Inkwell y cincuenta y dos de The Inkwell Imps. Ciento treinta y nueve aventuras del payaso del tintero."),

 dict(src="FI@260-350", label="LO PERDIERON", cap="#2",
      txt="Número dos. Los Fleischer perdieron a su propio payaso."),
 dict(src=["FI@260-360", "BT@340-440"], label="LO PERDIERON", cap="ALFRED WEISS",
      txt="A finales de 1928, los hermanos se pelearon con su socio, Alfred Weiss, y se fueron para fundar un estudio nuevo. Weiss se quedó con el personaje. En enero de 1929, el estudio del tintero se declaró en quiebra, y la serie siguió con otro equipo hasta julio de ese año, cuando terminó con un corto llamado Chemical Koko. Paramount la reemplazó con las Talkartoons de los Fleischer, ya con sonido, protagonizadas por Bimbo."),
 dict(src=["BT@440-525", "TM@260-380"], label="LO PERDIERON", cap="JA, JA, JA",
      txt="Koko pasó dos años retirado. En 1931 se resolvieron los problemas legales, y el payaso volvió en The Herring Murder Case. Después apareció en las Talkartoons, junto a Betty Boop y Bimbo, pero ya como personaje secundario, y nunca recuperó la fama que había tenido en la época muda. Su última aparición en el cine con los Fleischer fue en Ha! Ha! Ha!, de 1934, una caricatura de Betty Boop que era una nueva versión de un corto mudo del tintero, The Cure, de 1924."),

 dict(src="TF@150-215", label="EL REGRESO A COLOR", cap="#1",
      txt="Número uno. Koko volvió en color, y hoy es de todos."),
 dict(src=["TM@280-395", "HD@20-120"], label="EL REGRESO A COLOR", cap="CIEN EPISODIOS",
      txt="Su primera aparición en color fue un cameo en Toys Will Be Toys, de 1949, hecha por Famous Studios. Y en 1958, Max Fleischer reabrió su estudio junto con Hal Seeger, y en 1960 produjeron cien caricaturas nuevas de Out of the Inkwell, de cinco minutos y a color. Koko tenía novia, Kokette, un amigo llamado Kokonut y un villano, Mean Moe. Larry Storch les daba voz a todos. Según la historia del personaje, solo se conservan siete de esos episodios."),
 dict(src=["EC@240-340", "FI@360-460"], label="EL REGRESO A COLOR", cap="DOMINIO PÚBLICO",
      txt="Pero los cortos originales sí sobrevivieron, y desde 2025 todos los cortos de la serie están en el dominio público. En 2010, la Academia de Hollywood preservó The Hypnotist, de 1922, y en 2024 Koko's Earth Control entró al Registro Nacional de Cine. Gracias a eso, hoy cualquiera puede volver a ver al payaso que salía del tintero, más de cien años después de su primer salto."),
 dict(src=["EC@2-60", "KQ@300-420"], label="EL REGRESO A COLOR", cap="DEL CINE A LA TELEVISIÓN",
      txt="Antes de eso, los cortos mudos tuvieron una segunda vida en la televisión. En 1950, Stuart Productions llevó a la tele varios cortos de Out of the Inkwell y de The Inkwell Imps. Y en 1955, The Inkwell Imps se vendieron a la televisión junto con unos dos mil quinientos cortos y caricaturas de Paramount anteriores a octubre de 1950; la mayoría los compró U.M. and M. TV Corporation. Por eso en algunas copias, como esta de Koko's Earth Control, aparece su nombre en la tarjeta del título."),

 dict(src=["TF@150-215", "EC@280-340"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre Koko el Payaso. Un personaje calcado de los movimientos de un hermano disfrazado, con un traje inspirado en el teatro, un perro que se convirtió en Bimbo, un nombre que perdió un guion, y un creador que lo perdió a él. ¿Cuál de estos datos no conocías? ¿Habías visto alguno de sus cortos? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes olvidados esperando su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
