import json
L = "CARICATURAS DE 1975"
M = "EL MUNDO EN 1975"
D = "DEPATIE-FRELENG"
S = [
 dict(src=["MN@60-120", "ST@60-120"], label=L, cap="",
      txt="En 1975, un perro con traje elegante y sombrero blanco seguía mandando en los callejones de una ciudad de mentira. Perdía su yate en una partida de cartas, huía de la policía en avioneta y hasta intentaba casarse por dinero. ¿Lo recuerdas? Tal vez lo viste de niño en la televisión, entre los cortos de la Pantera Rosa, sin saber cómo se llamaba ni de dónde venía."),
 dict(src=["EB@60-120", "NR@60-120"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1975. En el video anterior te presentamos al Dogfather, la parodia de El Padrino con perros gánsteres, y sus primeros cortos de 1974. Este año fue el más ocupado de la serie: se estrenaron nueve cortos nuevos. Hoy veremos seis de ellos. Pero primero, como siempre, un poco de contexto."),

 dict(src=["AS@60-150", "AS@200-290"], label=M, cap="APOLLO-SOYUZ",
      txt="1975 fue el año en que dos enemigos se dieron la mano en el espacio. Estados Unidos y la Unión Soviética llevaban años compitiendo por llegar primero a todas partes: a la órbita, a la Luna, a las estaciones espaciales. Pero en julio de 1975 hicieron algo que nadie había hecho antes: la primera misión espacial tripulada internacional, conocida como Apollo-Soyuz."),
 dict(src=["AS@150-240", "AS@250-340"], label=M, cap="LA DISTENSIÓN",
      txt="La idea venía de lejos. Ya en 1962, después del vuelo orbital de John Glenn, el presidente Kennedy y el líder soviético Jruschov intercambiaron cartas sobre cooperar en el espacio. Pero la competencia siguió. Recién a principios de los años setenta, cuando las relaciones mejoraron, se planeó en serio una misión conjunta. Y en mayo de 1972, Richard Nixon y el primer ministro soviético Alexei Kosygin firmaron en Moscú el acuerdo que la hizo posible."),
 dict(src=["AS@350-440", "AS@450-540"], label=M, cap="UN PLANETA PEQUEÑO",
      txt="El líder soviético Leonid Brézhnev lo explicó así: los astronautas sabían que, desde el espacio, nuestro planeta se ve todavía más hermoso; que es lo bastante grande para vivir en paz, pero demasiado pequeño para ser amenazado por una guerra nuclear. Por eso los dos lados vieron la misión como un acto político de paz, además de un experimento científico."),
 dict(src=["AS@300-390", "AS@400-490"], label=M, cap="DOS NAVES, UN DÍA",
      txt="Las dos naves despegaron el quince de julio de 1975, con apenas siete horas y media de diferencia. Del lado estadounidense iban Thomas Stafford, Vance Brand y Deke Slayton. Del lado soviético, Alexei Leonov y Valery Kubasov. Y el diecisiete de julio, las dos naves se acoplaron en órbita, unidas por un módulo especial que permitía pasar de una a la otra."),
 dict(src=["AS@500-590", "AS@600-690"], label=M, cap="EL APRETÓN DE MANOS",
      txt="Tres horas después del acoplamiento, los dos comandantes, Stafford y Leonov, se dieron el primer apretón de manos internacional en el espacio, a través de la escotilla abierta de la Soyuz. Millones de personas lo vieron por televisión. Ese gesto se convirtió en el símbolo de la distensión, el breve momento de calma entre las dos potencias durante la Guerra Fría."),
 dict(src=["AS@700-790", "AS@800-890"], label=M, cap="EL ÚLTIMO APOLLO",
      txt="Además del saludo, hicieron experimentos juntos. Uno de los más curiosos fue un eclipse de sol fabricado a propósito: la nave Apollo se colocó frente al Sol para que los instrumentos de la Soyuz pudieran fotografiar la corona solar. Y fue una despedida. Esa nave Apollo, que había sobrado de misiones canceladas, fue la última del programa Apollo en volar."),
 dict(src=["AS@900-990", "AS@1000-1090"], label=M, cap="SEIS AÑOS SIN VOLAR",
      txt="Después de Apollo-Soyuz, Estados Unidos no volvió a mandar astronautas al espacio en casi seis años, hasta el primer lanzamiento del transbordador espacial, el doce de abril de 1981. Y la experiencia de trabajar juntos sirvió, mucho después, para las misiones compartidas entre estadounidenses y rusos, como la Estación Espacial Internacional. Pero volvamos a la Tierra, y a los perros gánsteres."),

 dict(src=["WB@60-120", "RH@60-120"], label=D, cap="EL AÑO MÁS OCUPADO",
      txt="The Dogfather era una serie del estudio DePatie-Freleng, el de la Pantera Rosa, distribuida por United Artists. Es una parodia de El Padrino: una banda de perros gánsteres en el Nueva York de los años cuarenta, dirigida por el Dogfather, un cocker spaniel basado en Vito Corleone. Sus ayudantes son Pugg, un bulldog fuerte pero lento, y Louie, un labrador que siempre quiere quedar bien con el jefe."),
 dict(src=["ST@130-190", "EB@130-190"], label=D, cap="NUEVE CORTOS",
      txt="La serie tuvo diecisiete cortos en total, entre 1974 y 1976. Siete salieron en 1974, nueve en 1975 y solo uno en 1976. Y aquí hay un dato que pocos conocen: nueve de los diecisiete eran nuevas versiones de cortos de Looney Tunes de entre 1948 y 1957, dirigidos por Friz Freleng, uno de los dueños del estudio. Es decir, Freleng volvió a contar sus propias historias, pero con perros gánsteres."),
 dict(src=["WB@130-190", "WB@200-260"], label=D, cap="WATCH THE BIRDIE",
      txt="El primer corto de 1975 fue Watch the Birdie, estrenado el veinte de marzo. Pugg tiene que impedir que Charlie, un pajarito cantante, le cuente todo a la policía. Lo persigue hasta una fábrica de químicos, donde Charlie bebe un refresco que lo convierte en un monstruo gigante cada vez que el jefe no está mirando. Era una nueva versión de Dr. Jerkyll's Hide, de 1954, y de Hyde and Go Tweet, de 1960."),

 dict(src=["RB@60-120", "RB@130-190"], label="#6 ROCK-A-BYE MAYBE", cap="LA CABAÑA DEL JEFE",
      txt="Número seis. Rock-A-Bye Maybe, estrenada el veintitrés de abril de 1975, dirigida por Gerry Chiniquy y con historia de John W. Dunn. El jefe está agotado y quiere descansar en su cabaña privada en la montaña. Así que manda a Pugg a limpiarla. La banda la había usado un año antes para esconderse de la policía, y desde entonces nadie había vuelto."),
 dict(src=["RB@200-260", "RB@270-330"], label="#6 ROCK-A-BYE MAYBE", cap="HICKORY Y COCO",
      txt="Pero cuando Pugg llega, descubre que dos ardillas, Hickory y Coco, se apoderaron de la cabaña. Y desde ese momento, Pugg pelea con ellas sin parar, tratando de que no despierten al jefe. Cada vez, las ardillas se escapan sin que nadie las vea. Al final, el Dogfather manda a Pugg al manicomio, porque se da cuenta de que lo que lo tenía agotado era la torpeza de Pugg."),
 dict(src=["RB@340-390", "ST@200-260"], label="#6 ROCK-A-BYE MAYBE", cap="EL TÍTULO",
      txt="El título juega con Rock-a-Bye Baby, una canción de cuna muy famosa en inglés, de esas que se cantan para dormir a los bebés. Solo cambia baby, bebé, por maybe, que significa quizás. Y tiene sentido: todo el corto se trata de si el jefe podrá dormir o no. Y la respuesta, como casi siempre en esta serie, es que no."),

 dict(src=["ST@60-120", "ST@130-190"], label="#5 SALTWATER TUFFY", cap="EL YATE PERDIDO",
      txt="Número cinco. Saltwater Tuffy, estrenada el veinte de marzo de 1975, dirigida por Arthur Leonardi y con historia de John W. Dunn. El Dogfather perdió su yate, el Mary Belle, en una partida de póker contra un gato gánster llamado Bucky McClaw. Así que manda a Pugg y a Louie a robarlo de vuelta."),
 dict(src=["ST@200-260", "ST@270-330"], label="#5 SALTWATER TUFFY", cap="POR DEBAJO DEL AGUA",
      txt="Los perros intentan subir al barco una y otra vez, y fallan. Entonces deciden entrar por debajo, y cortan un agujero en el casco. Pero el agujero hace que el yate se hunda, justo cuando Bucky, que se dio cuenta de que el barco lo mareaba, se lo acaba de vender de vuelta al Dogfather. Así que el jefe recupera su yate, pero en el fondo del mar."),
 dict(src=["ST@340-390", "EB@200-260"], label="#5 SALTWATER TUFFY", cap="TUGBOAT GRANNY",
      txt="Saltwater Tuffy era la nueva versión de Tugboat Granny, un corto de Looney Tunes de 1956. Y el título también es un juego de palabras: saltwater taffy es un dulce masticable que se vende en las playas de Estados Unidos, el caramelo de agua salada. Al cambiar taffy por tuffy, que suena a tough, rudo, el dulce se convierte en un gánster del mar."),

 dict(src=["EB@60-120", "EB@130-190"], label="#4 EAGLE BEAGLES", cap="LA HUIDA EN AVIONETA",
      txt="Número cuatro. Eagle Beagles, estrenada el cinco de mayo de 1975, dirigida por Gerry Chiniquy y con historia de John W. Dunn. Después de robar un banco, el Dogfather y Pugg escapan de la policía en una avioneta que el jefe guarda para emergencias. Pero hay un problema: el jefe escoge como piloto a Pugg, que nunca ha volado un avión."),
 dict(src=["EB@200-260", "EB@270-330"], label="#4 EAGLE BEAGLES", cap="BAJO EL AGUA",
      txt="Vuelan hacia las Bahamas, y cuando Pugg pone el piloto automático, termina volando el avión debajo del agua. Cuando por fin salen a la superficie, Pugg saca al jefe del avión por accidente mientras le quita el agua. Los dos caen en paracaídas justo dentro de una prisión federal, mientras el avión sigue volando solo, con todo el dinero robado a bordo."),
 dict(src=["EB@340-390", "NR@130-190"], label="#4 EAGLE BEAGLES", cap="HARE LIFT",
      txt="Eagle Beagles era la nueva versión de Hare Lift, un corto de Looney Tunes de 1952. El título mezcla eagle, águila, con beagle, una raza de perro, y suena parecido a eagle eagles, como si los perros se creyeran pájaros. Fíjate cómo el estudio usaba juegos de palabras en casi todos los títulos de la serie."),

 dict(src=["NR@60-120", "NR@130-190"], label="#3 FROM NAGS TO RICHES", cap="STREAKER Y LIGHTNING",
      txt="Número tres. From Nags to Riches, estrenada el mismo día que el anterior, el cinco de mayo de 1975, dirigida por Gerry Chiniquy y con historia de John W. Dunn. El Dogfather tiene un caballo de carreras viejo y cansado, llamado Streaker. Y le ofrece a su vecino, Dutch Schnauzer, cambiarlo por Lightning, su caballo más rápido."),
 dict(src=["NR@200-260", "NR@270-330"], label="#3 FROM NAGS TO RICHES", cap="EL ESPEJO",
      txt="Pero para quedárselo, tiene que atraparlo. Así que el jefe, Pugg y Louie hacen todo lo posible por capturarlo. Al final lo logran con un truco: un espejo, porque Lightning es muy vanidoso. Louie será el jinete. Pero el caballo lo tira, y lo persigue por toda la pista justo cuando empieza la carrera."),
 dict(src=["NR@340-390", "GL@60-120"], label="#3 FROM NAGS TO RICHES", cap="EL GANADOR",
      txt="Mientras tanto, Dutch motiva al viejo Streaker amenazándolo con mandarlo a la fábrica de pegamento, y el caballo llega en segundo lugar. Y como Lightning corrió sin jinete, lo descalifican, y Streaker termina ganando. El título juega con from rags to riches, de los harapos a la riqueza, pero cambia rags por nags, que es como se les dice a los caballos viejos."),

 dict(src=["GL@60-120", "GL@130-190"], label="#2 GOLDILOX & THE THREE HOODS", cap="UN CUENTO PARA DORMIR",
      txt="Número dos. Goldilox and the Three Hoods, estrenada el veintiocho de agosto de 1975, dirigida por Gerry Chiniquy y con historia de John W. Dunn. Aquí el Dogfather le cuenta un cuento para dormir a su sobrino. Y en el cuento, él, Pugg y Louie ayudan a tres cerdos policías a buscar a Goldilox, una fugitiva de la ley, a cambio de una recompensa."),
 dict(src=["GL@200-260", "GL@270-330"], label="#2 GOLDILOX & THE THREE HOODS", cap="RICITOS DE ORO",
      txt="Como en el cuento de Ricitos de Oro, Goldilox se come la pizza de Louie, rompe su silla y se duerme en su cama, en la casa del bosque de los perros. Los perros intentan asustarla con un ratón, pero cuando la persiguen por la puerta de atrás, los cerdos policías los arrestan a los cuatro. Y el Dogfather se queda dormido justo cuando termina su propio cuento."),
 dict(src=["GL@340-390", "MN@130-190"], label="#2 GOLDILOX & THE THREE HOODS", cap="LOS TRES MATONES",
      txt="Fíjate en el título: en inglés, el cuento se llama Goldilocks and the Three Bears, Ricitos de Oro y los tres osos. Aquí cambian los osos por hoods, que en el lenguaje de los gánsteres significa matones. Y en vez de una niña curiosa, Goldilox es una criminal buscada por la policía. Todo al revés, como en casi toda la serie."),

 dict(src=["MN@60-120", "MN@130-190"], label="#1 M-O-N-E-Y SPELLS LOVE", cap="LA VIUDA RICA",
      txt="Y el número uno. M-O-N-E-Y Spells Love, estrenada el veintitrés de abril de 1975, dirigida por Arthur Leonardi y con historia de Dave Detiege. El Dogfather quiere casarse con una viuda solo por su dinero. ¿Para qué? Para comprar un orfanato y convertirlo en un asilo de retiro para su banda de gánsteres."),
 dict(src=["MN@200-260", "MN@270-330"], label="#1 M-O-N-E-Y SPELLS LOVE", cap="ROCKY McSNARL",
      txt="Pero tiene un rival: Rocky McSnarl, otro gánster que también quiere a la viuda. Después de que Pugg y Rocky la persiguen sin éxito, el Dogfather reta a Rocky a una partida de póker, y gana con un doble as de espadas. Pero en la boda, Rocky intenta acusarlo de casarse por interés, y entonces la novia confiesa que no tiene dinero: ella era la sirvienta."),
 dict(src=["MN@340-390", "WB@270-330"], label="#1 M-O-N-E-Y SPELLS LOVE", cap="COCKER EL SPANIEL",
      txt="La verdadera viuda era la mujer que el Dogfather había confundido con la sirvienta en la puerta. Así que Rocky retira su objeción, para disgusto del jefe. Y este corto tiene un detalle que lo hace especial: es el único que revela el nombre real del Dogfather. Se llamaba Cocker the Spaniel. Era la nueva versión de Hare Trimmed, un corto de Bugs Bunny de 1953."),

 dict(src=["RH@130-190", "RH@200-260"], label=D, cap="EL FINAL DEL AÑO",
      txt="En 1975 también salieron Haunting Dog, en mayo, donde el fantasma de un gánster se mete en el coche nuevo del jefe, y Rockhounds, el veinte de noviembre, donde Pugg se hace pasar por mayordomo para robar un diamante. Después, solo quedaba un corto más: Medicur, estrenado el treinta de abril de 1976. Con él terminó la serie, y la última serie de caricaturas para el cine de DePatie-Freleng."),
 dict(src=["RH@270-330", "WB@340-390"], label=D, cap="LAS VOCES",
      txt="Las voces de la serie eran de actores muy conocidos en la animación: Bob Holt, Daws Butler, Frank Welker, Hazel Shermet, Larry D. Mann y Joan Gerber. Bob Holt hacía al Dogfather imitando a Marlon Brando, y también a Pugg. Y ese mismo 1975, Holt también fue la voz del Gran Simio, Grape Ape, en The New Tom and Jerry Show."),
 dict(src=["EB@270-330", "NR@270-330"], label=D, cap="LA PANTERA ROSA EN 1975",
      txt="Mientras tanto, la Pantera Rosa seguía en los cines. En 1975 se estrenaron once cortos nuevos de la Pantera, como Pink Streaker, Salmon Pink, Pink Elephant y The Scarlet Pinkernel. Y en la televisión, el estudio estrenó dos series para los sábados por la mañana en septiembre: Return to the Planet of the Apes, en NBC, y The Oddball Couple, en ABC."),
 dict(src=["RH@340-390", "GL@130-190"], label=D, cap="UN ÚLTIMO PANTERA",
      txt="Y un detalle curioso para los fanáticos: el último corto de la Pantera Rosa para el cine, Therapeutic Pink, salió hasta el primero de abril de 1977. Fue el único corto que el estudio estrenó ese año. Pero según la fecha de su copyright, en realidad se había producido en 1975. Así que, de alguna manera, también es una caricatura de este año."),
 dict(src=["GL@200-260", "RB@200-260"], label=D, cap="DE NUEVO EN LA TELE",
      txt="The Dogfather también llegó a la televisión, como parte del programa de los sábados de NBC, The Pink Panther and Friends. Y en 2018, la compañía Kino Lorber publicó los diecisiete cortos en DVD y Blu-ray. En 1993, los personajes volvieron en la serie de televisión de la Pantera Rosa, pero muy cambiados: el Dogfather ya no era un cocker spaniel, sino un bulldog."),

 dict(src=["MN@340-390", "ST@340-390"], label=L, cap="",
      txt="Seis caricaturas de 1975. El año del apretón de manos en el espacio y del último Apollo. El año de la cabaña de las ardillas, del yate hundido, de la avioneta bajo el agua, del caballo vanidoso, de Goldilox la fugitiva y de la boda por dinero. ¿Recordabas al Dogfather y a su banda? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1976."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
