import json
T = "TOBY THE PUP"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["TM@100-130", "TM@135-165"], label=T, cap="",
      txt="Un museo de noche. Un perrito con gorra de conserje barre el piso, entre estatuas que cobran vida y esqueletos de dinosaurio que se levantan a bailar. Esta caricatura es de 1930. Durante décadas, casi nadie pudo verla. Y su protagonista es uno de los personajes más misteriosos de la historia de la animación: un perro cuyas aventuras se perdieron casi por completo."),
 dict(src=["CT@100-130", "MK@156-186"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Se llama Toby the Pup, Toby el cachorro. Solo hizo doce caricaturas, entre 1930 y 1931, y de varias de ellas no queda ni una copia conocida. Algunas aparecieron en Europa, otra en una colección privada de Texas, y otra se descubrió apenas en 2024. Y detrás de él hay una historia que conecta a Betty Boop, a Walt Disney, a Mickey Mouse, a Dumbo y hasta a Bugs Bunny. Estos son diez datos increíbles sobre Toby the Pup, el perro perdido de los dibujos animados."),

 dict(src=["TM@10-40", "TM@44-74"], label=D(1), cap="THE MUSEUM (1930)",
      txt="Dato número uno: Toby debutó el 19 de agosto de 1930, en la caricatura The Museum, El museo. Era una producción de Charles Mintz, distribuida por RKO, uno de los grandes estudios de Hollywood de esa época. En esta caricatura Toby trabaja en un museo, y todo lo que hay dentro, estatuas, pinturas y esqueletos, termina cobrando vida a su alrededor."),
 dict(src=["TM@170-200", "TM@205-235"], label=D(1), cap="UN MUSEO QUE BAILA",
      txt="Hay un esqueleto de dinosaurio que se levanta y camina por la sala, estatuas que se ponen a bailar y figuras de piedra que se escapan de sus pedestales. Era el estilo de la época: en los primeros años del cine sonoro, todo en las caricaturas se movía al ritmo de la música. Y las caricaturas de Toby eran especialmente musicales y surrealistas."),
 dict(src=["TM@240-270", "TM@280-310"], label=D(1), cap="UN FRAGMENTO PERDIDO",
      txt="Y lo increíble es que esta caricatura estuvo a punto de desaparecer. La Biblioteca del Congreso de Estados Unidos solo guarda un fragmento de The Museum. Algunas copias aparecieron en colecciones privadas en Estados Unidos, y cuatro más se encontraron en Europa. Gracias a eso hoy podemos verla, aunque nadie está seguro de que alguna de esas copias esté completa."),

 dict(src=["BH@66-96", "TM@72-102"], label=D(2), cap="¿EL GEMELO DE BIMBO?",
      txt="Dato número dos: Toby se parece muchísimo a otro perro famoso. Si viste nuestro video sobre Bimbo, el perro de Fleischer y novio de Betty Boop, seguramente lo notaste. Toby era muy parecido a Bimbo, tanto en su personalidad como en su diseño. Y hay una buena razón: los dos personajes salieron, en parte, de las mismas manos."),
 dict(src=["BH@130-160", "BH@162-192"], label=D(2), cap="LOS MISMOS CREADORES",
      txt="Toby fue creado por tres animadores: Sid Marcus, Dick Huemer y Arthur Davis. Sid Marcus y Dick Huemer venían del estudio Fleischer. Y Sid Marcus incluso había animado en Hot Dog, la caricatura de 1930 donde debutó Bimbo. Así que cuando se fueron con Charles Mintz, se llevaron también el estilo de Fleischer. Toby era, en cierto modo, un primo de Bimbo."),
 dict(src=["BH@226-256", "BH@290-320"], label=D(2), cap="EL PERRO DE KOKO",
      txt="Y hay una conexión todavía más curiosa. Años antes, en el estudio Fleischer, Dick Huemer había rediseñado a Koko el payaso y le había creado un compañero perruno llamado Fitz. Según la historia de Bimbo, ese perro Fitz fue la base del diseño de Bimbo. Así que Dick Huemer estuvo detrás del antepasado de Bimbo, y luego creó a Toby. Los dos perros eran casi parientes."),
 dict(src=["CT@30-60", "MK@20-50"], label=D(2), cap="GORRA Y PATAS DE PERRO",
      txt="Pero Toby tenía sus propios detalles. Usaba una gorra de conserje, y unos zapatos que parecían patas de perro. Su cara era más redonda, con orejas largas y una nariz grande. Y su voz era la de uno de sus propios creadores: Dick Huemer, el mismo animador que diseñó gran parte del personaje. Así que Toby hablaba con la voz de su papá."),

 dict(src=["KF@34-64", "KF@82-112"], label=D(3), cap="EL HOMBRE QUE LE QUITÓ OSWALD A DISNEY",
      txt="Dato número tres: el productor de Toby fue el hombre que le quitó un personaje a Walt Disney. Charles Mintz era el productor de Oswald el conejo afortunado, el personaje que Disney creó en 1927. En febrero de 1928, cuando Walt Disney le pidió más presupuesto, Mintz se negó y convenció a casi todos sus animadores de quedarse con él. Así, Disney perdió a Oswald."),
 dict(src=["KF@114-144", "KF@162-192"], label=D(3), cap="Y DISNEY CREÓ A MICKEY",
      txt="Pero Mintz no logró contratar a Ub Iwerks, el animador estrella, que se fue con Disney. Y juntos crearon a un nuevo personaje: Mickey Mouse. Mintz, en cambio, perdió poco después el control de Oswald, cuando Universal se quedó con la serie. Así que, sin quererlo, Charles Mintz ayudó a que naciera el ratón más famoso del mundo."),
 dict(src=["KF@202-232", "KF@274-304"], label=D(3), cap="KRAZY KAT",
      txt="Después de eso, Mintz produjo las caricaturas de Krazy Kat para Columbia, desde 1929. Y según los historiadores, rediseñó al gato para que se pareciera más a Mickey Mouse que al personaje original de las historietas de George Herriman. Y mientras hacía Krazy Kat para Columbia, en 1930, decidió abrir una segunda serie, para otro estudio: RKO. Esa serie fue Toby the Pup."),

 dict(src=["KF@10-40", "CT@2-30"], label=D(3), cap="UNA PELÍCULA WINKLER",
      txt="Fíjate en el título de Circus Time: dice que es una película Winkler. Ese nombre también tiene historia. Margaret Winkler fue una distribuidora de caricaturas en los años veinte, y su compañía distribuyó algunas de las primeras caricaturas de Walt Disney, las Alice Comedies. En 1924 se casó con Charles Mintz, que tomó el control de su compañía. Por eso el nombre Winkler sigue apareciendo en las caricaturas de Toby."),
 dict(src=["KF@298-328", "KF@370-400"], label=D(3), cap="LA MÚSICA DE JOE DE NAT",
      txt="Y otro nombre aparece tanto en los títulos de Toby como en los de Krazy Kat: Joe de Nat, el compositor. Él escribía la música de las caricaturas del estudio de Mintz. Y en esa época, la música era lo más importante: las caricaturas se animaban al ritmo de la partitura, y muchas veces los personajes bailaban más de lo que hablaban."),
 dict(src=["CT@135-165", "CT@170-200"], label=D(4), cap="CIRCUS TIME (1931)",
      txt="Dato número cuatro: solo hubo doce caricaturas de Toby. Cinco se estrenaron en 1930 y siete en 1931. Esta es Circus Time, El tiempo del circo, de enero de 1931. Toby trabaja en un circo, entre acróbatas, payasos y animales. Y la única copia con sonido conocida de esta caricatura la guarda la Universidad de California en Los Ángeles, UCLA, en película de 35 milímetros."),
 dict(src=["CT@205-235", "CT@240-270"], label=D(4), cap="EL GLOBO Y EL LEÓN",
      txt="En Circus Time hay de todo: un hombre fuerte, una bailarina, un globo que se lleva a Toby por los aires y un león enorme que lo persigue. Toby, como siempre, sale adelante con ingenio y mucha suerte. Es el tipo de caricatura que llenaba los cines antes de las películas: un corto de siete minutos, con música, gags y personajes que no paran de moverse."),
 dict(src=["CT@282-312", "TM@44-74"], label=D(4), cap="POR QUÉ TERMINÓ",
      txt="¿Y por qué Toby solo duró doce caricaturas, si la serie tenía éxito? Según los historiadores, lo más probable es que RKO tuviera compromisos con otro estudio de animación, el estudio Van Beuren, y prefiriera quedarse con sus caricaturas. Así que, después de una sola temporada, Toby the Pup se quedó sin distribuidor. Y su carrera terminó en junio de 1931."),

 dict(src=["MK@58-88", "MK@100-130"], label=D(5), cap="THE MILKMAN (1931)",
      txt="Dato número cinco: algunas caricaturas de Toby sobrevivieron gracias a Francia. Esta es The Milkman, El lechero, de febrero de 1931. Fíjate en el título: dice Toby Laitier, que en francés significa Toby lechero. Esta copia viene de Francia, y la que se conserva es una copia de cine de 35 milímetros, guardada por la empresa francesa Lobster Films."),
 dict(src=["MK@142-172", "MK@184-214"], label=D(5), cap="TOBY LAITIER",
      txt="En The Milkman, Toby reparte leche por la ciudad con su carrito. Hay botellas que bailan, un carro que cobra vida y una tormenta que lo complica todo. Y es una de las caricaturas que Lobster Films incluyó en Cartoon Factory, una colección de caricaturas de dominio público que se transmitió en la televisión de varios países de Europa."),
 dict(src=["MK@289-319", "MK@331-361"], label=D(5), cap="RESCATADAS EN EUROPA",
      txt="Y no es la única. Tres caricaturas de Toby se salvaron gracias a copias europeas: The Milkman, Down South y Halloween. En esa época, las caricaturas estadounidenses se exportaban a Europa con títulos traducidos, y muchas de esas copias sobrevivieron allá mientras las originales se perdían en Estados Unidos. Por eso hoy los coleccionistas buscan en archivos de todo el mundo."),

 dict(src=["HW@72-102", "HW@107-137"], label=D(6), cap="HALLOWEEN (1931)",
      txt="Dato número seis: Toby tuvo su propia caricatura de Halloween. Se estrenó en mayo de 1931 y se llama simplemente Hallowe'en. Toby y su novia organizan una fiesta, con un piano, manzanas y muchos invitados. Pero la noche se va poniendo cada vez más rara: hay brujas que vuelan, fantasmas y esqueletos que aparecen por todos lados."),
 dict(src=["HW@142-172", "HW@177-207"], label=D(6), cap="MANZANAS Y BRUJAS",
      txt="Hay un gag muy curioso: uno de los invitados muerde una manzana y adentro encuentra un gusano en una bañera, tomando un baño. Y en otra manzana hay un letrero que dice asbesto. Eran los chistes visuales típicos de la época, rápidos y absurdos. Y esta caricatura también sobrevivió en una copia francesa de 35 milímetros."),
 dict(src=["HW@226-256", "HW@296-326"], label=D(6), cap="FANTASMAS Y ESQUELETOS",
      txt="La parte final es de terror cómico: brujas en escobas, fantasmas que salen de las paredes y esqueletos que bailan en la casa. Los estudios de los años treinta amaban los esqueletos, porque se podían animar de formas imposibles. Y en las caricaturas de Toby aparecen varias veces, en The Museum y en Halloween."),

 dict(src=["TM@149-179", "TM@289-318"], label=D(7), cap="4 CARICATURAS PERDIDAS",
      txt="Dato número siete: varias caricaturas de Toby siguen perdidas. De las doce, hoy se conocen ocho, aunque algunas solo en fragmentos. Y de cuatro no se conoce ninguna copia: The Miner, de 1930, The Bug House, también de 1930, y Aces Up y The Bull Thrower, de 1931. The Bull Thrower fue la última caricatura de Toby, estrenada el 7 de junio de 1931."),
 dict(src=["CT@72-100", "MK@226-256"], label=D(7), cap="THE SHOWMAN",
      txt="Y otras tienen historias de película. De The Showman, de noviembre de 1930, existe una copia con títulos en francés, y en 2010 se encontró una copia muda, sin títulos. Además, un fragmento con sonido fue encontrado por un coleccionista y donado al estudio Thunderbean, especializado en rescatar caricaturas antiguas."),
 dict(src=["HW@324-354", "TM@219-249"], label=D(7), cap="¿LAS ENCONTRARÁN?",
      txt="Por eso, cada cierto tiempo, los fanáticos de la animación clásica revisan colecciones privadas, archivos y viejos rollos de cine, buscando las caricaturas perdidas de Toby. Ya ha pasado antes: varias aparecieron después de décadas, en lugares que nadie esperaba. Muchas películas de esa época se hacían en nitrato, un material que se deteriora y hasta se incendia, y por eso tantas caricaturas antiguas desaparecieron. Así que quién sabe: tal vez algún día alguien encuentre The Bull Thrower en un ático."),

 dict(src=["MK@366-395", "CT@149-179"], label=D(8), cap="EL HALLAZGO DE TEXAS",
      txt="Dato número ocho: una caricatura de Toby apareció en Texas, y la encontró alguien llamado Toby. En 2005, en una colección privada en San Marcos, Texas, se encontró una copia completa en 16 milímetros de The Brown Derby, de 1931. Y el nombre de quien la encontró es Toby Heidel. Sí: un Toby encontró a Toby. La copia está guardada en UCLA."),
 dict(src=["HW@1-30", "TM@100-130"], label=D(8), cap="THE FIDDLER (2024)",
      txt="Y el hallazgo más reciente fue en 2024. Thunderbean descubrió una copia francesa de The Fiddler, la segunda caricatura de Toby, de septiembre de 1930. La incluyó en un Blu-ray especial que solo se vendió durante una semana. Más tarde, ese mismo año, la caricatura se filtró en internet, pero fue retirada. Así que, por ahora, sigue siendo casi imposible de ver."),
 dict(src=["TM@289-318", "CT@254-284"], label=D(8), cap="BLU-RAY 2016",
      txt="En 2016, la empresa Inkwell Images publicó un Blu-ray con cinco caricaturas de Toby: The Museum, The Milkman, Down South, Halloween y Circus Time. Fue la primera vez que muchas personas pudieron ver a Toby en buena calidad. Y esa misma empresa intentó registrar Toby the Pup como marca comercial para usarlo en videos caseros. Después de varios intentos, no lo logró."),

 dict(src=["BS@98-128", "BS@162-192"], label=D(9), cap="DE TOBY A SCRAPPY",
      txt="Dato número nueve: cuando Toby terminó, sus creadores inventaron a otro personaje. Charles Mintz negoció con Columbia una nueva serie, otra vez con Huemer, Marcus y Davis. Y para esa serie, Dick Huemer creó a un niño pequeño llamado Scrappy. Scrappy se convirtió en el mayor éxito del estudio de Mintz, y sus caricaturas siguieron hasta 1941."),
 dict(src=["BS@40-70", "BH@194-224"], label=D(9), cap="SCRAPPY",
      txt="Scrappy era un niño pequeño y travieso, y fue el gran personaje del estudio de Mintz durante los años treinta, que en 1933 cambió su nombre a Screen Gems. Curiosamente, el estudio usaría ese nombre durante años, y después Columbia lo usó para su división de televisión. Pero todo empezó con un perrito de gorra de conserje llamado Toby."),
 dict(src=["BS@194-224", "BS@242-272"], label=D(9), cap="DE TOBY A DUMBO",
      txt="Y Dick Huemer llegó muy lejos. En 1933 se fue a Disney, donde trabajó durante casi cuarenta años. Fue director de historia de Fantasía, y escribió el guion de Dumbo junto con Joe Grant. Le presentaron Dumbo a Walt Disney como capítulos con final de suspenso, para emocionarlo. Y funcionó. En 2007, Disney lo nombró Leyenda de Disney."),
 dict(src=["BS@274-304", "KF@330-360"], label=D(9), cap="Y LOS OTROS DOS",
      txt="Sus compañeros también hicieron carrera. Sid Marcus dirigió las caricaturas de Scrappy, trabajó en Warner Bros., en el estudio de Walter Lantz y en DePatie-Freleng. Y Arthur Davis llegó a dirigir su propia unidad en Warner Bros. Cartoons, el estudio de Bugs Bunny. Así que el pequeño Toby fue la escuela de tres grandes de la animación."),

 dict(src=["CT@100-130", "MK@296-326"], label=D(10), cap="DOMINIO PÚBLICO DESDE LOS 50",
      txt="Dato número diez: Toby es libre desde hace décadas. Todas las caricaturas de Toby the Pup pasaron al dominio público en los años cincuenta, porque nadie renovó sus derechos de autor. Por eso, las que sobrevivieron aparecen en colecciones de caricaturas antiguas, y por eso podemos mostrarlas en este video. Pero, en el caso de Toby, ser libre no sirvió de mucho: nadie cuidó las copias, y muchas se perdieron. Es la paradoja del dominio público: lo que es de todos, a veces no lo cuida nadie."),
 dict(src=["HW@142-172", "CT@205-235"], label=D(10), cap="TOBY EN COOL WORLD",
      txt="Y Toby tuvo un regreso inesperado. En 1992, en la película Cool World, de Ralph Bakshi, que mezclaba actores reales con personajes animados, se puede ver a Toby bailando en una de las escenas. Fue un pequeño homenaje a un personaje que muy pocas personas recordaban. Sesenta y un años después de su última caricatura, Toby volvió a la pantalla grande."),

 dict(src=["TM@170-200", "MK@366-395"], label=T, cap="¿LO CONOCÍAS?",
      txt="Diez datos de Toby the Pup: el perro de 1930 que parecía primo de Bimbo, producido por el hombre que le quitó Oswald a Disney, con solo doce caricaturas, cuatro perdidas para siempre, una encontrada por otro Toby en Texas, y unos creadores que llegaron hasta Dumbo y Bugs Bunny. ¿Conocías a Toby the Pup? Cuéntanos en los comentarios, y suscríbete para más datos de caricaturas clásicas."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
