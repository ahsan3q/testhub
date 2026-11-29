import json
L = "CARICATURAS DE 1967"
M = "EL MUNDO EN 1967"
S = [
 dict(src=["MM@50-140", "MT@130-230"], label=L, cap="",
      txt="En 1967, un ratón mago que hablaba como un viejo comediante de Hollywood hizo su primera función. Un tigre que hablaba como beatnik se burló de un cazador con un enorme bigote rojo. Y un general lleno de medallas le declaró la guerra a un ratón en el espacio. ¿Los recuerdas? Tal vez los viste de niño en la tele, sin saber que eran de uno de los años más raros de la animación."),
 dict(src=["RH@40-130", "OC@40-140"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1967. Ya en el canal te hablamos de las series de televisión de ese año. Esta vez volvemos al cine, con seis cortos que se proyectaban antes de las películas. Dos son de Warner Brothers, y cuatro de Paramount, un estudio que ese mismo año vivió sus últimos meses. Primero, como siempre, un poco de contexto."),

 dict(src=["EX@0-35", "EX@14-45"], label=M, cap="EXPO 67",
      txt="El veintiocho de abril de 1967 abrió sus puertas en Montreal, Canadá, una de las ferias mundiales más exitosas del siglo veinte: la Expo 67. Se construyó sobre islas en el río San Lorenzo: agrandaron la isla de Santa Elena, y crearon islas nuevas con tierra de relleno. Ese año, Canadá cumplía cien años, y la Expo fue su gran fiesta de aniversario. Y lo curioso es que no iba a ser en Canadá: primero se la habían dado a Moscú, pero en 1962 los soviéticos cancelaron, y Montreal se quedó con ella. En este noticiero de la época ves las islas desde el aire."),
 dict(src=["EX@30-60", "EX@44-70"], label=M, cap="LA LLAMA DE LA EXPO",
      txt="La ceremonia de inauguración fue un día antes, el veintisiete de abril, solo con invitados: más de siete mil, entre ellos cincuenta y tres jefes de Estado. El primer ministro, Lester Pearson, encendió la llama de la Expo, y el gobernador general declaró abierta la exposición. Y al día siguiente, en lugar de los doscientos mil visitantes que se esperaban, llegaron más de trescientos mil. Y al tercer día rompió el récord de visitantes en un solo día para una feria mundial: quinientas sesenta y nueve mil quinientas personas. Su lema era El hombre y su mundo, tomado de un libro de Antoine de Saint-Exupéry, el autor de El Principito."),
 dict(src=["EX@58-98", "EX@60-98"], label=M, cap="50 MILLONES DE VISITAS",
      txt="Hubo noventa pabellones, y participaron sesenta y dos países. El de Estados Unidos era una enorme cúpula geodésica diseñada por Buckminster Fuller. Cuando la Expo cerró, el veintinueve de octubre, había recibido casi cincuenta y cinco millones de visitas, en un país que entonces tenía apenas veinte millones de habitantes. Y el equipo de béisbol de Montreal, fundado dos años después, se llamó los Expos, en su honor."),
 dict(src=["MM@15-50", "OC@15-45"], label=M, cap="DOS ESTUDIOS EN CAMBIO",
      txt="Y en la animación, 1967 fue un año de despedidas y de intentos nuevos. En Warner Brothers, Jack Warner reorganizó el departamento de animación y contrató a Alex Lovy, que venía de Hanna-Barbera, para crear personajes nuevos. Y en Paramount, el estudio que antes se llamaba Famous Studios, retiraron sus series de siempre y estrenaron otras. Así que vamos con la cuenta regresiva, del número seis al número uno."),

 dict(src=["RH@15-45", "RH@40-120"], label="#6 ROBIN HOOD-WINKED", cap="LA ÚLTIMA NOVELTOON",
      txt="Número seis: Robin Hood-Winked, de 1967. Si viste nuestro video de 1966, ya conoces a su estrella: Sir Blur, el caballero de anteojos. Pero esta caricatura tiene algo especial. Es la última Noveltoon que se hizo. Noveltoons era la serie de Paramount donde nacieron personajes como Casper, el fantasmita amistoso, y Baby Huey. Empezó en 1943, y con este corto se terminó."),
 dict(src=["RH@120-200", "RH@200-270"], label="#6 ROBIN HOOD-WINKED", cap="VOTA POR SIR BLUR",
      txt="Aquí, Sir Blur anda en plena campaña: hay carteles que dicen vota por Sir Blur, y hasta una casilla de votación. Lo acompaña un mago de barba blanca que carga una pócima en una jarra. Y en el bosque aparece un Robin Hood enorme, vestido de verde. Hay un cañón sobre ruedas, un caballo tapado con una manta, y un tronco que usan como ariete para entrar a un castillo."),
 dict(src=["RH@270-340", "RH@340-396"], label="#6 ROBIN HOOD-WINKED", cap="SHAMUS CULHANE",
      txt="La dirigió Shamus Culhane, un veterano que había trabajado con los Fleischer y con Disney. En Blancanieves, Culhane animó una de las escenas más famosas: los siete enanos marchando de regreso a casa, cantando Heigh-Ho. En 1967 era el jefe del estudio de animación de Paramount. Ese año dirigió otro corto, My Daddy, the Astronaut, que fue la primera película de Paramount en presentarse en un festival de animación. Pero cuando la mesa directiva de Paramount rechazó la propuesta de hacer episodios para una serie de televisión de Spider-Man, Culhane renunció. Y este corto, su última Noveltoon, se quedó como un recuerdo de esa época."),

 dict(src=["BB@15-60", "BB@40-110"], label="#5 BROTHER BAT", cap="LA BRUJA A MEDIAS",
      txt="Número cinco: Brother Bat, con Honey Halfwitch, la bruja a medias. Honey había nacido dos años antes, en 1965, en un corto de la serie Modern Madcaps llamado Poor Little Witch Girl, la pobre brujita. La creó el equipo de Howard Post, que dirigía el estudio de Paramount en esos años. Y tuvo su propia serie, de 1965 a 1967. Esta es una de sus últimas aventuras, con historia del propio Howard Post."),
 dict(src=["BB@100-180", "BB@180-260"], label="#5 BROTHER BAT", cap="UNA CASA VOLADORA",
      txt="Fíjate en el principio: la casa de Honey vuela sobre los rascacielos de la ciudad. Adentro vive con una bruja vieja de piel verde, y hasta tienen una bola de cristal con antenas, como si fuera televisión. Un día llega un murciélago muy elegante, con sombrero de copa y capa, el hermano murciélago del título. Y la bruja vieja saca un libro de murciélagos para estudiarlo."),
 dict(src=["BB@260-340", "BB@330-385"], label="#5 BROTHER BAT", cap="UN FINAL DE CRISTAL",
      txt="Después viene un pastel, un poco de magia con varita, y muchos problemas. No te cuento todo, pero al final alguien termina atrapada debajo de una campana de vidrio. Fíjate también en el estilo: fondos casi vacíos, líneas sencillas y colores pastel. La música era de Winston Sharples, que compuso para el estudio durante más de veinte años."),

 dict(src=["OC@40-130", "OC@130-200"], label="#4 THE OPERA CAPER", cap="UNA GO-GO TOON",
      txt="Número cuatro: The Opera Caper. En 1967, Paramount retiró sus dos series de siempre, Noveltoons y Modern Madcaps, y las cambió por series nuevas. Una de ellas se llamaba Go-Go Toons, y este corto es una de ellas. Lo dirigió también Shamus Culhane, que además escribió la historia junto con Izzy Klein. Y la ópera no era un tema nuevo para Culhane."),
 dict(src=["OC@180-260", "OC@40-100"], label="#4 THE OPERA CAPER", cap="LA VOZ DEL MILLÓN DE DÓLARES",
      txt="Años antes, en el estudio de Walter Lantz, Culhane había dirigido al Pájaro Loco en una caricatura llamada The Barber of Seville, como la famosa ópera. Aquí la historia es de dos ladrones, uno grandote con boina y otro chiquito, que rondan el teatro de la ópera la noche en que se presenta la voz del millón de dólares. Ves a la cantante en su camerino, una caja muy sospechosa, y la taquilla del teatro."),
 dict(src=["OC@240-300", "OC@290-332"], label="#4 THE OPERA CAPER", cap="NOCHE DE ESTRENO",
      txt="Los dos se meten hasta el escenario, en plena función, entre trajes de ópera y lanzas. Y al final, el grandote termina solo, bajo la luz de un reflector, tratando de explicar lo que pasó. Fíjate en los fondos: calles azules de noche y edificios dibujados con líneas amarillas, muy al estilo de los sesenta. Y en los créditos de animación vas a ver nombres como Doug Crane, Al Eugster y Nick Tafuri, que aparecen en casi todos los cortos de Paramount de este video."),

 dict(src=["MM@40-110", "MM@100-180"], label="#3 MERLIN THE MAGIC MOUSE", cap="EL RATÓN MAGO",
      txt="Número tres: Merlin the Magic Mouse, el debut de Merlín, el ratón mago. Es una Merrie Melodie, y en el título dice: una caricatura de Warner Brothers-Seven Arts, el nombre que tenía la compañía después de unirse con Seven Arts. Merlín era un mago de espectáculos nocturnos que viajaba buscando trabajo. Su forma de hablar estaba inspirada en W. C. Fields, un comediante clásico de Hollywood."),
 dict(src=["MM@170-250", "MM@240-310"], label="#3 MERLIN THE MAGIC MOUSE", cap="ATASCADERO ESCONDIDO",
      txt="Aquí lo ves anunciado en la marquesina de un teatro. En el escenario hace sus trucos con sombrero de copa, bastón y un baúl, mientras un gato rojo y flaco intenta atraparlo. Lo curioso es que todos lo veían como un mago barato, pero su magia era de verdad. Sus palabras mágicas eran Atascadero Escondido. Y siempre se equivocaba al pronunciar la palabra prestidigitador."),
 dict(src=["MM@300-376", "MM@280-340"], label="#3 MERLIN THE MAGIC MOUSE", cap="SECOND BANANA",
      txt="Merlín tenía un ayudante, un ratoncito llamado Second Banana, que en inglés es como se le dice al ayudante de un mago. En este primer corto, a los dos les dio voz Daws Butler, la voz del Oso Yogui. Después, Larry Storch se encargó de ellos. Merlín protagonizó cinco caricaturas, entre 1967 y 1969, y décadas después, él y Cool Cat volvieron a aparecer en series nuevas de Warner. Y fíjate cómo termina el gato: flotando con globos, en un bote."),

 dict(src=["CC@30-110", "CC@100-170"], label="#2 COOL CAT", cap="EL ÚLTIMO ASTRO",
      txt="Número dos: Cool Cat, el debut del gato más moderno de Warner. También lo creó Alex Lovy, y la voz era de Larry Storch. Es un tigre de Bengala que hablaba en jerga beatnik, como un adolescente relajado de los sesenta, y casi siempre lo veías tocando la guitarra o viajando en su buggy. Su diseño se parece al de la Pantera Rosa y al de Tiro Loco McGraw. Y fue la última estrella de las caricaturas clásicas de Warner para el cine."),
 dict(src=["CC@160-240", "CC@230-300"], label="#2 COOL CAT", cap="EL CORONEL RIMFIRE",
      txt="Su enemigo es el coronel Rimfire, un cazador quisquilloso con acento británico, casco de explorador y un bigote rojo enorme, al que también le daba voz Larry Storch. En esta caricatura lo ves buscando al tigre por la mira de su arma, montado sobre un elefante rosa, y después sobre uno gris, que no se ve nada contento."),
 dict(src=["CC@290-370", "CC@340-389"], label="#2 COOL CAT", cap="EL FIN DE UNA ERA",
      txt="El coronel era, en pocas palabras, el Elmer Gruñón de este tigre. Cool Cat hizo seis caricaturas, entre 1967 y 1969. Y la última de ellas fue también la última caricatura que se hizo en el estudio original de Warner Brothers, antes de cerrar. Fíjate en el logotipo: es el de Warner Brothers-Seven Arts, una W y un siete dentro de un escudo."),

 dict(src=["MT@15-60", "MT@40-110"], label="#1 MOUSE TREK", cap="UN DIRECTOR DE 28 AÑOS",
      txt="Y el número uno: Mouse Trek. A mediados de 1967, Shamus Culhane dejó Paramount, y su lugar lo ocupó un animador joven que venía de Terrytoons: Ralph Bakshi, que tenía apenas veintiocho años. En los créditos lo ves como productor ejecutivo y director. Bakshi terminó los cortos que Culhane había dejado pendientes, y después hizo cuatro propios: The Fuz, Mini-Squirts, Marvin Digs, y este, Mouse Trek."),
 dict(src=["MT@100-200", "MT@190-280"], label="#1 MOUSE TREK", cap="GUERRA EN EL ESPACIO",
      txt="Su título juega con Star Trek, la serie de televisión que había empezado un año antes. Es un Fractured Fable, otra de las series nuevas de ese año. Un general lleno de medallas, con nariz roja, le declara la guerra a un ratón blanco larguísimo, en un planeta de cielo rosa. Usa tanques, cohetes y bombas. Y el ratón, como si nada. Fíjate en los colores: rosas, turquesas y amarillos que casi brillan."),
 dict(src=["MT@270-360", "MT@330-396"], label="#1 MOUSE TREK", cap="LA ÚLTIMA DE PARAMOUNT",
      txt="¿Por qué es la número uno? Porque es una despedida. A finales de 1967, los nuevos dueños de Paramount, la compañía Gulf and Western, decidieron cerrar el estudio de animación. Y Mouse Trek, el último Fractured Fable, se estrenó el treinta y uno de diciembre de 1967. Fue la última caricatura del estudio que había hecho a Casper y a Popeye. Y Bakshi, años después, dirigiría películas como El Señor de los Anillos, de 1978."),

 dict(src=["CC@1-30", "MM@15-45"], label="UNA ACLARACIÓN", cap="LOS QUE DEJAMOS FUERA",
      txt="Una aclaración. En 1967, Warner también estrenó varios cortos con Speedy González y el Pato Lucas. Los dejamos fuera de esta lista, porque se apoyan en estereotipos que hoy no queremos repetir. Por eso, de Warner, te trajimos a los dos personajes nuevos de ese año, que casi nadie recuerda."),

 dict(src=["MT@330-396", "CC@300-370"], label=L, cap="",
      txt="Seis caricaturas de 1967. El año de la Expo de Montreal, la de las islas hechas a mano y los cincuenta y cinco millones de visitas. El año del ratón mago, del tigre beatnik, de la última Noveltoon y de la última caricatura de Paramount. ¿Cuál de estas recordabas? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1968."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
