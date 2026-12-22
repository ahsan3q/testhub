import json
T = "BIMBO"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["HD@46-76", "HD@130-160"], label=T, cap="",
      txt="Es 1930. Un perrito blanco maneja un coche por la calle, coquetea con cada chica que ve, y termina frente a un juez. Pero en lugar de defenderse, saca un banjo y pone a bailar a todo el tribunal. Ese perrito era la gran apuesta de un estudio para competir con Mickey Mouse. Y hoy casi nadie recuerda su nombre."),
 dict(src=["DD@160-190", "KC@140-170"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Se llama Bimbo. Fue la estrella del estudio de Max Fleischer, el novio de Betty Boop, y desapareció de las pantallas en 1933, casi sin dejar rastro. Además, desde el primero de enero de 2026, todas sus caricaturas de 1930 son de dominio público. Estos son diez datos increíbles sobre Bimbo, el perro que debía ser el Mickey Mouse de Fleischer. Un perro que fue bombero, marinero, cocinero y astronauta, que tuvo a Betty Boop como novia, y que al final fue borrado por la censura."),

 dict(src=["HD@66-96", "HD@162-192"], label=D(1), cap="HOT DOG (1930)",
      txt="Dato número uno: Bimbo debutó sin nombre. Su primera caricatura fue Hot Dog, estrenada el 29 de marzo de 1930. Era el cuarto corto de la serie Talkartoons, las caricaturas con sonido que los hermanos Max y Dave Fleischer hacían para Paramount. En Hot Dog, el perrito todavía no se llamaba Bimbo. Ni siquiera tenía su aspecto definitivo: era blanco, flaco y de orejas largas."),
 dict(src=["HD@226-256", "HD@290-320"], label=D(1), cap="LA PRIMERA EN GRISES",
      txt="Y Hot Dog fue especial por otra razón. Fue la primera caricatura de Fleischer en usar tonos grises, porque fue la primera hecha casi por completo sobre acetatos transparentes, las famosas celdas de animación. También fue la primera con música de Lou Fleischer, otro de los hermanos. Y en la banda sonora se escucha una grabación de Saint Louis Blues tocada por el banjista Eddie Peabody."),
 dict(src=["HD@330-360", "HD@362-392"], label=D(1), cap="UN JUICIO MUSICAL",
      txt="El final de Hot Dog es puro estilo Fleischer. El perrito está en el banquillo de los acusados, toma su banjo y empieza a tocar. Y la música es tan contagiosa que el juez, el policía y todo el público terminan bailando. Así, con un banjo y mucha actitud, se presentó el personaje que Paramount esperaba convertir en una estrella."),

 dict(src=["SK@40-70", "SK@98-128"], label=D(2), cap="EL PERRO DEL HIJO DE MAX",
      txt="Dato número dos: el nombre de Bimbo tiene una historia familiar. Según la historia del estudio, el personaje se llamó así por la mascota de Richard Fleischer, el hijo de Max Fleischer: un perro de raza grifón belga que se llamaba Bimbo. Richard Fleischer, por cierto, después se convertiría en director de cine en Hollywood, con películas como Veinte mil leguas de viaje submarino."),
 dict(src=["SK@14-44", "SK@162-192"], label=D(2), cap="SU NOMBRE EN EL TÍTULO",
      txt="Pero en sus primeras caricaturas nadie lo llamaba por su nombre. En Hot Dog, Fire Bugs, Barnacle Bill y otras más, el perrito aparece sin nombre, o con el nombre del personaje que interpreta. Fue hasta Sky Scraping, estrenada el primero de noviembre de 1930, cuando el nombre Bimbo apareció por primera vez en la tarjeta de título. Desde entonces, ya casi siempre se le llamó así."),

 dict(src=["SK@194-224", "SK@242-272"], label=D(3), cap="CONTRA MICKEY MOUSE",
      txt="Dato número tres: Bimbo nació para competir con Mickey Mouse. A finales de los años veinte, Walt Disney se había vuelto famoso gracias a sus caricaturas con sonido, y Max Fleischer quería algo igual. Bimbo fue pensado como un personaje común y corriente, alguien con quien el público se identificara, igual que Mickey. Pero con un toque más travieso y menos inocente."),
 dict(src=["SK@274-304", "SK@330-360"], label=D(3), cap="LOS PIES DE MICKEY",
      txt="Y el propio Richard Fleischer reconoció que no funcionó del todo. Escribió que, por desgracia, quedó claro que ni siquiera los pies grandes de Bimbo alcanzaban a llenar los zapatos de Mickey. Le faltaba algo. Y lo que le faltaba, según la familia Fleischer, era una novia. Esa idea iba a cambiar la historia de la animación, aunque no de la forma que Bimbo esperaba."),
 dict(src=["UM@40-70", "UM@140-170"], label=D(3), cap="EL PERRO DE KOKO",
      txt="Además, Bimbo no salió de la nada. Según su historia, el personaje viene de un perro que acompañaba a Koko el payaso, la estrella de la serie Out of the Inkwell, de los Fleischer. El animador Dick Huemer le había dado a Koko un compañero perruno llamado Fitz. Y Bimbo fue, en buena parte, una versión rediseñada de ese perro."),

 dict(src=["FB@30-60", "FB@98-128"], label=D(4), cap="FIRE BUGS (1930)",
      txt="Dato número cuatro: una caricatura de Bimbo cambió la forma de dar crédito a los animadores. En Fire Bugs, estrenada en mayo de 1930, Bimbo es un bombero que corre a apagar un incendio en la ciudad. Y fue la primera caricatura de Fleischer en poner en pantalla los nombres de sus animadores: Ted Sears y Grim Natwick. Antes de eso, sus nombres no aparecían."),
 dict(src=["FB@130-160", "FB@170-200"], label=D(4), cap="GRIM NATWICK",
      txt="Y Grim Natwick es un nombre que hay que recordar. Nació en Wisconsin en 1890, estudió arte en Chicago, y fue uno de los pocos animadores de su época con formación de bellas artes. Años después se fue a Disney, donde fue el principal animador de Blanca Nieves en Blanca Nieves y los siete enanos. Y vivió hasta los cien años: murió en 1990."),
 dict(src=["FB@226-256", "FB@258-285"], label=D(4), cap="BOMBERO BIMBO",
      txt="En Fire Bugs se nota lo que hacía especial al estudio Fleischer. Las cosas tienen vida propia: los carros de bomberos se estiran, las mangueras se comportan como serpientes y los edificios respiran. Mientras Disney buscaba que todo se viera suave y bonito, los Fleischer preferían lo extraño, lo musical y lo surrealista. Y Bimbo era el perfecto guía de ese mundo loco."),

 dict(src=["DD@34-64", "DD@120-150"], label=D(5), cap="DIZZY DISHES (1930)",
      txt="Dato número cinco: Betty Boop nació como la novia de Bimbo. Según el animador Myron Waldman, fue Essie, la esposa de Max Fleischer, quien sugirió darle una novia a Bimbo. Dave Fleischer le encargó el trabajo a Grim Natwick, que diseñó una perrita inspirada en la cantante Helen Kane. Y así nació Betty Boop, el 9 de agosto de 1930, en la caricatura Dizzy Dishes."),
 dict(src=["DD@162-192", "DD@194-224"], label=D(5), cap="BETTY ERA UNA PERRITA",
      txt="Sí, leíste bien: al principio Betty Boop era una perrita, una poodle francesa con orejas largas y nariz de perro. En Dizzy Dishes, Bimbo es un cocinero que debe servirle un pato asado a un gorila hambriento. Pero ve a Betty cantando en el escenario, se enamora a primera vista, se olvida del gorila y se pone a bailar con el pato."),
 dict(src=["DD@226-256", "DD@290-320"], label=D(5), cap="DE BLANCO A NEGRO",
      txt="Y en esa misma caricatura pasó algo con Bimbo: su pelaje cambió de blanco a negro. Desde Dizzy Dishes, el Bimbo más conocido es un perrito redondo y negro. Mientras tanto, Betty era solo un personaje secundario. La historia trataba del cocinero torpe y del gorila furioso, que lo persigue hasta el final. Nadie imaginaba que esa perrita se iba a robar el show."),

 dict(src=["DD@98-128", "MM@226-256"], label=D(5), cap="LA VOZ DE BETTY",
      txt="La primera voz de Betty Boop fue la de Margie Hines, que también hacía las voces de las gatitas que cantan al principio de Dizzy Dishes. Después la interpretaron varias actrices, y la más famosa fue Mae Questel, desde 1931. Y poco a poco, con el trabajo de varios animadores, la perrita se convirtió en la chica humana que todos conocemos, con su famoso boop oop a doop."),
 dict(src=["BB@34-64", "BB@146-176"], label=D(6), cap="BARNACLE BILL (1930)",
      txt="Dato número seis: Bimbo hizo de marinero antes que Popeye. En Barnacle Bill, estrenada en agosto de 1930, Bimbo interpreta a Barnacle Bill, un marinero que llega al puerto y corre a la casa de su novia, Nancy Lee, interpretada por Betty Boop. Toda la caricatura sigue la letra de una canción popular de la época, Barnacle Bill the Sailor."),
 dict(src=["BB@178-208", "BB@282-312"], label=D(6), cap="EL MARINERO ENAMORADO",
      txt="Bimbo toca a la puerta, canta, conquista a Nancy Lee, y al final la deja para volver al mar. Era el tipo de historia un poco atrevida que hacía Fleischer antes de que existieran las reglas de censura. Y fíjate que Betty todavía conserva rasgos de perrita: sus orejas largas y su nariz. Su transformación en humana todavía no estaba completa."),
 dict(src=["BB@402-432", "BB@434-464"], label=D(6), cap="EL PAPEL DE BLUTO",
      txt="Y aquí viene lo curioso. En 1935, casi cinco años después, el mismo estudio Fleischer hizo una caricatura de Popeye llamada Beware of Barnacle Bill, con la misma canción. ¿Y quién hizo el papel de Barnacle Bill esa vez? Bluto, el enemigo de Popeye. Así que el papel que había sido de Bimbo terminó en manos del villano más famoso del marinero."),

 dict(src=["GU@138-168", "GU@186-216"], label=D(7), cap="LA VOZ DE BILLY MURRAY",
      txt="Dato número siete: la primera voz de Bimbo era la de un cantante famoso. En 1930 y 1931, Bimbo fue interpretado por Billy Murray, uno de los cantantes más populares de las primeras décadas del siglo veinte en Estados Unidos. Después le dieron voz otros actores, como Claude Reese. Y en 1933, en algunas canciones, la voz que se escucha cantando es nada menos que la de Cab Calloway."),
 dict(src=["GU@218-248", "GU@266-296"], label=D(7), cap="GRAND UPROAR",
      txt="En Grand Uproar, de octubre de 1930, Bimbo aparece en una ópera llena de cantantes, músicos y un público enorme. La música era el corazón de las caricaturas de Fleischer. Muchas se basaban en canciones de moda, y algunas eran casi videos musicales de la época, con personajes que cantaban y bailaban al ritmo de la orquesta."),
 dict(src=["GU@322-352", "UM@178-208"], label=D(7), cap="UNA OPERA LOCA",
      txt="Y el sello Fleischer siempre estaba ahí: los objetos cantan, los instrumentos bailan y los personajes se deforman al ritmo de la música. Por eso muchos historiadores dicen que las caricaturas de Bimbo, aunque hoy estén olvidadas, son de las más creativas y surrealistas de su tiempo. Eran raras, pero muy originales."),

 dict(src=["UM@40-70", "UM@106-136"], label=D(8), cap="UP TO MARS (1930)",
      txt="Dato número ocho: Bimbo viajó a Marte. En Up to Mars, estrenada en noviembre de 1930, Bimbo se sube a un cohete y sale disparado al espacio. Pasa entre planetas y llega a un planeta lleno de criaturas extrañas, que se estiran, cambian de forma y marchan en fila. Una caricatura de ciencia ficción, en 1930, cuando los cohetes todavía eran cosa de fantasía."),
 dict(src=["UM@258-288", "UM@306-336"], label=D(8), cap="LOS MARCIANOS",
      txt="Los marcianos de Fleischer no se parecen a nada que hayas visto. Tienen cuerpos de cuerda, cabezas raras y se mueven como si fueran de hule. Y aquí se nota el estilo de los animadores que trabajaron en la caricatura, Rudy Zamora y Jimmie Culhane. Culhane, conocido después como Shamus Culhane, también trabajó para Disney y para Walter Lantz."),
 dict(src=["MM@138-168", "MM@194-224"], label=D(8), cap="MYSTERIOUS MOSE",
      txt="Y en diciembre de 1930 llegó Mysterious Mose. Betty se despierta en una noche de tormenta y empiezan a pasar cosas inexplicables en su casa. Entonces aparece el misterioso Mose, que es Bimbo, cantando una canción de moda de ese año. Y al final, Mose explota y descubrimos que era un autómata, lleno de engranes y resortes."),

 dict(src=["MM@290-320", "MM@322-356"], label=D(9), cap="BETTY LE ROBÓ EL SHOW",
      txt="Dato número nueve: Betty Boop le robó el protagonismo a Bimbo. Para finales de 1931, Betty dominaba la serie Talkartoons. Koko el payaso regresó como tercer personaje, y luego la serie se cambió por la de Betty Boop, donde Bimbo y Koko quedaron como personajes secundarios. El perro que debía competir con Mickey se convirtió en el acompañante de su propia novia."),
 dict(src=["KC@50-80", "KC@106-136"], label=D(9), cap="BETTY BOOP'S KER-CHOO",
      txt="En Betty Boop's Ker-Choo, de 1933, por ejemplo, el título dice Betty Boop, con la ayuda de Bimbo y Koko. Betty participa en una carrera de autos, con un resfriado terrible, y Bimbo y Koko también aparecen en la carrera. Esta caricatura no renovó sus derechos de autor, y por eso hoy también es de dominio público."),
 dict(src=["KC@170-200", "KC@258-288"], label=D(9), cap="EL REGRESO DE KOKO",
      txt="El regreso de Koko también tiene su historia. Koko el payaso había sido la gran estrella de los Fleischer en la época del cine mudo, pero quedó atrapado en un pleito legal por los derechos del personaje. Cuando por fin se resolvió, Koko volvió a las caricaturas, junto a Betty y Bimbo. Y así se formó el trío de esta época: Betty, Bimbo y Koko."),
 dict(src=["PR@42-72", "PR@74-100"], label=D(9), cap="EL PROFESOR BIMBO",
      txt="Y en Is My Palm Read, también de 1933, Bimbo es el profesor Bimbo, un adivino que lee la fortuna en una bola de cristal. El letrero de su puerta dice que revela el pasado, el presente y el futuro. Fue una de sus últimas apariciones en la época dorada. Esta caricatura fue animada por Dave Tendlar y William Henning."),

 dict(src=["KC@226-256", "KC@306-336"], label=D(10), cap="LA CENSURA LO BORRÓ",
      txt="Dato número diez: la censura borró a Bimbo. En 1934, el código Hays, las reglas de censura de Hollywood, empezó a aplicarse con fuerza. Y la idea de un perro que era novio de una chica humana se consideró demasiado atrevida. Así que Bimbo desapareció de las caricaturas de Fleischer. Además, personajes comunes como Mickey, Oswald o Bosko ya no atraían tanto al público."),
 dict(src=["KC@338-368", "PR@330-356"], label=D(10), cap="NUNCA ME GUSTÓ",
      txt="En su lugar llegó Pudgy, un cachorrito que era la mascota de Betty, no su novio. Y el animador Myron Waldman fue muy sincero: dijo que Bimbo era un perro grandote que hablaba y no combinaba bien con Betty Boop. Y agregó: nunca me gustó. Así terminó la carrera del perro que iba a ser el Mickey Mouse de Fleischer."),
 dict(src=["BB@314-344", "DD@258-288"], label=D(10), cap="56 AÑOS DESPUÉS",
      txt="Pero la historia tiene un final feliz. Unos cincuenta y seis años después, en 1989, Bimbo regresó como coprotagonista en el especial de televisión The Betty Boop Movie Mystery, con mucho de su personalidad original. Luego apareció en historietas, en 1990 y en 2016, y en un videojuego para celular. Y hoy sigue apareciendo en productos de Betty Boop."),

 dict(src=["HD@194-224", "SK@350-378"], label=T, cap="¿POR QUÉ ES LIBRE?",
      txt="Y una última curiosidad. ¿Por qué en este video podemos mostrar estas caricaturas? Porque en Estados Unidos las obras publicadas en 1930 entraron al dominio público el primero de enero de 2026, noventa y cinco años después. Así que Hot Dog, Fire Bugs, Dizzy Dishes, Barnacle Bill, Sky Scraping, Up to Mars y Mysterious Mose ahora son de todos, y cualquiera puede verlas, compartirlas y usarlas libremente."),
 dict(src=["FB@200-226", "GU@296-322"], label=T, cap="LOS DE 1931",
      txt="En cambio, las caricaturas de Bimbo de 1931, como Bimbo's Initiation, una de las más famosas, todavía no son libres. Pero cada primero de enero, un año más de obras entra al dominio público en Estados Unidos. Así que el primero de enero de 2027, en solo unos días, las caricaturas de 1931 también serán de todos. Y podremos ver más aventuras del olvidado Bimbo."),
 dict(src=["DD@330-355", "UM@338-365"], label=T, cap="¿LO CONOCÍAS?",
      txt="Diez datos de Bimbo: el perro que debutó sin nombre en 1930, que llevaba el nombre de una mascota de la familia Fleischer, que fue el primer novio de Betty Boop, que viajó a Marte, que la censura borró en 1934, y que volvió cincuenta y seis años después. ¿Conocías a Bimbo? Cuéntanos en los comentarios, y suscríbete para más datos de caricaturas clásicas."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
