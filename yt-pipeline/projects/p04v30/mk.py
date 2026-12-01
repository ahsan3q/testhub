import json
L = "LOS OTROS TOM Y JERRY · 1931"
S = [
 dict(src=["TT@40-120", "PM@40-120"], label=L, cap="",
      txt="Se llamaban Tom y Jerry, pero no eran un gato y un ratón. Eran dos tipos, uno alto y flaco y otro bajito y gordito, que cantaban, bailaban, manejaban taxis, cocinaban en un vagón comedor y hasta se volvieron dibujantes de caricaturas. Salieron en los cines nueve años antes que el famoso gato y el famoso ratón. Y casi nadie recuerda que existieron."),
 dict(src=["PP@30-110", "HL@40-120"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre los otros Tom y Jerry, los del estudio Van Beuren. Vas a conocer de dónde salió su nombre, más de cien años antes de la caricatura; al futuro creador del Tom y Jerry de MGM, que trabajó en esta serie; el día en que les cambiaron el nombre; la voz de Betty Boop que se escondía en sus cortos; y por qué hoy cualquiera puede verlos gratis."),
 dict(src=["WN@20-110", "TR@40-120"], label="VAN BEUREN", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. La serie la produjo Amedee J. Van Beuren en Nueva York, y la distribuyó RKO Radio Pictures. Se hicieron veintiséis cortos entre 1931 y 1933. El primero fue Wot a Night, estrenado el primero de agosto de 1931, y el último, The Phantom Rocket, en septiembre de 1933. Los dirigieron sobre todo John Foster, junto con George Stallings o George Rufle."),

 dict(src=["TT@120-200", "PR@40-120"], label="NO ERAN UN GATO Y UN RATÓN", cap="#10",
      txt="Número diez. No eran un gato y un ratón. Eran humanos: Tom, el alto y flaco, y Jerry, su compañero bajito y gordito. Los historiadores de la animación los comparan con Mutt y Jeff, la famosa pareja de las tiras cómicas, que también era un alto y un bajito. En cada corto aparecían en una situación nueva o con un oficio distinto."),
 dict(src=["PP@110-190", "HL@120-200"], label="NO ERAN UN GATO Y UN RATÓN", cap="WAFFLES Y DON",
      txt="Y lo curioso es que casi fueron animales. Según la historia de la serie, Van Beuren los imaginó al principio como un gato y un perro, que se iban a llamar Waffles y Don. Después los rediseñó como personas. Su estilo era el llamado rubber hose, manguera de goma: brazos y piernas como tubos elásticos, sin codos ni rodillas, muy de moda en los estudios de Nueva York de la época."),
 dict(src=["TR@120-200", "PM@120-200"], label="NO ERAN UN GATO Y UN RATÓN", cap="MÚSICA Y LOCURA",
      txt="Los cortos se recuerdan por su uso del sonido sincronizado, con la música pegada a cada movimiento, y por su humor raro, casi surrealista. Las revistas de la época solían tratarlos bien. De Puzzled Pals, de 1933, la revista Film Daily escribió: algunos chistes novedosos, y una caricatura animada que agradará. Pero nunca lograron competir con Mickey Mouse ni con Betty Boop."),
 dict(src=["RK@40-120", "PT@260-340"], label="VAN BEUREN", cap="EN BUSCA DE UNA ESTRELLA",
      txt="Van Beuren sabía que las caricaturas de éxito tenían estrellas animadas, como Mickey o Betty Boop, y le insistía a su equipo para que inventara personajes nuevos. Además de Tom y Jerry, de ahí salió Cubby, un osito travieso que tuvo su propia serie. Pero ninguno de sus personajes llegó a ser tan famoso como los de Disney o los de los hermanos Fleischer."),

 dict(src=["WN@110-200", "PT@40-120"], label="UN NOMBRE DE 1821", cap="#9",
      txt="Número nueve. El nombre Tom y Jerry ya tenía más de cien años. En 1821, el escritor inglés Pierce Egan publicó un libro llamado Life in London, la vida en Londres, cuyos protagonistas eran dos jóvenes juerguistas llamados Tom y Jerry."),
 dict(src=["PP@190-260", "TT@200-280"], label="UN NOMBRE DE 1821", cap="UNA BEBIDA NAVIDEÑA",
      txt="El libro fue un éxito, tuvo una adaptación al teatro muy exitosa y hasta inspiró una bebida: un cóctel navideño llamado, precisamente, Tom and Jerry. A mediados del siglo diecinueve, la frase Tom y Jerry ya era parte del vocabulario popular. Y unos escritores de la editorial Sea Lion Press sostienen que Van Beuren seguramente tomó el nombre de la bebida, y no del libro."),

 dict(src=["PM@200-280", "PR@120-200"], label="EL JOVEN BARBERA", cap="#8",
      txt="Número ocho. En esta serie trabajó el hombre que, años después, crearía al otro Tom y Jerry. Se llamaba Joseph Barbera. Nació en Nueva York, hijo de inmigrantes italianos, tomó clases de arte y empezó en el departamento de tinta y pintura del estudio Fleischer, el de Betty Boop."),
 dict(src=["RK@40-120", "TR@200-280"], label="EL JOVEN BARBERA", cap="ANIMADOR Y GUIONISTA",
      txt="En 1932 entró al estudio Van Beuren como animador y artista de guion gráfico. Ahí trabajó en las Fábulas de Esopo, en la serie a color Rainbow Parade y en estos Tom y Jerry. Cuando Van Beuren cerró, en 1936, se fue al estudio Terrytoons, y en 1937 se mudó a California, a trabajar en MGM."),
 dict(src=["HL@200-280", "PT@120-200"], label="EL JOVEN BARBERA", cap="HANNA Y BARBERA",
      txt="En MGM conoció a William Hanna, y juntos crearon un gato y un ratón que, por coincidencia o no, también se llamaron Tom y Jerry. El primero de esos cortos es de 1940. Así que el creador del Tom y Jerry más famoso del mundo había trabajado, ocho años antes, en el Tom y Jerry que casi nadie recuerda."),

 dict(src=["PR@200-280", "TT@280-360"], label="DICK Y LARRY", cap="#7",
      txt="Número siete. Les cambiaron el nombre. A mediados de los años cuarenta, la compañía Official Films compró muchas películas de la biblioteca de Van Beuren, para venderlas como películas caseras y, más adelante, para la televisión. Y para no confundirlos con los exitosos gato y ratón de MGM, a nuestros Tom y Jerry les pusieron otros nombres: Dick y Larry."),
 dict(src=["HL@280-360", "PP@260-340"], label="DICK Y LARRY", cap="FIRE! FIRE!",
      txt="No fue el único cambio. Algunos cortos también cambiaron de título. Hook and Ladder Hokum, de 1933, en el que Tom y Jerry son bomberos que juegan damas mientras esperan una emergencia, se volvió a estrenar como Fire! Fire!, fuego, fuego, y en la televisión se llamó A Fireman's Life, la vida de un bombero. Por eso, durante años, mucha gente vio estas caricaturas sin saber cómo se llamaban en realidad."),

 dict(src=["RK@120-200", "WN@200-290"], label="PELEA POR EL SONIDO", cap="#6",
      txt="Número seis. El estudio nació de una pelea por el sonido. Amedee Van Beuren, que de niño se llamaba Amedee Vignot, venía del negocio de la publicidad en carteles. En 1928 se asoció con el estudio de Paul Terry, el de las Fábulas de Esopo animadas."),
 dict(src=["PR@280-360", "TR@280-360"], label="PELEA POR EL SONIDO", cap="DINNER TIME",
      txt="Van Beuren quería hacer caricaturas con sonido, que era la gran novedad. Terry, acostumbrado al cine mudo, no estaba muy convencido. Aun así, Van Beuren estrenó la primera caricatura sonora de Terry, Dinner Time, en 1928, un mes antes que Steamboat Willie, el famoso corto sonoro de Mickey Mouse. Al final, Van Beuren y Terry se separaron. Terry fundó su propio estudio, Terrytoons, y Van Beuren se quedó con el suyo."),
 dict(src=["RK@200-270", "HL@360-395"], label="PELEA POR EL SONIDO", cap="FRANK BUCK",
      txt="Van Beuren no solo hacía caricaturas. También producía cortos de acción real, y su mayor éxito fue con el cazador y explorador Frank Buck. En 1932, Buck filmó para él una serie de cortos de animales salvajes, pero a los ejecutivos de RKO les gustaron tanto que los juntaron en un largometraje: Bring 'Em Back Alive, tráelos vivos, que fue un éxito enorme. Por cierto, la música de esa película también la hizo Gene Rodemich."),

 dict(src=["PP@40-120", "PP@120-200"], label="LA MÚSICA DE RODEMICH", cap="#5",
      txt="Número cinco. La música era la verdadera estrella. En los créditos de casi todos los cortos aparece el mismo nombre: Gene Rodemich. Era un pianista y director de orquesta de San Luis, Misuri, y fue director musical del estudio Van Beuren de 1929 a 1934. En Pots and Pans, de 1932, Tom y Jerry atienden un vagón comedor, y hasta la comida baila al ritmo de la música. Luego llegan cuatro clientes, se unen al baile, y tanta energía termina mandando todo hacia las vías del tren, justo cuando viene una locomotora de frente."),
 dict(src=["PP@200-280", "PP@280-340"], label="LA MÚSICA DE RODEMICH", cap="LOS CORTOS DE CHAPLIN",
      txt="Rodemich también le puso música nueva a las comedias de Charlie Chaplin. En 1932, a Van Beuren le faltaban cortos para entregar, así que compró las doce comedias que Chaplin había hecho en 1916 y 1917 para la compañía Mutual. Pagó diez mil dólares por cada una, y su equipo de animación les agregó música y efectos de sonido. RKO las estrenó de 1932 a 1934."),
 dict(src=["TT@40-120", "TT@300-380"], label="LA MÚSICA DE RODEMICH", cap="UN FINAL TRISTE",
      txt="La historia de Rodemich terminó de forma triste. A principios de 1934 se enfermó mientras grababa con su orquesta, insistió en seguir trabajando, y murió de neumonía pocos días después, a los cuarenta y tres años. En el estudio lo reemplazó su asistente, Winston Sharples Rodemich tenía apenas cuarenta y tres años, y había hecho la música de cientos de cortos."),

 dict(src=["TR@40-120", "TR@120-200"], label="LA VOZ DE BETTY BOOP", cap="#4",
      txt="Número cuatro. En estos cortos se escondía la voz de Betty Boop. Casi no quedan registros de quiénes hacían las voces. Pero en diciembre de 1932, la revista Film Daily anunció que la cantante Margie Hines, la voz original de Betty Boop, había firmado un contrato exclusivo con Van Beuren. Antes de eso, según Hal Erickson, cuando los personajes hablaban, probablemente les daba voz gente del estudio vecino, el de los Fleischer."),
 dict(src=["TR@200-280", "TR@280-360"], label="LA VOZ DE BETTY BOOP", cap="TIGHT ROPE TRICKS",
      txt="Según el historiador Hal Erickson, su forma de cantar se nota en cortos como Magic Mummy y Tight Rope Tricks, ambos de 1933. Y en Tight Rope Tricks, que pasa en un circo, aparece un personaje femenino muy parecido a Betty Boop. Hines se quedó en Van Beuren hasta 1934, y después volvió con los Fleischer, donde se convirtió en la voz de Olivia, la novia de Popeye."),

 dict(src=["PM@40-120", "PM@120-200"], label="ROMPIERON LA CUARTA PARED", cap="#3",
      txt="Número tres. Tom y Jerry se volvieron dibujantes. En Pencil Mania, de 1932, los dos personajes se convierten en animadores: dibujan escenas sobre un fondo en blanco y luego se meten en ellas. Es lo que en el cine se llama romper la cuarta pared: los personajes saben que están en una caricatura. Los créditos empiezan con la canción I'm Looking Over a Four Leaf Clover, y el corto dura seis minutos y cincuenta y cuatro segundos."),
 dict(src=["PM@200-290", "PM@290-380"], label="ROMPIERON LA CUARTA PARED", cap="GEORGE STALLINGS",
      txt="Lo dirigieron John Foster y George Stallings. Stallings tiene una historia curiosa: en los años veinte inventó el disco de animación, la pieza giratoria en el centro de la mesa de dibujo, que para 1930 se usaba sobre todo para entintar los dibujos. Después de Van Beuren se fue a Disney, donde trabajó en las historias de Fantasía, Dumbo y Bambi."),
 dict(src=["WN@20-110", "WN@110-200"], label="ROMPIERON LA CUARTA PARED", cap="WOT A NIGHT",
      txt="Y su primera aventura también fue muy rara. En Wot a Night, de 1931, Tom y Jerry son taxistas que, en un día de tormenta, llevan a dos pasajeros idénticos hasta un castillo. Adentro, todo está embrujado: una nube toca las almenas como si fueran un piano, y aparecen fantasmas y esqueletos. Al final, los dos pasajeros señalan a Jerry, que se levanta la camisa y descubre que él también es un esqueleto. Y Tom también. El corto tiene una escena con caricaturas racistas típicas de esa época, que no mostramos."),

 dict(src=["HL@40-120", "PR@40-120"], label="RKO PERDIÓ LA PACIENCIA", cap="#2",
      txt="Número dos. La serie se acabó porque a RKO no le gustaba lo raros que eran. A mediados de 1933, la distribuidora estaba cansada de unos cortos que le parecían demasiado surrealistas y poco comerciales. Según el animador Mannie Davis, RKO puso como administrador del estudio a Hiram S. Brown Junior, apodado Bunny, hijo de un ejecutivo de la compañía."),
 dict(src=["PR@120-200", "PR@200-280"], label="RKO PERDIÓ LA PACIENCIA", cap="EL REY Y LOS DESPIDOS",
      txt="Brown chocó con John Foster, y el nombre de Foster desapareció de los créditos. El primero de septiembre de 1933, Film Daily anunció que la serie se había terminado, y que en su lugar llegaría The Little King, el pequeño rey de las tiras cómicas de Otto Soglow. Según ese anuncio, el último corto producido había sido Dough Nuts. Y el veintiuno de septiembre, Brown despidió a diez animadores y asistentes de un equipo de noventa y seis."),
 dict(src=["PR@280-360", "HL@200-280"], label="RKO PERDIÓ LA PACIENCIA", cap="EL FIN DE VAN BEUREN",
      txt="El estudio intentó recuperarse con una serie a color, Rainbow Parade, con un director traído de Disney, Burt Gillett. Las caricaturas a color fueron bien recibidas, pero cuando RKO firmó un contrato con el propio Walt Disney, ya no necesitó a Van Beuren. Además, su equipo había hecho una huelga en 1935, porque Van Beuren no quería reconocer al sindicato. El estudio cerró en 1936. Amedee Van Beuren murió en noviembre de 1938. Y John Foster, el director de Tom y Jerry, más tarde creó a Gandy Goose para Terrytoons."),
 dict(src=["PR@40-120", "RK@340-410"], label="RKO PERDIÓ LA PACIENCIA", cap="EL ÚLTIMO COHETE",
      txt="El último corto de la serie fue The Phantom Rocket, el cohete fantasma, estrenado el primero de septiembre de 1933. Es uno de los dos cortos de la serie en los que Tom y Jerry no aparecen animados en el título. Aun así, los dos personajes siguieron haciendo pequeñas apariciones hasta diciembre de ese año, en un corto llamado Galloping Fanny. Y luego desaparecieron para siempre de los cines."),

 dict(src=["PT@40-120", "PT@120-200"], label="SON DE TODOS", cap="#1",
      txt="Y el número uno. Hoy son de todos. Según la ley de Estados Unidos de esa época, una película tenía veintiocho años de derechos, y luego había que renovarlos. Si nadie los renovaba, la obra pasaba al dominio público. Y según los catálogos de la Oficina de Derechos de Autor de 1958 a 1961, ninguno de los cortos de Tom y Jerry de Van Beuren fue renovado."),
 dict(src=["PT@280-360", "PT@360-420"], label="SON DE TODOS", cap="NADIE LOS RENOVÓ",
      txt="Lo más curioso es que otras películas de Van Beuren, de acción real, sí se renovaron en esos mismos años. Pero de las caricaturas nadie se acordó. Por eso, los veintiséis cortos de Tom y Jerry son hoy de dominio público en Estados Unidos, y se pueden ver gratis en el Internet Archive, que es de donde vienen las imágenes de este video. En los años cuarenta y cincuenta, la biblioteca de Van Beuren pasó por las manos de varios distribuidores de televisión y de películas caseras, como Unity Pictures, Library Films y Official Films, y así los cortos siguieron circulando durante décadas."),
 dict(src=["PT@200-215", "HL@280-360"], label="SON DE TODOS", cap="UNA SEGUNDA VIDA",
      txt="Y gracias a eso tuvieron una segunda vida. La compañía Mill Creek metió doce de los veintiséis en colecciones baratas de caricaturas clásicas. Y en 2010, Thunderbean Animation sacó la serie en DVD, con una edición mejorada en Blu-ray en enero de 2024, hecha con las mejores copias que sobreviven. Piano Tooners, de 1932, viene del negativo original de cámara."),

 dict(src=["TT@300-380", "PM@300-390"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre los otros Tom y Jerry. Dos humanos que casi fueron un gato y un perro, con el nombre de un cóctel de Navidad, la música de Gene Rodemich, la voz de Betty Boop escondida en sus cortos, y un joven Joseph Barbera en el equipo. ¿Los conocías? ¿Cuál de estos datos te sorprendió más? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes olvidados esperando su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
