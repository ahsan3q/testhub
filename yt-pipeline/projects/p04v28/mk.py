import json
L = "GABBY · 1939"
S = [
 dict(src=["GT@60-140", "AW@40-130"], label=L, cap="",
      txt="Era chiquito, gritón, mandón, y se metía en todo. Fue el primero en descubrir a un gigante dormido en la playa, y por eso se ganó su propia serie de caricaturas en Technicolor. Pero el público no lo quiso, los dueños de los cines se quejaron, y hoy casi nadie recuerda su nombre. Se llamaba Gabby, el pregonero de Liliput."),
 dict(src=["KD@20-100", "SC@40-130"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre Gabby, el personaje que nació en Los viajes de Gulliver, la película animada de los hermanos Fleischer de 1939. Vas a conocer al actor que le daba voz, que también era la voz de Goofy, la carrera contra el reloj para competir con Blancanieves, y por qué una caricatura que parecía un éxito terminó ayudando a hundir a uno de los estudios más importantes de su época."),
 dict(src=["GT@300-380", "TZ@40-120"], label="LOS FLEISCHER", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Max y Dave Fleischer eran dos hermanos de Nueva York que fundaron su estudio en 1929. En los años treinta eran la gran competencia de Walt Disney. Sus caricaturas eran distintas: más urbanas, más raras, más atrevidas. De ese estudio salieron Betty Boop, Popeye el Marino y, más tarde, Superman. Y en 1939, también salió Gabby."),

 dict(src="GT@20-60", label="EL PREGONERO", cap="#10",
      txt="Número diez. Gabby fue el primero en ver al gigante."),
 dict(src=["GT@60-160", "GT@160-260"], label="EL PREGONERO", cap="TODO ESTÁ BIEN",
      txt="La película adapta, muy libremente, la primera parte de la novela de Jonathan Swift, publicada en 1726. En la película, el cinco de noviembre de 1699, el barco de Lemuel Gulliver naufraga en una tormenta, y el mar lo deja en la playa de Liliput, un país donde la gente mide unos cuantos centímetros. Esa noche, Gabby hace su ronda de pregonero, cantando una canción que dice: todo está bien. Y de pronto se tropieza con un hombre enorme, desmayado en la arena."),
 dict(src=["GT@260-360", "GT@360-460"], label="EL PREGONERO", cap="UN GIGANTE EN LA PLAYA",
      txt="Gabby corre al castillo para avisar que hay un gigante en la playa. Pero llega justo en un mal momento: el rey de Liliput y el rey de Blefuscu, el país vecino, están peleando por cuál himno se va a tocar en la boda de sus hijos. Gabby entra gritando, un guardia lo persigue, y por accidente agarra al rey Bombo, que se va furioso. Después, Gabby guía a una multitud hasta la playa para amarrar al gigante. Así, desde su primera escena, ya era el personaje que se mete en todo."),

 dict(src="KD@100-130", label="LA VOZ DE GOOFY", cap="#9",
      txt="Número nueve. Gabby tenía la misma voz que Goofy."),
 dict(src=["KD@130-220", "AW@130-220"], label="LA VOZ DE GOOFY", cap="PINTO COLVIG",
      txt="A Gabby le daba voz Pinto Colvig, que en 1930 había firmado un contrato de ocho años con Disney, primero como escritor. Colvig fue el primer actor que le dio voz a Goofy, hizo los ladridos de Pluto, fue el Cerdito Práctico de Los tres cerditos, y en Blancanieves les dio voz a dos enanos: Gruñón y Dormilón. En otras palabras, era una de las voces más conocidas de la animación."),
 dict(src=["AW@220-300", "TZ@120-200"], label="LA VOZ DE GOOFY", cap="UN PLEITO CON DISNEY",
      txt="Pero Colvig se peleó con Walt Disney, y entre 1939 y 1943 no trabajó para su estudio. Los Fleischer le ofrecieron trabajo, y a principios de 1938 se mudó a Miami, que era donde estaba su nuevo estudio. Además de Gabby, también le dio voz a Brutus, el enemigo de Popeye, porque el actor anterior, Gus Wickie, prefirió quedarse en Nueva York. Y mientras tanto, en Disney, Goofy se quedó varios años casi sin voz. Colvig también trabajó en la radio: hacía los ruidos del viejo coche Maxwell en el programa de Jack Benny, un sonido que después hizo Mel Blanc."),

 dict(src="TZ@200-230", label="EL PAYASO DEL PUEBLO", cap="#8",
      txt="Número ocho. El actor de Gabby era, literalmente, un payaso."),
 dict(src=["TZ@230-320", "SC@130-220"], label="EL PAYASO DEL PUEBLO", cap="PINTO, EL PAYASO",
      txt="Su nombre real era Vance DeBar Colvig, y nació en 1892 en Jacksonville, un pueblo de Oregón. Él mismo contó que a los siete años, por sus muchas pecas y sus payasadas, lo apodaron Pinto, el payaso del pueblo. Fue clarinetista en la banda de un circo, dibujante de periódicos y artista de vodevil. Y lo resumió así: no sabía si quería ser payaso, dibujar caricaturas, escribir, ser vagabundo o músico, así que lo junté todo e hice un guisado."),
 dict(src=["SC@220-310", "FC@50-130"], label="EL PAYASO DEL PUEBLO", cap="LA PRIMERA CARICATURA A COLOR",
      txt="En 1916 trabajó en una película animada de San Francisco llamada Creation, que según se reportó fue el primer largometraje de caricaturas del mundo. De ella solo sobreviven cinco cuadros. Y en 1919 produjo una caricatura llamada Pinto's Prizma Comedy Review, que hoy se considera la primera caricatura a color. Por desgracia, es una película perdida. Años después fue el primer Bozo el payaso. Murió en octubre de 1967, y en 1993 Disney lo nombró Leyenda de Disney."),

 dict(src="GT@460-500", label="LA RESPUESTA A BLANCANIEVES", cap="#7",
      txt="Número siete. Gabby existe gracias a Blancanieves."),
 dict(src=["GT@500-600", "GT@600-700"], label="LA RESPUESTA A BLANCANIEVES", cap="UN PEDIDO DE PARAMOUNT",
      txt="Max Fleischer quería hacer un largometraje desde 1934, pero Paramount, la compañía que distribuía sus caricaturas, siempre le dijo que no. Todo cambió con el éxito de Blancanieves y los siete enanos, de Disney. De pronto, Paramount quería su propia película animada, y la quería lista para la Navidad de 1939. Fue el primer largometraje animado de Paramount, y el segundo hecho por un estudio de Estados Unidos."),
 dict(src=["GT@700-800", "GT@800-900"], label="LA RESPUESTA A BLANCANIEVES", cap="¿POPEYE COMO GULLIVER?",
      txt="Y aquí viene lo curioso. Cuando escribieron la primera versión de la historia, en Nueva York, el papel de Gulliver era para Popeye el Marino. Esa idea se descartó cuando llegaron escritores de la costa oeste, como Cal Howard, Tedd Pierce y Edmond Seward, que cambiaron la estructura de la historia. Pero Popeye no se quedó sin su viaje: en los años sesenta, en su serie de televisión, hubo un episodio llamado Los viajes de Popeye."),

 dict(src="SC@310-340", label="LA MUDANZA A MIAMI", cap="#6",
      txt="Número seis. Gabby nació en Miami, no en Nueva York."),
 dict(src=["GT@900-1000", "SC@340-405"], label="LA MUDANZA A MIAMI", cap="UNA HUELGA",
      txt="En mayo de 1937, los trabajadores del estudio Fleischer se fueron a huelga, y la huelga duró cinco meses. Fue la primera huelga de ese tipo en la industria del cine. Después, los Fleischer decidieron mudarse a Miami, en Florida, en parte por los impuestos más bajos. El nuevo estudio abrió en octubre de 1938, justo cuando Paramount pedía la película. Y a partir de entonces, el estilo de los Fleischer cambió: dejaron atrás lo raro de Nueva York y empezaron a parecerse más a Disney. Gabby es un buen ejemplo: redondito, tierno a su manera, y con colores muy limpios."),
 dict(src=["GT@1000-1100", "GT@1100-1200"], label="LA MUDANZA A MIAMI", cap="800 EMPLEADOS",
      txt="Blancanieves había tenido dieciocho meses de producción, pero también otros dieciocho de desarrollo. Los Fleischer tenían solo dieciocho meses para todo. Así que el estudio creció hasta unos ochocientos empleados, organizaron clases de animación con escuelas de arte de Miami, y contrataron animadores de Hollywood. Las horas extra eran de todos los días, y Paramount llegó a pensar en cancelar la película. Pero la entregaron a tiempo para Navidad."),

 dict(src="GT@1200-1240", label="UN GIGANTE CALCADO", cap="#5",
      txt="Número cinco. Gulliver era un hombre de verdad, calcado cuadro por cuadro."),
 dict(src=["GT@1240-1340", "GT@1340-1440"], label="UN GIGANTE CALCADO", cap="EL ROTOSCOPIO",
      txt="Gabby y los liliputienses se animaron de la forma tradicional. Pero para Gulliver, la princesa Glory y el príncipe David usaron el rotoscopio, un invento de Max Fleischer: filmaban a actores reales y luego los animadores calcaban sus movimientos. Por eso Gulliver se mueve de una forma tan distinta a Gabby. Fíjate, en la misma escena, cómo el gigante parece mucho más real que el pregonero."),
 dict(src=["GT@1440-1540", "GT@1540-1640"], label="UN GIGANTE CALCADO", cap="SAM PARKER",
      txt="La voz de Gulliver era de Sam Parker, un locutor de radio que ganó el papel en un concurso de radio. Cuando los Fleischer lo conocieron, pensaron que su físico también servía, y él mismo actuó las escenas que se calcaron. ¿Y el rey de Liliput? Su voz era de Jack Mercer, la voz de Popeye. Las canciones de los príncipes las cantaron dos estrellas de la radio: Lanny Ross y Jessica Dragonette."),

 dict(src="GT@1640-1680", label="UN ÉXITO QUE SALIÓ CARO", cap="#4",
      txt="Número cuatro. La película fue un éxito, y aun así el estudio perdió."),
 dict(src=["GT@1680-1780", "GT@1780-1880"], label="UN ÉXITO QUE SALIÓ CARO", cap="20 DE DICIEMBRE DE 1939",
      txt="Los viajes de Gulliver se estrenó en Nueva York el veinte de diciembre de 1939, y llegó a los demás cines dos días después. Aunque al principio se proyectó en muy pocos cines, ganó tres millones doscientos setenta mil dólares en Estados Unidos. Y tuvo dos nominaciones al Óscar: mejor música y mejor canción. Las dos las perdió contra El mago de Oz. La música era de Victor Young, y para él era su tercera nominación al Óscar."),
 dict(src=["GT@1880-1980", "GT@1980-2080"], label="UN ÉXITO QUE SALIÓ CARO", cap="UNA MULTA DE 350 MIL",
      txt="El presupuesto fue de unos setecientos mil dólares, y se pasaron. Paramount ganó al menos un millón de dólares en Estados Unidos, y por el éxito de la primera semana pidió una segunda película. Pero al estudio Fleischer le cobró una multa de trescientos cincuenta mil dólares por pasarse del presupuesto. Ese fue el principio de sus problemas de dinero. Y en 1940 perdió otros doscientos cincuenta mil dólares por caricaturas que los cines rechazaron. Para pagar, tuvo que usar lo que ganaba con las de Popeye. Y con esa deuda encima, nació la serie de Gabby."),

 dict(src="KD@5-35", label="SU PROPIA SERIE", cap="#3",
      txt="Número tres. Gabby tuvo su propia serie en Technicolor."),
 dict(src=["KD@220-320", "KD@320-415"], label="SU PROPIA SERIE", cap="REY POR UN DÍA",
      txt="Poco después de la película, Paramount y los Fleischer le dieron a Gabby su propia serie, a todo color. Fueron ocho caricaturas, entre 1940 y 1941, todas dirigidas por Dave Fleischer, que ese año tomó el control total de la producción y dejó a su hermano Max a cargo de los negocios. La primera se estrenó el dieciocho de octubre de 1940, y se llamó King for a Day: rey por un día. Ya te imaginas a Gabby con corona."),
 dict(src=["AW@300-385", "FC@130-220"], label="SU PROPIA SERIE", cap="TODOS LOS OFICIOS",
      txt="En cada caricatura, Gabby intenta hacer un trabajo y lo arruina. En All's Well, de 1941, termina cuidando un carrito de bebé, con un mono de por medio. En Fire Cheese, cuyo título es un juego de palabras con fire chief, jefe de bomberos, lee una proclama muy solemne en la que jura ayudar a todo el que esté en problemas. En Swing Cleaning le toca limpiar el castillo, con escaleras, estatuas y muchos platos rotos. Y en Gabby Goes Fishing se va de pesca, con un pez de lo más expresivo."),

 dict(src="TZ@320-350", label="DETRÁS DE CÁMARAS", cap="#2",
      txt="Número dos. Popeye y Goofy trabajaban juntos en estas caricaturas."),
 dict(src=["TZ@40-140", "TZ@250-345"], label="DETRÁS DE CÁMARAS", cap="JACK MERCER",
      txt="En casi todas las caricaturas, a Pinto Colvig lo acompañaba Jack Mercer, la voz de Popeye. Mercer hacía a los reyes, al alcalde, a los peces, a los trabajadores del castillo, a los bomberos, y a veces hasta los tarareos de Gabby. Así que, en la misma caricatura, estaban la voz de Goofy y la voz de Popeye. Y la historia de Two for the Zoo, la del animal que llega en una caja enorme, la escribió el propio Pinto Colvig."),
 dict(src=["HD@40-140", "HD@140-240"], label="DETRÁS DE CÁMARAS", cap="LOS ESPÍAS TAMBIÉN",
      txt="Gabby no fue el único que salió de la película. Los tres espías del rey Bombo, Sneak, Snoop y Snitch, y la paloma mensajera Twinkletoes, protagonizaron cinco caricaturas en blanco y negro de otra serie, llamada Animated Antics. Y dos canciones de la película, All's Well y It's a Hap-Hap-Happy Day, se volvieron temas que se usaron muchas veces en la música de las caricaturas de Fleischer y de Famous Studios. Tanto que la última caricatura de Gabby, de agosto de 1941, se llamó así: It's a Hap-Hap-Happy Day, y en ella Gabby se va de campamento."),

 dict(src="GF@60-90", label="EL FINAL DE GABBY", cap="#1",
      txt="Y el número uno. Gabby fue un fracaso."),
 dict(src=["GF@90-190", "GF@190-290"], label="EL FINAL DE GABBY", cap="NADIE LO QUISO",
      txt="Las caricaturas de Gabby no les gustaron ni al público ni a los críticos. Las quejas eran casi siempre las mismas: su voz chillona, su carácter desagradable, y que no tenía lo necesario para ser el protagonista. Los dueños de los cines se quejaban de las series nuevas de los Fleischer, y decían que lo único que valía la pena eran las de Popeye. Gabby duró solo ocho caricaturas. Y no fue la única serie que fracasó: en 1940 el estudio también estrenó Stone Age Cartoons, doce caricaturas en la Edad de Piedra, veinte años antes de Los Picapiedra, y tampoco funcionaron."),
 dict(src=["GF@290-390", "HD@240-330"], label="EL FINAL DE GABBY", cap="EL FIN DE UN ESTUDIO",
      txt="Y mientras tanto, los hermanos Fleischer ya ni se hablaban. A finales de 1939 se comunicaban solo con memorándums. El fracaso de Gabby, el de la segunda película, Mr. Bug Goes to Town, y lo caro que costaban las caricaturas de Superman, terminaron de hundir al estudio. Paramount se quedó con todo, los hermanos salieron, y en mayo de 1942 el estudio Fleischer cambió de nombre: ahora se llamaba Famous Studios."),
 dict(src=["HD@330-425", "GT@2080-2200"], label="EL FINAL DE GABBY", cap="DOMINIO PÚBLICO",
      txt="Pero esta historia tiene un final curioso. Como nadie renovó sus derechos, hoy las caricaturas de Gabby son de dominio público, y Los viajes de Gulliver también, porque sus derechos no se renovaron en 1967. Por eso, durante décadas, la película se pasó en la televisión en Navidad, y en los cines siguió en las funciones infantiles de los sábados hasta mediados de los sesenta. Así que es muy posible que tú hayas visto a Gabby sin saber cómo se llamaba."),

 dict(src=["GT@2200-2400", "HD@380-425"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre Gabby. Un pregonero de unos centímetros, con la voz de Goofy, que descubrió a un gigante, se ganó su propia serie, y luego desapareció junto con el estudio que lo creó. ¿Cuál de estos datos no conocías? ¿Habías visto Los viajes de Gulliver? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes olvidados esperando su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
