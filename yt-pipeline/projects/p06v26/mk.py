import json
T = 'TIPOS DE TACOS'
S = [
 dict(src=['S1@1-27', 'MN@31-110'], label=T, cap='',
      txt='Una tortilla caliente, un puñado de carne, cebolla, cilantro y salsa. Parece sencillo, pero en México no existe un solo taco: existen cientos. Cada región, cada ciudad y casi cada esquina tiene su especialidad, su manera de cocinar la carne y hasta su hora del día. Hoy vamos a explicar todos los tipos de tacos.'),
 dict(src=['S18@1-28', 'TI@256-346'], label=T, cap='TODOS LOS TACOS',
      txt='Primero veremos de dónde viene la tortilla y la palabra taco. Luego recorreremos los grandes clásicos: al pastor y su origen libanés, las carnitas de Michoacán, la barbacoa, el suadero, la birria, los tacos de canasta, de cabeza y de lengua. Y terminaremos en la costa, con los tacos de pescado de Baja California y el taco gobernador de Sinaloa.'),
 # tortilla
 dict(src=['TI@78-450', 'TI@436-470'], label='LA TORTILLA', cap='EL MAÍZ',
      txt='Todo empieza con el maíz. Desde hace miles de años, los pueblos de Mesoamérica cocinan el grano con agua y cal, un proceso llamado nixtamalización. La palabra viene del náhuatl. La cal ablanda la cáscara del grano, cambia su sabor y aumenta muchísimo su contenido de calcio. El grano cocido se llama nixtamal.'),
 dict(src=['TI@139-511', 'TI@466-511'], label='LA TORTILLA', cap='EL COMAL',
      txt='El nixtamal se muele hasta formar la masa. Durante siglos, las mujeres lo molieron a mano sobre el metate, una piedra volcánica, como en estas imágenes de Taxco de los años cuarenta. Luego la masa se aplana y se cuece sobre el comal, un disco caliente de barro o metal. Así nace la tortilla de maíz, la base de casi todos los tacos.'),
 dict(src=['MN@486-960', 'TI@481-511'], label='LA TORTILLA', cap='DE HARINA',
      txt='En el norte de México, en cambio, manda la tortilla de harina de trigo, más grande y suave. El trigo llegó con los españoles y se adaptó muy bien a los estados del norte. Por eso, en Sonora o Chihuahua es normal pedir tacos con tortilla de harina, mientras que en el centro y el sur casi siempre son de maíz.'),
 dict(src=['TI@256-300', 'MN@61-110'], label='LA PALABRA TACO', cap='LAS MINAS',
      txt='¿Y de dónde viene la palabra taco? Nadie lo sabe con certeza. El historiador Jeffrey Pilcher propone una teoría interesante: en las minas de plata de México, un taco era una pequeña carga de pólvora envuelta en papel que se metía en la roca para hacerla explotar. Las tortillas enrolladas que comían los mineros se parecían a esas cargas.'),
 dict(src=['TI@301-346', 'MN@61-100'], label='LA PALABRA TACO', cap='TACOS DE MINERO',
      txt='Por eso, según esta teoría, una de las primeras referencias escritas habla de tacos de minero. Una de las primeras menciones del taco como comida aparece en la novela Los bandidos de Río Frío, de Manuel Payno. Es una teoría, no un hecho comprobado. Lo que sí sabemos es que la costumbre de envolver comida en tortilla es muchísimo más antigua que la palabra.'),
 # al pastor
 dict(src=['S1@1-27', 'S2@1-27'], label='AL PASTOR', cap='EL REY',
      txt='Empezamos con el rey de las taquerías: el taco al pastor. Es carne de cerdo marinada en un adobo rojo de chiles secos y achiote, apilada en capas en un asador vertical llamado trompo. El taquero corta láminas finas mientras la carne gira frente al fuego, y casi siempre corona el taco con un trozo de piña.'),
 dict(src=['S3@1-27', 'S14@3-28'], label='AL PASTOR', cap='EL SHAWARMA',
      txt='Pero su historia empieza muy lejos de México. A principios del siglo veinte llegaron a México miles de inmigrantes del Líbano, y muchos se establecieron en Puebla. Traían consigo el shawarma, la carne de cordero asada en un asador vertical, una técnica que en Medio Oriente se usaba desde hacía mucho tiempo.'),
 dict(src=['S14@1-28', 'MN@546-1020'], label='TACOS ÁRABES', cap='PUEBLA',
      txt='En Puebla, esa carne se convirtió en los tacos árabes: carne de cerdo cocinada en trompo y servida en pan árabe, un pan delgado parecido al pan pita, con salsa de chipotle y limón. Varias taquerías poblanas, fundadas por familias libanesas en los años treinta, presumen ser las pioneras. Los tacos árabes siguen siendo una especialidad de Puebla. Y de esa misma técnica, años después, nacería el taco más famoso del país.'),
 dict(src=['S1@2-27', 'MN@31-60'], label='AL PASTOR', cap='CIUDAD DE MÉXICO',
      txt='La versión que hoy conoce todo el mundo tomó forma en la Ciudad de México, y se popularizó en la década de los sesenta. Ahí la carne se cambió por cerdo con adobo de chiles, se sirvió en tortilla de maíz y se le agregó la piña. Dos taquerías capitalinas, El Huequito y El Tizoncito, se disputan el crédito de haberlo inventado.'),
 dict(src=['S2@2-27', 'S18@1-28'], label='AL PASTOR', cap='CON TODO',
      txt='Hoy el pastor es probablemente el taco más pedido de la capital. Se sirve en tortillas pequeñas, con cebolla picada, cilantro, un chorrito de limón y salsa al gusto. Y si pides tacos con todo, eso es exactamente lo que te dan. Un taco nacido de la mezcla de dos culturas que hoy es símbolo de México.'),
 # carnitas
 dict(src=['S4@1-27', 'TI@256-290'], label='CARNITAS', cap='MICHOACÁN',
      txt='Siguiente: las carnitas. Su tierra es Michoacán, y el pueblo de Quiroga se presume como la capital mundial de las carnitas. Se hacen con cerdo, cortado en trozos grandes y cocinado durante horas en su propia manteca, dentro de un enorme cazo de cobre, mientras el carnitero mueve todo con una pala de madera.'),
 dict(src=['S4@2-27', 'MN@646-700'], label='CARNITAS', cap='EL CAZO DE COBRE',
      txt='Muchos de esos cazos vienen de Santa Clara del Cobre, un pueblo michoacano famoso por sus artesanos del cobre. El resultado es una carne suave por dentro y dorada por fuera. En los puestos puedes pedir maciza, que es la carne magra, cuerito, que es la piel, o surtida, un poco de todo. Se acompañan con salsa verde, cebolla y cilantro.'),
 # barbacoa
 dict(src=['S5@1-27', 'TI@571-600'], label='BARBACOA', cap='HIDALGO',
      txt='Ahora, la barbacoa. En el centro de México, sobre todo en Hidalgo y el Estado de México, la barbacoa tradicional es de borrego. La carne se envuelve en pencas de maguey y se cocina toda la noche en un hoyo cavado en la tierra, cubierto con piedras calientes y tierra. Es una cocción lenta, al vapor y con humo.'),
 dict(src=['S5@2-27', 'TI@586-620'], label='BARBACOA', cap='EL CONSOMÉ',
      txt='Debajo de la carne se coloca una olla que recoge los jugos que gotean durante la noche. Con ellos se prepara el consomé, un caldo con garbanzos y arroz que se toma junto a los tacos. Por eso la barbacoa es comida de fin de semana: se compra temprano, en domingo, y se come en familia.'),
 dict(src=['S5@2-27', 'TI@316-346'], label='BARBACOA', cap='LA PALABRA',
      txt='La palabra barbacoa llegó al español desde el Caribe, donde los pueblos taínos la usaban para una estructura de palos sobre la que se asaba o se ahumaba la comida. De ahí también viene la palabra inglesa barbecue. En el norte de México, la barbacoa suele ser de res, y muchas veces de cabeza de res.'),
 # suadero
 dict(src=['S6@1-27', 'MN@61-100'], label='SUADERO', cap='CIUDAD DE MÉXICO',
      txt='El suadero es un taco muy chilango. Es un corte de res delgado, de textura suave, que se cocina lentamente en grasa, en un comal especial con forma de cúpula y un canal alrededor, llamado choricera. En el mismo comal suelen cocinarse longaniza y tripa, todo junto, con la grasa bañando la carne.'),
 dict(src=['S6@2-27', 'S18@3-28'], label='SUADERO', cap='',
      txt='El suadero se parece a las carnitas en su forma de cocinarse, pero es de res. Se pica en trozos pequeños, se sirve en tortillas chiquitas, dobles, y se termina con cebolla, cilantro y salsa. En la Ciudad de México es uno de los tacos más populares de la noche, junto al pastor.'),
 # birria
 dict(src=['S7@1-27', 'TI@616-660'], label='BIRRIA', cap='JALISCO',
      txt='La birria viene de Jalisco. Tradicionalmente es carne de chivo, marinada en una pasta de chiles secos y especias, y cocida lentamente hasta que se deshace. Se sirve en plato hondo con su caldo, o en tacos. Su nombre es un misterio: hay quien dice que viene de la palabra española birria, que significa algo sin valor.'),
 dict(src=['S19@1-28', 'S7@2-27'], label='QUESABIRRIA', cap='TIJUANA',
      txt='En Tijuana, la birria se empezó a hacer con carne de res, más barata y fácil de conseguir. Y ahí nació la quesabirria: tortilla bañada en la grasa roja del guiso, con queso derretido, carne y un vasito de consomé para remojar. Hacia 2016 llegó a Los Ángeles, y las redes sociales la hicieron famosa en todo Estados Unidos.'),
 # canasta
 dict(src=['S8@1-27', 'MN@61-100'], label='TACOS DE CANASTA', cap='TLAXCALA',
      txt='Los tacos de canasta son los tacos del desayuno y de la prisa. Se preparan de madrugada, se rellenan de guisos sencillos como papa, frijol, chicharrón prensado o adobo, y se acomodan en una canasta forrada con tela y plástico. Ahí se quedan calientes, sudando con su propio vapor. Por eso también se les llama tacos sudados.'),
 dict(src=['S8@2-27', 'TI@16-46'], label='TACOS DE CANASTA', cap='EN BICICLETA',
      txt='Su cuna más famosa es San Vicente Xiloxochitla, un pueblo de Tlaxcala, donde desde los años cincuenta muchas familias viven de hacerlos y venderlos. Los vendedores salen en bicicleta a los municipios cercanos, o en camión a ciudades como Puebla y la Ciudad de México. Es fácil reconocerlos: la canasta va amarrada detrás del asiento.'),
 # guisado
 dict(src=['S8@2-27', 'TI@616-650'], label='TACOS DE GUISADO', cap='',
      txt='Muy parecidos son los tacos de guisado. En lugar de una carne asada, el puesto tiene una fila de cazuelas de barro con guisos caseros: chicharrón en salsa verde, tinga de pollo, rajas con crema, papas con chorizo, mole, huevo con salsa. Tú eliges uno o varios, y en la Ciudad de México es común que te sirvan el taco con un poco de arroz encima.'),
 # cabeza y lengua
 dict(src=['S9@1-27', 'S10@1-28'], label='TACOS DE CABEZA', cap='',
      txt='Los tacos de cabeza aprovechan todo. Se hacen con la cabeza de la res cocida al vapor durante horas, y el cliente elige la parte que quiere: cachete, que es suave y jugoso; trompa; labio; sesos, que son cremosos; y hasta ojo. Si no sabes qué pedir, puedes pedir surtido, que es una mezcla de todo.'),
 dict(src=['S10@1-28', 'S9@2-27'], label='TACOS DE LENGUA', cap='',
      txt='De la misma vaporera sale uno de los tacos más caros de la taquería: el de lengua. La lengua de res se cuece lentamente, se le quita la piel y se pica en cubos. Su textura es muy suave, casi mantecosa. A mucha gente le da miedo probarla, pero quienes lo hacen suelen convertirse en fanáticos.'),
 # campechanos
 dict(src=['S6@2-27', 'S9@2-27'], label='CAMPECHANOS', cap='LA MEZCLA',
      txt='Si no puedes decidirte, pide campechanos. En México, campechano quiere decir mezclado. Un taco campechano combina dos o más carnes en la misma tortilla: por ejemplo, bistec con longaniza, o suadero con chorizo, y a veces chicharrón para dar algo crujiente. La combinación cambia según la taquería. Es la opción perfecta para quien quiere probar varias carnes en una sola mordida.'),
 # dorados
 dict(src=['S20@1-28', 'S20@5-28'], label='TACOS DORADOS', cap='',
      txt='Los tacos dorados son tortillas rellenas, enrolladas y fritas hasta quedar crujientes. Se rellenan de pollo deshebrado, papa o res, y se sirven con lechuga, crema, queso fresco y salsa. Cuando la tortilla es larga y el taco queda delgado, se les llama flautas, por su forma. Son de los pocos tacos que se comen con todo el crujido.'),
 dict(src=['S20@3-28', 'TI@88-460'], label='TACOS DORADOS', cap='EL TACO DURO',
      txt='De estos tacos fritos viene la idea del taco de concha dura que se hizo famoso en Estados Unidos, con su tortilla ya doblada en forma de U. Pero en México, un taco dorado se rellena primero y se fríe después, y casi nunca se sirve con queso amarillo ni con lechuga picada encima.'),
 # pescado
 dict(src=['S13@1-28', 'MN@301-360'], label='TACOS DE PESCADO', cap='BAJA CALIFORNIA',
      txt='Ahora vamos a la costa. Los tacos de pescado de Baja California se hacen con trozos de pescado blanco capeados y fritos, servidos en tortilla de maíz con col picada, salsa cremosa, pico de gallo y limón. Ensenada y San Felipe se disputan su origen, y ambas ciudades presumen tener los mejores.'),
 dict(src=['S13@3-28', 'MN@316-375'], label='TACOS DE PESCADO', cap='SAN DIEGO',
      txt='Su fama cruzó la frontera gracias a Ralph Rubio, un estudiante estadounidense que los probó en San Felipe durante unas vacaciones de primavera en 1974. Se hizo amigo del cocinero, aprendió la receta y en 1983 abrió en San Diego un pequeño puesto de tacos de pescado. Aquel puesto creció hasta convertirse en una cadena de restaurantes.'),
 # gobernador
 dict(src=['S15@1-28', 'MN@916-946'], label='TACO GOBERNADOR', cap='SINALOA',
      txt='En Sinaloa nació el taco gobernador: camarones salteados con cebolla, chile poblano y queso derretido, dentro de una tortilla tostada en el comal. Según la historia más contada, se creó en el restaurante Los Arcos de Mazatlán, para una cena de campaña de Francisco Labastida Ochoa, que buscaba ser gobernador del estado.'),
 dict(src=['S15@3-28', 'MN@931-960'], label='TACO GOBERNADOR', cap='EL NOMBRE',
      txt='Cuenta la historia que, cuando el político preguntó cómo se llamaba aquel platillo, el dueño respondió con orgullo: taco gobernador. Labastida ganó la elección y fue gobernador de Sinaloa entre 1987 y 1992, y el taco se quedó con el nombre. Hoy se sirve en marisquerías de todo el país.'),
 # como se come
 dict(src=['S2@2-27', 'MN@61-110'], label='CÓMO SE COME', cap='LA POSTURA',
      txt='Y hay una forma correcta de comerlo. El taco se toma con una mano, se dobla ligeramente y se inclina la cabeza hacia él, no el taco hacia la boca, para que no se derrame nada. Por eso muchos taqueros sirven dos tortillas encimadas: si la de abajo se rompe con el jugo de la carne, la otra aguanta. Y los cubiertos, mejor guárdalos.'),
 # salsas
 dict(src=['S18@1-28', 'TI@436-470'], label='LAS SALSAS', cap='',
      txt='Y ningún taco está completo sin salsa. La salsa verde se hace con tomate verde y chile; la roja, con jitomate o con chiles secos; y muchas taquerías tienen una de aguacate, cremosa y suave. Junto a ellas aparecen los acompañantes de siempre: rábanos, pepino, cebollitas asadas, limones y, a veces, nopales.'),
 dict(src=['S2@2-27', 'MN@1051-1100'], label='LA TAQUERÍA', cap='',
      txt='Hay tacos para cada hora del día. Por la mañana, de canasta y de guisado. Al mediodía, carnitas y barbacoa. Y por la noche, cuando prenden los trompos, el pastor y el suadero. En una taquería mexicana no se pide un taco: se piden tres, cuatro o cinco, de pie junto al puesto, mientras el taquero corta la carne frente a ti.'),
 dict(src=['S2@1-27', 'S19@3-28'], label=T, cap='',
      txt='Al pastor, carnitas, barbacoa, suadero, birria, canasta, cabeza, lengua, campechanos, dorados, pescado, árabes y gobernador. Trece tacos, trece historias, y aun así apenas tocamos la superficie. Detrás de cada uno hay una región, una técnica y a veces hasta una familia de inmigrantes. Y si algún día viajas a México, la regla es sencilla: busca el puesto con más gente esperando.'),
 dict(src=['S1@1-27', 'TI@751-830'], label=T, cap='',
      txt='¿Cuál es tu taco favorito? ¿Y cuál faltó en la lista? Cuéntanos en los comentarios. Si te gustó este recorrido por las taquerías de México, suscríbete para más comidas explicadas.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
