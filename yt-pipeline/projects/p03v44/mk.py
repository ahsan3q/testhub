import json
# Footage: archive.org "jonny-quest-e-07-calcutta-adventure" (Jonny Quest 1964-65), used muted, short transformed clips.
# OP = ep01 0-75s (opening titles); each other key = episode 90s..690s:
# LA ep01 Lizard Men, AS ep02 Arctic Splashdown, RS ep08 Robot Spy, SC ep10 Shadow of the Condor,
# SK ep11 Skull and Double Crossbones, FV ep16 Fraudulent Volcano, WT ep17 Werewolf of the Timberland,
# PB ep18 Pirates from Below, IM ep20 Invisible Monster.
# Episodes with stereotyped content (Calcutta Adventure, Small Matter of Pygmies, Dragons of Ashida, Turu,
# Po-Ho, Curse of Anubis, Tree People, Dreadful Doll, Riddle of the Gold) are NOT used.
OK = dict(OP=[(8, 56)], LA=[(16, 125), (135, 465), (475, 595)], AS=[(16, 595)],
          RS=[(16, 382), (408, 440), (460, 595)], SC=[(16, 425), (440, 595)],
          SK=[(142, 432), (442, 488), (502, 532)], FV=[(16, 440)], WT=[(16, 37), (58, 595)],
          PB=[(16, 492), (506, 595)], IM=[(16, 232), (260, 595)])
# excluded: title cards (0-15), HB logo + credits (OP 57-75), JQ logo bumpers, black frames,
# OP 0-7 (spear-carrying natives), SK ship's-cook caricature (<142, 436-439, >535),
# RS 383-407 (Hadji 'mystic' gesture), FV >440 (caricatured villain), IM 233-259 (native face close-up).
SPAN = 40
def wins(k):
    w = []
    sp = 20 if k == "OP" else SPAN
    for (x, y) in OK[k]:
        a = x
        while a + 12 <= y:
            w.append((a, min(a + sp, y))); a += sp + 5
    return w
CNT = {}
def r(k):
    w = wins(k); n = CNT.get(k, 0); CNT[k] = n + 1
    a, b = w[(n * 2 + (n * 2 // len(w))) % len(w)] if len(w) > 2 else w[n % len(w)]
    return f"{k}@{a}-{b}"
S = []
def seg(src, label, cap, txt, **kw):
    d = dict(src=src, label=label, cap=cap, txt=txt); d.update(kw); S.append(d)

seg([r("OP"), r("LA")], "JONNY QUEST (1964)", "15 DATOS RAROS",
    "Un niño rubio, un papá científico, un guardaespaldas experto en judo, un hermano adoptivo y un perrito blanco con una mancha negra en los ojos. Y una música de entrada que todavía hoy te pone la piel de gallina. Si creciste viendo Jonny Quest, hoy te traigo quince datos raros de esta caricatura de 1964 que casi nadie conoce.")
seg([r("AS"), r("IM")], "JONNY QUEST (1964)", "DEL 15 AL 1",
    "Todos los datos vienen de fuentes documentadas, y algunos te van a sorprender. Vamos del quince al uno. Y quédate hasta el final, porque el dato número uno explica cómo una serie que duró una sola temporada se negó a morir durante más de sesenta años, con regresos, películas, parodias y hasta una aparición en una película de Pixar.")
seg([r("RS"), r("SC")], "ANTES DE EMPEZAR", "HANNA-BARBERA, 1964",
    "Primero, el contexto. Jonny Quest la produjo Hanna-Barbera, el mismo estudio de Los Picapiedra y Los Supersónicos. Pero esta serie era completamente diferente. Tenía dibujos más realistas, personajes humanos y aventuras de verdad, inspiradas en las radionovelas y en los cómics de acción. Fue la primera de las series de aventuras del estudio, antes de Space Ghost, Los Herculoides o Birdman.")

seg([r("SK"), r("IM")], "ANTES DE EMPEZAR", "EL EQUIPO QUEST",
    "Y el equipo era inolvidable. Jonny era un niño estadounidense de once años que había perdido a su mamá. No le gustaba mucho la escuela, pero era inteligente, valiente y sabía judo y buceo. Vivía con su papá, el científico Benton Quest, en una casa en una isla de los Cayos de Florida llamada Palm Key. Desde ahí salían a recorrer el mundo investigando misterios científicos, que casi siempre terminaban siendo obra de algún villano.")

seg([r("LA"), r("SK")], "#15 IBA A SER OTRA SERIE", "JACK ARMSTRONG",
    "Número quince: Jonny Quest iba a ser la serie de otro personaje. El dibujante Doug Wildey llegó a Hanna-Barbera, y el estudio le pidió diseñar una serie de Jack Armstrong, un héroe muy famoso de la radio estadounidense. Wildey preparó una presentación completa, con dibujos e inventos. Pero Hanna-Barbera no pudo, o no quiso, conseguir los derechos del personaje.")
seg([r("FV"), r("AS")], "#15 IBA A SER OTRA SERIE", "ESCRITA EN UNA NOCHE",
    "Así que el estudio le pidió a Wildey que rehiciera la idea con personajes nuevos. Y según él mismo contó, se fue a su casa y escribió Jonny Quest esa misma noche, y dijo que no fue tan difícil. Para inspirarse usó películas de aventuras con niños, como las de Jackie Cooper, y la tira cómica Terry y los piratas, de Milton Caniff.")

seg([r("WT"), r("RS")], "#14 LA CULPA FUE DE 007", "DR. NO",
    "Número catorce: James Bond metió la mano en Jonny Quest. Por petición del estudio, Wildey también se inspiró en la película Dr. No, la primera de 007. Según contó en 1986, Joseph Barbera había visto esa película y quería meter cosas como los números de agente secreto. Y así fue: uno de los títulos de trabajo de la serie fue Quest File 037, el archivo 037.")
seg([r("PB"), r("SC")], "#14 LA CULPA FUE DE 007", "SACADO DEL DIRECTORIO",
    "Wildey contó que ese número era el nombre clave del papá, el doctor Quest, como científico del gobierno, pero que después lo quitaron porque no funcionó. Otro título de trabajo fue La saga de Chip Baloo, que según él nunca fue en serio. ¿Y el apellido Quest? Se eligió de un directorio telefónico, porque en inglés significa búsqueda y sonaba a aventura. Pero la idea del agente secreto se quedó: Race Bannon, el guardaespaldas, trabajaba para una agencia de espionaje llamada Inteligencia Uno.")

seg([r("IM"), r("LA")], "#13 INVENTOS DEL FUTURO", "LEYENDO REVISTAS",
    "Número trece: los aparatos de la serie salieron de revistas de ciencia. Para su presentación, Wildey revisó revistas como Popular Science, Popular Mechanics y Science Digest, tratando de imaginar lo que existiría unos diez años después. Así inventó o actualizó aparatos como un deslizador para la nieve y lanchas con hidroalas, que en la serie parecían sacados del futuro.")
seg([r("AS"), r("FV")], "#13 INVENTOS DEL FUTURO", "CIENCIA FICCIÓN REAL",
    "Por eso Jonny Quest se sentía tan moderna. En lugar de magia, los problemas se resolvían con aviones, radares, robots, rayos láser y satélites. El doctor Benton Quest era considerado uno de los tres mejores científicos del mundo, trabajaba para el gobierno de Estados Unidos, y los villanos iban desde robots espías y monstruos eléctricos hasta reptiles voladores prehistóricos.")

seg([r("SC"), r("PB")], "#12 EN HORARIO ESTELAR", "VIERNES, 7:30 P.M.",
    "Número doce: no era una caricatura de sábado por la mañana. Jonny Quest se estrenó en la cadena ABC el viernes 18 de septiembre de 1964, a las siete y media de la noche, en horario estelar, igual que Los Picapiedra años antes. Se transmitió hasta el 11 de marzo de 1965, y fue un éxito casi inmediato, tanto con la crítica como en el rating.")
seg([r("SK"), r("WT")], "#12 EN HORARIO ESTELAR", "PARA TODA LA FAMILIA",
    "Esto explica por qué sus historias eran tan serias. Había espías, contrabandistas, piratas y científicos malvados, con peligros reales y sin chistes de relleno. La serie estaba pensada para que la vieran niños y adultos juntos, en la hora de la cena. Y esa seriedad fue justamente lo que la volvió tan especial, y también lo que después le causó problemas.")

seg([r("RS"), r("PB")], "#11 SOLO 26 EPISODIOS", "DEMASIADO CARA",
    "Número once: fue un éxito y aun así la cancelaron. La serie original tuvo solo una temporada, con veintiséis episodios. ¿La razón? Sus altos costos de producción. Los dibujos realistas, los fondos detallados y la animación de acción costaban mucho más que las caricaturas normales del estudio. Y mantener ese nivel de calidad hacía que cada episodio fuera carísimo.")
seg([r("FV"), r("IM")], "#11 SOLO 26 EPISODIOS", "LA CADENA DIJO QUE NO",
    "Según Iwao Takamoto, que trabajó en la serie, William Hanna sí quería hacer más episodios, y le presentó a la cadena ABC los presupuestos para una segunda temporada. Pero la cadena no quiso comprometerse con un costo tan alto y no ordenó más capítulos. Como pasó con Viaje a las Estrellas, nadie imaginaba todavía lo rentable que sería la serie en repeticiones.")

seg([r("LA"), r("AS")], "#10 LAS TRES CADENAS", "ABC, CBS Y NBC",
    "Número diez: Jonny Quest pasó por todas las grandes cadenas de Estados Unidos. Después de ABC, se repitió los sábados por la mañana en CBS, de 1967 a 1970. Luego regresó a ABC, de 1970 a 1972. Y en 1979, NBC compró los derechos y la transmitió en su programación de los sábados. Junto con Los Supersónicos, es de las pocas series que estuvieron en las tres cadenas. Y desde 2024, sus repeticiones se transmiten en el canal MeTV Toons.")
seg([r("WT"), r("SK")], "#10 LAS TRES CADENAS", "UN ANILLO SECRETO",
    "Y mientras tanto, la serie vendía de todo: juegos de mesa, rompecabezas, libros para colorear y hasta proyectores de juguete. El producto más curioso fue un anillo con código secreto que regalaba la marca de tenis PF Flyers. Tenía lupa, luz de señales y un compartimento escondido. Y si descifrabas el código del anillo, el mensaje oculto era: usa PF, es decir, compra esos tenis.")

seg([r("SC"), r("RS")], "#9 SU CREADOR NO FUE EL CREADOR", "UNA IDEA DE…",
    "Número nueve: el creador de Jonny Quest peleó por su propio crédito. Doug Wildey contó que Hanna-Barbera se negó a darle el crédito de creador de la serie. Después de discutirlo, según él, llegaron a un acuerdo: en pantalla diría basado en una idea creada por Doug Wildey. Y ese fue todo su crédito, aunque fue él quien diseñó el mundo y a casi todos los personajes.")
seg([r("PB"), r("LA")], "#9 SU CREADOR NO FUE EL CREADOR", "VOLVIÓ EN CÓMIC",
    "Wildey siguió trabajando en animación, en series como Los Herculoides y, años después, en Centurions. Pero nunca se olvidó de su personaje más famoso. En 1986 regresó a Jonny Quest escribiendo y dibujando un cómic de la serie para la editorial Comico. Doug Wildey murió el 4 de octubre de 1994, y hoy se le reconoce como el verdadero cocreador de la serie.")

seg([r("IM"), r("WT")], "#8 EL PERRO QUE IBA A SER MONO", "BANDIT",
    "Número ocho: Bandit casi no existió. Wildey quería que la mascota de Jonny fuera un mono, pero Hanna-Barbera no lo aceptó. Así nació Bandit, un perro blanco con manchas negras alrededor de los ojos, como un antifaz de ladrón, y por eso su nombre, que significa bandido. Y curiosamente, Bandit no lo diseñó Wildey, sino el animador Dick Bickenbach.")
seg([r("AS"), r("SC")], "#8 EL PERRO QUE IBA A SER MONO", "NO ERA BULLDOG",
    "Según Wildey, Bandit debía ser un bulldog, pero se parece más a un Boston terrier. Y a diferencia de Scooby-Doo o Huckleberry Hound, Bandit no habla ni camina en dos patas: es un perro normal, aunque parece entender todo. Sus ladridos los hacía Don Messick, el mismo actor que después le daría la voz a Scooby-Doo, mezclados con la grabación de un perro real.")

seg([r("RS"), r("FV")], "#7 UN FINAL CON OTRO HÉROE", "EL PILOTO PERDIDO",
    "Número siete: en los créditos finales aparecía otra serie. Hanna-Barbera había filmado un piloto de prueba de Jack Armstrong, la serie que nunca se hizo. Esas escenas no aparecen en ningún episodio, pero sí se colaron en los créditos de cierre de Jonny Quest. Así que en el final de cada capítulo veías, sin saberlo, a otros dos personajes escapando en un aerodeslizador.")
seg([r("SK"), r("PB")], "#7 UN FINAL CON OTRO HÉROE", "CRÉDITOS EQUIVOCADOS",
    "Ese piloto de prueba, junto con dibujos y guiones ilustrados de Wildey, fue lo que se usó para venderle la serie a la cadena ABC y a los patrocinadores. Y hay otro detalle raro con los créditos: en la colección en DVD de 2004, casi todos los episodios tienen los créditos de cierre equivocados, con nombres que no corresponden a cada capítulo.")

seg([r("RS"), r("IM")], "#6 LA VOZ DE JONNY", "TIM MATHESON",
    "Número seis: la voz de Jonny se volvió estrella de Hollywood. A Jonny lo interpretó Tim Matheson, que en 1964 era un actor adolescente. Años después fue Otter, uno de los protagonistas de la comedia Animal House, de 1978, trabajó con Steven Spielberg en la película 1941, y en 1980 hizo audición para ser Indiana Jones, un papel que finalmente ganó Harrison Ford. Matheson nació el 31 de diciembre de 1947, así que tenía apenas dieciséis años cuando se estrenó la serie.")
seg([r("LA"), r("WT")], "#6 LA VOZ DE JONNY", "EL VICEPRESIDENTE",
    "Más tarde, Tim Matheson fue el vicepresidente John Hoynes en la serie The West Wing, un papel que le dio dos nominaciones al Emmy. Y el papá de Jonny también tuvo una historia curiosa: al doctor Quest lo interpretó John Stephenson en cinco episodios, y en el resto de la serie lo hizo Don Messick, el mismo actor de los ladridos de Bandit y de Scooby-Doo.")

seg([r("SC"), r("AS")], "#5 LA VOZ DE HADJI", "DANNY BRAVO",
    "Número cinco: la voz de Hadji estuvo en Los siete magníficos. Hadji, el hermano adoptivo y mejor amigo de Jonny, tenía la voz de Danny Bravo, cuyo nombre real era Daniel Zaldívar, nacido en Los Ángeles en 1948. Antes de la serie, tuvo un pequeño papel en el clásico western Los siete magníficos, de 1960, y protagonizó la película For the Love of Mike.")
seg([r("FV"), r("RS")], "#5 LA VOZ DE HADJI", "ADIÓS EN 2025",
    "En la historia, Hadji es un niño huérfano que salva la vida del doctor Quest y termina adoptado por él, convirtiéndose en hermano de Jonny. Los dos son inseparables, los dos saben judo y se meten juntos en problemas. Danny Bravo es recordado sobre todo por ese personaje. Murió el 30 de octubre de 2025, a los setenta y siete años.")

seg([r("OP"), r("SK")], "#4 LA MÚSICA", "HOYT CURTIN",
    "Número cuatro: el tema de Jonny Quest era una tortura para los músicos. Lo compuso Hoyt Curtin, el autor de los temas de Los Picapiedra, Los Supersónicos y Los Pitufos. Se grabó en los estudios RCA de Hollywood con una banda de jazz completa: cuatro trompetas, seis trombones, cinco instrumentos de viento y una sección rítmica con percusión.")
seg([r("PB"), r("OP")], "#4 LA MÚSICA", "MI BEMOL MENOR",
    "Curtin contó que escribió el tema en una tonalidad asesina, mi bemol menor, porque él tocaba trombón y sabía que esas posiciones eran las más difíciles. Dijo que los trombonistas se mataban en la grabación porque nadie quería equivocarse. Y según Curtin, su pianista Jack Cookerly armó para la serie un sintetizador casero con cajas de naranjas, un teclado y miles de tubos al vacío.")

seg([r("WT"), r("LA")], "#3 RACE BANNON", "EL GUARDAESPALDAS",
    "Número tres: Race Bannon era un agente secreto con nombre prestado. Race era el agente de Inteligencia Uno asignado para cuidar a Jonny las veinticuatro horas del día, como maestro, compañero y guardián. Su diseño se basó en el actor Jeff Chandler, y no era solo un guardaespaldas: tenía cinta negra de tercer grado en judo y también era piloto.")
seg([r("IM"), r("SC")], "#3 RACE BANNON", "DOS TIRAS EN UNA",
    "¿Y su nombre? Salió de dos tiras cómicas que Wildey había propuesto antes de la serie. Una tenía un personaje llamado Race Dunhill, y la otra uno llamado Stretch Bannon. Wildey juntó los dos y así nació Race Bannon. Y según su biografía de personaje, Race nació en Wilmette, Illinois, hijo de John y Sarah Bannon.")

seg([r("AS"), r("PB")], "#2 LA CENSURA", "FALTABAN 5 MINUTOS",
    "Número dos: durante años viste una versión recortada. Como la serie era muy intensa para la televisión infantil, con armas y peligros reales, las repeticiones se editaron. En los años ochenta, cuando se transmitía dentro de un paquete de Hanna-Barbera, a cada episodio le faltaban unos cinco minutos, quitados por tiempo y por contenido. Y la edición en DVD de 2004 también tenía escenas editadas.")
seg([r("SK"), r("FV")], "#2 LA CENSURA", "SIN CORTES EN 2019",
    "Tuvieron que pasar más de cincuenta años para ver la serie completa. En junio de 2019 salió por primera vez en Blu-ray, con una nueva remasterización en alta definición, y esta vez los episodios se presentaron sin ediciones y sin censura. Se restauraron los diálogos que faltaban en el DVD, aunque algunos problemas de audio siguieron ahí.")

seg([r("RS"), r("WT")], "#1 SE NEGÓ A MORIR", "1986: NUEVOS EPISODIOS",
    "Y el número uno: Jonny Quest volvió una y otra vez. Después de veinte años de repeticiones, en 1986 se hicieron trece episodios nuevos, que funcionaron casi como una segunda temporada, con nuevas voces como Scott Menville y Rob Paulsen. Joseph Barbera contó que desde 1984 seis compañías distintas le habían ofrecido hacer una serie o una película de acción real. Esos trece episodios se pueden ver como la segunda temporada que nunca llegó en los años sesenta.")
seg([r("LA"), r("IM")], "#1 SE NEGÓ A MORIR", "21 VECES POR SEMANA",
    "En los noventa llegaron dos películas para televisión y una serie nueva, The Real Adventures of Jonny Quest, con escenas en computadora. Turner la estrenó en 1996 en tres canales a la vez, veintiuna veces por semana. La película de acción real del director Richard Donner nunca se filmó. Pero Jonny apareció en Harvey Birdman, en Jellystone, y hasta en Los Increíbles 2.")
seg([r("FV"), r("PB")], "#1 SE NEGÓ A MORIR", "LA PARODIA",
    "Y quizá el homenaje más famoso es una burla. La serie animada The Venture Bros., de Adult Swim, se desarrolló como una parodia de Jonny Quest y de otras series de aventuras parecidas, y usó a los personajes originales, o versiones apenas disfrazadas de ellos, como invitados. Y en 2015, Jonny y su equipo hasta se juntaron con Tom y Jerry en una película llamada Tom and Jerry: Spy Quest.")

seg([r("OP"), r("SC")], "JONNY QUEST (1964)", "¿CUÁL NO SABÍAS?",
    "Así que ya lo sabes: una serie que iba a ser de otro héroe, un título inspirado en James Bond, un perro que iba a ser mono, un tema musical que torturaba a los trombonistas, y solo veintiséis episodios que siguen vivos sesenta años después. ¿Cuál de estos quince datos no conocías? Cuéntamelo en los comentarios. Y si te gustó, suscríbete para más datos raros de las caricaturas clásicas. ¡Nos vemos en la próxima aventura!")

json.dump(S, open('/tmp/claude-0/s/699308201956/scratchpad/w/p03v44/script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
