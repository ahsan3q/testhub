import json
T = 'LOS ADOLESCENTES DE LOS AÑOS 50'
S = [
 (T,'',['SG@30-120','MM@40-120'],
  'Imagina un sábado por la tarde en los años cincuenta: una fuente de sodas llena de muchachos, una rocola sonando en la esquina, faldas amplias, zapatos de dos colores y una radio que cabía en el bolsillo. Fue la primera época en que los adolescentes tuvieron un mundo propio. Hoy vamos a recordar doce cosas de los adolescentes de los años cincuenta que ya desaparecieron.'),
 (T,'PELÍCULAS DE LA ÉPOCA',['DD@30-120','BD@30-120'],
  'Casi todo lo que vas a ver son películas reales de aquellos años: cortos que se proyectaban en las escuelas para enseñar a los jóvenes cómo vestirse, cómo comportarse y cómo invitar a alguien a salir. Hoy nos parecen ingenuas, pero muestran cómo los adultos veían a una generación que estaba cambiando todo.'),
 # 1 teenager / Seventeen
 ('#1 EL NACIMIENTO DEL ADOLESCENTE','SEVENTEEN, 1944',['MM@120-210','SG@120-210'],
  'Número uno: el nacimiento del adolescente como público propio. En septiembre de 1944 apareció en Nueva York la revista Seventeen, fundada por el editor Walter Annenberg a partir de una idea de Helen Valentine. Su nombre venía de una novela de Booth Tarkington, y al principio quería que las chicas fueran trabajadoras y ciudadanas modelo.'),
 ('#1 EL NACIMIENTO DEL ADOLESCENTE','TEENA',['SG@210-300','MM@210-300'],
  'Ese mismo año, en julio de 1944, empezó la tira cómica Teena, de la dibujante Hilda Terry, sobre la vida de una adolescente típica. La revista la usó para explicarles a los anunciantes cómo eran las chicas de esa edad. Entre 1945 y 1946, Seventeen encuestó a sus lectoras, y se volvió una guía para los fabricantes que querían venderles a los jóvenes.'),
 ('#1 EL NACIMIENTO DEL ADOLESCENTE','UN NUEVO MERCADO',['MM@300-390','SG@300-390'],
  'Fue en esa época cuando nació la idea del adolescente como un grupo distinto, con sus propios gustos y su propia moda. Y Seventeen ayudó a convertir a los adolescentes en consumidores de la cultura popular. En los años cincuenta, todo un mundo de ropa, música y entretenimiento empezó a fabricarse pensando en ellos.'),
 # 2 social guidance films
 ('#2 LAS PELÍCULAS DE GUÍA','CÓMO COMPORTARSE',['DD@120-210','HP@30-120'],
  'Número dos: las películas de guía social. Durante la Segunda Guerra Mundial, el gobierno de Estados Unidos produjo películas para formar actitudes, y después de la guerra el género llegó a los salones de clase. Desde finales de los cuarenta hasta principios de los setenta, fueron parte de la vida escolar de millones de jóvenes.'),
 ('#2 LAS PELÍCULAS DE GUÍA','TRES MIL PELÍCULAS',['HP@120-210','BD@120-210'],
  'Había películas sobre modales, citas, higiene, buena salud, manejo seguro y responsabilidad cívica. Las hacían productoras como Coronet Instructional Films, Centron o Encyclopædia Britannica Films. El escritor Ken Smith, en su libro de 1999 sobre el tema, calculó que se hicieron alrededor de tres mil películas de este tipo entre 1945 y 1970.'),
 ('#2 LAS PELÍCULAS DE GUÍA','PRIMERA CITA, 1953',['BD@210-300','BD@300-390'],
  'Esta, por ejemplo, se llama Beginning to Date, empezando a salir, de 1953. Cuenta la historia de un muchacho inseguro que acaba de llegar a la edad de las citas y aprende a planear y disfrutar una salida, con una chica que es por lo menos un pie más alta que él. Y en el papel del entrenador de natación aparece el famoso escritor Studs Terkel.'),
 # 3 going steady
 ('#3 SALIR EN SERIO','GOING STEADY',['GS@30-120','DD@210-300'],
  'Número tres: salir en serio, o going steady. Antes de la Segunda Guerra Mundial, los estudiantes solían salir con varias personas, y tener muchas citas era señal de popularidad. Pero durante la guerra todo cambió, y en los años cincuenta la costumbre de tener una pareja fija se volvió lo normal en las preparatorias y universidades.'),
 ('#3 SALIR EN SERIO','EL ANILLO Y EL BRAZALETE',['GS@120-210','GS@210-300'],
  'Salir en serio solía anunciarse con un objeto: las parejas intercambiaban brazaletes de identificación o anillos de amistad, y los universitarios le daban a la chica el pin de su fraternidad. Según un estudio de los años cincuenta, tres de cada cuatro chicas y más de la mitad de los chicos de los últimos grados ya habían salido en serio, muchos por un año o más.'),
 ('#3 SALIR EN SERIO','UN PROBLEMA NACIONAL',['GS@300-390','GS@390-480'],
  'A los adultos no les gustaba nada. Un libro de 1951 llamó a esta costumbre un problema nacional, y la columnista Dorothy Dix escribió que tenía todo lo malo del matrimonio y ninguna de sus ventajas. En 1959, la revista Ladies Home Journal publicó un artículo titulado: si no sales en serio, eres diferente. Para los años setenta, la expresión ya casi no se usaba.'),
 # 4 soda fountain
 ('#4 LA FUENTE DE SODAS','EL SODA JERK',['RR@100-190','CK@30-120'],
  'Número cuatro: la fuente de sodas. Era un pequeño mostrador, muchas veces dentro de una farmacia o una dulcería, donde un empleado llamado soda jerk preparaba bebidas con agua carbonatada y jarabes, helados y a veces comidas ligeras. Las fuentes de sodas también eran un lugar para reunirse con los vecinos y enterarse de las noticias.'),
 ('#4 LA FUENTE DE SODAS','SU MEJOR ÉPOCA',['CK@120-210','RR@190-260'],
  'Las fuentes de sodas llegaron a su mejor momento en los años cuarenta y cincuenta. Estaban en farmacias, heladerías, tiendas de todo a diez centavos, tiendas departamentales y hasta en las estaciones de tren. Muchas crecieron hasta convertirse en barras de almuerzo, donde se servían sodas con helado, sundaes y egg creams.'),
 ('#4 LA FUENTE DE SODAS','EL FINAL',['CK@210-300','CK@300-390'],
  'Pero en 1950 la cadena de farmacias Walgreens empezó a abrir tiendas de autoservicio, y eso inició el declive de las fuentes de sodas. Luego llegaron la cultura del automóvil, los suburbios, los restaurantes para comer en el auto y los puestos de helados como Dairy Queen. Las tiendas cambiaron a las máquinas expendedoras de latas, y el mostrador con su soda jerk desapareció.'),
 # 5 jukebox
 ('#5 LA ROCOLA','JUKEBOX',['RR@30-120','TD@60-130'],
  'Número cinco: la rocola. La primera máquina de discos que funcionaba con monedas se instaló en 1889 en el Palais Royal Saloon de San Francisco. Y la palabra jukebox empezó a usarse en Estados Unidos hacia 1940; venía de los juke joints, y del término gullah juke, que significa escandaloso. Por eso, durante años, los fabricantes evitaron usar ese nombre.'),
 ('#5 LA ROCOLA','WURLITZER, SEEBURG, ROCK-OLA',['TD@130-200','RR@120-210'],
  'Las rocolas fueron más populares de los años cuarenta a mediados de los sesenta, sobre todo en los cincuenta, con marcas como Wurlitzer, Seeburg, Rock-Ola y AMI. A mediados de los cuarenta, tres cuartas partes de los discos que se producían en Estados Unidos iban a parar a rocolas. Y había pequeñas cajas en las mesas para elegir canciones sin levantarse.'),
 ('#5 LA ROCOLA','EL FIN DE LA LISTA',['TD@200-270','RR@210-300'],
  'En los cincuenta, la revista Billboard publicaba una lista de las canciones más tocadas en las rocolas. Pero para 1959 la popularidad de la rocola ya había bajado tanto que Billboard dejó de publicarla. Hoy, las rocolas clásicas son piezas de colección, y en 2016 al menos dos empresas seguían fabricando modelos con ese estilo.'),
 # 6 45 rpm
 ('#6 EL DISCO DE 45','31 DE MARZO DE 1949',['R2@30-120','RR@300-390'],
  'Número seis: el disco de cuarenta y cinco revoluciones. RCA Victor lo lanzó el 31 de marzo de 1949: un disco de siete pulgadas, más pequeño, más resistente y con mejor sonido que los viejos discos de setenta y ocho, que eran de goma laca. Tenía una canción por cada lado, el lado A y el lado B.'),
 ('#6 EL DISCO DE 45','DE COLORES',['R2@120-210','RR@390-480'],
  'Al principio, RCA sacó sus discos de siete pulgadas en distintos colores según el género musical, para que cada cliente encontrara fácilmente lo que le gustaba. Pero la novedad duró poco, y para 1952 todos los sencillos de RCA ya se fabricaban en vinilo negro. A principios de los cincuenta, todos los grandes sellos de Estados Unidos ya hacían discos de siete pulgadas.'),
 ('#6 EL DISCO DE 45','EL FORMATO DE LOS JÓVENES',['R2@210-300','TD@270-340'],
  'El disco de cuarenta y cinco era el formato de las rocolas y el preferido de los jóvenes en los cincuenta y sesenta. Según el New York Times, su mejor año fue 1974, con doscientos millones vendidos. Después vinieron los casetes y los discos compactos, y el pequeño disco con el agujero grande en el centro se volvió cosa de coleccionistas.'),
 # 7 sock hop
 ('#7 EL SOCK HOP','BAILAR EN CALCETINES',['TD@340-410','R2@300-390'],
  'Número siete: el sock hop, el baile en calcetines. Era un baile informal, pero organizado oficialmente, para adolescentes, con música popular. El nombre venía de una regla muy práctica: los bailarines tenían que quitarse los zapatos para no rayar el piso barnizado del gimnasio de la escuela. Por eso todos bailaban en calcetines.'),
 ('#7 EL SOCK HOP','DESDE 1943',['TD@410-480','R2@390-480'],
  'Ya en 1943 había bailes anunciados como sock hops, y la Cruz Roja Juvenil los organizaba para reunir fondos durante la guerra. Se hacían en el gimnasio o en la cafetería de la escuela, con discos de vinilo y a veces con un disc jockey o una banda en vivo. Con los años, los hops quedaron asociados con los cincuenta y con el primer rock and roll.'),
 ('#7 EL SOCK HOP','AT THE HOP',['TD@480-550','R2@480-570'],
  'En 1957, el grupo Danny and the Juniors lanzó la canción At the Hop, que mencionaba muchos de los bailes de moda en esas fiestas. Después, cuando se popularizaron los tenis y otros zapatos de interior, la costumbre de quitarse los zapatos se perdió, y la palabra se empezó a usar para cualquier baile informal de adolescentes.'),
 # 8 American Bandstand
 ('#8 AMERICAN BANDSTAND','FILADELFIA, 1952',['TD@550-620','RR@480-570'],
  'Número ocho: bailar frente a la televisión. En 1952 empezó en Filadelfia un programa local llamado Bandstand, en el canal WFIL. Al principio pasaba cortos musicales, y desde octubre de 1952 mostraba a adolescentes bailando en el estudio las canciones de moda. En 1956 el conductor Bob Horn fue despedido, y el puesto quedó en manos de Dick Clark.'),
 ('#8 AMERICAN BANDSTAND','20 MILLONES',['TD@620-690','RR@570-660'],
  'El 5 de agosto de 1957, la cadena ABC lo transmitió a todo el país con el nombre de American Bandstand. Se emitía en vivo por las tardes entre semana, y para 1959 tenía unos veinte millones de espectadores. Fue un éxito de audiencia de 1957 a 1979, y se mudó de Filadelfia a Los Ángeles en 1964.'),
 ('#8 AMERICAN BANDSTAND','LA OTRA HISTORIA',['RR@660-750','TD@690-760'],
  'Pero tuvo un lado oscuro. Desde 1954 los productores limitaron en la práctica la entrada de jóvenes negros al estudio, y según la revisión de las grabaciones, el público siguió siendo casi solo blanco hasta la mudanza a Los Ángeles. Aun así, el programa presentó a artistas negros, y duró hasta 1989.'),
 # 9 poodle skirt
 ('#9 LA FALDA DE PERRITO','1947',['R2@570-660','SG@390-480'],
  'Número nueve: la falda de perrito, o poodle skirt. Era una falda amplia de fieltro de un solo color, con un dibujo aplicado, casi siempre un perro poodle. La creó en 1947 Juli Lynne Charlot, que necesitaba una falda para Navidad y, con poco dinero y sin saber coser bien, la hizo ella misma de fieltro, en una sola pieza.'),
 ('#9 LA FALDA DE PERRITO','LA PRIMERA MODA ADOLESCENTE',['R2@660-750','MM@390-480'],
  'Su primer diseño de perros tenía tres perros salchicha, cada uno con su personalidad, porque Charlot quería que sus faldas contaran historias. La falda se volvió tan popular entre las chicas que en 1952 ya había catálogos por correo dedicados solo a ellas. Se le ha llamado la primera moda adolescente, y era perfecta para bailar.'),
 # 10 transistor radio
 ('#10 LA RADIO DE BOLSILLO','REGENCY TR-1, 1954',['SG@480-570','CK@390-480'],
  'Número diez: la radio de transistores. Bell Labs fabricó el primer transistor funcional en 1947, pero era caro. En 1954 Texas Instruments buscó a un fabricante de radios para usar sus transistores, y ninguno de los grandes quiso. Aceptó una pequeña empresa de Indianápolis, y el 18 de octubre de 1954 anunció la Regency TR-1, la primera radio de transistores comercial.'),
 ('#10 LA RADIO DE BOLSILLO','LA MÚSICA EN EL BOLSILLO',['SG@570-660','CK@600-690'],
  'La TR-1 salió a la venta en noviembre de 1954 en Nueva York y Los Ángeles. Tenía solo cuatro transistores, y su sonido recibió malas críticas, pero cabía en la mano. En 1957 llegó la Sony TR-63, más pequeña y barata, y la radio de transistores se convirtió en el aparato de comunicación más popular de los sesenta y setenta.'),
 # 11 hot rod
 ('#11 LOS HOT RODS','AUTOS HECHOS EN CASA',['CH@40-120','CH@120-210'],
  'Número once: los hot rods. Eran autos, casi siempre estadounidenses, reconstruidos con motores más potentes para ganar velocidad. Aparecieron a finales de los años treinta en el sur de California, donde se corría en lagos secos al noreste de Los Ángeles. Después de la guerra, los aficionados corrían en pistas de aeropuertos militares abandonados.'),
 ('#11 LOS HOT RODS','HOT ROD, 1948',['CH@210-300','CH@300-390'],
  'En 1948 nació la revista Hot Rod, y en 1951 se fundó la Asociación Nacional de Hot Rods, para sacar las carreras de aceleración de las calles y llevarlas a lugares controlados. Los hot rods se volvieron parte de la cultura juvenil y de grupos como los greasers, y llegaron a la música, al cine y al diseño.'),
 ('#11 LOS HOT RODS','COOL HOT ROD, 1953',['CH@390-480','CH@480-570'],
  'Estas imágenes son de Cool Hot Rod, una película de 1953 narrada por un adolescente, que muestra cómo un club de hot rods promovía el manejo seguro, con reglas estrictas y carreras solo en pistas de aceleración. Muchos hot rods de los cincuenta usaban el motor Ford flathead V8, y más tarde el Chrysler FirePower, conocido como el primer hemi. Hoy hay toda una corriente de constructores que vuelven al estilo tradicional de aquellos años.'),
 # 12 comics code
 ('#12 LOS CÓMICS BAJO SOSPECHA','1954',['HP@210-300','SG@660-750'],
  'Número doce: los cómics bajo sospecha. En 1954, en plena alarma por la delincuencia juvenil, el Senado celebró audiencias sobre el tema, y el psiquiatra Fredric Wertham publicó su libro La seducción del inocente, que culpaba a los cómics. Muchos pedían que el gobierno los regulara.'),
 ('#12 LOS CÓMICS BAJO SOSPECHA','EL SELLO DEL CÓDIGO',['HP@300-390','MM@480-570'],
  'Para evitarlo, en septiembre de 1954 las editoriales formaron la Comics Code Authority, que revisaba cada número y le ponía su sello si cumplía las reglas. Prohibía, por ejemplo, las palabras horror o terror en los títulos. Sin el sello, era difícil que un cómic llegara a los puestos. El código perdió fuerza con los años, y desapareció en 2011.'),
 # bonus Alan Freed
 ('BONUS: EL ROCK AND ROLL','ALAN FREED',['RR@750-840','R2@750-840'],
  'Y un bonus: el rock and roll. El 11 de julio de 1951, el disc jockey Alan Freed empezó a poner discos de rhythm and blues en la radio WJW de Cleveland, y popularizó la expresión rock and roll. El 21 de marzo de 1952 organizó el Moondog Coronation Ball, considerado el primer gran concierto de rock and roll, que se suspendió por exceso de público.'),
 ('BONUS: EL ROCK AND ROLL','ROCK, ROCK, ROCK, 1956',['R2@840-895','RR@840-895'],
  'En 1954 Freed se mudó a la radio WINS de Nueva York, y llevó a jóvenes blancos y negros a escuchar la misma música. Estas imágenes son de Rock, Rock, Rock, de 1956, una película en la que Freed aparece como él mismo, y donde dice que el rock and roll es un río de música que ha absorbido muchas corrientes.'),
 # epilogue
 (T,'',['DD@300-390','GS@480-570'],
  'La revista Seventeen, las películas de guía, salir en serio, la fuente de sodas, la rocola, el disco de cuarenta y cinco, el sock hop, American Bandstand, la falda de perrito, la radio de bolsillo, los hot rods y el sello de los cómics. Los adolescentes de los cincuenta inventaron una forma de ser joven que todavía nos acompaña.'),
 (T,'',['DD@390-480','BD@390-480'],
  '¿Cuál de estas cosas viviste tú, o te contaron tus padres o tus abuelos? ¿Bailaste alguna vez en calcetines o pusiste una moneda en una rocola? Cuéntanos en los comentarios. Y si te gustó este viaje a los días dorados de América, suscríbete para no perderte el próximo.'),
]
out = [dict(src=s, label=l, cap=c, txt=t) for (l, c, s, t) in S]
json.dump(out, open('script.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), sum(len(s['txt'].split()) for s in out))
