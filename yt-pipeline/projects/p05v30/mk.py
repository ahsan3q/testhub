import json
T = 'VOLAR EN LOS AÑOS 50 Y 60'
S = [
 dict(src=['KL@60-300', 'AP@150-210'], label=T, cap='',
      txt='Imagina subir a un avión sin pasar por ningún detector de metales, mientras una azafata con guantes blancos te ofrece una comida servida en vajilla y el pasajero de al lado enciende un cigarrillo. Así era volar en Estados Unidos en los años cincuenta y sesenta. Hoy vamos a recordar doce cosas de aquella época dorada de la aviación que hoy serían impensables.'),
 dict(src=['TW@380-520', 'FT@100-240'], label=T, cap='PELÍCULAS DE LA ÉPOCA',
      txt='Casi todo lo que vas a ver son películas reales de la época: cintas promocionales de aerolíneas como TWA, Pan Am y KLM, películas educativas sobre aeropuertos y hasta un curso de entrenamiento para azafatas. Las aerolíneas las filmaban para presumir lo moderno que era volar, y hoy son una ventana a un mundo que ya desapareció.'),
 # 1 enfermera
 dict(src=['ST@0-160', 'TW@560-700'], label='#1 LA AZAFATA ENFERMERA', cap='ELLEN CHURCH, 1930',
      txt='Número uno: la azafata que tenía que ser enfermera. La primera mujer sobrecargo de la historia fue Ellen Church, una enfermera titulada de Iowa que además sabía pilotar. Quería ser piloto comercial, pero ese trabajo no estaba abierto a las mujeres. Así que propuso otra idea: poner enfermeras a bordo para calmar el miedo del público a volar.'),
 dict(src=['ST@160-330', 'SC@100-260'], label='#1 LA AZAFATA ENFERMERA', cap='15 DE MAYO DE 1930',
      txt='La empresa Boeing Air Transport, antecesora de United Airlines, aceptó. El quince de mayo de 1930, Church despegó en un Boeing 80A para un vuelo de veinte horas entre Oakland y Chicago, con trece escalas y catorce pasajeros. Sus compañeras, a las que la empresa llamaba las chicas del cielo, también ayudaban a cargar equipaje, a poner combustible y hasta a empujar el avión hasta el hangar.'),
 # 2 requisitos
 dict(src=['ST@160-240', 'SJ@160-330'], label='#2 REQUISITOS IMPOSIBLES', cap='1936: DE 45 A 53 KILOS',
      txt='Número dos: los requisitos para ser azafata. En 1936, el New York Times describía lo que se pedía: chicas menudas, de entre cuarenta y cinco y cincuenta y tres kilos, de un metro cincuenta y dos a un metro sesenta y dos de estatura y de veinte a veintiséis años de edad. Además, debían pasar un examen médico riguroso cuatro veces al año.'),
 dict(src=['SJ@330-520', 'ST@380-540'], label='#2 REQUISITOS IMPOSIBLES', cap='SOLTERAS, SIN EXCEPCIÓN',
      txt='Treinta años después, en 1966, un anuncio de Eastern Airlines pedía mujeres solteras, graduadas de secundaria y con buena vista sin anteojos. En Estados Unidos las azafatas tenían que ser solteras y las despedían si se casaban. También perdían el empleo al cumplir treinta y dos o treinta y cinco años, según la aerolínea, o si subían de peso más allá de lo permitido.'),
 dict(src=['SJ@520-680', 'LH@600-700'], label='#2 REQUISITOS IMPOSIBLES', cap='1968: ILEGAL',
      txt='Las propias azafatas pelearon contra esas reglas. Fueron de las primeras en presentar quejas ante la nueva comisión federal de igualdad en el empleo, y en 1968 esa comisión declaró ilegales los límites de edad. En 1971, el caso Diaz contra Pan Am obligó a todas las aerolíneas a contratar también hombres, y la prohibición de casarse desapareció de toda la industria en los años ochenta.'),
 dict(src=['SJ@330-440', 'ST@330-470'], label='#2 REQUISITOS IMPOSIBLES', cap='RUTH CAROL TAYLOR, 1958',
      txt='Esas reglas afectaron a pioneras como Ruth Carol Taylor, la primera azafata afroamericana de Estados Unidos. Fue contratada en diciembre de 1957, y el once de febrero de 1958 trabajó en un vuelo de Mohawk Airlines entre Ithaca y Nueva York. Pero menos de seis meses después la dejaron ir, por la prohibición de casarse que entonces era común en la aerolínea.'),
 # 3 fumar
 dict(src=['KL@430-500', 'LH@840-895'], label='#3 FUMAR A BORDO', cap='CENICEROS EN CADA ASIENTO',
      txt='Número tres: fumar dentro del avión. Durante décadas, encender un cigarrillo en pleno vuelo era algo completamente normal. En 1969, el defensor de los consumidores Ralph Nader fue de los primeros en pedir que se prohibiera, y los sindicatos de azafatas lo apoyaron. Pero las tabacaleras y las propias aerolíneas pelearon contra cualquier regla.'),
 dict(src=['KL@500-600', 'TW@560-700'], label='#3 FUMAR A BORDO', cap='UNITED, 1971',
      txt='En 1971, United Airlines creó una sección de no fumadores, la primera aerolínea en hacerlo. En 1973 se prohibió fumar en los baños de los aviones, después de un accidente posiblemente provocado por un cigarrillo tirado en un basurero. Y en 1976, la junta que regulaba a las aerolíneas prohibió los puros y las pipas a bordo, pero no los cigarrillos.'),
 dict(src=['KL@600-700', 'LH@780-850'], label='#3 FUMAR A BORDO', cap='2000: PROHIBICIÓN TOTAL',
      txt='La prohibición llegó poco a poco. En 1988, las aerolíneas de Estados Unidos dejaron de permitir fumar en los vuelos nacionales de menos de dos horas. En febrero de 1990 la regla se extendió a los vuelos de menos de seis horas, y en el año 2000 a todos los vuelos nacionales e internacionales. Curiosamente, a los pilotos se les siguió permitiendo fumar en la cabina después de 1990.'),
 # 4 seguridad
 dict(src=['AP@230-330', 'TW@120-200'], label='#4 SIN DETECTORES DE METALES', cap='DEL MOSTRADOR AL AVIÓN',
      txt='Número cuatro: no había control de seguridad. Comprabas tu boleto, entregabas tu maleta y caminabas directo hasta el avión. Nadie revisaba tu equipaje de mano ni te pedía pasar por un detector de metales. Esa libertad terminó por una razón muy concreta: una ola de secuestros aéreos como nunca se había visto. El veintiocho de julio de 1961, la FAA ya había prohibido que personas no autorizadas llevaran armas ocultas a bordo.'),
 dict(src=['AP@440-540', 'EB@1-55'], label='#4 SIN DETECTORES DE METALES', cap='326 INTENTOS EN 5 AÑOS',
      txt='El primer secuestro de un avión hacia Cuba ocurrió el primero de mayo de 1961, en un vuelo de Miami a Key West. Según la FAA, en los años sesenta hubo cien intentos de secuestro de aviones estadounidenses. Entre 1968 y 1972 el mundo vivió trescientos veintiséis intentos, uno cada cinco punto seis días, y la mayoría ocurrieron en Estados Unidos.'),
 dict(src=['AP@560-640', 'EA@10-55'], label='#4 SIN DETECTORES DE METALES', cap='5 DE ENERO DE 1973',
      txt='Eran tan frecuentes que la revista Time publicó una pieza de humor titulada Qué hacer cuando llega el secuestrador. En 1971, un hombre conocido como D. B. Cooper secuestró un avión, cobró doscientos mil dólares de rescate y saltó en paracaídas sobre Oregón; nunca fue identificado. Finalmente, la FAA ordenó revisar a todos los pasajeros y su equipaje de mano a partir del cinco de enero de 1973.'),
 # 5 stratocruiser
 dict(src=['SC@100-300', 'SC@300-500'], label='#5 EL BAR BAJO CUBIERTA', cap='BOEING 377, 1949',
      txt='Número cinco: un salón con bar debajo de la cabina. El Boeing 377 Stratocruiser voló por primera vez en julio de 1947 y entró en servicio con Pan Am el primero de abril de 1949. Estaba basado en el bombardero B-29 de la Segunda Guerra Mundial, y su fuselaje tenía forma de ocho, con dos pisos para pasajeros.'),
 dict(src=['SC@500-700', 'SC@700-895'], label='#5 EL BAR BAJO CUBIERTA', cap='14 ASIENTOS EN EL SALÓN',
      txt='En el piso principal cabían hasta cien pasajeros, y por una escalera se bajaba a un salón en la cubierta inferior con lugar para catorce personas más. En los vuelos nocturnos podía configurarse con veintiocho literas para dormir. Era un lujo, pero un lujo caro y poco fiable: sus enormes motores daban muchos problemas, y apenas se construyeron cincuenta y seis.'),
 # 6 constellation
 dict(src=['FT@100-250', 'TW@880-960'], label='#6 LA CONSTELLATION', cap='TRIPLE COLA, 1943',
      txt='Número seis: la Constellation, a la que todos llamaban la Connie. Era un avión de cuatro hélices con una inconfundible triple cola y un fuselaje con forma de delfín. Fue la primera familia de aviones comerciales de uso masivo con cabina presurizada, lo que le permitía volar por encima de casi todo el mal tiempo.'),
 dict(src=['TW@380-560', 'FT@160-250'], label='#6 LA CONSTELLATION', cap='HOWARD HUGHES Y TWA',
      txt='Detrás del avión estaba un nombre famoso: Howard Hughes, el millonario que controlaba TWA. En 1939, a instancias de Hughes, la aerolínea pidió a Lockheed un avión transcontinental para cuarenta pasajeros. La Connie voló por primera vez en enero de 1943, entró en servicio con TWA en 1945, y entre 1943 y 1958 se construyeron ochocientas cincuenta y seis.'),
 # 7 707
 dict(src=['AP@150-210', 'EA@10-55'], label='#7 LLEGA LA ERA DEL JET', cap='26 DE OCTUBRE DE 1958',
      txt='Número siete: la llegada de los aviones a reacción. El británico de Havilland Comet fue el primer avión comercial a reacción en entrar en servicio, en 1952. Pero el que cambió todo fue el Boeing 707: Pan Am comenzó a volarlo con regularidad el veintiséis de octubre de 1958, y a ese avión se le atribuye el inicio de la era del jet.'),
 dict(src=['GT@30-200', 'AP@360-430'], label='#7 LLEGA LA ERA DEL JET', cap='1,010 AVIONES',
      txt='El 707 dominó el transporte de pasajeros durante los años sesenta y siguió siendo común en los setenta, en vuelos nacionales, transcontinentales y sobre el Atlántico. Entre 1958 y 1978 se construyeron mil diez unidades para uso civil.'),
 # 8 comidas
 dict(src=['KL@300-430', 'TW@260-330'], label='#8 COMIDA DE RESTAURANTE', cap='VAJILLA Y MANTELES',
      txt='Número ocho: la comida. En los primeros años de la aviación, los salones de los aviones tenían vajilla fina y manteles blancos. Pan Am es considerada la primera aerolínea en calentar comida a bordo, y su servicio, inspirado en el famoso restaurante Maxim\'s de París, llegó a ser legendario. Su personal de cabina solía ser multilingüe y con estudios universitarios.'),
 dict(src=['KL@600-720', 'SJ@560-640'], label='#8 COMIDA DE RESTAURANTE', cap='1958: LA GUERRA DEL SÁNDWICH',
      txt='Pero en 1958 la asociación internacional de aerolíneas reconoció oficialmente la clase económica, y acordó que en ella solo se podía servir comida sencilla y barata. Así empezó lo que se conoció como la guerra del sándwich: las aerolíneas europeas servían sándwiches abiertos cada vez más elaborados, mientras las norteamericanas se quedaban con el sándwich tradicional.'),
 dict(src=['KL@500-600', 'TW@260-330'], label='#8 COMIDA DE RESTAURANTE', cap='1969: CARRITOS',
      txt='Y la comida fue cambiando con los aviones. A finales de los años veinte, Western Air Express ya servía pollo frito, pastel, fruta y sándwiches entre Los Ángeles y San Francisco. En 1969 llegó el Boeing 747, con capacidad para trescientos sesenta y dos pasajeros y seis cocinas a bordo, y con él aparecieron por primera vez los carritos rodantes que hoy vemos en cada vuelo.'),
 # 9 peliculas
 dict(src=['KL@200-300', 'LH@540-600'], label='#9 PELÍCULAS EN EL AIRE', cap='1921: LA PRIMERA',
      txt='Número nueve: el cine a bordo. La primera película proyectada en un vuelo fue en 1921, en un hidroavión de Aeromarine Airways que daba vueltas sobre Chicago. Pero el cine en el aire no se volvió algo común hasta los años sesenta. En 1961, TWA fue la primera aerolínea en estrenar un largometraje en pleno vuelo, con un sistema de película de dieciséis milímetros.'),
 dict(src=['KL@700-790', 'SJ@440-520'], label='#9 PELÍCULAS EN EL AIRE', cap='AUDÍFONOS DE AIRE, 1963',
      txt='¿Y cómo se escuchaba la película? En 1963 llegaron a TWA los primeros audífonos neumáticos: no tenían cables eléctricos, sino tubos huecos por los que viajaba el sonido, como un estetoscopio. Durante los años sesenta, algunas aerolíneas también reproducían películas desde cintas de video en pequeñas pantallas colgadas sobre los asientos, varias filas de por medio.'),
 # 10 uniformes
 dict(src=['BW@0-27', 'SJ@160-330'], label='#10 UNIFORMES DE DISEÑADOR', cap='BRANIFF, 1965',
      txt='Número diez: los uniformes de alta moda. En 1965, la aerolínea Braniff contrató a la publicista Mary Wells para renovar su imagen, en una campaña conocida como el fin del avión aburrido. Los aviones se pintaron cada uno de un solo color brillante, con quince colores distintos durante los años sesenta, y los uniformes los diseñó el modisto italiano Emilio Pucci.'),
 dict(src=['SJ@200-330', 'BW@0-27'], label='#10 UNIFORMES DE DISEÑADOR', cap='CASCOS ESPACIALES',
      txt='Pucci se inspiró en la era espacial: las azafatas usaban unas burbujas de plástico transparente sobre la cabeza, que Braniff llamaba RainDome, para que la lluvia no les arruinara el peinado entre la terminal y el avión. Otra aerolínea, Pacific Southwest, vistió a sus azafatas con minifalda en los sesenta y con pantalones cortos a principios de los setenta.'),
 # 11 precios
 dict(src=['TW@60-200', 'LH@600-700'], label='#11 PRECIOS FIJADOS POR EL GOBIERNO', cap='LA CAB, DESDE 1938',
      txt='Número once: no existían las ofertas. Desde la ley de aeronáutica civil de 1938, una agencia federal, la Junta de Aeronáutica Civil, controlaba con mano dura la industria: decidía qué rutas volaba cada aerolínea y regulaba los precios. Eso limitaba la competencia, pero también daba estabilidad a las aerolíneas y garantizaba vuelos a ciudades pequeñas que de otro modo se habrían quedado sin servicio.'),
 dict(src=['LH@700-780', 'AP@560-640'], label='#11 PRECIOS FIJADOS POR EL GOBIERNO', cap='24 DE OCTUBRE DE 1978',
      txt='Durante décadas, los economistas criticaron que esa regulación hacía todo más caro e ineficiente. El veinticuatro de octubre de 1978, el presidente Jimmy Carter firmó la ley de desregulación de las aerolíneas, que eliminó el control de precios y abrió el mercado a nuevas empresas. La junta reguladora desapareció por completo en 1985, y volar dejó de ser un lujo para unos pocos.'),
 # 12 pan am
 dict(src=['GT@200-400', 'SJ@560-680'], label='#12 PAN AM, EL SÍMBOLO', cap='KEY WEST - LA HABANA, 1927',
      txt='Número doce: Pan Am, la aerolínea que fue símbolo de toda una época. Nació en 1927 con vuelos de correo y pasajeros entre Key West, en Florida, y La Habana, en Cuba. Bajo el mando de Juan Trippe compró una flota de hidroaviones y se expandió primero por América Central y del Sur, y luego cruzó el Atlántico y el Pacífico.'),
 dict(src=['GT@400-600', 'SC@200-400'], label='#12 PAN AM, EL SÍMBOLO', cap='JUAN TRIPPE',
      txt='Un dato curioso: a pesar de su nombre, Juan Trippe no tenía ascendencia hispana. Su nombre venía del segundo esposo de su abuela materna, un acaudalado colono irlandés de Venezuela llamado Juan Terry, y Trippe lo usaba a su favor al negociar con los líderes de América Latina. En junio de 1947, Pan Am inició el primer vuelo regular alrededor del mundo.'),
 dict(src=['GT@600-890', 'AP@150-210'], label='#12 PAN AM, EL SÍMBOLO', cap='4 DE DICIEMBRE DE 1991',
      txt='Pan Am fue durante buena parte del siglo veinte la mayor aerolínea internacional del mundo, y fue pionera en los aviones gigantes y en los sistemas de reservaciones por computadora. Pero a mediados de los setenta empezaron los problemas, y la competencia que llegó con la desregulación de 1978 la golpeó duro. Dejó de volar el cuatro de diciembre de 1991.'),
 # cierre
 dict(src=['KL@60-200', 'SJ@440-520'], label=T, cap='',
      txt='Azafatas que tenían que ser enfermeras, solteras y menores de treinta y cinco, ceniceros en cada asiento, cero detectores de metales, un bar debajo de la cabina, la triple cola de la Connie, el rugido del primer 707, comidas de restaurante, películas con audífonos de tubo, uniformes de Pucci y precios fijados por el gobierno. Así era volar en los años cincuenta y sesenta.'),
 dict(src=['GT@200-400', 'TW@880-960'], label=T, cap='',
      txt='¿Llegaste a volar en aquella época, o tus padres te contaron cómo era? ¿Te habría gustado subir a un Stratocruiser con bar en el piso de abajo? Cuéntanos en los comentarios. Y si te gustó este viaje a los días dorados de la aviación, suscríbete para más recuerdos de la América que recordamos.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
