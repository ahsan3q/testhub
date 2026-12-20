import json
T = "LA PEQUEÑA AUDREY"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["SS@40-80", "SS@84-104"], label=T, cap="",
      txt="Es Nochebuena de 1947. Santa Claus vuela por todo el mundo repartiendo regalos: pasa por los molinos de Holanda, por los tejados de Asia y por los rascacielos de Nueva York. En un departamento de Manhattan, sobre una camita, duerme una niña pelirroja con tres coletas. Lo que Santa no sabe es que esa noche, al volver al Polo Norte, no va a volver solo."),
 dict(src=["SS@300-342", "TF@60-120"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Esa niña se llama Audrey Smith, aunque todos la conocen como la pequeña Audrey. Fue la estrella navideña de un estudio que hizo a Popeye y a Gasparín, y luego cayó en el olvido. Hoy, muchas de sus caricaturas son de dominio público. Estos son diez datos increíbles sobre la pequeña Audrey que probablemente no sabías."),

 dict(src=["TF@36-90", "GG@36-60"], label=D(1), cap="NACIÓ DE UN CONTRATO",
      txt="Dato número uno: la pequeña Audrey nació por un contrato que no se renovó. En los años cuarenta, el estudio Famous Studios, de Paramount, hacía caricaturas de la pequeña Lulú, el personaje de historietas creado por Marjorie Henderson Buell, conocida como Marge. Pero Paramount decidió no renovar la licencia de Lulú. Así que necesitaban una niña traviesa propia, que no tuvieran que pagarle a nadie."),
 dict(src=["TF@90-150", "SB@60-100"], label=D(1), cap="NO ES LULÚ",
      txt="Y aunque se parecen un poco, los animadores se esforzaron para que Audrey fuera distinta de Lulú. Le dieron otra combinación de colores y el estilo típico de Famous Studios a finales de los cuarenta. Lulú tenía el dibujo personal de su autora; Audrey, en cambio, se parecía a las demás estrellas del estudio. Fíjate en su peinado: tres coletas, dos abajo y una arriba, con moños."),

 dict(src=["GG@36-60", "TF@36-90"], label=D(1), cap="FAMOUS STUDIOS",
      txt="Para entender a Audrey hay que conocer a su casa, Famous Studios. Nació en 1942, cuando los hermanos Fleischer dejaron el estudio que habían fundado, y Paramount lo reorganizó. Entre sus fundadores estaban Sam Buchwald, Seymour Kneitel e Isadore Sparber. Su serie Noveltoons, de 1943 a 1967, fue la heredera de las Color Classics de Fleischer, y de ahí salieron Gasparín, Herman y Katnip, Baby Huey y la pequeña Audrey."),
 dict(src=["LD@36-56", "LD@76-100"], label=D(2), cap="UN GENIO DE DISNEY",
      txt="Dato número dos: la diseñó uno de los mejores animadores de la historia. Se llamaba Bill Tytla, y antes de llegar a Famous Studios había sido una estrella de Disney. Animó a Stromboli, el titiritero de Pinocho, y a Chernabog, el demonio gigante de Una noche en el Monte Pelado, en Fantasía. También trabajó en Blancanieves y en Dumbo. En 1998, Disney lo nombró Leyenda de Disney."),
 dict(src=["LD@103-150", "SB@100-160"], label=D(2), cap="SU HIJA TAMMY",
      txt="Según se cuenta, Tytla se inspiró en su propia hija, Tammy, para dibujar a Audrey. Y también la había usado de inspiración para la versión de Famous Studios de la pequeña Lulú, que él mismo trabajó y dirigió en varios cortos. Así que, en cierta forma, las dos niñas traviesas de Paramount tenían la misma modelo. Tytla además creó a Audrey junto al director Seymour Kneitel."),

 dict(src=["SS@40-80", "LD@76-100"], label=D(2), cap="SEYMOUR KNEITEL",
      txt="Su compañero, Seymour Kneitel, también tenía una larga historia. Nació en Nueva York en 1908 y empezó coloreando dibujos para los estudios Bray. En 1928 volvió al estudio de Max Fleischer, donde estuvo catorce años y llegó a jefe de animadores. Cuando Famous Studios tomó el relevo, Kneitel se convirtió en uno de sus directores principales, y fue él quien dirigió el debut de Audrey."),
 dict(src=["GG@110-170", "TF@180-240"], label=D(3), cap="EL NOMBRE ERA UN CHISTE",
      txt="Dato número tres: el nombre de Little Audrey ya existía mucho antes que el personaje. En Estados Unidos había toda una serie de chistes de la pequeña Audrey, algunos desde la época de la Primera Guerra Mundial. El folclorista B. A. Botkin los incluyó en su libro sobre cuentos populares estadounidenses."),
 dict(src=["GG@170-230", "LD@258-300"], label=D(3), cap="LA NIÑA DE MELBOURNE",
      txt="Los chistes seguían de moda en 1934: el escritor canadiense Pierre Berton recordó uno sobre las quintillizas Dionne, nacidas ese mismo año. Y la fama llegó hasta Australia: en Melbourne hay un famoso letrero luminoso de una niña saltando la cuerda, el Skipping Girl Sign, que la gente apodó Little Audrey, porque allí esos chistes eran muy populares."),

 dict(src=["SS@130-170", "SS@170-205"], label=D(4), cap="SANTA'S SURPRISE",
      txt="Dato número cuatro: su debut fue una caricatura de Navidad. Se llamó Santa's Surprise, la sorpresa de Santa, y se estrenó en diciembre de 1947, dentro de la serie Noveltoons. Mira los créditos del principio: dirección de Seymour Kneitel, animación de Myron Waldman y William Pattengill, historia de Larz Bourne y música de Winston Sharples. Larz Bourne, por cierto, años después crearía a Deputy Dawg."),
 dict(src=["SS@40-80", "SS@84-104"], label=D(4), cap="MOM, POP Y AUDREY",
      txt="Fíjate en el viaje de Santa al principio: pasa por un molino, por una pagoda y por los rascacielos de Nueva York, para mostrar que reparte regalos en todo el mundo. Y en la puerta del departamento de Manhattan hay un letrerito con tres nombres: Mom, Pop y Little Audrey, mamá, papá y la pequeña Audrey. Así, en pocos segundos, el público conocía a su nueva protagonista."),
 dict(src=["SS@84-104", "SS@130-160"], label=D(4), cap="EL SANTA SOLITARIO",
      txt="La historia es muy tierna. En esta versión, Santa vive solo en el Polo Norte, sin esposa y sin duendes que lo ayuden. Después de repartir los regalos de todo el mundo, vuelve agotado y se duerme. Lo que no sabe es que Audrey y un grupo de niños de distintos países se escondieron en su trineo para darle una sorpresa: limpiarle toda la casa mientras duerme."),
 dict(src=["SS@300-342", "SS@372-394"], label=D(4), cap="¡A LIMPIAR!",
      txt="Los niños barren, lavan los platos, limpian la pecera, usan la lavadora y hasta hacen florecer una flor en la nieve. Algunos de esos niños están dibujados con estereotipos de la época, y por eso no los mostramos. Al final, escapan en el trineo justo cuando Santa despierta y encuentra la casa reluciente, con una nota en el calendario: Santa, no te olvides de nosotros el año que viene."),
 dict(src=["SS@412-430", "SS@450-497"], label=D(4), cap="FECHA EN DISPUTA",
      txt="Un detalle curioso para los coleccionistas: ni siquiera las fuentes se ponen de acuerdo en la fecha exacta del estreno. Unas dicen el cinco de diciembre de 1947 y otras el siete. Lo que sí es seguro es que fue la primera aparición de la pequeña Audrey, y su primer corto dentro de la serie Noveltoons. Y se volvió a estrenar en los cines en 1954."),

 dict(src=["TF@240-300", "GG@230-290"], label=D(5), cap="LA VOZ DE BETTY BOOP",
      txt="Dato número cinco: su voz era la de una leyenda. A Audrey le dio voz Mae Questel, la misma actriz que hacía a Betty Boop desde 1931 y a Olivia, la novia de Popeye, desde 1933. Questel empezó en el vodevil haciendo imitaciones, y a los diecisiete años ganó un concurso de talentos en el Bronx imitando a la cantante Helen Kane. Max Fleischer la vio y la contrató."),
 dict(src=["TF@300-360", "GG@230-290"], label=D(5), cap="80 CORTOS DE BETTY",
      txt="Mae Questel fue la voz de Betty Boop en más de ochenta cortos, entre 1931 y 1938, más que ninguna otra actriz. En los años treinta también grabó la canción On the Good Ship Lollipop, que vendió más de dos millones de copias. Y sus padres, judíos ortodoxos, al principio no querían que se dedicara al espectáculo. Por suerte para la animación, no les hizo caso."),
 dict(src=["SB@160-220", "TF@300-360"], label=D(5), cap="LA TÍA BETHANY",
      txt="Y aquí va una conexión navideña que casi nadie conoce: el último papel de Mae Questel fue el de la tía Bethany en la comedia navideña National Lampoon's Christmas Vacation, de 1989, la de la familia Griswold. Sí, la viejita despistada de esa película era la misma voz de la pequeña Audrey, de Betty Boop y de Olivia."),

 dict(src=["GG@290-350", "SB@220-280"], label=D(6), cap="CAMEO CON POPEYE",
      txt="Dato número seis: antes de tener su propio corto, Audrey hizo un cameo en Popeye. En enero de 1948 apareció un momento en Olive Oyl for President, Olivia para presidenta, empujando un cochecito de bebé con un enorme cono de helado adentro, mientras se lo come. Hoy ese corto es propiedad de Warner Bros., a diferencia de la mayoría de las caricaturas de Audrey."),
 dict(src=["TF@360-405", "LD@375-420"], label=D(6), cap="SU PRIMER CORTO SOLO",
      txt="Su primera caricatura como protagonista absoluta llegó ese mismo año, 1948: Butterscotch and Soda. En ella, Audrey quiere comer dulces en vez de un almuerzo nutritivo, sueña con un país de golosinas, se empacha y termina sin querer ver un dulce nunca más. Esa no la mostramos aquí, porque incluye a una sirvienta dibujada con un estereotipo racista de la época."),

 dict(src=["LD@36-56", "LD@103-150"], label=D(7), cap="LOS SUEÑOS",
      txt="Dato número siete: casi todas sus aventuras eran sueños. Como muchas caricaturas de la época, las de Audrey usaban la fantasía infantil y los sueños como base de la historia. En The Lost Dream, el sueño perdido, de 1949 y dirigida por el propio Bill Tytla, Audrey sueña cómo se fabrican los sueños, y no puede resistir la tentación de abrir una puerta prohibida."),
 dict(src=["LD@76-100", "LD@103-150"], label=D(7), cap="EL EQUIPO DE TYTLA",
      txt="Mira los créditos de The Lost Dream: dirección de Bill Tytla, animación de George Germanetti y Harvey Patterson, historia de Steve Muffatti, Bill Turner y Larz Bourne, y música de Winston Sharples. Varios de ellos repitieron en Song of the Birds y en Tarts and Flowers. Y fíjate en el pequeño personaje que acompaña a Audrey en su sueño, por el país donde se fabrican los sueños."),
 dict(src=["LD@258-300", "LD@375-440"], label=D(7), cap="PELIGRO: NO PASAR",
      txt="Fíjate en el letrero: peligro, no pasar. Detrás de esa puerta están las pesadillas. En la caricatura se ven calles de nubes con nombres como Dream Street, la calle de los sueños, y escenas muy oscuras, casi de terror, para una película infantil. Por eso es una de las caricaturas más extrañas de la pequeña Audrey."),
 dict(src=["TF@36-120", "TF@120-170"], label=D(7), cap="TARTS AND FLOWERS",
      txt="En Tarts and Flowers, de mayo de 1950, Audrey intenta hornear en la cocina, ensucia todo de harina y, mientras espera que algo salga del horno, se queda dormida. Entonces un hombrecito de jengibre la lleva al país de los pasteles, donde asiste a una boda. Fíjate en los detalles: casas de pastel, una tienda de galletas de animales y hasta una policía hecha de cupcakes."),
 dict(src=["GG@36-60", "GG@110-170"], label=D(7), cap="MAMÁ GANSA",
      txt="Y en Goofy Goofy Gander, de agosto de 1950, Audrey se aburre en la escuela leyendo un libro de rimas de Mamá Ganso, la Mother Goose de los cuentos infantiles ingleses. Se queda dormida sobre el libro y termina volando entre las nubes con Mamá Ganso, montada en un ganso, visitando a personajes como Humpty Dumpty o la viejita que vivía en un zapato."),

 dict(src=["SB@60-100", "SB@100-160"], label=D(8), cap="LA ESCOPETA DE AIRE",
      txt="Dato número ocho: una de sus caricaturas trata un tema muy serio para niños. En Song of the Birds, la canción de los pájaros, de 1949, Audrey se divierte disparando con una escopeta de aire comprimido. Hasta que derriba a un pajarito bebé. Al verlo, se llena de remordimiento. En casa, por la noche, no puede dejar de pensar en lo que hizo."),
 dict(src=["SB@160-220", "SB@300-360"], label=D(8), cap="EL PERDÓN",
      txt="Después descubre que el pajarito sobrevivió, y destruye su escopeta. Pero los demás pájaros no le creen que haya cambiado de verdad, y solo cuando el propio pajarito lo demuestra, la aceptan. Y un dato extra: esta caricatura es una nueva versión de The Song of the Birds, un corto de mediados de los años treinta de la serie Color Classics de Max Fleischer."),
 dict(src=["SB@360-400", "SB@220-280"], label=D(8), cap="BILL TYTLA OTRA VEZ",
      txt="Este corto también lo dirigió Bill Tytla. De hecho, de las caricaturas de Audrey anteriores a octubre de 1950, Tytla dirigió cuatro: The Lost Dream, Song of the Birds, Tarts and Flowers y Goofy Goofy Gander. Fíjate en el final: grandes primeros planos de la cara de Audrey, con el pajarito en la mano."),

 dict(src=["TF@180-240", "GG@290-350"], label=D(9), cap="SU PROPIA CANCIÓN",
      txt="Dato número nueve: Audrey fue la única del grupo con canción propia cantada. En la serie Noveltoons, algunos personajes tenían su propio tema, pero solo instrumental. Audrey tenía una canción con letra: Little Audrey Says, la pequeña Audrey dice, compuesta por Winston Sharples y Buddy Kaye. Gasparín y Herman y Katnip también tuvieron canción cantada, pero solo después de salir de la serie."),
 dict(src=["TF@300-360", "LD@258-300"], label=D(9), cap="700 CARICATURAS",
      txt="Winston Sharples, por cierto, fue uno de los compositores más prolíficos de la animación: en treinta y cinco años de carrera puso música a más de setecientas caricaturas de Paramount y Famous Studios. En total, la pequeña Audrey protagonizó dieciséis caricaturas para el cine, entre 1947 y 1958, y varias se volvieron a empaquetar para la televisión desde finales de los cincuenta."),

 dict(src=["SS@450-497", "TF@360-405"], label=D(10), cap="DOMINIO PÚBLICO",
      txt="Dato número diez: por qué hoy puedes ver muchas de sus caricaturas gratis. A mediados de los años cincuenta, Paramount vendió los cortos de Famous Studios anteriores a octubre de 1950 a la distribuidora de televisión U.M. and M. En 1957, esa empresa fue comprada por National Telefilm Associates. Y la nueva dueña no renovó los derechos de autor de esas caricaturas de Audrey, que pasaron al dominio público."),
 dict(src=["GG@350-395", "SB@300-360"], label=D(10), cap="DE HARVEY A DREAMWORKS",
      txt="Las caricaturas posteriores a octubre de 1950 siguieron otro camino: Harvey Comics, la editorial de Gasparín y Richie Rich, compró a Audrey y a los demás personajes de Famous a finales de los cincuenta. Hoy esas caricaturas pertenecen a DreamWorks Classics, de NBCUniversal. Por eso algunas caricaturas de Audrey son libres y otras no."),
 dict(src=["TF@240-300", "SS@412-430"], label=D(10), cap="EL VESTIDO ROJO",
      txt="En las historietas, Audrey vivió mucho más. Primero con la editorial St. John, de 1948 a 1952, y luego con Harvey, donde le cambiaron el vestido azul de las caricaturas por uno rojo y le dieron un archienemigo, el bromista Melvin Wisenheimer. Iba a tener un cameo en ¿Quién engañó a Roger Rabbit?, pero no consiguieron los derechos a tiempo."),

 dict(src=["GG@350-395", "TF@180-240"], label=D(10), cap="PLAYFUL LITTLE AUDREY",
      txt="En 1951 hasta tuvo una tira cómica de corta duración, dibujada por Steve Muffatti, uno de los animadores de Famous, y distribuida por King Features. Con Harvey, el personaje se registró como Playful Little Audrey en 1961, y hacia 1960 era el personaje femenino más conocido de la editorial. Sus historietas siguieron hasta 1976, cuando una crisis de distribución cerró casi todas las revistas infantiles de Harvey."),
 dict(src=["SB@360-400", "LD@375-420"], label=D(10), cap="SU DESCENDIENTE",
      txt="Y Audrey nunca desapareció del todo. Tuvo apariciones en The Richie Rich Show, en 1996, y en la película Baby Huey's Great Easter Adventure, de 1998. Y en la serie animada Harvey Girls Forever, de DreamWorks, aparece una Audrey moderna, descendiente de la pequeña Audrey, con el pelo castaño, ropa actual y el mismo carácter travieso, con la voz de Stephanie Lemelin."),
 dict(src=["SS@450-497", "SB@360-400"], label=T, cap="¿LA CONOCÍAS?",
      txt="Diez datos de la pequeña Audrey: la niña que nació de un contrato perdido, diseñada por un genio de Disney, con la voz de Betty Boop, que debutó colándose en la casa de Santa Claus. ¿Conocías a la pequeña Audrey? ¿Viste alguna vez Santa's Surprise en Navidad? Cuéntanoslo en los comentarios, y suscríbete para más datos de caricaturas clásicas. ¡Feliz Navidad!"),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
