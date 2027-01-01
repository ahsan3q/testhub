import json
# Footage: archive.org "meteoro-03-ladyarmaroid.org" (Latin-American Spanish dub, 1967-68), used muted.
# OP = original Japanese opening (1080p file, scaled); MA ep01, MB ep03, MC ep05, MD ep07, ME ep09, MF ep14,
# MG ep20, MH ep26, MI ep34, MJ ep45, MK ep51 - each slice = episode 150s..750s
OK = dict(OP=[(3, 118)], MA=[(5, 595)], MB=[(5, 595)], MC=[(5, 595)], MD=[(5, 595)], ME=[(5, 595)], MF=[(5, 540)],
          MG=[(5, 595)], MH=[(5, 595)], MI=[(5, 595)], MJ=[(5, 595)], MK=[(5, 595)])
SPAN = 40
def wins(k):
    w = []
    for (x, y) in OK[k]:
        a = x
        while a + 12 <= y:
            w.append((a, min(a + SPAN, y))); a += SPAN + 5
    return w
CNT = {}
def r(k):
    w = wins(k); n = CNT.get(k, 0); CNT[k] = n + 1
    a, b = w[(n * 2 + (n * 2 // len(w))) % len(w)] if len(w) > 2 else w[n % len(w)]
    return f"{k}@{a}-{b}"
S = []
def seg(src, label, cap, txt, **kw):
    d = dict(src=src, label=label, cap=cap, txt=txt); d.update(kw); S.append(d)

seg([r("OP"), r("MA")], "METEORO (1967)", "15 DATOS RAROS",
    "Un auto blanco con una gran letra M en el cofre, un volante lleno de botones secretos, un hermanito con un chimpancé que siempre se metía en problemas, y un corredor enmascarado que aparecía justo cuando más lo necesitabas. Si creciste viendo Meteoro, hoy te traigo quince datos raros de esta serie japonesa de 1967 que casi nadie conoce.")
seg([r("MB"), r("OP")], "METEORO (1967)", "DEL 15 AL 1",
    "Todos los datos vienen de fuentes documentadas, y algunos te van a cambiar la forma en que ves la serie. Vamos del quince al uno. Y quédate hasta el final, porque el dato número uno explica cómo una caricatura japonesa hecha hace casi sesenta años sigue regresando una y otra vez, con cómics, películas y hasta una serie nueva en desarrollo.")
seg([r("MC"), r("MD")], "ANTES DE EMPEZAR", "ABRIL DE 1967",
    "Primero, un poco de contexto. En Japón, la serie se llamaba Mach GoGoGo. La produjo el estudio Tatsunoko y se transmitió por Fuji Television desde abril de 1967 hasta marzo de 1968. Se hicieron cincuenta y dos episodios. En Estados Unidos se llamó Speed Racer, y en América Latina la conocimos como Meteoro. Y lo más curioso: llegó a la televisión estadounidense casi al mismo tiempo que en Japón.")

seg([r("MA"), r("ME")], "#15 SU NOMBRE REAL", "GŌ MIFUNE",
    "Número quince: Meteoro tenía un nombre japonés lleno de significado. En el original se llamaba Gō Mifune. Gō suena igual que la palabra japonesa para el número cinco, el número de su auto. Por eso lleva una letra G amarilla bordada en su camisa azul. Y el apellido Mifune era un homenaje a Toshiro Mifune, la gran estrella del cine japonés de esa época.")
seg([r("MF"), r("MB")], "#15 SU NOMBRE REAL", "UN HOMENAJE AL CINE",
    "Y no era el único homenaje. Su novia, a la que en inglés llamaron Trixie, en japonés se llamaba Michi Shimura, por el actor Takashi Shimura, que trabajó muchas veces junto a Toshiro Mifune. Por eso Trixie lleva una M en la blusa, por Michi. Y el mecánico Sabu llevaba una S en la camisa. En la versión latinoamericana, a Sabu lo conocimos como Bujía.")

seg([r("MG"), r("MC")], "#14 LA LETRA M", "¿MACH, MIFUNE O METEORO?",
    "Número catorce: la letra M del cofre no significaba lo que creías. Es el emblema de Mifune Motors, el negocio familiar de la serie original, y también aparece en el casco del protagonista. Pero cada país la interpretó a su manera. En Norteamérica todos asumieron que era la M de Mach Cinco. Y en la versión latinoamericana, la M pasó a ser la de Meteoro.")
seg([r("MH"), r("MD")], "#14 LA LETRA M", "RACER MOTORS, POPS MOTORS",
    "Y el nombre de la empresa también cambió de un idioma a otro. En la caricatura, Mifune Motors aparece como Pops Motors, por el apodo del papá. Y años después, en la película de 2008, la empresa se llamó Racer Motors. Así que una sola letra en el cofre terminó teniendo por lo menos tres significados distintos, según dónde vieras la serie: Mifune, Mach o Meteoro.")

seg([r("MA"), r("OP")], "#13 ELVIS + JAMES BOND", "LA RECETA SECRETA",
    "Número trece: Meteoro nació de dos películas de Hollywood. El creador, Tatsuo Yoshida, se inspiró en dos cintas muy populares en Japón en esos años: Viva Las Vegas, con Elvis Presley, y Goldfinger, de James Bond. De Elvis tomó la imagen del piloto de carreras, con el pañuelo en el cuello y el copete negro. Y de Bond, tomó el auto lleno de trucos.")
seg([r("MI"), r("ME")], "#13 ELVIS + JAMES BOND", "EL ASTON MARTIN DE 007",
    "El modelo fue el Aston Martin DB5 de James Bond, el auto lleno de aparatos escondidos que aparece en Goldfinger. Si lo piensas, el Mach Cinco es exactamente eso: un auto de carreras con gadgets secretos. Y la historia tampoco salió de la nada. Yoshida ya había dibujado antes un cómic de carreras más popular, llamado Pilot Ace, que le dio la estructura y el estilo de los personajes.")

seg([r("MJ"), r("MF")], "#12 PRIMERO FUE UN MANGA", "JUNIO DE 1966",
    "Número doce: Meteoro fue primero un cómic. Antes de la caricatura, Yoshida publicó Mach GoGoGo como manga en la revista Shōnen Book, de la editorial Shueisha, desde junio de 1966 hasta mayo de 1968. Y la serie animada usó varias historias del manga, como El gran plan, El desafío del corredor enmascarado o El motor secreto, aunque con pequeños cambios en el pasado de algunos personajes.")
seg([r("MK"), r("MG")], "#12 PRIMERO FUE UN MANGA", "CAMBIOS DE ÚLTIMA HORA",
    "¿Por qué hay diferencias entre el cómic y la caricatura? Porque se hicieron al mismo tiempo. Mientras el manga seguía saliendo, la serie ya estaba en producción, y la animación terminó usando borradores anteriores de las historias. Décadas después, en Estados Unidos se publicaron partes de ese manga original, y en 2008 salió completo en inglés, en una caja especial por los cuarenta años de la serie.")

seg([r("MB"), r("MH")], "#11 EL ESTUDIO", "TATSUNOKO, 1962",
    "Número once: Meteoro fue apenas la segunda caricatura de su estudio. Tatsuo Yoshida fundó Tatsunoko en octubre de 1962 junto con sus dos hermanos menores. Al principio era una empresa dedicada al manga, pero Yoshida se interesó por la animación. Su primera serie animada fue Space Ace, en 1965. La segunda fue Mach GoGoGo, y fue un éxito enorme en Estados Unidos.")
seg([r("MC"), r("MI")], "#11 EL ESTUDIO", "DESPUÉS VINO GATCHAMAN",
    "Ese éxito le abrió las puertas a Tatsunoko. Después produjo series como Gatchaman, que en inglés se conoció como Battle of the Planets, y Casshan. Yoshida buscaba un estilo diferente, con personajes de trazo detallado, inspirado en los cómics estadounidenses. Lamentablemente, murió de cáncer de hígado el 5 de septiembre de 1977, apenas diez años después del estreno de Meteoro.")

seg([r("MD"), r("MJ")], "#10 LOS BOTONES", "DE LA A A LA G",
    "Número diez: el volante del Mach Cinco era un control remoto de trucos. Meteoro activaba sus aparatos apretando botones marcados con letras, de la A a la G, en el centro del volante. Dato curioso: en el manga también había botones, pero las letras solo existen en la caricatura y en la película de 2008. Y cada botón escondía una sorpresa distinta para salir de cualquier peligro.")
seg([r("ME"), r("MK")], "#10 LOS BOTONES", "NO ERA EL MÁS RÁPIDO",
    "Lo más sorprendente es que el Mach Cinco no era el auto más poderoso de la serie. Tenía carrocería con forma de botella de refresco, interior rojo y dos asientos, pero otros vehículos, como el Auto Mamut o el auto del motor GRX, eran técnicamente superiores. Si Meteoro ganaba casi todas las carreras, era por su habilidad al volante, no por tener la mejor máquina.")

seg([r("MF"), r("MA")], "#9 RACER X", "ERA SU HERMANO",
    "Número nueve: el misterioso corredor enmascarado, Racer X, era el hermano mayor de Meteoro. En japonés se llamaba Fukumen Racer, es decir, el corredor enmascarado, y su nombre real era Kenichi Mifune. En inglés lo llamaron Rex Racer. Seis años antes, Rex había chocado un auto de carreras que construyó su papá, cuando iba ganando a menos de una vuelta del final.")
seg([r("MG"), r("MB")], "#9 RACER X", "EL NÚMERO 9",
    "Su papá explotó de enojo y lo regañó, y Rex se fue de la casa, jurando convertirse en el mejor piloto del mundo. Volvió con una máscara y un auto amarillo con el número nueve, el Shooting Star, la estrella fugaz. Y muchas veces perdía carreras a propósito para proteger a su hermano de los tramposos. Meteoro ganaba, Racer X llegaba segundo, y desaparecía sin que nadie lo notara.")

seg([r("MH"), r("MC")], "#8 EL HERMANITO Y EL CHANGO", "KURIO Y SANPEI",
    "Número ocho: el hermanito y su chimpancé tenían nombres japoneses que casi nadie conoce. El niño se llamaba Kurio Mifune, y el chimpancé, Sanpei. En inglés los llamaron Spritle y Chim-Chim. Según Peter Fernandez, el adaptador de la serie al inglés, a Spritle lo llamaron así por ser un duende inquieto, y a Chim-Chim, simplemente por ser un chimpancé.")
seg([r("MI"), r("MD")], "#8 EL HERMANITO Y EL CHANGO", "IGUALITOS",
    "Los dos vestían igual, con el mismo overol y la misma gorra a rayas, y muchas veces hacían exactamente los mismos movimientos. Eran rebeldes, se metían en problemas, y los sobornaban con dulces. Pero casi siempre, sin querer, sus travesuras terminaban salvando a Meteoro de algún peligro. Y en la película de 2008, los dos aparecieron casi idénticos a la caricatura.")

seg([r("MJ"), r("ME")], "#7 TRIXIE", "NO ERA UNA DAMISELA",
    "Número siete: la novia de Meteoro rompía las reglas de su época. A diferencia de casi todos los personajes femeninos de las caricaturas de entonces, Trixie no era una víctima indefensa. Volaba su propio helicóptero durante las carreras para vigilar la pista, y en el manga se explica que su papá era presidente de una compañía de aviación, Shimura Aviation.")
seg([r("MK"), r("MF")], "#7 TRIXIE", "A VECES ELLA LO RESCATABA",
    "Y cuando había que pelear, Trixie demostraba estar a la altura de Meteoro. Si los villanos la capturaban, no lloraba ni suplicaba: les daba una buena regañada hasta que la rescataban o escapaba sola. Y en varias ocasiones fue ella la que rescató a Meteoro o a otros personajes. Eso sí, para la comedia, se ponía celosa cada vez que él le prestaba atención a otra chica.")

seg([r("MA"), r("MG")], "#6 LAS VOCES EN INGLÉS", "UN HOMBRE PARA TODO",
    "Número seis: en inglés, casi toda la serie dependía de dos personas. Peter Fernandez escribió y dirigió los diálogos en inglés, y además hizo muchas de las voces, entre ellas las de Speed y de Racer X. También reacomodó la melodía del tema, compuesto por Nobuyoshi Koshibe, y le escribió la letra en inglés, la canción que millones de niños estadounidenses aprendieron de memoria.")
seg([r("MB"), r("MH")], "#6 LAS VOCES EN INGLÉS", "UNA SOLA ACTRIZ",
    "La otra era Corinne Orr, una actriz canadiense. Ella interpretó a Trixie y a todos los personajes femeninos de la serie, y además era la voz ronquita del hermanito Spritle. Años después, Fernandez y Orr recorrieron Estados Unidos con un Mach Cinco de verdad para promover una campaña de seguridad infantil. Fernandez murió en 2010, y Orr quedó como la última integrante viva del elenco en inglés.")

seg([r("MC"), r("MI")], "#5 EL PRIMER GRAN ÉXITO", "ANTES DE QUE EXISTIERA EL 'ANIME'",
    "Número cinco: Meteoro fue uno de los primeros grandes éxitos del anime en Estados Unidos. Los derechos en inglés los compró la distribuidora Trans-Lux, y la serie se estrenó en la televisión estadounidense en el verano de 1967. Fue tan exitosa que, según Wikipedia, definió lo que era el anime en ese país hasta los años noventa, con una audiencia estimada de cuarenta millones de espectadores entre los sesenta y los setenta.")
seg([r("MD"), r("MJ")], "#5 EL PRIMER GRAN ÉXITO", "EL NÚMERO 29 DE IGN",
    "Y eso que su animación no era perfecta. En una reseña de la revista Gateways, el crítico Jape Trostle escribió que, aunque la animación muchas veces era de mala calidad, como de línea de ensamblaje, fue una de las primeras caricaturas con el aspecto distintivo del anime, que terminaría influyendo en toda la animación. Y el sitio IGN la puso en el lugar veintinueve de sus cien mejores series animadas.")

seg([r("OP"), r("MK")], "#4 EL TRUCO DE MATRIX", "MÁS DE 30 AÑOS ANTES",
    "Número cuatro: la entrada de Meteoro hizo algo que el cine tardaría décadas en popularizar. Al final de la secuencia de apertura, Meteoro salta del Mach Cinco y se queda congelado en el aire, mientras la cámara gira a su alrededor, de frente a un costado. Es uno de los primeros ejemplos en el anime de lo que hoy se conoce como tiempo bala, el efecto que se hizo famoso con Matrix.")
seg([r("ME"), r("MA")], "#4 EL TRUCO DE MATRIX", "Y LOS WACHOWSKI...",
    "Y aquí viene lo curioso: los hermanos Wachowski, los creadores de Matrix, fueron justamente quienes escribieron y dirigieron la película de acción real de Meteoro, estrenada el 9 de mayo de 2008. Así que, de alguna manera, el efecto que en 1967 se veía en la entrada de esta caricatura regresó, cuatro décadas después, de la mano de los mismos directores que lo hicieron famoso en el cine.")

seg([r("MF"), r("MB")], "#3 EL AUTO MAMUT", "50 MILLONES EN ORO",
    "Número tres: uno de los villanos tenía un plan que no cuadraba con la física. En la serie aparece el Auto Mamut, supuestamente el vehículo de carreras más grande del mundo, rojo y parecido a un tren de carretera. Lo construyó un villano usando cincuenta millones de dólares en lingotes de oro robados, para sacarlos del país disfrazados de auto durante una carrera sin límites.")
seg([r("MG"), r("MC")], "#3 EL AUTO MAMUT", "NO ALCANZABA EL ORO",
    "El problema es que las cuentas no salen. Con el precio del oro de esa época, treinta y cinco dólares la onza, esa cantidad de oro ocuparía solo unos setenta y cuatro pies cúbicos, poco más de dos metros cúbicos: cabría en un cubo de menos de metro y medio por lado. Nada que ver con un vehículo gigante. Y otro detalle: el auto Melange se llamaba así por un error de traducción; debía llamarse Marengo, como el caballo de Napoleón.")

seg([r("MH"), r("MD")], "#2 SOLO CAMBIARON EL AUDIO", "CASI SIN CENSURA",
    "Número dos: la serie casi no se censuró en la imagen. A diferencia de otras caricaturas importadas, al adaptar Meteoro se cambió mucho el sonido, los diálogos y se agregó un narrador, pero la imagen casi no se editó. Lo que sí cambió fueron los nombres de los villanos, que se volvieron más caricaturescos. Por ejemplo, el episodio japonés de los autos ninja pasó a llamarse La banda de asesinos.")
seg([r("MI"), r("ME")], "#2 SOLO CAMBIARON EL AUDIO", "TEMAS MUY REALES",
    "Por eso Meteoro se sentía más intensa que otras caricaturas de la época. Según Wikipedia, la serie original tenía temas más realistas, como la violencia de pandillas y los lazos familiares. En el penúltimo episodio, por ejemplo, una organización terrorista engaña a Meteoro y al Equipo de Autos Acróbatas para enfrentarlos en una carrera con bombas de tiempo escondidas en los autos.")

seg([r("MJ"), r("MF")], "#1 NUNCA SE FUE", "MTV, CARTOON NETWORK Y BOOMERANG",
    "Y el número uno: Meteoro se negó a desaparecer. En los años noventa, una empresa llamada Speed Racer Enterprises compró los derechos, y la serie original volvió en repeticiones en MTV, de madrugada. En 1996 pasó a Cartoon Network, y luego a Boomerang, hasta 2005. En 1993 hasta se juntaron dos episodios para hacer una película de cine, con una caricatura de regalo: el Coronel Bleep.")
seg([r("MK"), r("MG")], "#1 NUNCA SE FUE", "DEL FRACASO AL CULTO",
    "Vinieron remakes: una serie estadounidense de 1993 que Tatsunoko no autorizó y que duró solo trece episodios, una nueva versión japonesa en 1997, y otra serie en 2008. La película de los Wachowski fue un fracaso de taquilla, con menos de noventa y tres millones de dólares contra un presupuesto de al menos ciento veinte, pero con los años se volvió película de culto.")
seg([r("MA"), r("MH")], "METEORO (1967–2027)", "SIGUE CORRIENDO",
    "En diciembre de 2013, Tatsunoko recuperó todos los derechos de la franquicia. En 2022 se anunció que J. J. Abrams prepara una serie de acción real para Apple TV Plus. En 2025 salió un nuevo cómic en Estados Unidos con muy buenas críticas. Y una empresa estadounidense volvió a lanzar la serie original en 2024. Casi sesenta años después, el Mach Cinco sigue corriendo.")
seg([r("OP"), r("MB")], "METEORO (1967)", "¿CUÁL NO SABÍAS?",
    "Así que ya lo sabes: un nombre que significa cinco, una letra M con tres significados, un auto inspirado en James Bond y un efecto que se adelantó más de treinta años a Matrix. ¿Cuál de estos quince datos no conocías? ¿Y qué botón del Mach Cinco te hubiera gustado tener? Cuéntamelo en los comentarios. Y si te gustó, suscríbete y activa la campanita para más datos raros de las caricaturas que marcaron nuestra infancia. ¡Nos vemos en la próxima carrera!")

json.dump(S, open('/tmp/claude-0/s/699308201956/scratchpad/w/p03v43/script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
