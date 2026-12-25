import json
T = "STONE AGE (1940)"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["GR@40-75", "NC@40-75"], label=T, cap="",
      txt="Un hotel hecho de piedra. Un recepcionista, un vendedor de periódicos, una operadora de teléfono y un ventrílocuo, todos vestidos con pieles, en plena prehistoria, pero viviendo como en una ciudad moderna. Si piensas en Los Picapiedra, no te culpo. Pero esta caricatura es de 1940. Es decir, veinte años antes de que Pedro Picapiedra gritara su famoso Yabba Dabba Doo por primera vez."),
 dict(src=["NA@40-75", "WW@40-75"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Se llaman Stone Age Cartoons, las caricaturas de la Edad de Piedra, y las hizo Fleischer Studios, el estudio de Betty Boop y de Popeye. Fueron doce caricaturas, una se perdió durante décadas, casi nadie las recuerda, y uno de sus guionistas terminó trabajando en el estudio que creó Los Picapiedra. Estos son diez datos increíbles sobre la serie que llegó a la prehistoria veinte años antes que Pedro y Pablo."),

 dict(src=["GR@90-125", "NA@90-125"], label=D(1), cap="LA PREHISTORIA MODERNA",
      txt="Dato número uno: la idea era exactamente la misma que la de Los Picapiedra. En las Stone Age Cartoons, la gente de las cavernas hace cosas modernas, pero con herramientas primitivas: hay hoteles, clubes nocturnos, teléfonos, bomberos y vendedores de periódicos, todo hecho de piedra, de madera y de animales prehistóricos. Es la misma fórmula que, en 1960, convirtió a Los Picapiedra en un fenómeno mundial."),
 dict(src=["NC@90-125", "GR@140-175"], label=D(1), cap="12 CARICATURAS EN 1940",
      txt="La serie tuvo doce caricaturas, y todas se estrenaron en un solo año: la primera en enero de 1940 y la última en septiembre. Eran en blanco y negro, duraban apenas cinco o seis minutos cada una, y las distribuía Paramount Pictures. Todas las dirigió Dave Fleischer, el hermano menor de Max Fleischer, que en esos años había tomado el control de la producción del estudio."),
 dict(src=["WW@90-125", "NA@140-175"], label=D(1), cap="LA PROPIA ENCICLOPEDIA LO DICE",
      txt="Y no es solo una opinión de los fanáticos. Hasta el artículo de Wikipedia sobre Los Picapiedra lo menciona: la idea de la serie ya había aparecido antes en las Stone Age Cartoons de Fleischer, doce caricaturas estrenadas entre enero y septiembre de 1940, donde la gente de la Edad de Piedra hace cosas modernas con medios primitivos. Veinte años antes, alguien ya había tenido la misma idea."),

 dict(src=["GR@190-225", "GR@240-275"], label=D(2), cap="GRANITE HOTEL",
      txt="Dato número dos: la caricatura más famosa de la serie es un hotel de granito. Se llama Granite Hotel, Hotel de granito, y se estrenó en abril de 1940. Es la cuarta de la serie. Nos presenta una galería de personajes: un vendedor de periódicos, el recepcionista del hotel, una operadora de teléfono y varios huéspedes, todos en un edificio de piedra lleno de inventos prehistóricos."),
 dict(src=["GR@290-325", "GR@60-95"], label=D(2), cap="UNA PARODIA DE LA RADIO",
      txt="Y tiene una parodia muy de su época. Uno de los personajes es un ventrílocuo llamado Edgar Burgundy, con su muñeco Charlie Bagardi. Es una burla de Edgar Bergen y su muñeco Charlie McCarthy, que eran estrellas enormes en Estados Unidos en esos años. Hasta los nombres son un chiste: Burgundy es un vino, y Bagardi suena casi igual que una famosa marca de ron."),
 dict(src=["GR@330-360", "GR@110-145"], label=D(2), cap="¡LLAMEN A LOS BOMBEROS!",
      txt="Y tiene un chiste de puro humor absurdo: el departamento de bomberos llega montado en un saurópodo, uno de esos dinosaurios gigantes de cuello largo. Un dinosaurio usado como camión de bomberos: exactamente el tipo de chiste que, veinte años después, haría famosos a Los Picapiedra, con sus dinosaurios convertidos en grúas, aspiradoras y tocadiscos."),

 dict(src=["NA@190-225", "NC@140-175"], label=D(3), cap="LA CARICATURA PERDIDA",
      txt="Dato número tres: la primera caricatura de la serie se perdió durante décadas. Se llama Way Back When a Triangle Had Its Points, algo así como Hace mucho, cuando un triángulo tenía sus puntas, y se estrenó el 26 de enero de 1940. Durante muchos años se consideró una caricatura perdida, hasta que el Archivo de Cine y Televisión de la Universidad de California, UCLA, encontró una copia."),
 dict(src=["WW@140-175", "NC@180-212"], label=D(3), cap="TODAVÍA NO SE PUEDE VER",
      txt="Pero aunque la encontraron, casi nadie la ha visto. Esa primera caricatura todavía no está disponible para el público. Por eso, muchas colecciones de las Stone Age Cartoons empiezan directamente con la segunda. Es uno de los pequeños misterios de la animación clásica: la caricatura que inició la idea de una prehistoria moderna sigue guardada en un archivo."),

 dict(src=["NA@225-258", "NA@295-325"], label=D(4), cap="TÍTULOS CON TRUCO",
      txt="Dato número cuatro: casi todos los títulos eran juegos de palabras. Muchas caricaturas de la serie empiezan igual: Way Back When, que significa Hace muchísimo tiempo, cuando. Y luego viene el chiste. Por ejemplo, Way Back When a Nag Was Only a Horse. En inglés, nag puede ser un caballo viejo, pero también una persona que regaña todo el tiempo. El título dice: Hace mucho, cuando un nag era solo un caballo."),
 dict(src=["NC@255-285", "NC@290-320"], label=D(4), cap="EL CLUB NOCTURNO",
      txt="Otro título es Way Back When a Nightclub Was a Stick. En inglés, club significa club nocturno, pero también garrote, el típico palo de los hombres de las cavernas. Entonces el chiste es: hace mucho, cuando un club nocturno era solo un palo. Y en la caricatura vemos justamente un club nocturno prehistórico, con su espectáculo, su público y su ambiente de fiesta, todo en plena Edad de Piedra."),
 dict(src=["WW@190-225", "WW@240-275"], label=D(4), cap="EL ÚLTIMO TÍTULO",
      txt="Y la última de la serie, de septiembre de 1940, se llama Way Back When Women Had Their Weigh. Aquí el juego está en dos palabras que suenan igual en inglés: way, que significa manera, y weigh, que significa pesar. La frase original, women had their way, quiere decir que las mujeres se salían con la suya. Otros títulos de la serie fueron Wedding Belts, The Ugly Dino y Springtime in the Rockage."),

 dict(src=["GT@60-95", "GT@120-155"], label=D(5), cap="DESPUÉS DE GULLIVER",
      txt="Dato número cinco: la serie nació justo después de la gran apuesta de Fleischer. En diciembre de 1939, el estudio estrenó Gulliver's Travels, Los viajes de Gulliver, su primera película animada de largometraje, que Paramount encargó después del enorme éxito de Blancanieves, de Disney. La película fue un éxito de taquilla, pero costó mucho más de lo previsto, y el estudio quedó endeudado con Paramount."),
 dict(src=["GT@180-215", "NA@60-95"], label=D(5), cap="UN ESTUDIO EN MIAMI",
      txt="Además, el estudio se había mudado de Nueva York a Miami, en Florida, en 1938, buscando impuestos más bajos y alejarse de una huelga de trabajadores. Y los hermanos Max y Dave Fleischer, que dirigían el estudio juntos, ya casi no se hablaban: llegaron a comunicarse solo por memorándum. En medio de ese ambiente, Dave lanzó nuevas series de caricaturas, y una de ellas fue la de la Edad de Piedra."),
 dict(src=["GT@300-335", "NC@60-95"], label=D(5), cap="LA VOZ DE POPEYE",
      txt="Y en las voces había una estrella del estudio. En Granite Hotel aparece en el reparto Jack Mercer, el actor que hacía la voz de Popeye. Mercer había empezado en Fleischer como aprendiz de animador, y terminó siendo la voz de Popeye durante décadas. En Los viajes de Gulliver también hizo las voces de los tres espías, Sneak, Snoop y Snitch."),

 dict(src=["NC@120-155", "WW@60-95"], label=D(6), cap="EL CREADOR DE BETTY BOOP",
      txt="Dato número seis: detrás de estas caricaturas había leyendas de la animación. Entre sus animadores y guionistas estaba Grim Natwick, el artista más conocido por dibujar a Betty Boop, el personaje más popular de Fleischer. Y tiene un récord curioso: vivió cien años, de 1890 a 1990, y siguió dibujando hasta muy mayor."),
 dict(src=["WW@120-155", "NA@120-155"], label=D(6), cap="EL INSPIRADOR DE PEPE LE PEW",
      txt="Otro guionista era Tedd Pierce, que pasó casi toda su carrera en Warner Bros., el estudio de Bugs Bunny, trabajando con directores como Chuck Jones y Friz Freleng. Entre 1939 y 1941 trabajó en Fleischer. Y tiene una curiosidad enorme: Chuck Jones contó en su autobiografía que Pierce, que se presumía de conquistador, fue la inspiración para Pepe Le Pew, el zorrillo enamorado."),
 dict(src=["GR@160-195", "NC@160-195"], label=D(6), cap="UN EQUIPO DE ESTRELLAS",
      txt="Y los animadores también eran grandes nombres. Myron Waldman, David Tendlar, Bill Nolan, Al Eugster y Shamus Culhane trabajaron en estas caricaturas. Casi todos eran veteranos de Popeye y de Betty Boop. Pero el nombre más importante para nuestra historia es el de un guionista que escribió dos de las caricaturas: Dan Gordon."),

 dict(src=["NA@210-245", "GR@210-245"], label=D(7), cap="EL FRACASO",
      txt="Dato número siete: la serie no tuvo el éxito que esperaban. Según su historia, las Stone Age Cartoons no recibieron la respuesta que Fleischer esperaba del público, y el estudio decidió pasar a otra serie: la de Gabby, el pregonero de Los viajes de Gulliver. La Edad de Piedra terminó en septiembre de 1940, después de solo doce caricaturas, y nunca volvió en el estudio Fleischer."),
 dict(src=["GT@240-275", "GT@480-515"], label=D(7), cap="LA SERIE DE GABBY",
      txt="Pero la serie que la reemplazó tampoco funcionó. Las caricaturas de Gabby, a color y con la voz de Pinto Colvig, el mismo actor que hacía a Goofy en Disney, también fueron mal recibidas. Y esos fracasos, junto con otros problemas de dinero, ayudaron a que Paramount se quedara con el estudio y despidiera a los hermanos Fleischer."),
 dict(src=["WW@210-245", "NC@241-271"], label=D(7), cap="EL FINAL DE FLEISCHER",
      txt="El final fue durísimo. A finales de 1941, Dave dejó el estudio, y Max fue obligado a salir de la empresa que había fundado. En 1942, Paramount le cambió el nombre: Fleischer Studios pasó a llamarse Famous Studios, y siguió haciendo Popeye sin los hermanos Fleischer. Para entonces, las caricaturas de la Edad de Piedra ya eran solo un recuerdo."),

 dict(src=["GR@260-295", "NA@282-315"], label=D(8), cap="SOLO 4 SON LIBRES",
      txt="Dato número ocho: casi todas las caricaturas de Fleischer pasaron al dominio público, pero estas no. Cuando Paramount vendió la biblioteca de Fleischer a la televisión, en los años cincuenta, muchas caricaturas quedaron libres porque nadie renovó sus derechos. Pero con las Stone Age Cartoons pasó algo distinto: de las doce, ocho sí tuvieron sus derechos renovados, y siguen teniendo dueño."),
 dict(src=["NC@270-300", "WW@260-295"], label=D(8), cap="LAS 4 LIBRES",
      txt="Solo cuatro son de dominio público: Way Back When a Nag Was Only a Horse, Way Back When a Nightclub Was a Stick, Granite Hotel y Way Back When Women Had Their Weigh. Por eso, en este video solo te mostramos esas cuatro. Y por eso las otras, como The Foul Ball Player o The Ugly Dino, son mucho más difíciles de ver, y casi nunca aparecen en las colecciones baratas."),

 dict(src=["GR@200-235", "WW@160-195"], label=D(8), cap="VENDIDAS A LA TELEVISIÓN",
      txt="¿Y cómo terminaron en televisión? En 1956, Paramount vendió un gran paquete de sus caricaturas antiguas a una empresa llamada U.M. and M. TV Corporation, para transmitirlas en los canales de televisión. Entre ellas estaban las caricaturas de la Edad de Piedra. Así, una serie que había fracasado en los cines en 1940 empezó a aparecer en las pantallas de las casas de los años cincuenta, justo unos años antes de que Hanna-Barbera llevara la prehistoria al horario estelar de la televisión."),

 dict(src=["FX@20-55", "FX@70-105"], label=D(9), cap="LOS QUE LLEGARON ANTES",
      txt="Dato número nueve: Fleischer tampoco fue el primero en ir a la prehistoria. Ya en 1922, el gato Félix tuvo una caricatura llamada The Stone Age, La Edad de Piedra. Y desde 1932 existía Alley Oop, una tira cómica de periódico creada por V. T. Hamlin, sobre un hombre de las cavernas fuerte y valiente que montaba a su dinosaurio mascota, Dinny, y vivía en el reino prehistórico de Moo."),
 dict(src=["FX@110-145", "GR@300-335"], label=D(9), cap="OTRAS INSPIRACIONES",
      txt="Y Los Picapiedra tuvieron otras inspiraciones. La más famosa fue la serie de televisión The Honeymooners, de Jackie Gleason, sobre un chofer de autobús, su esposa y sus vecinos, igual que Pedro, Vilma, Pablo y Betty. Gleason incluso pensó en demandar a Hanna-Barbera, pero decidió no hacerlo. Además, en 1955, Tex Avery dirigió en MGM una caricatura llamada The First Bad Man, sobre el primer criminal de la historia, en un Texas prehistórico, con chistes visuales que Los Picapiedra usarían años después."),
 dict(src=["NA@305-335", "WW@270-300"], label=D(9), cap="¿ROMANOS O PEREGRINOS?",
      txt="Y casi no fueron cavernícolas. Antes de elegir la Edad de Piedra, Hanna y Barbera pensaron en hacer la serie con campesinos de las montañas, con antiguos romanos, con peregrinos o con nativos americanos. Al final eligieron la Edad de Piedra, el escenario perfecto para convertir cualquier aparato moderno en un chiste. Y su primer nombre no fue Los Picapiedra: la serie se iba a llamar The Flagstones."),

 dict(src=["GT@420-455", "FX@40-75"], label=D(9), cap="SEPTIEMBRE DE 1960",
      txt="Los Picapiedra se estrenaron el 30 de septiembre de 1960, en la cadena ABC, y fueron la primera serie animada en horario estelar de la televisión, y también la primera comedia animada de situación. Al principio estaba pensada para adultos: tenía risas grabadas, y en sus dos primeras temporadas su patrocinador fue una marca de cigarrillos. En 1961 fue la primera serie animada nominada al Emmy a la mejor comedia, aunque perdió."),
 dict(src=["GT@540-575", "NA@160-195"], label=D(9), cap="THE FLAGSTONES",
      txt="Además, la familia original iba a ser distinta: Pedro, Vilma y un hijo, Pedro Junior. El nombre The Flagstones se cambió, posiblemente para no confundirlos con los Flagston, una familia de una tira cómica, y durante un tiempo la serie se llamó The Gladstones. Al final se quedó como The Flintstones, y Pedro y Vilma empezaron como una pareja sin hijos. Pebbles llegaría hasta la tercera temporada."),

 dict(src=["GR@100-135", "NC@100-135"], label=D(10), cap="EL ESLABÓN PERDIDO",
      txt="Dato número diez: hay un hombre que conecta a Fleischer con Los Picapiedra. Se llama Dan Gordon. En 1940 trabajaba en Fleischer, y fue uno de los guionistas de las caricaturas de la Edad de Piedra. Antes había trabajado en Terrytoons junto a un joven animador llamado Joe Barbera. Después pasó a Fleischer, donde también ayudó a reescribir Los viajes de Gulliver. Y casi veinte años después, Gordon y Barbera se volvieron a encontrar."),
 dict(src=["NA@315-340", "GR@320-355"], label=D(10), cap="DE FLEISCHER A HANNA-BARBERA",
      txt="En 1957, William Hanna y Joe Barbera abrieron su propio estudio para hacer caricaturas de televisión, el estudio que después crearía al Oso Yogui, a Scooby-Doo y a Los Supersónicos. Y Dan Gordon se unió a ellos. Y cuando el estudio decidió hacer una comedia familiar en horario estelar con un toque prehistórico, Gordon ya tenía experiencia con cavernícolas: la había ganado en Fleischer, en 1940."),
 dict(src=["WW@280-312", "NC@285-315"], label=D(10), cap="«DAN GORDON ES EL RESPONSABLE»",
      txt="Y aquí viene lo más impresionante. William Hanna dijo, con estas palabras: para mí, Dan Gordon es el responsable de Los Picapiedra; a él se le ocurrió la idea básica de hacerlo con cavernícolas vestidos con pieles. Y Joe Barbera contó en su autobiografía que los dos primeros episodios de Los Picapiedra fueron obra suya y de Dan Gordon: Barbera controlaba el contenido, y Gordon hacía los guiones gráficos."),

 dict(src=["NA@18-45", "WW@36-66"], label=T, cap="¿LAS CONOCÍAS?",
      txt="Diez datos de las Stone Age Cartoons: doce caricaturas de 1940 con hoteles, clubes y bomberos de piedra, una perdida durante décadas, solo cuatro libres hoy, un ventrílocuo de la radio convertido en cavernícola, la voz de Popeye, el dibujante de Betty Boop, y un guionista que, según William Hanna, terminó siendo el responsable de Los Picapiedra. ¿Las conocías? Cuéntanos en los comentarios, y suscríbete para más datos de caricaturas clásicas."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
