import json
# keys: PA PB Popeye and Son (1987) | TA TB Tom & Jerry Show (1975) | GA GB 13 Ghosts of Scooby-Doo (1985)
#       DA DB DC Daffy & Speedy (1965-68) | KA KB KC KD Gene Deitch Tom & Jerry (1961-62) | FZ Flintstones "El Gran Gazoo" (1965)
#       SC SD Scooby-Doo and Scrappy-Doo (1979)
# allowed (clean) intervals per key, after reviewing chk/d_*.jpg; titles, credits, logos, black frames excluded
OK = dict(
 PA=[(75,630)], PB=[(70,630)],
 TA=[(20,165),(178,430)], TB=[(15,430)],
 GA=[(30,84),(102,690)], GB=[(0,104),(126,468),(552,690)],
 DA=[(42,365)], DB=[(30,150),(175,245),(335,355)],
 KA=[(42,495)], KB=[(32,398)], KC=[(32,430)], KD=[(32,158),(178,380)],
 FZ=[(5,995)], SC=[(5,695)], SD=[(12,695)])
SPAN = 40
def wins(k):
    w = []
    for (x, y) in OK[k]:
        a = x
        while a + 12 <= y:
            w.append((a, min(a + SPAN, y))); a += SPAN + 5
    return w
CNT = {}
def r(k, i=None):
    w = wins(k); n = CNT.get(k, 0); CNT[k] = n + 1
    a, b = w[(n * 2 + (n * 2 // len(w))) % len(w)] if len(w) > 2 else w[n % len(w)]
    return f"{k}@{a}-{b}"
S = []
def seg(src, label, cap, txt, **kw):
    d = dict(src=src, label=label, cap=cap, txt=txt); d.update(kw); S.append(d)

seg([r("SC", 0), r("FZ", 0)], "LOS CAMBIOS MÁS ODIADOS", "¿QUÉ LE HICIERON?",
    "Un extraterrestre verde que llega a la Edad de Piedra. Un Tom y Jerry donde el gato y el ratón son mejores amigos. Un Popeye casado con un hijo que odia las espinacas. Y un cachorro que muchos fans de Scooby-Doo no soportan... pero que, en realidad, salvó la serie. Hoy te traigo los cambios más odiados de las caricaturas clásicas.")
seg([r("TA", 0), r("KA", 0)], "LOS CAMBIOS MÁS ODIADOS", "DEL 7 AL 1",
    "Son siete casos documentados, de los años sesenta a los ochenta, en los que un estudio decidió cambiar una caricatura que ya funcionaba. A veces por dinero, a veces por la censura, y a veces por desesperación. Vamos del siete al uno, y quédate hasta el final, porque el número uno tiene la historia más sorprendente de todas.")

# 7 Popeye and Son
seg([r("PA", 0), r("PB", 0)], "#7 POPEYE AND SON (1987)", "POPEYE, CASADO Y CON HIJO",
    "Número siete: Popeye and Son, de 1987. Hanna-Barbera y King Features hicieron una serie donde Popeye por fin estaba casado con Olivia, y tenían un hijo llamado Popeye Junior. El chico heredó la fuerza de su papá cuando come espinacas. El problema: Junior odiaba el sabor de las espinacas. Él prefería las hamburguesas, como Pilón, para gran decepción de Popeye.")
seg([r("PA", 1), r("PB", 1)], "#7 POPEYE AND SON (1987)", "BRUTUS TAMBIÉN TENÍA FAMILIA",
    "Y no era el único cambio. Brutus también estaba casado, con una mujer llamada Lizzie, y tenía un hijo llamado Tank. Así que la vieja rivalidad entre Popeye y Brutus pasó también a sus hijos. Otra diferencia importante: Jack Mercer, la voz clásica de Popeye, había muerto en 1984, y el papel lo tomó Maurice LaMarche.")
seg([r("PA", 2), r("PB", 2)], "#7 POPEYE AND SON (1987)", "SOLO 13 EPISODIOS",
    "El resultado duró muy poco. Popeye and Son se transmitió por la cadena CBS del 19 de septiembre al 12 de diciembre de 1987: una sola temporada, con trece episodios. Y si creciste con Popeye, es muy posible que nunca hayas visto esta versión, donde el marinero tenía un hijo que se negaba a comer espinacas.")

# 6 Tom & Jerry 1975
seg([r("TA", 1), r("TB", 1)], "#6 TOM Y JERRY (1975)", "¿AHORA SON AMIGOS?",
    "Número seis: el Tom y Jerry de 1975. Ese año, Tom y Jerry regresaron con sus creadores originales, William Hanna y Joseph Barbera, en una serie para los sábados por la mañana en ABC. Pero había un cambio enorme: el gato y el ratón, que llevaban más de treinta años persiguiéndose, ahora eran amigos pacíficos que se iban juntos de aventuras.")
seg([r("TA", 2), r("TB", 2)], "#6 TOM Y JERRY (1975)", "UN MOÑO ROJO",
    "Hasta cambiaron de look: Jerry ahora usaba un moño rojo. ¿Por qué tanta amistad? Según Wikipedia, Hanna-Barbera tenía que cumplir las estrictas reglas contra la violencia en la televisión infantil de esa época. Y una caricatura famosa justamente por sus golpes, sartenes y trampas, de pronto se quedó sin lo que la hacía funcionar.")
seg([r("TA", 3), r("TB", 3)], "#6 TOM Y JERRY (1975)", "CON GRAPE APE Y MUMBLY",
    "Se hicieron cuarenta y ocho cortos de siete minutos, que se transmitieron junto a otras caricaturas como Grape Ape y Mumbly, del 6 de septiembre de 1975 al 3 de septiembre de 1977. Y según Wikipedia, esa fórmula de los amigos nunca se volvió a usar en las versiones nuevas de Tom y Jerry. El gato y el ratón volvieron a perseguirse.")
seg([r("TA", 4), r("TB", 4)], "#6 TOM Y JERRY (1975)", "LA MODA DE LOS BEBÉS",
    "Y años después llegó otro cambio muy discutido: la moda de convertir a los personajes clásicos en niños. En 1990 se estrenó Tom y Jerry Kids, con versiones pequeñas del gato y el ratón, en Fox Kids. Wikipedia la describe como parte de una de las grandes tendencias de la televisión de los ochenta y noventa: hacer versiones infantiles de las estrellas de siempre.")

# 5 13 Ghosts
seg([r("GA", 0), r("GB", 0)], "#5 LOS 13 FANTASMAS (1985)", "¿DÓNDE ESTÁN FRED Y VILMA?",
    "Número cinco: Los 13 fantasmas de Scooby-Doo, de 1985. En esta versión, Scooby y Shaggy son engañados para abrir el Cofre de los Demonios, y liberan a los trece fantasmas más terribles del mundo. Pero los fans notaron algo de inmediato: Fred y Vilma no estaban. Solo quedaban Daphne, Shaggy, Scooby, Scrappy... y un niño nuevo llamado Flim Flam.")
seg([r("GA", 1), r("GB", 1)], "#5 LOS 13 FANTASMAS (1985)", "VINCENT PRICE",
    "Y en lugar de desenmascarar a un señor disfrazado, ahora los monstruos eran reales. El gran acierto de la serie fue su aliado: un brujo llamado Vincent Van Ghoul, basado en el actor de películas de terror Vincent Price, y con la voz del propio Vincent Price. Desde su bola de cristal, el brujo ayudaba al grupo en su viaje alrededor del mundo.")
seg([r("GA", 2), r("GB", 2)], "#5 LOS 13 FANTASMAS (1985)", "EL FANTASMA QUE NUNCA LLEGÓ",
    "Pero la serie terminó con solo trece episodios, y hasta hoy es la más corta de toda la franquicia de Scooby-Doo. Lo más raro: nunca atraparon a los trece fantasmas. La historia quedó sin final durante más de treinta años, hasta que en 2019 una película, Scooby-Doo! and the Curse of the 13th Ghost, por fin mostró al último fantasma.")
seg([r("GA", 3), r("GB", 3)], "#5 LOS 13 FANTASMAS (1985)", "EXPLICARON LA AUSENCIA",
    "Y en esa misma película de 2019 por fin explicaron dónde estaban Fred y Vilma durante todo ese tiempo. Según la historia, se habían ido a un campamento de verano. Así de simple. Treinta y cuatro años después, los guionistas cerraron una de las preguntas que más se hacían los fans de la serie cuando la veían de niños.")

# 4 Daffy & Speedy
seg([r("DA", 0), r("DB", 0)], "#4 LUCAS CONTRA SPEEDY", "UNA PAREJA OBLIGADA",
    "Número cuatro: el Pato Lucas contra Speedy González. En los años sesenta, Warner Bros. le pasó la producción de sus caricaturas al estudio DePatie-Freleng. Y en varias de esas caricaturas, el Pato Lucas se convirtió en el rival de Speedy González, que lo llamaba el pato loco.")
seg([r("DA", 3), r("DA", 1)], "#4 LUCAS CONTRA SPEEDY", "PROHIBIDO USAR A BUGS",
    "Lo curioso es que no fue idea de los directores. Según el director Robert McKimson, les prohibieron usar a Bugs Bunny, y la pareja de Lucas y Speedy fue una orden de los ejecutivos. Wikipedia la describe como una pareja poco armoniosa. Y en muchas de las últimas caricaturas, el pato ya ni siquiera era un villano completo, sino un personaje más simpático.")
seg([r("DB", 1), r("DB", 3)], "#4 LUCAS CONTRA SPEEDY", "DE 1965 A 1968",
    "Esa pareja duró de 1965 a 1968. Su primera caricatura juntos fue It's Nice to Have a Mouse Around the House, de 1965. Y la última fue See Ya Later Gladiator, de 1968, donde los dos viajan en una máquina del tiempo a la Roma antigua, terminan en la arena de los gladiadores, y acaban con el emperador Nerón tocando el violín en la banda de Speedy.")
seg([r("DA", 2), r("DB", 2)], "#4 LUCAS CONTRA SPEEDY", "'LA PEOR DE WARNER'",
    "Y ese corto tiene una fama terrible: según Wikipedia, los fans de la animación lo llaman la peor caricatura que hizo Warner Bros. Además, fue el último corto de cine de la época dorada protagonizado por los personajes clásicos de Warner. Después, hasta que el departamento cerró en 1969, solo quedaron personajes nuevos, como Cool Cat o Merlin, el ratón mágico.")

# 3 Gene Deitch Tom & Jerry
seg([r("KA", 1), r("KB", 0)], "#3 TOM Y JERRY DESDE PRAGA", "HECHOS DETRÁS DE LA CORTINA DE HIERRO",
    "Número tres: el Tom y Jerry hecho en Checoslovaquia. El estudio de animación de MGM había cerrado en 1957. Pero en 1961, MGM decidió revivir a Tom y Jerry, y contrató a un estudio en Praga, del otro lado de la Cortina de Hierro. El director fue el estadounidense Gene Deitch, que vivía en Praga desde 1959.")
seg([r("KC", 0), r("KD", 0)], "#3 TOM Y JERRY DESDE PRAGA", "NO LE GUSTABA TOM Y JERRY",
    "Lo curioso es que a Deitch no le gustaba Tom y Jerry. Venía de otro estilo de animación y pensaba que eran caricaturas innecesariamente violentas. Después cambió de opinión: dijo que nadie se tomaba en serio esa violencia, que era una parodia de las emociones humanas exageradas, y que era como la historia de David y Goliat, donde el pequeño puede ganar.")
seg([r("KA", 2), r("KB", 1)], "#3 TOM Y JERRY DESDE PRAGA", "10 MIL DÓLARES POR CORTO",
    "El problema fue el resultado. El equipo solo había visto unos pocos cortos originales, y tenía un presupuesto de apenas diez mil dólares por cortometraje. La animación era limitada y brusca, los fondos eran simples y angulares, y el sonido tenía música electrónica, mucho eco, efectos futuristas y diálogos murmurados. Muchos los consideran casi surrealistas, aunque esa no era la intención.")
seg([r("KC", 1), r("KD", 1)], "#3 TOM Y JERRY DESDE PRAGA", "NOMBRES CAMBIADOS",
    "Y había un detalle político: para que no se relacionara la serie con el comunismo, Deitch cambió los nombres checos de su equipo en los créditos para que sonaran más estadounidenses. Por ejemplo, el compositor Štěpán Koníček aparecía como Steven Konichek. Y en la tarjeta final no aparecía la frase hecho en Hollywood, ni se decía dónde se había producido.")
seg([r("KA", 3), r("KB", 2)], "#3 TOM Y JERRY DESDE PRAGA", "UN DUEÑO MUY VIOLENTO",
    "Los cortos también cambiaron al dueño de Tom. Ya no aparecía la empleada de la casa de los cortos originales, sino un hombre calvo, gordo y de muy mal genio, que castigaba a Tom con muchísima violencia, y ese personaje fue muy mal recibido. Además, Tom y Jerry salían de la casa hacia lugares exóticos: un barco ballenero del siglo diecinueve, la antigua Grecia o el Viejo Oeste.")
seg([r("KC", 2), r("KD", 2)], "#3 TOM Y JERRY DESDE PRAGA", "LOS PEORES... Y UN ÉXITO",
    "Hoy, esos trece cortos se consideran muchas veces los peores de Tom y Jerry en el cine. El propio Deitch dijo que, por la inexperiencia y el bajo presupuesto, casi no tenían oportunidad de triunfar, y que entendía las críticas. Pero aquí está lo raro: fueron un éxito comercial. En 1962, Tom y Jerry superó a Looney Tunes como la serie de cortos animados más taquillera, un puesto que Looney Tunes tenía desde hacía dieciséis años.")

# 2 Gazoo
seg([r("FZ", 0), r("FZ", 1)], "#2 EL GRAN GAZOO (1965)", "UN EXTRATERRESTRE EN LA EDAD DE PIEDRA",
    "Número dos: el Gran Gazoo. En la sexta y última temporada de Los Picapiedra, el 29 de octubre de 1965, apareció un pequeño científico verde que flotaba en el aire. Lo habían exiliado de su planeta por inventar un arma capaz de destruir todo, y su platillo volador se estrelló justo en la Edad de Piedra, donde lo encontraron Pedro y Pablo.")
seg([r("FZ", 2), r("FZ", 3)], "#2 EL GRAN GAZOO (1965)", "'TONTOS'",
    "Gazoo podía hacer casi cualquier cosa: aparecer y desaparecer objetos, teletransportarse, congelar el tiempo y viajar por él. Pero cada vez que intentaba ayudar, empeoraba las cosas. Llamaba a Pedro y a Pablo dum-dums, es decir, tontos. Y solo ellos, los niños y los animales podían verlo, así que Vilma creía que Pedro estaba hablando solo.")
seg([r("FZ", 4), r("FZ", 5)], "#2 EL GRAN GAZOO (1965)", "IBA A LLAMARSE PROFESOR OGG",
    "El personaje fue creado por la guionista Joanna Lee, que escribió más de veinte episodios de la serie. En el primer borrador, el episodio se llamaba El mago de Ogg, y Gazoo se iba a llamar Profesor Ogg. Otros nombres que se propusieron fueron Rip van Zonk y Hocus el Pocus. Y su voz era del comediante Harvey Korman, famoso después por El show de Carol Burnett.")
seg([r("FZ", 6), r("FZ", 7)], "#2 EL GRAN GAZOO (1965)", "'SALTÓ EL TIBURÓN'",
    "El problema: según Wikipedia, Gazoo es un personaje absurdo que altera la premisa de la serie. Como llegó a mitad de la última temporada, fans y críticos lo citan a menudo como el ejemplo de cuando Los Picapiedra saltaron el tiburón, la expresión en inglés para el momento en que una serie empieza a decaer. Y su comportamiento insoportable se menciona como otro factor de la cancelación.")
seg([r("FZ", 8), r("FZ", 9)], "#2 EL GRAN GAZOO (1965)", "EL ÚLTIMO EPISODIO",
    "Los Picapiedra terminó el 1 de abril de 1966, después de seis temporadas. Pero Gazoo no desapareció: siguió apareciendo en muchos comerciales del cereal Pebbles, en otras series, y en la película de 2000, Los Picapiedra en Viva Rock Vegas, interpretado por Alan Cumming. Un personaje tan criticado terminó siendo de los más usados.")

# 1 Scrappy
seg([r("SC", 1), r("SD", 0)], "#1 SCRAPPY-DOO (1979)", "EL SOBRINO DE SCOOBY",
    "Y el número uno: Scrappy-Doo. En 1979 apareció el sobrino de Scooby-Doo, un cachorro de gran danés pequeño, valiente y peleonero, que siempre quería enfrentarse a los monstruos. Su primera voz fue de Lennie Weinrib, y desde 1980 lo interpretó Don Messick, el mismo actor que hacía la voz de Scooby. Y el productor Tom Ruegger lo resumió así: es mucho más fácil querer a Scooby que querer a Scrappy.")
seg([r("SC", 2), r("SD", 1)], "#1 SCRAPPY-DOO (1979)", "SCOOBY IBA A SER CANCELADO",
    "Pero aquí está el giro: Scrappy salvó a Scooby-Doo. En 1979, la audiencia del programa estaba cayendo, y Fred Silverman, uno de sus grandes defensores en ABC, se había ido a NBC. ABC iba a elegir entre Scooby-Doo y un piloto nuevo del estudio Ruby-Spears. Así que Hanna-Barbera cambió el programa por completo, y le agregó a Scrappy.")
seg([r("SC", 3), r("SD", 2)], "#1 SCRAPPY-DOO (1979)", "Y FUNCIONÓ",
    "Y funcionó. Según Wikipedia, la audiencia subió con la llegada de Scrappy, y el personaje siguió siendo un éxito durante la siguiente década. Un editor de historias explicó por qué: antes era difícil meter a Shaggy y a Scooby en situaciones peligrosas, pero Scrappy simplemente los cargaba y los llevaba ahí. Se lanzaba sin pensar. Era todo lo contrario de Shaggy y Scooby.")
seg([r("SC", 4), r("SD", 3)], "#1 SCRAPPY-DOO (1979)", "ADIÓS A FRED, DAPHNE Y VILMA",
    "El costo fue alto para el resto del grupo. En la serie de 1979, Fred, Daphne y Vilma se volvieron cada vez menos importantes en las historias, y para la siguiente temporada fueron eliminados. Shaggy, Scooby y Scrappy se quedaron como protagonistas. Es decir: la llegada de Scrappy coincidió con la salida de la pandilla original, algo que muchos fans nunca le perdonaron.")
seg([r("SC", 5), r("SD", 4)], "#1 SCRAPPY-DOO (1979)", "EL VILLANO DE LA PELÍCULA",
    "El rechazo llegó hasta el cine. En la película con actores de Scooby-Doo, de 2002, Scrappy resultó ser el villano principal, que quería vengarse de la pandilla por haberlo abandonado. El guionista James Gunn admitió después que no sabía lo popular que era Scrappy entre los niños, y dijo que todavía le parecía gracioso, pero que había niños que se enojaron de verdad.")
seg([r("SC", 6), r("SD", 5)], "#1 SCRAPPY-DOO (1979)", "¿HÉROE O VILLANO?",
    "Así que la próxima vez que alguien diga que Scrappy-Doo arruinó a Scooby-Doo, recuerda esto: sin él, es posible que la serie hubiera sido cancelada en 1979, y que no existieran todas las películas y series que vinieron después. El personaje más criticado de la franquicia quizás fue el que la mantuvo viva.")

seg([r("GA", 4), r("KA", 4)], "LOS CAMBIOS MÁS ODIADOS", "¿ARRUINARON O SALVARON?",
    "Y fíjate en el patrón: casi todos estos cambios nacieron de algo que estaba fuera de las caricaturas. Las reglas contra la violencia, un presupuesto pequeño, una orden de los ejecutivos, o una audiencia que bajaba. Algunos cambios desaparecieron rápido, como Popeye Junior. Otros, como Scrappy y Gazoo, se quedaron décadas, aunque mucha gente diga que los odia.")
seg([r("TB", 5), r("FZ", 10)], "LOS CAMBIOS MÁS ODIADOS", "¿CUÁL ODIABAS TÚ?",
    "Ahora quiero saber tu opinión: ¿cuál de estos cambios te parece el peor? ¿Y crees que Scrappy-Doo arruinó o salvó a Scooby-Doo? Cuéntamelo en los comentarios. Y si te gustó, suscríbete y activa la campanita para más historias de las caricaturas que marcaron nuestra infancia. Nos vemos en el próximo video.")

json.dump(S, open('/tmp/claude-0/s/699308201956/scratchpad/w/p03v42/script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
