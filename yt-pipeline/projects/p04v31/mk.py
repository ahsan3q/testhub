import json
L = "FARMER AL FALFA · 1915"
S = [
 dict(src=["BP@140-220", "AN@275-340"], label=L, cap="",
      txt="Tenía barba blanca, sombrero de paja y muy mal carácter. Vivía rodeado de gatos, ratones, perros y elefantes que no lo dejaban en paz. Salió en los cines durante cuarenta y un años, antes que Mickey Mouse, antes que Betty Boop y antes que el pájaro loco. Y hoy casi nadie recuerda su nombre. Se llamaba Farmer Al Falfa, el granjero Al Falfa."),
 dict(src=["DO@20-95", "FA@75-150"], label=L, cap="10 DATOS INCREÍBLES",
      txt="Hoy te cuento diez datos increíbles sobre el granjero Al Falfa. Vas a conocer la película que lo hizo nacer, en 1915; la caricatura que inspiró a su creador; el truco que usaban para dibujarlo más rápido; las moralejas absurdas que cerraban sus cortos; la primera caricatura sonora que se estrenó al público, semanas antes que Mickey Mouse; y el día en que la televisión le cambió el nombre."),
 dict(src=["AN@15-90", "BU@20-100"], label="PAUL TERRY", cap="UN POCO DE CONTEXTO",
      txt="Primero, un poco de contexto. Al granjero lo creó Paul Terry, un dibujante nacido en California en 1887. Terry empezó como fotógrafo de noticias y dibujante en periódicos de San Francisco, y en 1910 se mudó a Nueva York. Con los años produjo más de mil trescientas caricaturas, y fundó el estudio Terrytoons, el de Súper Ratón y el de Heckle y Jeckle, de los que ya te hablamos en este canal. Pero su primer personaje famoso fue este granjero."),

 dict(src=["DO@200-280", "BP@230-300"], label="NACIÓ EN 1915", cap="#10",
      txt="Número diez. Nació hace más de cien años. Su primera aparición fue en Down on the Phoney Farm, abajo en la granja falsa, estrenada el doce de octubre de 1915 por la compañía Thanhouser. Era apenas la segunda película animada de Paul Terry. Y su historia era bastante rara para una caricatura de hoy."),
 dict(src=["AN@90-160", "FA@150-220"], label="NACIÓ EN 1915", cap="DOWN ON THE PHONEY FARM",
      txt="El granjero riega la tierra y de inmediato crece una planta que da como fruto una jarra de cerveza. Se la toma y quiere otra. Pero la segunda planta da una copa de vino, con un diablillo al lado. Como no se fía, el granjero le da la copa a su vaca. La vaca se la toma, se pone furiosa y lo persigue por un lago y por las cimas de las montañas. Al final, el granjero se esconde en lo alto de una flor gigante, y la vaca se va sin verlo."),
 dict(src=["BU@100-180", "DO@340-420"], label="NACIÓ EN 1915", cap="41 AÑOS EN LOS CINES",
      txt="Desde ese día, y durante cuarenta y un años, el granjero apareció en una cantidad enorme de cortos, primero mudos y después sonoros. Sobrevivió a casi todos sus competidores de la época del cine mudo, y a muchos de la edad de oro de la animación. Lo que ves en este video son algunas de sus caricaturas de los años veinte y treinta."),

 dict(src=["BP@10-80", "AN@160-245"], label="UN DINOSAURIO LO INSPIRÓ", cap="#9",
      txt="Número nueve. Al granjero lo inspiró, de cierta forma, un dinosaurio. En 1914, Paul Terry vio Gertie el dinosaurio, la famosa caricatura de Winsor McCay, y quedó fascinado con la animación. Mientras seguía trabajando en el periódico, hizo su primera película, Little Herman. Le tomó cuatro meses, y la hizo en la sala de su casa."),
 dict(src=["FA@220-300", "BU@180-260"], label="UN DINOSAURIO LO INSPIRÓ", cap="UNA PRUEBA CON NIÑOS",
      txt="Después le costó mucho venderla. Ningún distribuidor la quería, hasta que en 1915 conoció a Edwin Thanhouser, de la compañía Thanhouser, en New Rochelle, Nueva York. Thanhouser organizó una función de prueba con niños, la prueba salió bien, y aceptó distribuir la película. Ese mismo año, Terry terminó su segunda película: la del granjero y la vaca."),

 dict(src=["DO@420-500", "AF@75-140"], label="SE LO LLEVÓ CONSIGO", cap="#8",
      txt="Número ocho. El granjero era de Terry, y se lo llevó a todas partes. En 1916, Terry entró a trabajar en los estudios Bray, y ahí dirigió y produjo una serie de once películas del granjero. La primera fue Farmer Al Falfa's Cat-Tastrophe, la catástrofe gatuna del granjero. Pero antes de que terminara el año se fue de Bray, y se llevó con él los derechos del personaje."),
 dict(src=["BP@300-318", "AN@15-80"], label="SE LO LLEVÓ CONSIGO", cap="LA GUERRA",
      txt="En 1917 fundó su propia compañía, Paul Terry Productions, e hizo nueve películas más, una de ellas del granjero. Pero entonces cerró su estudio para entrar al ejército de Estados Unidos, y peleó en la Primera Guerra Mundial. Cuando lo dieron de baja, en 1919, supervisó por un tiempo caricaturas para Paramount. Y luego llegó la idea que cambiaría todo."),

 dict(src=["FA@15-75", "BU@12-60"], label="LAS FÁBULAS DE ESOPO", cap="#7",
      txt="Número siete. Su gran éxito fue una serie de fábulas. Al joven guionista Howard Estabrook se le ocurrió hacer caricaturas basadas en las fábulas de Esopo, el antiguo narrador griego. Terry contó después que nunca había oído hablar de Esopo, pero que la idea le pareció buena. El historiador Hal Erickson dice que eso es falso: en esa época, las fábulas se enseñaban en todas las escuelas de Estados Unidos."),
 dict(src=["AN@120-200", "DO@520-600"], label="LAS FÁBULAS DE ESOPO", cap="19 DE JUNIO DE 1921",
      txt="Terry se asoció con Amedee J. Van Beuren y fundó un estudio para la serie. El primer corto, The Goose That Laid the Golden Egg, la gallina de los huevos de oro, se estrenó el diecinueve de junio de 1921, distribuido por Pathé. Solo los primeros eran adaptaciones de verdad de las fábulas. Muy pronto, los cortos se llenaron de gatos, de ratones y de un granjero gruñón. Y así, el granjero vivió su época de mayor fama."),
 dict(src=["AN@275-340", "BP@140-220"], label="LAS FÁBULAS DE ESOPO", cap="MUY POPULARES",
      txt="Los cortos fueron enormemente populares durante los años veinte. Mira este, por ejemplo: Amateur Night on the Ark, noche de aficionados en el arca, de 1923, donde los animales del arca de Noé hacen un concurso de talentos. Y este otro, Barnyard Politics, política de corral, de 1928, donde hay un candidato que pide votos para ser cazador de perros. El granjero era el vecino gruñón de todas esas historias."),

 dict(src=["DO@600-670", "FA@15-75"], label="LAS FÁBULAS DE ESOPO", cap="MILT GROSS",
      txt="Por el estudio de las fábulas pasó gente que después sería famosa. Por ejemplo, el caricaturista Milt Gross, que trabajó un tiempo en la serie como guionista y animador. Y Mannie Davis y John Foster, dos colaboradores de Terry que años después dirigirían sus propias caricaturas. Era una fábrica de cortos que no se detenía nunca: había que sacar uno nuevo cada semana."),
 dict(src=["FA@220-300", "BP@80-140"], label="UN TRUCO PARA IR MÁS RÁPIDO", cap="#6",
      txt="Número seis. Para dibujarlo más rápido, lo partían en dos. Las fábulas se estrenaban cada semana, y eso obligaba a trabajar a toda velocidad. Así que rediseñaron al granjero para simplificar la animación. Su cabeza y sus brazos se dibujaban en una hoja transparente, y el resto del cuerpo, en otra."),
 dict(src=["BU@260-330", "DO@600-670"], label="UN TRUCO PARA IR MÁS RÁPIDO", cap="ANIMACIÓN LIMITADA",
      txt="Así, para que el granjero hablara o moviera los brazos, no había que volver a dibujar el cuerpo entero. Ese truco se adelantó a la llamada animación limitada, la que décadas más tarde usarían las caricaturas de televisión. Paul Terry fue de los primeros en usar el sistema de hojas transparentes, o celdas, y animar por separado las partes del cuerpo. Le gustaban las técnicas que simplificaban el trabajo, y se resistía a las que lo complicaban."),

 dict(src=["FA@230-300", "FA@300-360"], label="UN TRUCO PARA IR MÁS RÁPIDO", cap="ANTI-FAT, 1927",
      txt="Fíjate en este corto, Anti-Fat, de 1927, que podríamos traducir como contra la gordura. Un vendedor flaco y elegante ofrece unas pastillas mágicas para adelgazar, de una caja que dice antifat, antithin: contra la gordura y contra la flacura. Hay un escenario, un letrero de función gratis y una multitud de animales mirando, entre ellos un dinosaurio. Todo dibujado con líneas simples, en blanco y negro, y a toda velocidad."),
 dict(src=["BP@300-318", "FA@300-360"], label="MORALEJAS ABSURDAS", cap="#5",
      txt="Número cinco. Las moralejas no tenían nada que ver. Cada fábula terminaba con una moraleja, como las de Esopo. Pero casi nunca tenía relación con lo que acababas de ver. Mira esta, al final de Barnyard Politics: hace dos mil seiscientos años, Esopo dijo: si se te caen los cuchillos y los tenedores, viene visita. Si te faltan los cuchillos y los tenedores, la visita ya se fue."),
 dict(src=["AN@200-245", "BU@330-390"], label="MORALEJAS ABSURDAS", cap="MÁS GRACIOSAS QUE EL CORTO",
      txt="Otras decían cosas como: anda por ahí buscando pelea y alguien te va a romper la cara. O: el matrimonio es una buena institución, pero ¿quién quiere vivir en una institución? Mannie Davis, que trabajó con Terry, dijo una vez que las moralejas eran más graciosas que la película entera. Y el propio Terry explicó que lo gracioso era justamente que fueran ambiguas."),

 dict(src=["BU@12-60", "AF@150-230"], label="MORALEJAS ABSURDAS", cap="EL FIN DE LAS MORALEJAS",
      txt="Cuando la serie se volvió completamente sonora, en 1929, las moralejas se convirtieron en pequeñas escenas animadas, casi siempre con un gato y un ratón. Pero a principios de 1930 desaparecieron. Ya no tenía sentido poner un letrero con una frase: ahora los personajes podían hablar."),
 dict(src=["DO@230-300", "AN@90-150"], label="DISNEY QUERÍA SER COMO ÉL", cap="#4",
      txt="Número cuatro. Walt Disney quería ser como él. Según la historia de la serie, Disney admitió que su primera ambición era hacer caricaturas con una calidad comparable a las de Paul Terry. Hoy suena extraño, pero a principios de los años veinte, las fábulas de Terry eran de las caricaturas más vistas de Estados Unidos."),
 dict(src=["FA@300-360", "BU@100-160"], label="DISNEY QUERÍA SER COMO ÉL", cap="TIFFANY Y WOOLWORTH",
      txt="Los dos estudios tomaron caminos muy distintos. Disney gastaba en color, en sonido y en detalle. Terry prefería trabajar rápido y barato, y su estudio fue lento para pasarse al sonido y al color. Pero logró mantenerlo con ganancias, mientras otros quebraban. Él mismo lo resumió así: Walt Disney es la Tiffany del negocio, la joyería de lujo, y yo soy la Woolworth, la tienda de todo barato."),

 dict(src=["BP@80-140", "DO@340-400"], label="ANTES QUE MICKEY", cap="#3",
      txt="Número tres. Habló antes que Mickey Mouse. Cuando el cine sonoro se puso de moda, Van Beuren, que ya era dueño del estudio, presionó a Terry para que le agregara sonido a las fábulas. Terry pensaba que el sonido solo complicaría el trabajo, pero lo hizo de todos modos. Y la serie cambió de nombre: de fábulas de película a fábulas sonoras."),
 dict(src=["DO@400-470", "BP@220-290"], label="ANTES QUE MICKEY", cap="DINNER TIME, 1928",
      txt="Así nació Dinner Time, la hora de la cena, de 1928, la primera caricatura con sonido sincronizado que se estrenó al público. Y adivina quién salía: el granjero Al Falfa, como un carnicero malhumorado que tenía que defenderse de una jauría de perros hambrientos. Pero el corto no despertó mucho interés, y quedó opacado por Steamboat Willie, de Walt Disney, que llegó a los cines semanas después."),

 dict(src=["BU@260-330", "AN@15-80"], label="ANTES QUE MICKEY", cap="MUDOS HASTA 1930",
      txt="Lo curioso es que, aunque la primera caricatura sonora salió de este estudio, las fábulas mudas siguieron haciéndose por un buen tiempo más. El estudio no dejó de producir cortos sin sonido hasta el estreno de A Bugville Romance, el ocho de junio de 1930, casi dos años después de Dinner Time. Durante un tiempo, el granjero vivió en los dos mundos: el mudo y el sonoro."),
 dict(src=["CS@30-110", "CS@110-190"], label="LA PELEA POR EL GRANJERO", cap="#2",
      txt="Número dos. Hubo una pelea por él. En 1929, Terry y Van Beuren no se pusieron de acuerdo sobre el cambio al sonido, y Terry se fue a fundar su propio estudio, Terrytoons. Van Beuren se quedó con el estudio de las fábulas, y durante casi un año siguió poniendo al granjero en sus cortos. Pero el personaje era de Terry, y Terry amenazó con demandarlo. Después de eso, el granjero desapareció de las películas de Van Beuren."),
 dict(src=["CS@190-270", "SA@100-180"], label="LA PELEA POR EL GRANJERO", cap="TERRYTOONS",
      txt="En Terrytoons, el granjero volvió en 1930 con French Fried, y siguió saliendo hasta 1937. Estas imágenes son de dos de sus cortos sonoros de esa época: A Close Shave, de 1937, donde el granjero tiene una barbería, y Skunked Again, de 1936, donde viaja en dirigible hasta el Polo Norte junto a Kiko, el canguro, y unos zorrillos que van en un remolque, colgados detrás."),
 dict(src=["SA@15-100", "CS@20-100"], label="LA PELEA POR EL GRANJERO", cap="DE VUELTA EN NEW ROCHELLE",
      txt="La primera caricatura de Terrytoons fue Caviar, de 1930. Al principio las distribuía Educational Pictures, y desde 1937, la Twentieth Century Fox. Y hay una coincidencia bonita: en 1932, Terry mudó su estudio a New Rochelle, Nueva York, la misma ciudad donde estaba la compañía Thanhouser, la que había comprado sus primeras películas, la del granjero y la vaca incluida."),
 dict(src=["SA@180-260", "CS@270-350"], label="LA PELEA POR EL GRANJERO", cap="UN RETIRO A MEDIAS",
      txt="Después, el granjero casi se jubiló. Pero nunca desapareció del todo. Apareció como personaje secundario en las dos primeras caricaturas de Heckle y Jeckle, en 1946, y protagonizó Uranium Blues, en 1956. Para entonces, su creador ya había vendido su estudio y su biblioteca de películas a la cadena CBS, en 1955, por cinco millones de dólares, y se había retirado."),

 dict(src=["SA@260-340", "BU@20-90"], label="LA TELEVISIÓN LE CAMBIÓ EL NOMBRE", cap="#1",
      txt="Y el número uno. La televisión le cambió el nombre. A principios de los años cincuenta, al granjero empezaron a llamarlo Farmer Gray, el granjero Gray. El nombre probablemente se lo puso Fred Sayles, el presentador de Junior Frolics, un programa infantil diario de la estación WATV de Newark, en Nueva Jersey. Sayles también les puso nombre a otros personajes que nunca lo habían tenido: el burro Bumpy, los gatos Casper y Bad Mike, y los ratones Marty y Millie."),
 dict(src=["AN@200-245", "DO@20-80"], label="LA TELEVISIÓN LE CAMBIÓ EL NOMBRE", cap="FARMER GRAY",
      txt="Las historietas de Terrytoons de mediados de los cincuenta también lo llamaron Farmer Gray por un tiempo, para aprovechar la fama del programa. Pero el cambio no duró: el nombre se usaba un mes sí y otro no, y para finales de los cincuenta volvió para siempre el nombre original. En el otoño de 1958 se estrenó un programa de televisión con sus cortos viejos en blanco y negro: Farmer Al Falfa and his Terrytoon Pals."),
 dict(src=["CS@270-350", "SA@180-260"], label="LA TELEVISIÓN LE CAMBIÓ EL NOMBRE", cap="SUS VOCES",
      txt="Y como pasó tanto tiempo en las pantallas, el granjero tuvo varias voces. Según los registros del personaje, en 1944 se la dio Roy Halee, y en 1959, Tom Morrison. Además, Paul Terry fue el primer gran productor de caricaturas que empaquetó sus películas viejas para venderlas a la televisión. Y así, gracias a la tele, el granjero llegó a una nueva generación de niños que nunca lo habían visto en un cine."),
 dict(src=["FA@150-220", "BP@10-70"], label="LA TELEVISIÓN LE CAMBIÓ EL NOMBRE", cap="HOY",
      txt="Y luego desapareció de la televisión durante décadas. Muchas de sus primeras caricaturas, sobre todo las mudas, terminaron en colecciones de dominio público, como la serie de videos Cartoonal Knowledge, de los años ochenta. Y en 2024 se estrenó en HBO Max The Life and Times of Farmer Al, con una introducción del crítico Leonard Maltin. Era la primera vez que sus caricaturas volvían a la televisión desde los años cincuenta."),

 dict(src=["BU@180-260", "AN@15-80"], label=L, cap="",
      txt="Esos fueron diez datos increíbles sobre el granjero Al Falfa. Un personaje que nació en 1915 con una vaca furiosa, que inspiró a un joven Walt Disney, que se dibujaba en dos partes, que cerraba sus cortos con moralejas absurdas, que habló antes que Mickey Mouse y que la televisión rebautizó como Farmer Gray. ¿Lo conocías? ¿Cuál de estos datos te sorprendió más? Cuéntanos en los comentarios. Y suscríbete, porque en este canal hay muchos más personajes olvidados esperando su historia."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
