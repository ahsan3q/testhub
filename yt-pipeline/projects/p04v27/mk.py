import json
L = "KRAZY KAT · 1913"
S = [
 dict(src=["KW@60-130", "LA@60-150"], label=L, cap="",
      txt="Un ratón le avienta un ladrillo a un gato en la cabeza. Y el gato, en lugar de enojarse, suspira de amor. Así de simple, y así de raro, era Krazy Kat, una tira cómica que casi nadie leía, que un millonario se negó a cancelar, y que hoy muchos consideran la mejor historieta estadounidense del siglo veinte."),
 dict(src=["KC@20-100", "BS@40-130"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre Krazy Kat, el gato de la historieta, sobre Ignatz, el ratón del ladrillo, y sobre las caricaturas que hicieron con ellos varios estudios, desde las películas mudas de 1916 hasta los cortos con sonido de los años treinta. Si alguna vez viste a un gatito negro tocando en una banda en una caricatura vieja, quédate hasta el final."),
 dict(src=["KB@20-100", "KW@20-60"], label="GEORGE HERRIMAN", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Su creador fue George Herriman, un dibujante nacido en 1880 en Nueva Orleans. Cuando tenía diez años, su familia se mudó a Los Ángeles. Allí empezó a trabajar en los periódicos, primero en el departamento de grabado, y después dibujando caricaturas. Krazy Kat apareció en los periódicos de William Randolph Hearst, el hombre más poderoso de la prensa de Estados Unidos. Recuerda ese nombre, porque va a ser muy importante."),

 dict(src="KC@5-30", label="NACIÓ EN EL SÓTANO", cap="#10",
      txt="Número diez. Krazy Kat nació en la parte de abajo de otra historieta."),
 dict(src=["KC@30-100", "KB@100-160"], label="NACIÓ EN EL SÓTANO", cap="THE DINGBAT FAMILY",
      txt="En 1910, Herriman dibujaba una tira llamada The Dingbat Family, sobre una familia que vivía molesta con sus vecinos de arriba. Y como le sobraba espacio debajo de los cuadros, empezó a llenarlo con una pequeña historia: el ratón de la familia de arriba molestando al gato de los Dingbat. Herriman dijo que lo hacía para llenar el espacio vacío."),
 dict(src=["KB@140-200", "KC@100-170"], label="NACIÓ EN EL SÓTANO", cap="26 DE JULIO DE 1910",
      txt="El veintiséis de julio de 1910, en esa parte de abajo, el ratón le aventó un ladrillo al gato por primera vez. Un mes después, el gato se acercó al ratón dormido y le dio un beso. El ratón despertó diciendo: soñé que un ángel me besó. Poco a poco, los dos se fueron comiendo la tira. En julio de 1912, mientras los Dingbat estaban de vacaciones, el gato y el ratón se quedaron con la tira completa. Y por fin, y el veintiocho de octubre de 1913, Krazy Kat estrenó su propia tira diaria."),

 dict(src="LA@100-130", label="EL LADRILLO ES AMOR", cap="#9",
      txt="Número nueve. Para Krazy, cada ladrillo era una muestra de amor."),
 dict(src=["LA@130-220", "KW@80-130"], label="EL LADRILLO ES AMOR", cap="LI'L AINJIL",
      txt="La idea de la tira era sencilla. Krazy está perdidamente enamorado de Ignatz, el ratón. Pero Ignatz no lo soporta, y le avienta ladrillos a la cabeza. Y Krazy, en lugar de sentirse atacado, piensa que es la forma en que el ratón le demuestra su cariño, y responde con frases como li'l ainjil, que es su manera de decir: angelito."),
 dict(src=["LA@220-300", "KW@95-135"], label="EL LADRILLO ES AMOR", cap="LA LADRILLERA DE KELLY",
      txt="Y luego está Bull Pupp, el oficial de policía, un perro que también quiere a Krazy, y que hace todo lo posible por atrapar a Ignatz y meterlo a la cárcel. Hasta hubo una tira que explicaba el origen de todo: un antepasado de Ignatz, en el antiguo Egipto, se enamoró de una princesa gata y le lanzó un ladrillo con un mensaje de amor. Los ladrillos salían de un lugar fijo: la ladrillera de Kolin Kelly, un perro que los cocía en su horno. En esta caricatura de 1916 hasta ves un letrero: una milla a la ladrillera de Kelly."),

 dict(src="KB@60-90", label="NI ÉL NI ELLA", cap="#8",
      txt="Número ocho. Nadie supo nunca si Krazy era gato o gata."),
 dict(src=["KB@90-150", "LA@20-80"], label="NI ÉL NI ELLA", cap="UN DUENDE",
      txt="Herriman nunca lo dejó claro. A veces lo dibujaba como él, y a veces como ella, y hasta publicó tiras burlándose de la confusión. El director de cine Frank Capra, que era fanático de la historieta, le preguntó directamente si Krazy era macho o hembra. Y según se cuenta, Herriman le respondió que Krazy era algo así como un duende, un espíritu libre, que no era ni él ni ella."),
 dict(src=["KC@120-180", "KW@20-60"], label="NI ÉL NI ELLA", cap="WILHELMINA",
      txt="En la tira, la mayoría de los personajes le dice él. Pero en una ocasión, cuando Ignatz le pregunta cuál es su verdadero nombre, Krazy contesta: Wilhelmina. Y muchos autores después de Herriman, empezando por el poeta E. E. Cummings, se referían a Krazy solo como ella. En la serie de televisión de los sesenta, por ejemplo, Krazy era gata."),

 dict(src="LA@20-50", label="LO SALVÓ UN MILLONARIO", cap="#7",
      txt="Número siete. Krazy Kat sobrevivió gracias a un solo lector."),
 dict(src=["LA@50-120", "BS@130-220"], label="LO SALVÓ UN MILLONARIO", cap="WILLIAM RANDOLPH HEARST",
      txt="A mucha gente no le gustaba. No tenía chistes fáciles, los fondos cambiaban de un cuadro a otro, y los personajes hablaban de una forma muy extraña. Algunos editores ni siquiera querían ponerla en la sección de historietas, y al principio salió en la sección de arte y teatro. Pero el dueño, William Randolph Hearst, la adoraba. Y a veces seguía publicándose solo porque él lo ordenaba."),
 dict(src=["BS@220-300", "LA@300-342"], label="LO SALVÓ UN MILLONARIO", cap="SOLO 35 PERIÓDICOS",
      txt="En los años treinta, Krazy Kat salía en apenas treinta y cinco periódicos, mientras otras tiras de la época llegaban, según algunas fuentes, hasta a mil. Durante años se dijo que Hearst le había dado a Herriman un contrato de por vida. Pero el biógrafo Michael Tisserand, en 2016, no encontró ninguna prueba de ese contrato. Lo que sí es seguro es que, cuando Herriman murió, Hearst canceló la tira, porque no quería que otro dibujante la continuara."),

 dict(src="BS@10-40", label="LOS INTELECTUALES", cap="#6",
      txt="Número seis. Los artistas y escritores más famosos de su época la amaban."),
 dict(src=["BS@40-120", "KC@40-110"], label="LOS INTELECTUALES", cap="GILBERT SELDES",
      txt="Fue una de las primeras historietas que los críticos trataron como arte serio. En 1924, el crítico Gilbert Seldes la llamó la obra de arte más divertida, fantástica y satisfactoria que se estaba haciendo en Estados Unidos. El poeta E. E. Cummings escribió la introducción de la primera colección en forma de libro. Y entre sus admiradores estaban T. S. Eliot, el pintor Willem de Kooning y el escritor Jack Kerouac. Se dice que hasta el presidente Woodrow Wilson la leía. Y en 1931, el pintor inglés Paul Nash escribió que ningún país había producido un filósofo fantástico como George Herriman."),
 dict(src=["BS@300-384", "LG@100-180"], label="LOS INTELECTUALES", cap="UN BALLET DE JAZZ",
      txt="Y en 1922, Krazy Kat llegó al escenario como un ballet de jazz. La música fue de John Alden Carpenter, la coreografía de Adolph Bolm, y Herriman diseñó el vestuario y el escenario. Llenó el teatro dos noches seguidas y tuvo buenas críticas en el New York Times. Pero no logró lo que Hearst esperaba: que la historieta se volviera más popular."),

 dict(src="KW@20-45", label="EL CONDADO DE COCONINO", cap="#5",
      txt="Número cinco. Krazy Kat vivía en un desierto de verdad."),
 dict(src=["KW@45-100", "KB@20-70"], label="EL CONDADO DE COCONINO", cap="ARIZONA",
      txt="La tira pasaba en el condado de Coconino, en Arizona, un lugar real, pero dibujado como un sueño. Herriman viajaba seguido a los desiertos del suroeste: a Monument Valley, a la Mesa Encantada de Nuevo México, y a Kayenta, en tierra navaja. Y llenaba sus dibujos de mesetas, cactus, macetas con diseños navajos y techos de teja."),
 dict(src=["KB@150-200", "LA@240-300"], label="EL CONDADO DE COCONINO", cap="UN POCO DE ESPAÑOL",
      txt="Lo más curioso es que los fondos cambiaban de un cuadro al siguiente, aunque los personajes no se movieran. Detrás de Krazy podía haber una montaña, y en el siguiente cuadro, un árbol en una maceta. Herriman también viajaba a México, y la arquitectura y la cerámica mexicana entraron en sus dibujos. Hasta usaba palabras en español en los diálogos."),

 dict(src="KC@60-90", label="DE NUEVA ORLEANS", cap="#4",
      txt="Número cuatro. El creador de Krazy Kat venía de una familia criolla de Nueva Orleans."),
 dict(src=["KC@90-150", "KB@40-100"], label="DE NUEVA ORLEANS", cap="UNA ABUELA DE LA HABANA",
      txt="George Herriman nació en 1880 en una familia criolla de Nueva Orleans, de origen mixto, que hablaba francés. Y su abuela paterna había nacido en La Habana, Cuba. Muchos estudiosos creen que la forma tan especial de hablar de Krazy, una mezcla de inglés, francés, español y otros idiomas, se inspiraba en el dialecto de Nueva Orleans."),
 dict(src=["KW@100-135", "KB@160-201"], label="DE NUEVA ORLEANS", cap="EN UN TREN DE CARGA",
      txt="Y su carrera empezó como una aventura. A los veinte años se subió a escondidas a un tren de carga rumbo a Nueva York, para probar suerte como artista. Al principio no le fue bien, y sobrevivió trabajando como pintor de anuncios y anunciador en Coney Island. Hasta que la revista de humor Judge empezó a publicar sus dibujos, en 1901. Y todo había empezado en Los Ángeles, cuando vendió un dibujo de un hotel al periódico Los Angeles Herald, que le dio trabajo por dos dólares a la semana."),

 dict(src="KC@5-30", label="CARICATURAS SIN SU CREADOR", cap="#3",
      txt="Número tres. Las primeras caricaturas de Krazy Kat se hicieron sin Herriman."),
 dict(src=["KC@30-120", "KW@20-90"], label="CARICATURAS SIN SU CREADOR", cap="HEARST · 1916",
      txt="En febrero de 1916, el estudio de Hearst estrenó la primera caricatura de Krazy Kat y de Ignatz. Hasta agosto de 1917 hicieron más de veinticinco cortos mudos como estos. Fíjate en el título: dice A Cartoon, by George Herriman, una caricatura de George Herriman. Pero Herriman no participó. Debajo vienen los nombres de los animadores de verdad, como Leon Searl y Frank Moser."),
 dict(src=["KB@0-30", "KB@40-120"], label="CARICATURAS SIN SU CREADOR", cap="GLOBOS DE TEXTO",
      txt="Y como eran películas mudas, los personajes hablaban con globos de texto, como en la historieta. En Bugologist, Krazy estudia insectos en el bosque, con sombrero de copa, y se encuentra una abeja dormida y un elefante enojado. Después, en 1920, el estudio de John Bray hizo otra serie, más fiel a la tira, con al menos once cortos hasta 1921."),

 dict(src="BS@5-30", label="EL GATO QUE SE VOLVIÓ MICKEY", cap="#2",
      txt="Número dos. En el cine, Krazy terminó pareciéndose a otro ratón famoso."),
 dict(src=["BS@60-150", "LG@20-100"], label="EL GATO QUE SE VOLVIÓ MICKEY", cap="CHARLES MINTZ",
      txt="En 1925, Bill Nolan revivió a Krazy, pero cambió todo: ahora era un gato macho, que se parecía mucho al Gato Félix. Después tomaron el control Ben Harrison y Manny Gould, y luego Charles Mintz, que empezó a hacerlas con sonido en 1929. En 1931, Mintz se llevó el estudio a California y rediseñó a Krazy, que terminó pareciéndose a Mickey Mouse, con novia y perro incluidos."),
 dict(src=["RR@200-300", "LA@140-230"], label="EL GATO QUE SE VOLVIÓ MICKEY", cap="LI'L AINJIL · 1936",
      txt="Y estas caricaturas las distribuía Columbia Pictures, la misma compañía que al principio distribuyó las de Mickey. En 1936 hubo un intento por volver al estilo de la tira: Li'l Ainjil, del animador Isadore Klein, la única de Mintz pensada para parecerse a la historieta, con Ignatz, el oficial Pupp y los ladrillos. Pero Klein quedó muy decepcionado con el resultado, y el Krazy parecido a Mickey regresó. En 1939, Mintz le vendió su estudio a Columbia, y la última caricatura de esa época, The Mouse Exterminator, se estrenó en enero de 1940. Fue la última adaptación al cine mientras Herriman vivía."),

 dict(src="LA@300-330", label="UN LEGADO DE LADRILLO", cap="#1",
      txt="Número uno. Krazy Kat sigue apareciendo donde menos te lo esperas."),
 dict(src=["LA@60-140", "RR@300-380"], label="UN LEGADO DE LADRILLO", cap="LA ÚLTIMA TIRA",
      txt="George Herriman dibujó Krazy Kat hasta su muerte, en abril de 1944. En total hizo alrededor de tres mil tiras. La última página dominical se publicó dos meses después, el veinticinco de junio. Pero el gato no desapareció. Entre 1962 y 1964 se hicieron cincuenta caricaturas para televisión, la mayoría en el estudio de Gene Deitch en Praga, que hoy es la capital de la República Checa. En esa versión, Ignatz volvía a ser el objeto del amor de Krazy, y el oficial Pupp aparecía muy seguido."),
 dict(src=["LA@200-280", "BS@200-280"], label="UN LEGADO DE LADRILLO", cap="UN PREMIO DE LADRILLO",
      txt="Hoy existe un premio para historietas independientes que se llama Premio Ignatz, y el trofeo es un ladrillo. En 1995, Krazy Kat apareció en una estampilla del correo de Estados Unidos. En 1999, la revista The Comics Journal la eligió como la mejor historieta estadounidense del siglo veinte. Y en la película Pulp Fiction, el personaje de Samuel L. Jackson usa una camiseta con Krazy, Ignatz y el oficial Pupp. En el parque Islands of Adventure, de Universal, en Florida, hay una estatua de Ignatz dejando caer un ladrillo sobre la cabeza de Krazy. Y en 1984, Cyndi Lauper le hizo un homenaje en una de sus canciones, con la frase: Ignatz, te amo."),
 dict(src=["KW@60-120", "KB@150-200"], label="UN LEGADO DE LADRILLO", cap="EL CORRECAMINOS",
      txt="Y su influencia está en todos lados. Los desiertos del Coyote y el Correcaminos de Chuck Jones se inspiran en el estilo de Herriman. Charles Schulz, el creador de Snoopy, dijo que Krazy Kat fue una de las razones por las que quiso ser dibujante. Y Bill Watterson, el de Calvin y Hobbes, la nombró entre sus tres grandes influencias, junto con Peanuts y Pogo."),

 dict(src=["LA@300-342", "KW@100-135"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre Krazy Kat. Un gato que nació en la parte de abajo de otra tira, un ratón que le demostraba su odio con ladrillos, y un dibujante de Nueva Orleans que convirtió todo eso en arte. ¿Cuál de estos datos no conocías? ¿Habías visto alguna de estas caricaturas? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes esperando a que contemos su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
