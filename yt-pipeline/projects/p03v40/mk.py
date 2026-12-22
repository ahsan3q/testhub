import json
S = [
 dict(src=["SA@75-155", "SC@75-155"], label="LOS PITUFOS (1981)", cap="15 DATOS RAROS",
      txt="Los Pitufos existen gracias a que su creador olvidó una palabra en una cena. La serie de televisión nació por un muñeco que un ejecutivo le compró a su hija. Y Pitufina, la única chica de la aldea, fue creada por Gargamel para destruirlos. Hoy te traigo quince datos raros de Los Pitufos, la serie de Hanna-Barbera de 1981, y de su creador, Peyo."),
 dict(src=["SB@75-155", "SD@75-155"], label="LOS PITUFOS (1981)", cap="DEL 15 AL 1",
      txt="Todos los datos vienen de fuentes documentadas, y algunos te van a sorprender, sobre todo si creciste viendo a los duendes azules los sábados por la mañana. Vamos del quince al uno. Y quédate hasta el final, porque el dato número uno explica por qué el creador de Los Pitufos terminó peleado con el estudio que los hizo famosos en todo el mundo."),


 dict(src=["SF@600-680", "SG@75-155"], label="ANTES DE EMPEZAR: PEYO", cap="¿QUIÉN ERA PEYO?",
      txt="Antes de empezar, ¿quién era Peyo? Pierre Culliford nació en 1928 en Schaerbeek, en Bruselas, hijo de padre inglés y madre belga. Su seudónimo viene de un primo inglés que pronunciaba mal Pierrot, el diminutivo de Pierre, y le decía algo parecido a Peyo. Empezó en un pequeño estudio de animación belga, donde conoció a dibujantes que luego serían famosos, como André Franquin y Morris, el creador de Lucky Luke."),
 dict(src=["SG@150-230", "SB@150-230"], label="ANTES DE EMPEZAR: PEYO", cap="LO RECHAZARON",
      txt="Cuando ese estudio cerró después de la guerra, sus compañeros se fueron a trabajar a la editorial Dupuis. Pero a Peyo, que era unos años más joven, no lo aceptaron. Tuvo que ganarse la vida con dibujos publicitarios y con una tira cómica diaria sobre un gato llamado Poussy, en el periódico Le Soir. Fue Franquin quien en 1952 lo llevó a la revista Spirou. Y ahí empezó todo."),
 dict(src=["SA@150-230", "SE@75-155"], label="#15 LA PALABRA OLVIDADA", cap="¿ME PASAS EL... SCHTROUMPF?",
      txt="Número quince: el nombre nació de un olvido. El creador de Los Pitufos fue el dibujante belga Pierre Culliford, conocido como Peyo. Según él mismo contó, estaba comiendo con su amigo, el historietista André Franquin, en la costa belga. Quiso pedirle la sal, pero se le olvidó la palabra. Y en lugar de sal, le dijo en francés: pásame el schtroumpf."),
 dict(src=["SE@150-230", "SF@75-155"], label="#15 LA PALABRA OLVIDADA", cap="UN FIN DE SEMANA PITUFO",
      txt="Franquin le siguió el juego y le contestó algo como: aquí tienes el schtroumpf, y cuando termines de schtroumpfear, me lo schtroumpfeas de regreso. Los dos se pasaron el resto del fin de semana hablando así. De esa broma nacieron el nombre en francés, Les Schtroumpfs, y el famoso idioma de los Pitufos, donde cualquier palabra se puede cambiar por pitufo."),

 dict(src=["SF@150-230", "SG@75-155"], label="#14 ¿POR QUÉ PITUFOS?", cap="HECHO EN BARCELONA",
      txt="Número catorce: la palabra Pitufo se inventó en Barcelona. La creó Miguel Agustí, director de la revista española Strong, la primera que publicó la historieta en español. Según contó, caminaba por la ciudad buscando un nombre, y vio una escultura del buey de Patufet, un personaje del folclor catalán. De Patufet sacó una palabra que no existía: Pitufo. Y así se quedó en casi todo el mundo hispano."),
 dict(src=["SG@150-230", "SA@240-320"], label="#14 ¿POR QUÉ PITUFOS?", cap="55 NOMBRES",
      txt="Hay alrededor de cincuenta y cinco traducciones de la palabra schtroumpf. En inglés y en neerlandés son Smurfs. En italiano, Puffi. En alemán, Schlümpfe. Y en hebreo se eligió Dardasim, una palabra antigua para decir pantufla. La serie tuvo tanto éxito en Israel que hoy casi nadie usa esa palabra para hablar de pantuflas. Los Pitufos se la quedaron."),

 dict(src=["MF@60-140", "MF@150-230"], label="#13 ERAN PERSONAJES SECUNDARIOS", cap="JOHAN Y PIRLUIT",
      txt="Número trece: los Pitufos no nacieron como protagonistas. Peyo dibujaba otra historieta, Johan y Pirluit, sobre un joven paje valiente y su amigo bajito y presumido, en la Europa medieval. El 23 de octubre de 1958, en la historia La flauta de los seis pitufos, aparecieron por primera vez unos duendecillos azules. Eran personajes secundarios. Pero los lectores se enamoraron de ellos."),
 dict(src=["MF@240-320", "MG@60-140"], label="#13 ERAN PERSONAJES SECUNDARIOS", cap="35 MINUTOS DE ESPERA",
      txt="En 1959 ya tenían su propia serie, y muy pronto dejaron atrás a Johan y Pirluit en popularidad. Y un detalle curioso: en la película de 1975, Los Pitufos y la flauta mágica, dirigida por el propio Peyo y producida por el estudio belga Belvision, los Pitufos no aparecen sino hasta treinta y cinco minutos después de empezar. Respetaron la historia original al pie de la letra."),

 dict(src=["SB@150-230", "SC@150-230"], label="#12 LOS GOBLINS", cap="¿GOBLINS?",
      txt="Número doce: en inglés estuvieron a punto de llamarse de otra manera. Antes de ser los Smurfs, aparecieron brevemente como the goblins, los duendes, en un libro de 1973 llamado Dilly Duckling and the Goblins. Después se quedaron con Smurf, la traducción neerlandesa. Y en Bélgica, en 1965, ya se había estrenado en cines una película en blanco y negro de ochenta y siete minutos, armada con cinco cortos hechos para la televisión."),

 dict(src=["SG@240-320", "SG@330-410"], label="#11 GARGAMEL", cap="IBA A SALIR UNA SOLA VEZ",
      txt="Número once: Gargamel iba a ser un villano de una sola historia. Apareció por primera vez en 1959, en El ladrón de pitufos. Quería atrapar a un pitufo para hacer una poción capaz de convertir metales comunes en oro: la piedra filosofal. Los pitufos se unieron, lo derrotaron, y él juró venganza. Peyo pensaba retirarlo, pero lo siguió usando, y se convirtió en el archienemigo eterno."),
 dict(src=["SG@420-500", "SG@510-590"], label="#11 GARGAMEL", cap="EL GATO AZRAEL",
      txt="Su compañero, el gato Azrael, nunca habla, pero se comporta casi como una persona, y responde con la misma mala actitud cuando Gargamel lo maltrata. Y algunas de sus ideas eran tan absurdas que llegó a inventar un imán azul que solo atraía cosas azules. Torpe, sí. Pero tuvo un momento de genio que cambió la historia de los Pitufos para siempre."),

 dict(src=["SA@80-160", "SA@330-410"], label="#10 PITUFINA", cap="CREADA POR GARGAMEL",
      txt="Número diez: ese momento de genio fue Pitufina. En la historieta de 1966, Gargamel la creó con magia para espiar a los Pitufos y sembrar celos entre ellos. Al principio tenía el cabello negro. Pero cuando quiso convertirse en una pitufa de verdad, Papá Pitufo le lanzó un hechizo que cambió su cabello de negro a rubio, como señal de su transformación."),
 dict(src=["SA@510-590", "SA@600-680"], label="#10 PITUFINA", cap="EL BLOQUEO DE PEYO",
      txt="Y diseñarla casi vuelve loco a Peyo. Había prometido un dibujo adelantado de Pitufina para una revista femenina, pero no se le ocurría cómo dibujar la versión bonita. Su debut se retrasó varias veces. Hizo un primer boceto con cabello rubio, pestañas y tacones, inspirado de forma libre en la actriz francesa Mylène Demongeot. No le convencía. Fue Franquin quien lo convenció de quedarse con esa primera versión."),

 dict(src=["SA@690-770", "SA@780-860"], label="#9 LA CHICA QUE SE FUE", cap="ADIÓS, ALDEA",
      txt="Número nueve: en la historieta original, Pitufina no se quedaba. Al final de su primera historia, seguía causando problemas entre los Pitufos, y terminaba yéndose de la aldea para que todo volviera a la normalidad. Solo aparecía de vez en cuando. Fue la serie de televisión de los ochenta la que la convirtió en personaje fijo, incluso en historias donde en el cómic no estaba."),
 dict(src=["SD@150-230", "SD@240-320"], label="#9 LA CHICA QUE SE FUE", cap="LA TELE CAMBIÓ EL CÓMIC",
      txt="Y pasó algo curioso: después de la serie, las historietas también empezaron a usar a Pitufina como personaje permanente. Es decir, la caricatura estadounidense terminó cambiando el cómic belga. Durante años fue la única chica, hasta que llegaron Sassette, una de los pequeños Pitufos, y la Abuela Pitufa. En 2008, el hijo de Peyo anunció que habría más pitufas en las historias."),

 dict(src=["SC@240-320", "SC@330-410"], label="#8 EL GORRO", cap="EL GORRO DE LA LIBERTAD",
      txt="Número ocho: el gorro de los Pitufos tiene historia. No es un gorro cualquiera: es un gorro frigio, el mismo que en la época moderna se convirtió en símbolo de libertad. Además, según la descripción oficial, los Pitufos miden tres manzanas de alto, tienen piel azul, pantalones blancos con un agujero para su colita y viven en casas con forma de hongo."),
 dict(src=["SC@420-500", "SB@240-320"], label="#8 EL GORRO", cap="MÁS DE CIEN PITUFOS",
      txt="Y hay más de cien pitufos distintos. Sus nombres salen de su personalidad: Bromista hace bromas, Filósofo se cree el más inteligente, Fortachón es el fuerte, Gruñón siempre se queja. Es una de las ideas más simples y efectivas de la historieta: con solo oír el nombre, ya sabes cómo es el personaje. Y casi todos se ven igualitos, salvo por un detalle o un accesorio."),

 dict(src=["SB@330-410", "SB@420-500"], label="#7 UN MUÑECO", cap="UN REGALO PARA SU HIJA",
      txt="Número siete: la serie existe gracias a un muñeco. En 1976, el empresario estadounidense Stuart R. Ross vio a los Pitufos en un viaje a Bélgica y consiguió los derechos para Norteamérica. Junto con la empresa Wallace Berrie, lanzó figuras y muñecos que fueron un éxito enorme. Y un día, Fred Silverman, presidente de NBC, le compró un muñeco de pitufo a su hija Melissa en Aspen, Colorado."),
 dict(src=["SB@510-590", "SB@600-680"], label="#7 UN MUÑECO", cap="FRED SILVERMAN",
      txt="Silverman pensó que una serie de los Pitufos podía funcionar en la programación infantil del sábado por la mañana. Y tenía razón. La serie fue uno de los pocos grandes éxitos de su etapa al frente de NBC. Así que, de alguna manera, Melissa Silverman y su muñeco azul son responsables de que millones de niños en América crecieran con los Pitufos."),

 dict(src=["SE@240-320", "SE@330-410"], label="#6 PEYO VIGILABA", cap="SUPERVISOR DE HISTORIAS",
      txt="Número seis: Peyo no se desentendió. En la serie de Hanna-Barbera fue supervisor de historias, y quería que la adaptación fuera lo más fiel posible a su obra. En los ochenta dedicó mucho tiempo a la serie estadounidense, a pesar de sus problemas de salud. El contrato entre Peyo, NBC y Hanna-Barbera lo negoció el belga Freddy Monnickendam, que trabajaba con la editorial Dupuis."),
 dict(src=["SE@420-500", "SE@510-590"], label="#6 PEYO VIGILABA", cap="LOS SNORKS",
      txt="Y Monnickendam quiso repetir la fórmula. Después impulsó otra serie de criaturitas para Hanna-Barbera: los Snorks, que se estrenaron en 1984 y vivían bajo el mar. Duraron hasta 1989, pero, según Wikipedia, nunca alcanzaron el éxito de los Pitufos, y eso terminó con su sociedad con el dibujante Nic Broca, que había creado sus primeros diseños."),

 dict(src=["SC@510-590", "SC@600-680"], label="#5 UNA HORA COMPLETA", cap="12 DE SEPTIEMBRE DE 1981",
      txt="Número cinco: debutó en grande. La serie se estrenó en NBC el 12 de septiembre de 1981, y no en un espacio de media hora, sino de una hora completa. Fue producida por Hanna-Barbera junto con la empresa belga SEPP International. Y fue un éxito inmediato: en la temporada 1982 a 1983 ganó el Emmy diurno a la mejor serie de entretenimiento infantil."),


 dict(src=["SC@600-680", "SD@690-770"], label="#5 UNA HORA COMPLETA", cap="SIETE ESPECIALES",
      txt="El éxito fue tan grande que la serie generó siete especiales de televisión, casi uno por año. Desde 1986, una versión de media hora se vendió a otras estaciones con el título Smurfs' Adventures. Y los Pitufos salieron de la pantalla: fueron el número infantil del espectáculo sobre hielo Ice Capades, y desde 1984 tuvieron atracciones en parques de diversiones de Norteamérica, como una aldea pitufa completa en Canada's Wonderland."),
 dict(src=["SF@240-320", "SF@330-410"], label="#4 MÚSICA CLÁSICA", cap="BACH, BEETHOVEN, SCHUBERT",
      txt="Número cuatro: la música de fondo era clásica. La compuso Hoyt Curtin, el director musical de Hanna-Barbera, pero en esta serie usó muchísimas piezas de música clásica europea como temas de los personajes. Hay fragmentos de Bach, de Beethoven, como la sonata Claro de luna, de Mozart, de Prokofiev, de Albéniz y de Schubert."),
 dict(src=["SF@420-500", "SG@600-680"], label="#4 MÚSICA CLÁSICA", cap="EL TEMA DE GARGAMEL",
      txt="El más famoso es el de Gargamel. Cada vez que aparecía el brujo o los Pitufos estaban en peligro, sonaba el primer movimiento de la Sinfonía Inacabada de Franz Schubert. Así que, sin saberlo, toda una generación de niños aprendió música clásica gracias a un brujo que quería convertir pitufos en oro. Incluso hubo un episodio llamado Smurphony in C."),

 dict(src=["SD@330-410", "SD@420-500"], label="#3 LAS VOCES", cap="LA VOZ DE SCOOBY-DOO",
      txt="Número tres: las voces originales en inglés eran de leyenda. A Papá Pitufo y también al gato Azrael les daba voz Don Messick, el mismo actor que hacía la voz de Scooby-Doo. A Gargamel, Paul Winchell, durante ocho temporadas. Pitufina tenía la voz de Lucille Bliss, Fortachón la de Frank Welker, y Filósofo la de Danny Goldman."),
 dict(src=["SD@510-590", "SD@600-680"], label="#3 LAS VOCES", cap="EL ABUELO PITUFO",
      txt="Y en las temporadas posteriores, el Abuelo Pitufo tenía la voz del comediante Jonathan Winters. Al Bebé Pitufo le daba voz Julie McWhirter. Y en las listas de voces adicionales aparecen actores como René Auberjonois o Peter Cullen, la voz de Optimus Prime. Hanna-Barbera reunió a casi todos los actores de voz importantes de su época."),

 dict(src=["SE@600-680", "SE@690-770"], label="#2 RÉCORD", cap="256 EPISODIOS",
      txt="Número dos: un récord que duró hasta 1996. La serie duró de 1981 a 1989, con doscientos cincuenta y seis episodios y cuatrocientas diecisiete historias. Fue la serie animada de los sábados por la mañana más larga de Estados Unidos, hasta que las Tortugas Ninja la superaron en 1996. En una época en que casi todas las caricaturas desaparecían después de dos temporadas, eso era rarísimo."),

 dict(src=["SA@780-860", "SE@690-770"], label="#2 RÉCORD", cap="200 EPISODIOS",
      txt="Para que te des una idea: en 1989, la serie ya estaba en su novena temporada y había pasado los doscientos episodios. En esa época, la mayoría de las caricaturas desaparecían después de dos temporadas y unos veintidós episodios, y una serie típica para venta a estaciones locales llegaba a unos sesenta y cinco. Los Pitufos multiplicaron esa cifra por más de tres."),
 dict(src=["SB@690-770", "SC@690-770"], label="#2 RÉCORD", cap="VIAJES EN EL TIEMPO",
      txt="Y para la última temporada, NBC hizo un cambio extraño: sacó a algunos Pitufos de su bosque y de su aldea, y los puso a viajar por el tiempo, en un formato parecido a series como The Time Tunnel o Quantum Leap. El último episodio original se transmitió el 2 de diciembre de 1989. Después, NBC canceló sus caricaturas del sábado para pasar a programas con actores."),

 dict(src=["SG@690-770", "SA@75-155"], label="#1 EL ENOJO DE PEYO", cap="SIN PERMISO",
      txt="Y el número uno: Peyo terminó peleado con Hanna-Barbera. En 1990, varios personajes famosos de caricaturas aparecieron juntos en un especial contra las drogas, Cartoon All-Stars to the Rescue, y Papá Pitufo y Filósofo estaban ahí. Según Wikipedia, Hanna-Barbera decidió incluirlos sin el permiso de Peyo, y por eso él cortó los lazos entre los Pitufos y el estudio."),
 dict(src=["MG@150-230", "MG@240-320"], label="#1 EL ENOJO DE PEYO", cap="24 DE DICIEMBRE DE 1992",
      txt="Después intentó publicar sus propias historias con una editorial nueva, Cartoon Creation, que cerró por problemas de administración. En 1992 se unió a Le Lombard, pero murió unos meses después, de un ataque al corazón, el 24 de diciembre de 1992, en Bruselas, a los sesenta y cuatro años. Su estudio sigue existiendo, y sus hijos continúan su obra."),

 dict(src=["MG@330-410", "SD@75-155"], label="LOS PITUFOS (1981)", cap="4 MIL MILLONES",
      txt="Y el legado es enorme. Para 2008, la franquicia de los Pitufos había generado unos cuatro mil millones de dólares. La canción de los Pitufos del cantante neerlandés Pierre Kartner, conocido como Padre Abraham, llegó al número uno en dieciséis países. Y en 2008, Bélgica emitió una moneda de colección de cinco euros por los cincuenta años de los Pitufos."),
 dict(src=["SF@510-590", "SE@75-155"], label="LOS PITUFOS (1981)", cap="¿CUÁL NO SABÍAS?",
      txt="Así que ya lo sabes: todo empezó por una sal olvidada, un nombre inventado en Barcelona y un muñeco comprado en Aspen. ¿Cuál de estos quince datos no conocías? ¿Y quién era tu pitufo favorito? Cuéntamelo en los comentarios. Y si te gustó, suscríbete y activa la campanita para más datos raros de las caricaturas que marcaron nuestra infancia. Nos vemos en el próximo video. ¡Hasta pitufo pronto!"),
]
json.dump(S, open('/tmp/claude-0/s/699308201956/scratchpad/w/p03v40/script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
