import json
T = 'LA ESCUELA DE LOS AÑOS 50'
S = [
 (T,'',['HQ@20-110','SR@40-125'],
  'Imagina un salón de clases de los años cincuenta: pupitres de madera en filas perfectas, un pizarrón al frente, una maestra con el gis en la mano y hojas recién impresas que olían a alcohol. Así era la escuela en Estados Unidos para millones de niños. Hoy vamos a recordar doce cosas de aquellas escuelas que ya desaparecieron o que cambiaron para siempre.'),
 (T,'PELÍCULAS DE LA ÉPOCA',['LM@35-120','LG@20-110'],
  'Casi todo lo que vas a ver son películas reales de la época, de las que se proyectaban en los mismos salones: cortos sobre cómo portarse en el comedor, cómo guardar silencio en clase o cómo respetar las reglas de la escuela. Hoy parecen ingenuas, pero son una ventana a cómo se educaba a toda una generación.'),
 # 1 duck and cover
 ('#1 AGÁCHATE Y CÚBRETE','DUCK AND COVER, 1952',['DC@95-170','DC@170-250'],
  'Número uno: los simulacros de agacharse y cubrirse. En 1949 la Unión Soviética probó su primer artefacto nuclear, y Estados Unidos dejó de ser el único país con la bomba. Muy pronto, los ejercicios de agacharse y cubrirse se volvieron parte de los simulacros de defensa civil que practicaba todo el mundo, desde los niños hasta los ancianos.'),
 ('#1 AGÁCHATE Y CÚBRETE','BERT LA TORTUGA',['DC@5-50','DC@250-330'],
  'Para los niños se hizo una película: Duck and Cover. La financió la Administración Federal de Defensa Civil, y se estrenó en enero de 1952. Empieza con una caricatura de Bert, una tortuga que se mete en su caparazón cuando un mono le explota un petardo, y Bert queda sin un rasguño. Luego pasa a escenas reales con niños de Nueva York.'),
 ('#1 AGÁCHATE Y CÚBRETE','CUANDO VEAS EL DESTELLO',['DC@330-430','DC@430-550'],
  'El narrador explicaba qué hacer cuando vieran el destello de una bomba atómica: agacharse, meterse debajo del pupitre, cubrirse y buscar la protección de una pared. Según la Biblioteca del Congreso, la vieron millones de escolares en los años cincuenta. En 2004 fue elegida para el Registro Nacional de Cine, y hoy es de dominio público.'),
 # 2 Dick and Jane
 ('#2 DICK Y JANE','APRENDER A LEER',['LG@110-200','HQ@110-200'],
  'Número dos: Dick y Jane. Eran los protagonistas de una serie de libros para aprender a leer, creados por Zerna Sharp, una antigua maestra, y escritos por William S. Gray. Aparecieron en 1930, y tenían a toda una familia: Mamá, Papá, la hermanita Sally, el perro Spot, la gata Puff y un osito de peluche llamado Tim.'),
 ('#2 DICK Y JANE','EL 80 POR CIENTO',['SR@110-200','LM@110-200'],
  'Llegaron a su mayor popularidad en los años cincuenta, cuando el ochenta por ciento de los alumnos de primer grado de Estados Unidos aprendían a leer con ellos. Usaban el método de palabra completa, también llamado mira y di: cada página presentaba una sola palabra nueva, y cada cuento solo cinco. Por eso las frases se repetían una y otra vez.'),
 ('#2 DICK Y JANE','EL FINAL DE UNA ÉPOCA',['HQ@200-290','LG@200-290'],
  'Pero no todos estaban contentos. En 1955 el libro Por qué Juanito no puede leer, de Rudolf Flesch, criticó el método porque no enseñaba fonética. La edición de 1965 fue la última, y presentó por primera vez a una familia afroamericana en un libro de lectura de primer grado. Los libros se siguieron vendiendo hasta 1973, y para los ochenta ya habían desaparecido de las escuelas.'),
 # 3 blackboard
 ('#3 EL PIZARRÓN','DE NEGRO A VERDE',['SR@200-290','HQ@290-380'],
  'Número tres: el pizarrón. Los primeros pizarrones se hacían con láminas delgadas de pizarra, una piedra negra o gris oscuro. En Estados Unidos, el primer uso registrado del gis sobre un pizarrón fue el 21 de septiembre de 1801, en un curso de matemáticas del profesor George Baron. Y el gis de colores se le atribuye a James Pillans, en 1814.'),
 ('#3 EL PIZARRÓN','EL PIZARRÓN VERDE',['LG@290-380','SR@290-380'],
  'Las superficies verdes de porcelana esmaltada se usaron por primera vez en 1930, y en Estados Unidos los pizarrones verdes empezaron a aparecer en las escuelas en los años cincuenta. Los mejores, de acero esmaltado con porcelana, duraban de diez a veinte años de uso intenso. Desde los años dos mil, los pizarrones blancos y los electrónicos venden mucho más.'),
 # 4 ditto
 ('#4 LAS COPIAS MORADAS','LA MÁQUINA DITTO',['LM@200-290','SP@20-110'],
  'Número cuatro: las copias moradas. Antes de las fotocopiadoras, las tareas y los exámenes se imprimían en la escuela con dos máquinas: el mimeógrafo y el duplicador de alcohol, conocido en Norteamérica como máquina Ditto. El duplicador lo inventó en Alemania Wilhelm Ritzerfeld en 1923, y el fabricante más conocido del mundo fue Ditto Corporation, de Illinois.'),
 ('#4 LAS COPIAS MORADAS','EL OLOR A ALCOHOL',['HQ@380-470','SP@110-200'],
  'Las copias del duplicador salían de un tono morado o lavanda, que se iba aclarando con cada copia. Y el aroma ligeramente dulce de las hojas recién salidas de la máquina fue parte de la vida escolar de toda una época. El mimeógrafo daba copias más oscuras y legibles. Desde finales de los sesenta, la fotocopiadora los fue desplazando a ambos.'),
 ('#4 LAS COPIAS MORADAS','EDISON Y EL MIMEÓGRAFO',['SR@125-210','LG@380-470'],
  'El mimeógrafo tiene una historia curiosa. Funciona empujando tinta a través de un esténcil, y una de sus raíces está en Thomas Edison, que en 1876 patentó una pluma eléctrica para perforar esténciles y una prensa para copiarlos. La palabra mimeógrafo la usó por primera vez Albert Blake Dick, cuando compró la licencia de las patentes de Edison en 1887.'),
 # 5 filmstrips
 ('#5 LAS TIRAS DE DIAPOSITIVAS','EL FILMSTRIP',['FS@30-120','FS@100-200'],
  'Número cinco: las tiras de diapositivas, o filmstrips. Eran un rollo de película de treinta y cinco milímetros con imágenes fijas en orden, por lo general de treinta y dos a sesenta y cuatro. Desde los años veinte hasta los ochenta fueron una alternativa barata a las películas, ocupaban poco espacio y se rebobinaban muy rápido.'),
 ('#5 LAS TIRAS DE DIAPOSITIVAS','CON SU DISCO Y SU CAMPANITA',['FS@125-238','SL@40-130'],
  'Las tiras podían venir con texto en cada imagen, con un guion para el maestro, o con un disco o una cinta que narraba la historia. Esta, por ejemplo, se llama Hermanos y hermanas, de 1953, y cuenta la historia de Steve, un niño que desearía no tener tantos hermanos. A finales de los ochenta, los videocasetes, cada vez más baratos, las volvieron obsoletas.'),
 # 6 guidance films
 ('#6 LAS PELÍCULAS DE MODALES','EL COMEDOR, 1959',['LM@290-380','LM@380-470'],
  'Número seis: las películas de modales. En los años cincuenta, las escuelas proyectaban cortos educativos sobre cómo comportarse. Este se llama Lunchroom Manners, modales en el comedor, de 1959. En ella, un títere grosero y torpe, el señor Bungle, les muestra a los niños cómo no hay que portarse en la cafetería de la escuela. Con los años se volvió una película de culto.'),
 ('#6 LAS PELÍCULAS DE MODALES','CÓMO AYUDA EL SILENCIO, 1953',['HQ@470-560','SR@380-470'],
  'Había películas para todo: Cómo ayuda el silencio en la escuela, de 1953; Las reglas de la escuela y cómo nos ayudan, también de 1953; o Seamos buenos ciudadanos en la escuela. La idea era siempre la misma: que las reglas hacían la vida más agradable, tranquila y segura. Muchas de estas películas hoy se conservan y se pueden ver gratis en Internet Archive.'),
 # 7 lunch box
 ('#7 LA LONCHERA DE METAL','HOPALONG CASSIDY, 1950',['LM@470-560','EH@20-110'],
  'Número siete: la lonchera de metal. La primera lonchera decorada con un personaje famoso salió en 1935, y era de Mickey Mouse. Pero en 1950 Aladdin Industries creó la primera lonchera infantil basada en un programa de televisión: Hopalong Cassidy. Salió a tiempo para el regreso a clases de 1950, y solo en su primer año vendió seiscientas mil unidades.'),
 ('#7 LA LONCHERA DE METAL','120 MILLONES',['EH@110-200','LG@380-470'],
  'En 1953 llegaron las de Roy Rogers y Dale Evans, y después siguieron más de cuatrocientos cincuenta modelos decorados. Entre 1950 y 1970 se vendieron más de ciento veinte millones de loncheras de metal, muchas con su termo. Pero desde los años setenta, empezando en Florida, muchas escuelas las prohibieron, porque los padres decían que se usaban como armas en las peleas.'),
 ('#7 LA LONCHERA DE METAL','UNA PIEZA DE COLECCIÓN',['EH@200-290','LM@35-95'],
  'Hoy, algunas loncheras de los años cincuenta y sesenta se venden en miles de dólares. En 1999, una lonchera de Superman de 1954 se subastó en once mil quinientos dólares, el precio más alto que se había pagado por una lonchera. Las loncheras de vinilo llegaron en 1959, y en los noventa el plástico terminó de reemplazar al metal.'),
 # 8 milk
 ('#8 LA LECHE DE LA ESCUELA','',['EH@290-380','LM@80-170'],
  'Número ocho: la leche de la escuela. En 1942, en plena Segunda Guerra Mundial, el Departamento de Agricultura publicó un folleto que llamaba a la leche un alimento de la victoria, y esperaba reducir la desnutrición de los niños. Después, el programa quedó autorizado por la Ley Agrícola de 1954, con la idea de dar a los estudiantes más acceso a la leche.'),
 ('#8 LA LECHE DE LA ESCUELA','MEDIA PINTA',['EH@380-470','EH@470-560'],
  'El programa servía al mismo tiempo para apoyar a los productores de leche y para que los niños tomaran más. A las escuelas se les reembolsa por cada media pinta que sirven, y según los ingresos de la familia, el alumno compra la leche subsidiada o la recibe gratis. Desde la Ley de Nutrición Infantil de 1966, el programa está autorizado de forma permanente.'),
 # 9 polio
 ('#9 LOS PIONEROS DE LA POLIO','',['SP@200-290','HQ@20-80'],
  'Número nueve: la vacuna contra la polio. El 23 de febrero de 1954, la vacuna de Jonas Salk se probó en la Escuela Primaria Arsenal y en el Hogar Watson para Niños, en Pittsburgh. Luego vino la prueba de campo de Francis, el experimento médico más grande de la historia hasta entonces, que empezó con unos cuatro mil niños de una escuela primaria de Virginia.'),
 ('#9 LOS PIONEROS DE LA POLIO','1.8 MILLONES DE NIÑOS',['SP@290-380','LG@470-520'],
  'Al final participaron un millón ochocientos mil niños en cuarenta y cuatro estados. Los resultados se anunciaron el 12 de abril de 1955, y después vinieron campañas de vacunación infantil impulsadas por la Marcha de los Diez Centavos. Los casos anuales en Estados Unidos bajaron de treinta y cinco mil en 1953 a cinco mil seiscientos en 1957, y para 1961 solo se registraron ciento sesenta y uno.'),
 # 10 handwriting
 ('#10 LA CALIGRAFÍA PALMER','',['HW@230-320','HW@320-410'],
  'Número diez: la caligrafía. Durante décadas, los niños aprendían a escribir en cursiva con el método Palmer, desarrollado por Austin Palmer a finales del siglo diecinueve, con movimientos elípticos y rítmicos de todo el brazo. Se volvió el sistema de escritura más popular de Estados Unidos, pero empezó a perder popularidad en los años cincuenta.'),
 ('#10 LA CALIGRAFÍA PALMER','EL BOLÍGRAFO',['HW@410-500','HW@100-160'],
  'Al mismo tiempo llegó otro cambio: el bolígrafo. El primero con éxito comercial en Estados Unidos, el Reynolds Rocket, salió a la venta el 29 de octubre de 1945 en la tienda Gimbels de Nueva York, a doce dólares con cincuenta. En 1953 Marcel Bich acortó su nombre a Bic. Esta película de 1963 se llama La caligrafía es importante.'),
 # 11 slide rule
 ('#11 LA REGLA DE CÁLCULO','',['SX@60-150','SX@150-240'],
  'Número once: la regla de cálculo. Es una calculadora mecánica de reglas deslizantes, desarrollada en el siglo diecisiete por el reverendo William Oughtred a partir de los logaritmos de John Napier. Antes de las calculadoras de bolsillo, era la herramienta de cálculo más usada en la ciencia y la ingeniería, y su uso siguió creciendo en los años cincuenta y sesenta.'),
 ('#11 LA REGLA DE CÁLCULO','EL FIN, 1972',['SX@240-330','SX@330-420'],
  'Pero en 1972 llegó la calculadora científica de mano HP-35, y cuando se volvió barata, a mediados de los setenta, las reglas de cálculo quedaron prácticamente obsoletas. Esta película de entrenamiento, de 1944, explica cómo usarla para proporciones, porcentajes, cuadrados y raíces cuadradas.'),
 # 12 Sputnik
 ('#12 EL SPUTNIK Y LA MATEMÁTICA MODERNA','4 DE OCTUBRE DE 1957',['SL@130-220','SP@380-470'],
  'Y el número doce: el día que un satélite cambió las escuelas. El 4 de octubre de 1957 la Unión Soviética lanzó el Sputnik, el primer satélite artificial. Muchos estadounidenses temieron que la educación soviética fuera superior. El 2 de septiembre de 1958 se firmó la Ley de Educación para la Defensa Nacional, que llevó más de mil millones de dólares a mejorar la enseñanza de las ciencias.'),
 ('#12 EL SPUTNIK Y LA MATEMÁTICA MODERNA','LA MATEMÁTICA MODERNA',['SL@220-310','SX@420-510'],
  'También llegó la matemática moderna, o New Math: teoría de conjuntos, lógica y bases distintas de diez. Pero muchos maestros no la entendían, y los padres no podían ayudar a sus hijos con la tarea. En 1965 el músico Tom Lehrer le dedicó una canción satírica, y para finales de los setenta la matemática moderna ya estaba prácticamente abandonada.'),
 # bonus bus
 ('BONUS: EL AUTOBÚS AMARILLO','',['SB@30-120','SB@120-210'],
  'Y un bonus que no desapareció: el autobús escolar amarillo. En 1939, el experto en educación rural Frank W. Cyr organizó una conferencia en la Universidad de Columbia que acordó cuarenta y cuatro normas para los autobuses escolares. De ahí salió el color oficial, el amarillo, elegido porque se veía mejor al amanecer y al atardecer y contrastaba con las letras negras.'),
 ('BONUS: EL AUTOBÚS AMARILLO','EL AUTOBÚS Y TÚ, 1951',['SB@210-300','SB@300-390'],
  'Esta película de 1951 se llama El autobús escolar y tú, y enseñaba cómo subir y bajar del autobús, cuándo y por dónde cruzar la calle, y el trabajo de las patrullas escolares que ayudaban a los niños en las esquinas y en las paradas. Muchas de las normas de 1939 se han modificado, pero el color amarillo sigue siendo parte de todos los autobuses escolares de Norteamérica.'),
 # epilogue
 (T,'LA BIBLIOTECA',['SL@310-400','SL@400-490'],
  'Mientras tanto, las escuelas cambiaban. En 1940 había alrededor de medio millón de estudiantes universitarios en Estados Unidos; para 1960 ya eran tres punto seis millones. Los niños que hacían simulacros bajo el pupitre y leían a Dick y Jane fueron la primera generación que llegó en masa a la universidad.'),
 (T,'',['SR@470-560','HQ@560-620'],
  'Simulacros bajo el pupitre, Dick y Jane, el pizarrón verde, las copias moradas, las tiras de diapositivas, las películas de modales, la lonchera de metal, la media pinta de leche, la vacuna de la polio, la caligrafía Palmer, la regla de cálculo y el Sputnik. Algunas cosas desaparecieron, y otras siguen aquí, como ese autobús amarillo.'),
 (T,'',['LG@20-80','LM@500-560'],
  '¿Cuál de estas cosas viviste tú, o te contaron tus padres o tus abuelos? ¿Te tocó oler una copia morada recién impresa o hacer un simulacro debajo del pupitre? Cuéntanos en los comentarios. Y si te gustó este viaje a los días dorados de América, suscríbete para no perderte el próximo.'),
]
out = [dict(src=s, label=l, cap=c, txt=t) for (l, c, s, t) in S]
json.dump(out, open('script.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), sum(len(s['txt'].split()) for s in out))
