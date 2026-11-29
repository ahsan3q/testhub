import json
L = "RAGGEDY ANN · 1915"
S = [
 dict(src=["RA@310-420", "ES@150-260"], label=L, cap="",
      txt="Fue una muñeca antes que un libro. Su nombre salió de dos poemas. Su origen está lleno de leyendas que su propio creador ayudó a inventar. Y veintiséis años después de nacer, llegó al cine con un guion escrito por el hijo de ese creador. Es Raggedy Ann, la muñeca de trapo con el pelo de estambre rojo."),
 dict(src=["RA@430-540", "ES@460-570"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre Raggedy Ann, la muñeca de trapo con la nariz en forma de triángulo, y sobre su hermano, Raggedy Andy. Dos muñecos que salieron de los cuentos para niños, llegaron a las jugueterías, y después a las caricaturas de Fleischer y de Famous Studios. Si alguna vez viste a una muñequita pelirroja de trapo en la tele, quédate hasta el final."),
 dict(src=["RA@40-150", "RA@150-260"], label="JOHNNY GRUELLE", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Su creador fue Johnny Gruelle, un dibujante estadounidense nacido en 1880 en Arcola, Illinois. De niño se mudó con su familia a Indianápolis. Su padre, Richard Gruelle, era pintor de paisajes y retratos, y aprendió solo. Johnny aprendió a dibujar con él, y empezó su carrera haciendo caricaturas para los periódicos de Indianápolis. Tenía dos hermanos menores: Justin, que también fue pintor, y Prudence, su única hermana. Recuerda ese nombre, porque va a ser importante."),

 dict(src="RA@15-40", label="DOS POEMAS", cap="#10",
      txt="Número diez. Su nombre salió de dos poemas."),
 dict(src=["RA@260-330", "ES@100-150"], label="DOS POEMAS", cap="JAMES WHITCOMB RILEY",
      txt="En Indianápolis, la familia Gruelle era amiga y vecina de un poeta muy famoso en su estado: James Whitcomb Riley. Y dos de sus poemas se volvieron el nombre de la muñeca. Uno se llamaba The Raggedy Man, el hombre andrajoso. El otro, Little Orphant Annie, la pequeña huérfana Annie. Gruelle juntó las dos ideas, y nació Raggedy Ann. A Riley lo conocían como un poeta hoosier, que es como les dicen a los habitantes de Indiana, el estado de Indianápolis."),
 dict(src=["ES@150-230", "RA@330-400"], label="DOS POEMAS", cap="UNA MARCA REGISTRADA",
      txt="Y Gruelle protegió ese nombre muy pronto. El diecisiete de junio de 1915 pidió registrarlo como marca, y la Oficina de Patentes de Estados Unidos se lo aprobó el veintitrés de noviembre de ese mismo año. Años después, en 1921, Gruelle le dedicó un libro entero a Riley, como homenaje al famoso poema de la pequeña huérfana."),

 dict(src="RA@400-430", label="PRIMERO FUE MUÑECA", cap="#9",
      txt="Número nueve. Raggedy Ann fue una muñeca antes de ser un libro."),
 dict(src=["RA@150-260", "RA@260-330"], label="PRIMERO FUE MUÑECA", cap="LA PATENTE DE 1915",
      txt="Mucha gente piensa que primero vino el cuento y después el juguete. Pero fue al revés. El veintiocho de mayo de 1915, Gruelle pidió una patente para el diseño de una muñeca de trapo, y se la aprobaron el siete de septiembre. Ese diseño es el prototipo de la Raggedy Ann que conocemos. El primer libro todavía tardaría tres años en salir. Para entonces, Gruelle vivía en Connecticut, cerca de Norwalk, y es posible que las mujeres de su familia cosieran a mano algunas de las primeras muñecas, para ayudar a promover los libros."),
 dict(src=["RA@430-500", "SI@40-110"], label="PRIMERO FUE MUÑECA", cap="RAGGEDY ANN STORIES",
      txt="Ese libro fue Raggedy Ann Stories, publicado en 1918 por la editorial P. F. Volland, con textos y dibujos del propio Gruelle. Y aquí está el truco: el libro se vendió junto con la muñeca. Esa combinación de cuento y juguete fue un éxito enorme. Y desde entonces, Gruelle publicó por lo menos una historia nueva de Raggedy Ann cada año, hasta su muerte."),

 dict(src="ES@230-260", label="LA LEYENDA DEL ÁTICO", cap="#8",
      txt="Número ocho. La historia más famosa de su origen es una leyenda."),
 dict(src=["ES@260-330", "ES@330-395"], label="LA LEYENDA DEL ÁTICO", cap="UNA MUÑECA SIN CARA",
      txt="Seguro la has escuchado. Dicen que Marcella, la hija de Gruelle, encontró en el ático de su abuela una muñeca de trapo sin cara. Que su papá le dibujó la cara, y que le pidió a la abuela que le cosiera un botón de zapato en el ojo que le faltaba. Pero la biógrafa de Gruelle, Patricia Hall, dice que esa historia es más mito que historia."),
 dict(src=["RA@540-575", "ES@470-540"], label="LA LEYENDA DEL ÁTICO", cap="LO QUE CONTÓ SU ESPOSA",
      txt="Hall encontró la historia contada con fechas desde 1900 hasta 1914, y en tres lugares distintos. Y lo más curioso es que el propio Gruelle, con su famoso sentido del humor, ayudó a crear varias de esas leyendas. Según su esposa, Myrtle, lo que pasó fue otra cosa: fue Johnny quien encontró, en el ático de sus padres en Indianápolis, una muñeca vieja que su mamá le había hecho a su hermana. Y dijo: esta muñeca daría para un buen cuento. Esa hermana era Prudence. Myrtle contó que Johnny guardó la idea en la cabeza durante años, hasta que nació su hija."),

 dict(src="SI@110-140", label="NO FUE UN HOMENAJE", cap="#7",
      txt="Número siete. Raggedy Ann no nació como un homenaje."),
 dict(src=["SI@140-210", "ES@20-100"], label="NO FUE UN HOMENAJE", cap="MARCELLA",
      txt="Marcella, la primera hija de Johnny y Myrtle, nació en 1902, y murió en noviembre de 1915, con apenas trece años, por una infección. Durante décadas se repitió que Gruelle creó la muñeca y los cuentos para recordarla. Es una historia muy conmovedora, pero las fechas no cuadran."),
 dict(src=["SI@210-280", "RA@1000-1050"], label="NO FUE UN HOMENAJE", cap="LAS FECHAS NO MIENTEN",
      txt="La solicitud de patente de la muñeca ya estaba en trámite en mayo de 1915, más o menos cuando Marcella se enfermó. Así que la muñeca ya existía. Lo que sí parece cierto, según contó Myrtle, es que Johnny se inspiraba en su hija. La veía jugar con sus muñecas, y escribía historias sobre las cosas que ella hacía."),

 dict(src="RA@325-355", label="LLEGA ANDY", cap="#6",
      txt="Número seis. Raggedy Andy llegó dos años después."),
 dict(src=["RA@355-430", "RA@600-680"], label="LLEGA ANDY", cap="RAGGEDY ANDY STORIES",
      txt="En 1920, Gruelle publicó Raggedy Andy Stories, y así presentó al hermano de Raggedy Ann. Andy era un muñeco de trapo, también pelirrojo, que en la caricatura de 1941 lleva un gorrito blanco. Ese mismo año, Gruelle patentó el diseño de un muñeco masculino, y poco después de su debut en el libro, Raggedy Andy ya se vendía como muñeco en las tiendas."),
 dict(src=["RA@680-760", "RA@760-840"], label="LLEGA ANDY", cap="EL CAMELLO DE LAS RODILLAS ARRUGADAS",
      txt="Y con los años llegaron más amigos. Uno de los más queridos fue el Camello de las Rodillas Arrugadas, un camello de juguete que también se convirtió en muñeco y en personaje de los libros. Aquí lo ves en la caricatura de 1941, donde se ofrece a llevar a los muñecos a un castillo. Pero en el camino se le doblan las rodillas, y tienen que rellenarlo de aserrín."),

 dict(src="ES@540-570", label="ANTES DE LA MUÑECA", cap="#5",
      txt="Número cinco. Antes de la muñeca, Gruelle ganó un concurso enorme."),
 dict(src=["RA@40-120", "SI@280-350"], label="ANTES DE LA MUÑECA", cap="MR. TWEE DEEDLE",
      txt="Entre 1910 y 1911, el periódico New York Herald organizó un concurso de historietas de página completa. Se presentaron mil quinientos participantes. Gruelle mandó dos trabajos, y ganó el primero y el segundo lugar. Su tira ganadora, Mr. Twee Deedle, se publicó cada semana en todo el país, hasta 1918. Y en 1914 recibió su primer gran encargo como ilustrador: una edición de los cuentos de los hermanos Grimm, con once láminas a todo color."),
 dict(src=["SI@350-420", "RA@120-180"], label="ANTES DE LA MUÑECA", cap="EL CUERVO DEL CLIMA",
      txt="Y hay más. En 1903, trabajando para el periódico Indianapolis Star, Gruelle dibujó un cuervo con sombrero de copa que empezó a salir en la primera plana, con comentarios del día. Ese cuervo se volvió el pájaro del pronóstico del clima del periódico. Y siguió apareciendo en la portada incluso después de la muerte de Gruelle. Además, en 1917 hizo una serie de caricaturas animadas, Quacky Doodles, para el estudio de John Bray."),

 dict(src="RA@500-530", label="MILLONES DE COPIAS", cap="#4",
      txt="Número cuatro. Las ventas crecieron como nadie esperaba."),
 dict(src=["RA@180-260", "ES@330-395"], label="MILLONES DE COPIAS", cap="DE 24 DOCENAS A 3200",
      txt="El primer pedido de muñecas que hizo la editorial Volland fue de apenas veinticuatro docenas, a la fábrica Non-Breakable Toy Company. Pero en los primeros ocho meses de producción, ese número subió a unas tres mil doscientas muñecas. Por eso Gruelle le dio a Volland los derechos exclusivos para fabricarlas y venderlas, mientras siguiera publicando sus libros."),
 dict(src=["SI@420-490", "RA@930-1000"], label="MILLONES DE COPIAS", cap="7 MILLONES DE LIBROS",
      txt="Y los libros también volaron. Para 1938, el primer libro de Raggedy Ann ya había vendido más de tres millones de copias. Y para el final de los años cuarenta, los libros de Raggedy Ann sumaban más de siete millones. Gruelle incluso escribió letras de canciones para niños, como el cancionero Raggedy Ann's Sunny Songs, de 1930. ¿Y sabes quién le puso la música? William Woodin, que había sido secretario del Tesoro de los Estados Unidos."),

 dict(src="RA@900-930", label="LA GUERRA DE LAS COPIAS", cap="#3",
      txt="Número tres. Gruelle tuvo que pelear en la corte por su muñeca."),
 dict(src=["RA@890-960", "SI@490-560"], label="LA GUERRA DE LAS COPIAS", cap="GRUELLE CONTRA GOLDMAN",
      txt="Con tanto éxito, llegaron las imitaciones. Una empresaria llamada Mollye Goldman, dueña de una compañía de ropa para muñecas, empezó a fabricar sus propias Raggedy Ann y Raggedy Andy, muy parecidas a las originales. Su abogado argumentó que la patente de Gruelle había vencido en 1929, y que Gruelle nunca había registrado el nombre de Raggedy Andy. Y la oficina de patentes hasta le dio a Goldman su propia marca."),
 dict(src=["RA@960-1050", "RA@600-660"], label="LA GUERRA DE LAS COPIAS", cap="LA VICTORIA FINAL",
      txt="Gruelle la llevó a juicio en 1935, y al principio perdió: en 1936 el caso fue desechado. Pero apeló, y el veintitrés de diciembre de 1937, la corte de apelaciones le dio la razón. La compañía de Goldman ya no podía fabricar muñecos llamados Raggedy Ann y Raggedy Andy. Fue una victoria justo a tiempo: Johnny Gruelle murió apenas unas semanas después, el nueve de enero de 1938. Después, su viuda, Myrtle, siguió peleando por los derechos de sus obras, y promovió a los muñecos a través de la Johnny Gruelle Company."),

 dict(src="RA@15-40", label="EL HIJO EN LOS CRÉDITOS", cap="#2",
      txt="Número dos. En la caricatura de 1941, la historia la firmó un Gruelle."),
 dict(src=["RA@15-40", "RA@40-120"], label="EL HIJO EN LOS CRÉDITOS", cap="FLEISCHER · 1941",
      txt="El once de abril de 1941, el estudio de Max y Dave Fleischer, el de Popeye y Betty Boop, estrenó Raggedy Ann and Raggedy Andy, una caricatura de diecisiete minutos, a todo color, distribuida por Paramount. Fue la primera caricatura de Paramount con Raggedy Ann. La dirigió Dave Fleischer. Y en los créditos, la historia es de William Turner y de Worth Gruelle, el hijo de Johnny, que ya había ayudado a su papá a ilustrar algunos de sus últimos libros."),
 dict(src=["RA@120-200", "RA@200-310"], label="EL HIJO EN LOS CRÉDITOS", cap="NOVIOS, NO HERMANOS",
      txt="Y aquí viene la sorpresa: en esta caricatura, Raggedy Ann y Raggedy Andy no son hermanos, como en los libros. Son novios. Empieza en una juguetería, donde una niña ve dos muñecos de trapo con las manos cosidas, y el juguetero le explica por qué no los puede separar. Entonces viajamos a Ragland, la tierra de los trapos, donde agujas, tijeras e hilos cobran vida y fabrican a los dos muñecos."),
 dict(src=["RA@1000-1050", "RA@940-1000"], label="EL HIJO EN LOS CRÉDITOS", cap="VOCES FAMOSAS",
      txt="Un pincel les pinta la cara y les da un corazón mágico de caramelo. Más adelante, el corazón de Ann se rompe, y ella termina en un hospital para muñecos. Y aunque no salen en los créditos, las voces eran famosas: Pinto Colvig, la voz de Goofy, hizo al camello y al juguetero, y Jack Mercer, la voz de Popeye, hizo al pincel. Al final reciben sus nombres, y les cosen las manos para que nunca se separen. Por eso el juguetero no los quería vender por separado."),

 dict(src="ES@40-70", label="DEL CINE A LA TELE", cap="#1",
      txt="Número uno. Las caricaturas de Raggedy Ann terminaron siendo de todos."),
 dict(src=["ES@70-150", "SI@10-80"], label="DEL CINE A LA TELE", cap="FAMOUS STUDIOS",
      txt="Después de los Fleischer, el estudio de Paramount pasó a llamarse Famous Studios, y Raggedy Ann volvió en su serie Noveltoons. Primero en Suddenly It's Spring, de 1944, y después en The Enchanted Square, de 1947, dirigida por Seymour Kneitel. En esta última, un policía le regala la muñeca a una niña que no puede ver, y Raggedy Ann le muestra un mundo lleno de colores."),
 dict(src=["SI@555-581", "ES@260-330"], label="DEL CINE A LA TELE", cap="U.M. & M. TV",
      txt="En 1956, Paramount vendió sus Noveltoons anteriores a octubre de 1950 a una distribuidora de televisión, U.M. and M. TV Corporation. Por eso esta copia vieja, ya despintada, termina con su logotipo. La mayoría de esos cortos cayeron en el dominio público, entre ellos The Enchanted Square y Suddenly It's Spring. Y así, Raggedy Ann pasó del cine a la tele, a los videos caseros, y hasta a Internet. Mientras tanto, la muñeca siguió en las jugueterías: a principios de los sesenta la fabricaba Knickerbocker, y hoy la marca de la muñeca de peluche pertenece a Hasbro."),

 dict(src=["RA@1000-1050", "ES@540-572"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre Raggedy Ann. Una muñeca patentada en 1915, con un nombre tomado de dos poemas, una leyenda que su creador ayudó a inventar, y una caricatura escrita por su hijo. ¿Cuál de estos datos no conocías? ¿Tuviste una Raggedy Ann? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes esperando a que contemos su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
