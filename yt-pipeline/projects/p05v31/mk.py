import json
T = 'VIAJAR EN AUTO EN LOS 50 Y 60'
R = json.load(open('ranges.json'))   # seg index -> [src, src]
S = [
 dict(label=T, cap='',
      txt='Imagina subir a la familia entera al auto, sin cinturones de seguridad, con un mapa de papel que te regalaron en la gasolinera, y salir a recorrer el país por una carretera de dos carriles llena de letreros con rimas. Así eran los viajes por carretera en Estados Unidos en los años cincuenta y sesenta. Hoy vamos a recordar doce cosas de aquellos viajes que ya desaparecieron.'),
 dict(label=T, cap='PELÍCULAS DE LA ÉPOCA',
      txt='Casi todo lo que vas a ver son películas reales de la época: películas caseras filmadas por familias en sus vacaciones, cortos educativos sobre cómo manejar, películas promocionales de la industria del automóvil y comerciales de televisión de entonces. Son una ventana a un mundo donde el auto era el centro de la vida familiar y el viaje era tan importante como el destino.'),
 # 1
 dict(label='#1 EL EMPLEADO DE LA GASOLINERA', cap='SERVICIO COMPLETO',
      txt='Número uno: el empleado de la gasolinera. En aquellos años no te bajabas a cargar gasolina. Llegabas y un empleado uniformado salía a atenderte. Eso se llamaba servicio completo: el encargado operaba la bomba, limpiaba el parabrisas y muchas veces revisaba el nivel de aceite y la presión de las llantas, y luego te cobraba.'),
 dict(label='#1 EL EMPLEADO DE LA GASOLINERA', cap='',
      txt='Las grandes marcas competían por ofrecer el mejor servicio, y sus comerciales presumían a empleados impecables, casi como soldados de la atención al cliente. Hoy esa escena es casi un recuerdo. La gran mayoría de las gasolineras del país pasaron al autoservicio, y quien maneja tiene que bajarse, pagar y cargar el tanque por su propia cuenta.'),
 # 2
 dict(label='#2 LOS MAPAS GRATIS', cap='CORTESÍA DE LA GASOLINERA',
      txt='Número dos: los mapas de carretera gratis. Antes del GPS y de los teléfonos inteligentes, el copiloto viajaba con un mapa de papel desplegado sobre las piernas. Y lo mejor es que no costaba nada. Las gasolineras los regalaban como cortesía para atraer clientes, con el logotipo de la compañía petrolera impreso en la portada.'),
 dict(label='#2 LOS MAPAS GRATIS', cap='CERCA DE 8 MIL MILLONES',
      txt='Tres empresas, Rand McNally, Gousha y General Drafting, imprimieron la mayor parte de los cerca de ocho mil millones de mapas gratuitos que se repartieron en las gasolineras estadounidenses entre más o menos 1920 y 1980. La costumbre se redujo mucho en los años setenta, y doblar un mapa de vuelta a su forma original se volvió una habilidad perdida.'),
 # 3
 dict(label='#3 LAS ESTAMPILLAS VERDES', cap='S&H GREEN STAMPS',
      txt='Número tres: las estampillas verdes. Cada vez que cargabas gasolina o hacías el súper, te daban unas estampillas de la compañía Sperry and Hutchinson, fundada en 1896. Las familias las pegaban en libretitas, y cuando juntaban suficientes, las cambiaban por productos del catálogo: artículos para el hogar y muchos otros premios.'),
 dict(label='#3 LAS ESTAMPILLAS VERDES', cap='35 MILLONES DE CATÁLOGOS',
      txt='La fiebre fue tan grande que durante los años sesenta la compañía emitía más estampillas que el propio servicio postal de Estados Unidos, y repartía treinta y cinco millones de catálogos al año. Pegar estampillas en la mesa de la cocina era casi un pasatiempo familiar, y muchas gasolineras las usaban para ganarse la lealtad de los conductores.'),
 # 4
 dict(label='#4 LOS LETREROS DE BURMA-SHAVE', cap='DESDE 1926',
      txt='Número cuatro: los letreros de Burma-Shave. Burma-Shave era una crema de afeitar sin brocha, lanzada en 1925 por una compañía de Minneapolis. Y su publicidad fue genial: en lugar de un solo cartel, ponían seis letreritos seguidos a la orilla de la carretera, espaciados para que los conductores los leyeran uno tras otro, como una rima en cámara lenta.'),
 dict(label='#4 LOS LETREROS DE BURMA-SHAVE', cap='UNOS 600 VERSOS',
      txt='Los primeros aparecieron en 1926 en la carretera 65, cerca de Lakeville, Minnesota. Al principio los dueños, Allan y Clinton Odell, escribían los versos, y después organizaron concursos con premios en efectivo para que el público los escribiera. Se conocen unas seiscientas series distintas. Pero en 1963 la compañía fue vendida a Philip Morris, y los letreros fueron retirados.'),
 dict(label='#4 LOS LETREROS DE BURMA-SHAVE', cap='LOS VERSOS',
      txt='Uno de los primeros decía, letrero por letrero: aféitate a la manera moderna, sin brocha, sin espuma, sin frotar, tubo grande a treinta y cinco centavos en farmacias, Burma-Shave. Y ya en 1928 tenían sentido del humor: uno presumía que la crema le quitaba la hache a la palabra afeitarse en inglés, y así te hacía ahorrar tiempo y dinero.'),
 # 5
 dict(label='#5 EL MOTEL DE CARRETERA', cap='SAN LUIS OBISPO, 1925',
      txt='Número cinco: el motel de carretera clásico. ¿Sabías que la palabra motel nació en California? En 1925, Arthur Heineman construyó en San Luis Obispo un hospedaje para automovilistas. Quería llamarlo Milestone Motor Hotel, pero el nombre no cabía en el techo. Así que juntó las dos palabras, motor y hotel, y lo llamó Milestone Mo-Tel.'),
 dict(label='#5 EL MOTEL DE CARRETERA', cap='DE LAS CABAÑAS AL MOTEL',
      txt='Antes de los moteles existían los campamentos para turistas y las cortes de cabañas. Cuando las cabañas se unieron bajo un mismo techo nació la corte motorizada, y luego el motel. El motel típico era de un solo piso, con los cuartos abriendo directamente al estacionamiento, así que bajabas las maletas del auto a la puerta en unos segundos.'),
 # 6
 dict(label='#6 EL GRAN LETRERO DE HOLIDAY INN', cap='MEMPHIS, 1952',
      txt='Número seis: el gran letrero de Holiday Inn. Kemmons Wilson, un vecino de Memphis, Tennessee, se llevó una gran decepción durante un viaje familiar a Washington: los hospedajes de carretera eran de muy mala calidad. Así que decidió construir el suyo. El primer Holiday Inn abrió en agosto de 1952 sobre la avenida Summer, que entonces era la carretera principal.'),
 dict(label='#6 EL GRAN LETRERO DE HOLIDAY INN', cap='EL GREAT SIGN',
      txt='El nombre lo propuso su arquitecto, Eddie Bluestein, como broma, en referencia a la película musical Holiday Inn de 1942, con Bing Crosby y Fred Astaire. Y su enorme letrero de carretera, conocido como el Great Sign, se volvió una imagen familiar en las carreteras del país desde los años cincuenta hasta los setenta.'),
 # 7
 dict(label='#7 LA RUTA 66', cap='11 DE NOVIEMBRE DE 1926',
      txt='Número siete: la Ruta 66. Fue establecida el once de noviembre de 1926 y corría desde Chicago, pasando por Misuri, Kansas, Oklahoma, Texas, Nuevo México y Arizona, hasta terminar en Santa Mónica, California. Eran unas dos mil cuatrocientas cuarenta y ocho millas, casi cuatro mil kilómetros, de pueblos, cafeterías y moteles.'),
 dict(label='#7 LA RUTA 66', cap='LA CARRETERA MADRE',
      txt='John Steinbeck la llamó la Carretera Madre en su novela Las uvas de la ira, de 1939, y también se le conocía como la calle principal de América. Para millones de familias de la posguerra, recorrerla era el viaje de sus vidas. Pero las nuevas autopistas interestatales la fueron reemplazando, y en 1985 fue retirada oficialmente del sistema de carreteras federales.'),
 dict(label='#7 LA RUTA 66', cap='LA RUTA MÁS CORTA Y MÁS BONITA',
      txt='El empresario Cyrus Avery fue uno de los que más impulsaron que la ruta uniera Chicago con Los Ángeles, y la defendía como la ruta más corta, la mejor y la más pintoresca. Pero ya en los años cincuenta muchos tramos habían sido rodeados por trazos nuevos y más rápidos, y los pueblos que quedaban a un lado empezaban a perder a sus viajeros.'),
 # 8
 dict(label='#8 EL AUTOCINEMA', cap='6 DE JUNIO DE 1933',
      txt='Número ocho: el autocinema. La idea la patentó Richard Hollingshead, un empresario químico de Camden, Nueva Jersey. Pidió la patente en agosto de 1932 y se la concedieron en mayo de 1933. Su autocinema abrió el seis de junio de 1933 en Pennsauken, Nueva Jersey. Por primera vez podías ver una película sin bajarte del auto.'),
 dict(label='#8 EL AUTOCINEMA', cap='MÁS DE 4.000 EN 1958',
      txt='Su mejor época llegó a finales de los cincuenta y principios de los sesenta, sobre todo en zonas rurales. En 1958 había más de cuatro mil autocines en Estados Unidos. Los intermedios eran un espectáculo propio: caricaturas de hot dogs y refrescos que bailaban para invitarte a pasar a la cafetería, y relojes que contaban los minutos para que empezara la película.'),
 dict(label='#8 EL AUTOCINEMA', cap='TERROR Y CIENCIA FICCIÓN',
      txt='Las películas de terror y de ciencia ficción eran muy populares en el circuito de los autocinemas, y muchas estaban pensadas sobre todo para los adolescentes. Y los propios autocines invitaban a llegar temprano: en uno de estos anuncios de intermedio de la época, la pantalla prometía toda una noche de diversión y un buen lugar para estacionarte si llegabas antes.'),
 dict(label='#8 EL AUTOCINEMA', cap='EL ALTAVOZ EN LA VENTANA',
      txt='El sonido salía de unas bocinas que se colgaban de la ventanilla del auto, conectadas por un cable a un poste. Y muchos conductores olvidaban quitarla al irse: arrancaban y rompían el cable, la ventana o hasta arrancaban el poste completo. Para finales de los años ochenta quedaban menos de doscientos autocinemas funcionando en Estados Unidos y Canadá.'),
 # 9
 dict(label='#9 VIAJAR SIN CINTURÓN', cap='NASH, 1949',
      txt='Número nueve: viajar sin cinturón de seguridad. Hoy parece impensable, pero durante años la mayoría de los autos ni siquiera traían cinturones. Nash fue el primer fabricante estadounidense en ofrecer cinturones como opción de fábrica, en sus modelos de 1949. Pero el público no los quería: después de un año, solo se habían usado unos mil.'),
 dict(label='#9 VIAJAR SIN CINTURÓN', cap='OBLIGATORIOS DESDE 1968',
      txt='En 1959 Volvo introdujo como equipo de serie el cinturón de tres puntos, diseñado por el inventor sueco Nils Bohlin. En Estados Unidos, los fabricantes empezaron a poner anclajes para cinturones en los modelos de 1962, y en 1966 el presidente Lyndon Johnson firmó dos leyes que los hicieron obligatorios en todos los autos de pasajeros a partir de 1968.'),
 dict(label='#9 VIAJAR SIN CINTURÓN', cap='INSEGUROS A CUALQUIER VELOCIDAD',
      txt='Ese cambio llegó después de mucha presión. El abogado Ralph Nader citó estudios sobre accidentes en su libro Inseguros a cualquier velocidad, y el senador Abraham Ribicoff encabezó audiencias en el Congreso. El primero de enero de 1968 entró en vigor la norma federal número 208 sobre los cinturones, y viajar sin ellos empezó a quedar en el pasado.'),
 # 10
 dict(label='#10 LA CAMIONETA FAMILIAR', cap='EL BABY BOOM',
      txt='Número diez: la camioneta familiar, la station wagon. Fue el auto de la familia de los años cincuenta y sesenta. Su producción en Estados Unidos alcanzó los niveles más altos desde los cincuenta hasta los setenta, impulsada por el baby boom. Y a finales de los cincuenta, la madera de verdad de los costados fue reemplazada por vinilo que imitaba la madera.'),
 dict(label='#10 LA CAMIONETA FAMILIAR', cap='EL ASIENTO QUE MIRABA HACIA ATRÁS',
      txt='Pero lo que más recuerdan los niños de esa época es el asiento de la tercera fila, que en muchos modelos iba mirando hacia atrás. General Motors lo usó en la mayoría de sus modelos entre 1959 y 1971. Así, los niños viajaban saludando a los autos que venían detrás. Hoy la camioneta familiar fue reemplazada por las minivans y las camionetas deportivas.'),
 # 11
 dict(label='#11 LAS ALETAS TRASERAS', cap='CADILLAC, 1948',
      txt='Número once: las aletas traseras. A Harley Earl, jefe de diseño de General Motors, se le suele dar el crédito, aunque muchas fuentes dicen que el verdadero creador fue Franklin Hershey. Él se inspiró en el avión P-38, cuyos timones dobles le parecieron una gran idea para la parte trasera de los autos. Las primeras aletas pequeñas aparecieron en el Cadillac de 1948.'),
 dict(label='#11 LAS ALETAS TRASERAS', cap='EL CADILLAC ELDORADO 1959',
      txt='Luego el diseñador de Chrysler Virgil Exner llevó la idea más lejos, y los fabricantes empezaron a competir por aletas cada vez más grandes. Las más extremas llegaron en 1959, con el Cadillac Eldorado, cuyas aletas parecían estabilizadores de avión a reacción con dos luces en forma de bala. A principios de los sesenta empezaron a encogerse, hasta casi desaparecer.'),
 # 12
 dict(label='#12 LA CARRETERA DE DOS CARRILES', cap='29 DE JUNIO DE 1956',
      txt='Número doce: la vieja carretera de dos carriles que pasaba por el centro de cada pueblo. Todo cambió el veintinueve de junio de 1956, cuando el presidente Dwight Eisenhower firmó la ley de autopistas federales. Autorizaba veinticinco mil millones de dólares para construir cuarenta y una mil millas de autopistas interestatales en diez años.'),
 dict(label='#12 LA CARRETERA DE DOS CARRILES', cap='EL CONVOY DE 1919',
      txt='Fue la mayor obra pública de la historia del país hasta ese momento. Algunos biógrafos lo relacionan con una experiencia de juventud de Eisenhower: en 1919 participó en el primer convoy militar que cruzó Estados Unidos por la carretera Lincoln. El viaje fue un caos de puentes rotos y vehículos atascados en el lodo, y demostró que el país necesitaba mejores caminos.'),
 dict(label='#12 LA CARRETERA DE DOS CARRILES', cap='EL FIN DE UNA ÉPOCA',
      txt='Las autopistas hicieron los viajes más rápidos y más seguros, pero también dejaron atrás a muchos pueblos, cafeterías y moteles que vivían de los viajeros. Muchos de los lugares que vimos hoy quedaron a un lado del camino, y hoy son visitados por los nostálgicos que buscan recorrer, aunque sea por un rato, la América de antes.'),
 # bonus
 dict(label='BONUS · VE EL PAÍS EN TU CHEVROLET', cap='DINAH SHORE',
      txt='Y no podemos terminar sin la canción que resumía toda esta época. La cantante Dinah Shore condujo programas de variedades en televisión patrocinados por Chevrolet, y en 1956 empezó a presentar especiales mensuales a todo color en la cadena NBC. Al año siguiente el programa se rebautizó como el Dinah Shore Chevy Show.'),
 dict(label='BONUS · VE EL PAÍS EN TU CHEVROLET', cap='SEE THE USA IN YOUR CHEVROLET',
      txt='Y en sus comerciales cantaba el famoso jingle que invitaba a las familias a ver el país en su Chevrolet. Esa canción era una invitación a hacer exactamente lo que hemos recordado hoy: subir a la familia al auto, abrir el mapa y salir a la carretera, sin prisas, parando en cada gasolinera, motel y autocinema del camino.'),
 dict(label=T, cap='',
      txt='Empleados que te limpiaban el parabrisas, mapas gratis, estampillas verdes, versos de Burma-Shave, moteles de carretera, el gran letrero de Holiday Inn, la Ruta 66, el autocinema, viajar sin cinturón, el asiento que miraba hacia atrás, las aletas traseras y la carretera de dos carriles. Así eran los viajes en auto en los años cincuenta y sesenta.'),
 dict(label=T, cap='',
      txt='¿Llegaste a viajar así, o te lo contaron tus padres o tus abuelos? ¿Cuál de estas doce cosas extrañas más? Cuéntanos en los comentarios. Y si te gustó este viaje a los días dorados de la carretera, suscríbete para más recuerdos de la América que recordamos.'),
]
assert len(S) == len(R), (len(S), len(R))
for s, r in zip(S, R): s['src'] = r
S = [dict(src=s['src'], label=s['label'], cap=s['cap'], txt=s['txt']) for s in S]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
