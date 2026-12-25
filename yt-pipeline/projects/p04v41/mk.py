import json
T = "COLOR CLASSICS"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["SD@60-95", "PC@120-155"], label=T, cap="",
      txt="Dos niños pobres sueñan con un país hecho de pasteles y helados. Una Cenicienta pelirroja baila con su príncipe. Un pajarito cae del cielo y todo el bosque se pone de luto. Parecen caricaturas de Disney, pero no lo son. Son de su gran rival: los hermanos Fleischer, los creadores de Betty Boop y de Popeye. Y existen porque Fleischer quería, con todas sus fuerzas, ganarle a Disney en su propio juego."),
 dict(src=["CH@60-95", "HS@90-125"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Se llaman Color Classics, y fueron treinta y seis caricaturas a color, hechas entre 1934 y 1941. Hoy casi nadie las recuerda, pero detrás de ellas hay una guerra de colores, un invento que se adelantó a Disney, dos nominaciones al Óscar, un par de burritos olvidados y un error de papeleo que las dejó libres para todos. Estos son diez datos increíbles sobre los Color Classics de Fleischer, la respuesta a Disney que casi nadie conoce."),

 dict(src=["SB@40-75", "EN@40-75"], label=D(1), cap="LA RESPUESTA A DISNEY",
      txt="Dato número uno: los Color Classics nacieron para competir con Disney. A principios de los años treinta, Walt Disney tenía una serie llamada Silly Symphonies: caricaturas musicales, sin personajes fijos, llenas de color y de canciones. Fleischer Studios, que trabajaba para Paramount Pictures, decidió crear su propia versión. Mismo estilo, mismo tipo de historias, mismo objetivo: conquistar al público con color."),
 dict(src=["GH@60-95", "SB@100-135"], label=D(1), cap="¿ORIGINAL O COPIA?",
      txt="Y la comparación era inevitable. Igual que las Silly Symphonies, casi todos los Color Classics eran historias independientes: cuentos de hadas, animales que cantan, lecciones para niños. Fueron treinta y seis caricaturas en total, y todas las dirigió Dave Fleischer, el hermano de Max. Durante siete años, esta serie fue la gran apuesta de los Fleischer para parecerse a Disney, y al mismo tiempo, para superarlo."),
 dict(src=["EN@100-135", "GH@120-155"], label=D(1), cap="PARAMOUNT PIDE DISNEY",
      txt="Además, el propio estudio les pedía eso. En 1934 llegó el Código Hays, que censuró el contenido atrevido del cine de Hollywood, y Paramount cambió de rumbo: quería películas para toda la familia. Para las caricaturas, eso significaba una sola cosa: parecerse a Disney. Así que el estudio de Betty Boop, famoso por su humor raro y adulto, terminó haciendo cuentos dulces y coloridos."),

 dict(src=["PC@180-215", "PC@230-265"], label=D(2), cap="LA GUERRA DEL TECHNICOLOR",
      txt="Dato número dos: Fleischer perdió la carrera del color por culpa del dinero. En 1932, Herbert Kalmus desarrolló el Technicolor de tres tiras, el primer sistema que reproducía todos los colores. Max Fleischer, que era un gran inventor, vio enseguida su potencial y le pidió a Paramount hacer caricaturas a color. Pero Paramount estaba al borde de la bancarrota, y dijo que no. Era demasiado caro."),
 dict(src=["SD@120-155", "SB@160-195"], label=D(2), cap="DISNEY DIJO QUE SÍ",
      txt="Walt Disney, en cambio, aceptó. Con ese sistema hizo Flowers and Trees, Flores y árboles, de 1932, que ganó el primer Óscar de la historia a la mejor caricatura. Y Disney fue más lejos: firmó un contrato de exclusividad con Technicolor. Durante varios años, ningún otro estudio de caricaturas pudo usar el sistema de tres colores. Fleischer se había quedado afuera."),
 dict(src=["EN@160-195", "CH@120-155"], label=D(2), cap="SOLO DOS COLORES",
      txt="Solo después del éxito de Disney, y de mucha insistencia de Max, el jefe de Paramount, Adolph Zukor, aceptó la serie de color. Pero ya era tarde para el Technicolor completo. Así que Fleischer tuvo que usar sistemas inferiores: el Cinecolor, que solo tenía rojo y azul, y el Technicolor de dos tiras, que solo tenía rojo y verde. Sus primeros Color Classics se ven así, con colores limitados."),

 dict(src=["PC@280-315", "PC@330-365"], label=D(3), cap="POOR CINDERELLA (1934)",
      txt="Dato número tres: el primer Color Classic fue también la única aparición de Betty Boop a color en la época de Fleischer. Se llama Poor Cinderella, Pobre Cenicienta, y se estrenó el 3 de agosto de 1934. Fue la primera película a color del estudio Fleischer, y también la primera caricatura a color de Paramount. Y Betty Boop, en el papel de Cenicienta, apareció con algo que nadie le había visto antes."),
 dict(src=["PC@390-425", "PC@440-475"], label=D(3), cap="¡BETTY PELIRROJA!",
      txt="Betty Boop era pelirroja. Como la película se hizo en Cinecolor, con rojos muy fuertes, decidieron pintarle el cabello de rojo para aprovechar el color, y además le dieron ojos color turquesa. Para millones de personas que solo la conocían en blanco y negro, fue una sorpresa. Y nunca se repitió: en todas sus demás caricaturas de la época de Fleischer, Betty siguió siendo en blanco y negro."),
 dict(src=["PC@500-535", "PC@550-585"], label=D(3), cap="UNA ESTRELLA DE LA RADIO",
      txt="La caricatura sigue el cuento clásico: las hermanastras, el hada madrina, el baile y la zapatilla de cristal. Pero tiene un detalle muy de su época: durante el baile aparece una caricatura de Rudy Vallée, un cantante muy famoso en esos años, cantando la canción principal. Y algunas escenas usaron un invento secreto de Fleischer para darle profundidad a la imagen."),

 dict(src=["CH@180-215", "SD@180-215"], label=D(4), cap="EL INVENTO DE FLEISCHER",
      txt="Dato número cuatro: Fleischer inventó una forma de hacer caricaturas en tres dimensiones, años antes que Disney. Para compensar los colores limitados, Max Fleischer trabajó con John Burks, un empleado del departamento de cámaras que sabía hacer de todo. Juntos crearon el Proceso Estereóptico. La idea era genial: en lugar de pintar el fondo, construían maquetas reales en miniatura."),
 dict(src=["CH@240-275", "PS@60-95"], label=D(4), cap="MAQUETAS DE VERDAD",
      txt="Las maquetas se hacían de papel maché, madera de balsa, arcilla y cartón, y se colocaban sobre una plataforma giratoria frente a la cámara. Los personajes, dibujados sobre acetato, se fotografiaban sobre un vidrio delante de la maqueta, mientras la plataforma giraba un poquito en cada cuadro. El resultado: fondos que se movían con profundidad real. Max Fleischer presentó la primera solicitud de patente el 2 de noviembre de 1933, y una segunda en diciembre de 1936."),
 dict(src=["SD@240-275", "AP@60-95"], label=D(4), cap="ANTES QUE DISNEY",
      txt="Y aquí viene lo mejor: este proceso es anterior a la famosa cámara multiplano de Disney, por varios años. Fleischer lo usó también en Popeye y en Betty Boop, pero brilló sobre todo en los Color Classics. El problema era el costo: era tan caro y tan lento que normalmente solo se usaba en una escena por caricatura. Su último gran uso fue en Ants in the Plants, de 1940."),

 dict(src=["SD@300-335", "SD@350-385"], label=D(5), cap="SOMEWHERE IN DREAMLAND",
      txt="Dato número cinco: cuando por fin terminó la exclusividad de Disney, Fleischer hizo una obra maestra. En septiembre de 1935 venció el contrato de Disney con Technicolor, y todos los estudios pudieron usar los tres colores. El primer Color Classic con Technicolor completo fue Somewhere in Dreamland, En algún lugar del país de los sueños, estrenada el 17 de enero de 1936."),
 dict(src=["SD@400-435", "SD@60-95"], label=D(5), cap="UNA HISTORIA DE LA GRAN DEPRESIÓN",
      txt="La historia es muy distinta a las de Disney. Ocurre en plena Gran Depresión: dos hermanos pobres juntan leña en invierno, miran los pasteles de una panadería que no pueden comprar, y cenan pan duro con agua. Su madre llora porque no puede darles más. Esa noche sueñan con un país de dulces, juguetes y helados. Y al despertar, los comerciantes del pueblo les tienen una gran sorpresa."),
 dict(src=["SD@450-485", "SD@120-155"], label=D(5), cap="RESTAURADA EN 2021",
      txt="Y esta caricatura tuvo una segunda vida. En 2021, la nieta de Max Fleischer, Jane Fleischer Reid, impulsó un proyecto para restaurar las caricaturas de su abuelo, junto con Paramount. La primera fue Somewhere in Dreamland, restaurada desde los negativos originales, y se estrenó en televisión, en la cadena MeTV, en diciembre de 2021, durante un especial de Navidad."),

 dict(src=["EF@40-75", "EF@100-135"], label=D(6), cap="NOMINADO AL ÓSCAR",
      txt="Dato número seis: los Color Classics compitieron contra Disney en los Óscar, y siempre perdieron. Paramount mandaba sus caricaturas a color a la Academia, porque pensaba que eran su mejor oportunidad. Una de ellas fue Educated Fish, El pez educado, de 1937, sobre un pececito travieso llamado Tommy Cod que prefiere jugar en vez de estudiar, y aprende de la peor manera lo que es un anzuelo."),
 dict(src=["EF@160-195", "EF@220-255"], label=D(6), cap="CONTRA THE OLD MILL",
      txt="Educated Fish fue nominada al Óscar a la mejor caricatura en la décima ceremonia de los premios. ¿Y quién ganó? The Old Mill, El viejo molino, de Disney, una Silly Symphony que fue la primera en usar la cámara multiplano. El problema, según la historia de la serie, era que su animación, más simple y más primitiva, se veía tosca al lado de la de Disney."),
 dict(src=["HS@150-185", "HS@210-245"], label=D(6), cap="CONTRA FERDINAND",
      txt="Y al año siguiente pasó lo mismo. Otra caricatura de la serie fue nominada al Óscar de 1938, y perdió contra Ferdinand the Bull, Fernando el toro, de Disney. Un detalle curioso: en esa película, la voz de la mamá de Ferdinand la hizo el propio Walt Disney. Las dos nominaciones tuvieron un efecto inesperado: de ellas nacieron las únicas secuelas de los Color Classics."),

 dict(src=["HS@270-305", "HS@330-365"], label=D(7), cap="HUNKY Y SPUNKY",
      txt="Dato número siete: los Color Classics crearon a dos personajes que casi nadie recuerda. La caricatura nominada en 1938 se llamaba Hunky and Spunky, y sus protagonistas eran una mamá burra, Hunky, y su hijo, Spunky. La historia ocurre en el Viejo Oeste, donde un buscador de oro intenta convertir al pequeño Spunky en su animal de carga."),
 dict(src=["HS@390-425", "VH@60-95"], label=D(7), cap="EL IDIOMA BURRO",
      txt="Una revista de cine de la época, The Film Daily, la elogió por presentar personajes nuevos y divertidos, y dijo que su forma de hablar, en idioma burro, iba a divertir a los niños. Gracias a la nominación, Fleischer hizo seis caricaturas más con los dos burritos, entre 1939 y 1941. Y la última de todas, Vitamin Hay, fue también el último Color Classic de la historia."),
 dict(src=["VH@120-155", "VH@180-215"], label=D(7), cap="EL REGRESO DE SPUNKY",
      txt="Pero Spunky no desapareció del todo. Cuando Famous Studios reemplazó a Fleischer, revivió al burrito para tres caricaturas más: Yankee Doodle Donkey, de 1944; Boo Kind to Animals, de 1955, donde fue el compañero de Gasparín, el fantasma amigable; y Okey Dokey Donkey, de 1958. Y El pez educado también tuvo continuaciones. Fueron las únicas caricaturas de la serie que dieron origen a secuelas."),

 dict(src=["CC@60-95", "CC@120-155"], label=D(8), cap="EL ABUELO INVENTOR",
      txt="Dato número ocho: un personaje de Betty Boop tuvo su única caricatura propia en esta serie. En diciembre de 1936 se estrenó Christmas Comes But Once a Year, La Navidad llega solo una vez al año. Su protagonista es Grampy, el abuelo inventor de las caricaturas de Betty Boop, y fue su única aparición sin Betty. Su voz la hizo el actor Everett Clark."),
 dict(src=["CC@180-215", "CC@240-275"], label=D(8), cap="JUGUETES DE COCINA",
      txt="La historia ocurre en un orfanato. Es la mañana de Navidad, y los niños descubren que sus juguetes son viejos y se rompen en sus manos. Grampy pasa por ahí en su trineo con motor, escucha el llanto, se pone su gorro de pensar, con un foco que se enciende, y fabrica juguetes nuevos con cosas de la cocina: una tabla de lavar, una cortina, las piezas de un reloj viejo."),
 dict(src=["CC@300-335", "CC@360-395"], label=D(8), cap="DE PEE-WEE A POPEYE",
      txt="Detrás de esta caricatura hay más curiosidades. Todos los huérfanos se animaron usando como modelo a uno solo de ellos. En 1988 apareció en el especial de Navidad de Pee-wee's Playhouse. Y su canción se reescribió al año siguiente para una caricatura de Popeye de Año Nuevo, cantada por Popeye y Brutus. En 2022, también fue restaurada desde los negativos originales."),

 dict(src=["SB@220-255", "SB@280-315"], label=D(9), cap="CARICATURAS CON LECCIÓN",
      txt="Dato número nueve: muchos Color Classics eran pequeñas lecciones, y algunas bastante tristes. En The Song of the Birds, de 1935, un niño con un rifle de aire dispara a todo lo que ve, hasta que hiere a un pajarito. Todas las aves del bosque se reúnen para su funeral, el cielo se oscurece, y el niño, arrepentido, llora en su ventana. Al final, la lluvia devuelve la vida al pajarito, y el niño rompe su rifle."),
 dict(src=["PS@150-185", "PS@240-275"], label=D(9), cap="PLAY SAFE (1936)",
      txt="En Play Safe, Juega seguro, de 1936, un niño que sueña con ser maquinista se sube a un tren de carga, se cae y se golpea en las vías. En su sueño maneja una locomotora que no puede detener, mientras los relojes le advierten: juega seguro. Y en la vida real, su enorme perro San Bernardo, Rover, se suelta de su correa y lo rescata justo antes de que pase otro tren."),
 dict(src=["AP@120-155", "AP@200-235"], label=D(9), cap="¿UNA ALEGORÍA DE GUERRA?",
      txt="Y una de las últimas, Ants in the Plants, de 1940, es casi una película de guerra. Un oso hormiguero amenaza a una colonia de hormigas, y la reina organiza un ejército, con fortificaciones y municiones, montada en un caracol. Como se estrenó en los primeros meses de la Segunda Guerra Mundial, antes de los grandes combates en Europa, algunos creen que hace referencia a la Línea Maginot de Francia. Y no a todos les gustó: el historiador de animación Charles Solomon la llamó dolorosamente sin gracia."),

 dict(src=["GH@200-235", "EN@220-255"], label=D(10), cap="EL FINAL DE LA SERIE",
      txt="Dato número diez: los Color Classics terminaron libres por un error de papeleo. La serie acabó en 1941, porque, según se cuenta, la novedad del color ya no sorprendía al público, y fue reemplazada por la serie de Gabby. Después, Famous Studios creó una serie parecida, los Noveltoons. Y a mediados de los años cincuenta, Paramount vendió los derechos de estas caricaturas a una empresa de televisión, U.M. and M."),
 dict(src=["CH@300-335", "GH@280-315"], label=D(10), cap="BARRAS NEGRAS",
      txt="Paramount no quería su nombre asociado a la televisión, que veía como competencia. Así que la empresa empezó a quitar de los títulos las palabras Paramount y Technicolor. Pero antes de terminar, fue comprada por otra empresa, NTA, que tomó un atajo: tapó esos nombres con barras negras. Por eso, durante décadas, muchas copias de estas caricaturas se vieron con títulos tapados."),
 dict(src=["EN@280-315", "PS@330-365"], label=D(10), cap="35 DE 36: DOMINIO PÚBLICO",
      txt="Y luego vino el error. NTA no renovó los derechos de autor de los Color Classics, excepto de uno solo: The Tears of an Onion, de 1938, que todavía tiene dueño. Las otras treinta y cinco pasaron al dominio público. Por eso aparecieron en miles de videocasetes baratos, y por eso podemos mostrarlas aquí. Y lo más irónico: en 1999, Paramount compró la empresa sucesora, y recuperó sus negativos originales."),

 dict(src=["PS@400-435", "CH@360-395"], label=D(10), cap="RESCATADAS POR FANÁTICOS",
      txt="Y fueron los fanáticos quienes las rescataron. En 2003, el archivista de animación Jerry Beck intentó lanzar una colección oficial, pero no consiguió el permiso. Entonces la empresa Kit Parker Films aportó sus mejores copias en 35 y 16 milímetros, y salió la colección Somewhere in Dreamland, con todas las caricaturas menos The Tears of an Onion. Y en 2026 salió un Blu-ray con caricaturas restauradas de Fleischer, que incluye tres Color Classics."),

 dict(src=["SD@60-95", "HS@90-125"], label=T, cap="¿LAS CONOCÍAS?",
      txt="Diez datos de los Color Classics: la serie que Fleischer creó para competir con Disney, que tuvo que empezar con solo dos colores, que inventó fondos en tres dimensiones antes que el multiplano, que pintó de rojo el cabello de Betty Boop, que perdió dos veces el Óscar contra Disney, y que terminó libre para todos por un error. ¿Conocías los Color Classics? ¿Cuál es tu favorita? Cuéntanos en los comentarios, y suscríbete para más datos de caricaturas clásicas."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
