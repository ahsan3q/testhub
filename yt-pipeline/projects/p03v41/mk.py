import json
W = {}  # usable windows per key (filled after contact-sheet review)
EXCL = {}
# 1973 series = Portuguese-dub archive.org item "super-amigos-dublado" (S01 = 1973), video only:
# FA S01E01, FB S01E02, FC S01E03 (G.E.E.C.), FG S01E09, FJ S01E10 (Frerps, Plastic Man), FL S01E14 (Gulliver), FM S01E13, FP S01E16
# EA = Challenge of the Superfriends (1978) slice, used only for the later-years segments; IN = 1973 opening
OK = dict(FA=[(5,695)], FB=[(5,695)], FC=[(5,695)], FG=[(5,695)], FJ=[(5,550),(572,695)], FL=[(5,530)], FM=[(5,128),(146,695)], FP=[(5,615),(648,695)],
          EA=[(5,655)], IN=[(4,16),(14,23),(29,42),(41,55)])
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

seg([r("IN"), r("FA")], "SÚPER AMIGOS (1973)", "15 DATOS RAROS",
    "Antes de la Liga de la Justicia que conoces hoy, hubo un grupo de héroes que los sábados por la mañana resolvía todo... hablando. Tenían un perro que hablaba, dos ayudantes sin ningún poder, y un cuartel copiado de una estación de tren real. Hoy te traigo quince datos raros de Súper Amigos, la serie de Hanna-Barbera que se estrenó en 1973.")
seg([r("FB"), r("FC")], "SÚPER AMIGOS (1973)", "DEL 15 AL 1",
    "Todos los datos vienen de fuentes documentadas, y algunos te van a sorprender, sobre todo si creciste viendo a Superman, Batman, Robin, la Mujer Maravilla y Aquaman reunidos en el Salón de la Justicia. Vamos del quince al uno. Y quédate hasta el final, porque el dato número uno explica cómo una serie cancelada después de una sola temporada terminó durando doce años.")
seg([r("IN"), r("FG")], "ANTES DE EMPEZAR", "8 DE SEPTIEMBRE DE 1973",
    "Primero, un poco de contexto. Súper Amigos se estrenó en la cadena ABC el 8 de septiembre de 1973. La produjo Hanna-Barbera, el estudio de Los Picapiedra y Scooby-Doo, y estaba basada en los cómics de la Liga de la Justicia de DC. El equipo era de cinco héroes: Superman, Batman y Robin, la Mujer Maravilla y Aquaman. Y cada episodio duraba casi una hora.")

seg([r("FA"), r("FG")], "#15 EL NOMBRE", "¿POR QUÉ NO 'LIGA DE LA JUSTICIA'?",
    "Número quince: no se llamó Liga de la Justicia por una razón política. Según Wikipedia, la cadena cambió el nombre del grupo a Súper Amigos para evitar cualquier acusación de patriotismo extremo. La Wikipedia en español agrega que el nombre Liga de la Justicia de América se consideró políticamente incorrecto en la época de la guerra de Vietnam y los años que siguieron.")
seg([r("FB"), r("FJ")], "#15 EL NOMBRE", "PERO SE LES ESCAPABA",
    "Lo curioso es que el nombre nunca desapareció del todo. En la narración del principio, el cuartel se describe como el gran salón de la Liga de la Justicia. Y en varios episodios, los propios héroes se referían a sí mismos como la Liga de la Justicia. Es decir: cambiaron el título del programa, pero dentro de la historia, el equipo seguía siendo el mismo.")

seg([r("FC"), r("FL")], "#14 SOLO 16 EPISODIOS", "UNA SOLA TEMPORADA",
    "Número catorce: la primera serie fue cortísima. Solo se hicieron dieciséis episodios de una hora. El primero, El pirata del poder, salió el 8 de septiembre de 1973, y el último episodio nuevo, Los hombres de agua, se transmitió el 22 de diciembre de ese mismo año. Es decir, todo lo nuevo de la primera temporada cupo en poco más de tres meses.")
seg([r("FG"), r("FM")], "#14 SOLO 16 EPISODIOS", "CANCELADA EN 1974",
    "Después, ABC repitió esos mismos dieciséis episodios varias veces, hasta el 24 de agosto de 1974. Y ahí la serie fue cancelada. Siguió apareciendo en repeticiones, pero no se produjo nada nuevo durante años. Si la recuerdas como algo que estaba siempre en la tele, no es tu imaginación: fueron muchas repeticiones de muy pocos episodios.")

seg([r("FJ"), r("FP")], "#13 HÉROES SIN GOLPES", "LA PRESIÓN DE LOS PADRES",
    "Número trece: los Súper Amigos casi no peleaban, y había una razón. A finales de los años sesenta, un grupo de padres de Massachusetts llamado Action for Children's Television presionó al Congreso y a la Comisión Federal de Comunicaciones contra las caricaturas violentas de superhéroes. Series como Space Ghost, Los Herculoides y Los Cuatro Fantásticos salieron del aire para la temporada de 1969 a 1970.")
seg([r("FL"), r("FA")], "#13 HÉROES SIN GOLPES", "VILLANOS CON BUENAS INTENCIONES",
    "Así que en 1973, la violencia de los cómics se suavizó para respetar las normas de la televisión infantil. Los villanos de la primera temporada nunca eran el Guasón ni Lex Luthor. Eran científicos locos o extraterrestres que, al final, resultaban tener buenas intenciones. Y la historia se resolvía con una conversación tranquila, donde los héroes los convencían de usar métodos más razonables.")

seg([r("FM"), r("FB")], "#12 WENDY Y MARVIN", "AYUDANTES SIN PODERES",
    "Número doce: dos de los personajes principales no venían de ningún cómic. Hanna-Barbera quería ayudantes jóvenes con los que los niños se pudieran identificar, y así nacieron Wendy, Marvin y el Perro Maravilla. Ninguno tenía poderes. Wendy y Marvin eran detectives o superhéroes en entrenamiento, y Marvin usaba una capa con una gran letra M en el pecho.")
seg([r("FP"), r("FC")], "#12 WENDY Y MARVIN", "MARVIN 'PRACTICABA' VOLAR",
    "En la caricatura, Marvin aparecía practicando a volar, y no le salía muy bien. Era amable e inteligente, pero algo torpe, y muchas veces era el que tenía que aprender la lección del día. Los críticos no fueron generosos: en el libro Saturday Morning Fever, los hermanos Timothy y Kevin Burke los describieron como casi tan útiles para el equipo como una apendicitis.")

seg([r("FA"), r("FG")], "#12 WENDY Y MARVIN", "SUS ORÍGENES SECRETOS",
    "En la serie, Wendy y Marvin no tenían historia. Se la inventó después el escritor E. Nelson Bridwell, en el primer número del cómic de Súper Amigos, en 1976. Según él, Wendy era sobrina de Harvey Harris, un detective que le dio a Bruce Wayne su primera experiencia como investigador cuando era adolescente. Y Marvin era hijo de Diana Prince, la enfermera cuyo nombre tomó la Mujer Maravilla.")
seg([r("FB"), r("FJ")], "#11 EL PERRO MARAVILLA", "UN PERRO QUE HABLABA",
    "Número once: el Perro Maravilla podía pensar y hablar, y nadie explicó nunca por qué. En esa época, los adolescentes detectives con un animal parlante eran una fórmula de Hanna-Barbera, popularizada por Scooby-Doo. Según el mismo libro de los hermanos Burke, los ejecutivos de televisión, como Fred Silverman, estaban convencidos de que poner un perro hacía que cualquier caricatura le gustara a los niños.")
seg([r("FC"), r("FL")], "#11 EL PERRO MARAVILLA", "UNA SOLA VOZ PARA DOS",
    "Y un detalle de producción: Marvin y el Perro Maravilla tenían la misma voz. Los dos fueron interpretados por el actor Frank Welker. Así que en muchas escenas, el chico y su perro conversaban entre sí... y en el estudio de grabación era una sola persona hablando consigo misma con dos voces distintas.")

seg([r("FG"), r("FM")], "#10 LA VOZ DE WENDY", "UNA MOUSEKETEER",
    "Número diez: Wendy tenía la voz de una ex estrella infantil de Disney. Sherry Alberoni empezó su carrera en El Club de Mickey Mouse, el programa diario de ABC. De adulta trabajó para Hanna-Barbera, y además de Wendy fue la voz de Alexandra Cabot en Josie y las Melódicas. Y su hermano en esa serie, Alexander Cabot, tenía la voz de Casey Kasem, el mismo actor que hacía de Robin.")
seg([r("FJ"), r("FP")], "#10 LA VOZ DE WENDY", "DICIEMBRE DE 2026",
    "Hay una noticia triste: según Wikipedia, Sherry Alberoni falleció el 2 de diciembre de 2026, dos días antes de cumplir ochenta años, en Ladera Ranch, California. Su voz es parte de los recuerdos de muchas infancias. Si creciste viendo a Wendy resolver misterios en el Salón de la Justicia, este video también es un pequeño homenaje para ella.")

seg([r("FL"), r("FA")], "#9 EL SALÓN DE LA JUSTICIA", "UNA ESTACIÓN DE TREN REAL",
    "Número nueve: el Salón de la Justicia existe en la vida real... más o menos. Lo diseñó Al Gmuer, que fue supervisor de fondos de Hanna-Barbera por más de treinta años y sabía de arquitectura. Se inspiró en la Cincinnati Union Terminal, una estación de tren de estilo art déco diseñada a finales de los años veinte, en Cincinnati, Ohio.")
seg([r("FM"), r("FB")], "#9 EL SALÓN DE LA JUSTICIA", "'TENÍA PESADILLAS'",
    "Y no fue casualidad: la empresa dueña de Hanna-Barbera en esa época, Taft Broadcasting, tenía su sede en Cincinnati. Gmuer dijo después que el estudio convirtió su dibujo en una copia casi exacta de la estación, en contra de lo que él quería. Y según el periódico The Cincinnati Enquirer, contó que odiaba ese edificio, porque era muy difícil de dibujar, y que hasta tenía pesadillas con él.")

seg([r("FP"), r("FC")], "#8 'MIENTRAS TANTO...'", "UNA FRASE QUE SE VOLVIÓ MEME",
    "Número ocho: una sola frase del narrador se volvió famosa por sí sola. Como casi todo pasaba en el cuartel, cada cambio de escena empezaba con la voz del narrador, Ted Knight, diciendo: Mientras tanto, en el Salón de la Justicia... Esa frase se convirtió en un meme por sí misma, y todavía hoy se repite en bromas y parodias de superhéroes.")
seg([r("FA"), r("FG")], "#8 'MIENTRAS TANTO...'", "LA ALERTA DE PROBLEMAS",
    "Dentro del Salón había una mesa redonda para las reuniones, y una enorme computadora llamada TroubAlert, la Alerta de Problemas, que avisaba de cada emergencia. Esa computadora también hablaba, y su voz era de Casey Kasem. En la entrada, el jet invisible de la Mujer Maravilla y el Batimóvil solían estar estacionados en el jardín, junto a una gran fuente.")

seg([r("FB"), r("FJ")], "#7 LA VOZ DE SUPERMAN", "'ESTA BUD ES PARA TI'",
    "Número siete: Superman tenía la voz más escuchada de la publicidad. Danny Dark fue Superman durante doce años, de 1973 a 1985, en todas las versiones de la serie. Pero fuera de la caricatura, era uno de los locutores comerciales más famosos de Estados Unidos: suya era la voz de los anuncios de Budweiser con la frase This Bud's for you, y la de los anuncios del atún StarKist.")
seg([r("FC"), r("FL")], "#7 LA VOZ DE SUPERMAN", "BATMAN Y ADAM WEST",
    "Y Batman también tiene su historia. Su voz era de Olan Soule, que ya había hecho de Batman en 1968 en una serie de Filmation. Soule apareció como presentador de noticias en un episodio de la serie de Batman con actores, junto a Adam West. Años después, el propio Adam West lo reemplazó como la voz de Batman en Súper Amigos. Soule murió en 1994, a los ochenta y cuatro años.")

seg([r("FG"), r("FM")], "#6 ROBIN ERA SHAGGY", "LA MISMA VOZ",
    "Número seis: Robin y Shaggy eran la misma persona. Casey Kasem, la voz de Robin de 1973 a 1985, fue también el primer actor en dar voz a Shaggy en Scooby-Doo, desde 1969. Y además era un locutor de radio famosísimo: en 1970 lanzó el programa American Top 40, la lista semanal de las canciones más populares, que presentó por casi dos décadas.")
seg([r("FJ"), r("FP")], "#6 ROBIN ERA SHAGGY", "UN ACTOR, MUCHAS VOCES",
    "En el primer año de Súper Amigos, Kasem no solo fue Robin. Según el reparto de esa temporada, también hizo de Jor-El, el padre de Superman, en El divisor de planetas, y de varios científicos y personajes secundarios en otros episodios. Nació en Detroit, hijo de padres de origen libanés, y murió en 2014, a los ochenta y dos años.")

seg([r("FL"), r("FA")], "#5 LA MUJER MARAVILLA", "DESCUBIERTA EN UN COMERCIAL",
    "Número cinco: la Mujer Maravilla fue descubierta en un comercial de vitaminas. Shannon Farnon, actriz nacida en Toronto, estaba haciendo de mamá en un anuncio de las vitaminas masticables de Los Picapiedra cuando el director de voces Wally Burr le pidió que hiciera una prueba. Así se convirtió en la primera actriz en dar voz a la Mujer Maravilla en una producción de Hanna-Barbera.")
seg([r("FM"), r("FB")], "#5 LA MUJER MARAVILLA", "DIEZ AÑOS Y LA CAMBIARON",
    "Farnon interpretó a la heroína de 1973 a 1983, en casi todas las versiones de la serie. Pero en 1984, para una nueva temporada, le dieron el papel a otra actriz. Según Wikipedia, este caso se ha mencionado muchas veces como un ejemplo de injusticia en la industria de la animación. Y un dato familiar: es hermana de las actrices Charmian Carr y Darleen Carr.")

seg([r("FP"), r("FC")], "#4 AQUAMAN", "LA VOZ DE SIR KAY",
    "Número cuatro: Aquaman tenía una voz que ya conocías de Disney. En la primera temporada, Norman Alden reemplazó a Marvin Miller, que había sido Aquaman en la serie anterior de Filmation. Alden también era la voz de Sir Kay en La espada en la piedra, de Disney, de 1963. Y en 1985 apareció en Volver al futuro como Lou, el dueño de la cafetería.")
seg([r("FA"), r("FG")], "#4 AQUAMAN", "TRES HÉROES, UNA VOZ",
    "Y en Súper Amigos, Alden no se quedó con un solo héroe. Además de Aquaman, puso la voz de Flecha Verde en el episodio de Gulliver, y del Hombre Plástico en el episodio de la computadora del profesor Goodfellow, además de varios pilotos, guardias y villanos. Alden sirvió en el ejército durante la Segunda Guerra Mundial y murió en 2012, a los ochenta y siete años.")

seg([r("FB"), r("FJ")], "#3 EL HOMBRE DETRÁS", "DEL CAMPO DE MANZANAR A DISNEY",
    "Número tres: el productor tenía una historia increíble. Iwao Takamoto, director creativo y productor de la serie, nació en Los Angeles. Durante la Segunda Guerra Mundial, su familia fue enviada al campo de internamiento de Manzanar, como miles de familias japonesas-estadounidenses. Ahí aprendió a dibujar con dos compañeros que habían sido directores de arte en Hollywood.")
seg([r("FM"), r("FP")], "#3 EL HOMBRE DETRÁS", "EL CREADOR DE SCOOBY-DOO",
    "Con un cuaderno de dibujos se presentó en Disney, y lo contrataron en 1945. Trabajó en La Cenicienta, La dama y el vagabundo y La bella durmiente. En Hanna-Barbera diseñó a Scooby-Doo, a Astro de Los Supersónicos y a Penélope Glamour. Y en 1973, el mismo año de Súper Amigos, dirigió su única película, La telaraña de Carlota.")

seg([r("FC"), r("FL")], "#2 EPISODIOS RAROS", "UN RATÓN Y UNA COMPUTADORA",
    "Número dos: algunos episodios eran rarísimos. En uno, una computadora que iba a liberar a la humanidad del trabajo se vuelve loca porque se le mete un ratón, y tienen que llamar al Hombre Plástico. En otro, la Tierra se está saliendo de su órbita, y Flash la regresa a su lugar invirtiendo los polos magnéticos del planeta con su súper velocidad.")
seg([r("FJ"), r("FL")], "#2 EPISODIOS RAROS", "INVITADOS DE UNA SOLA VEZ",
    "En otro episodio, un científico encoge a todos los adultos del mundo, incluidos los héroes, a cinco centímetros de altura, y Flecha Verde llega a ayudar. Y en El divisor de planetas, Marvin cuenta el origen de Superman. Por cierto, el Hombre Plástico y Flecha Verde aparecieron como invitados en esta primera temporada, y nunca volvieron en ninguna versión posterior de la serie.")

seg([r("FP"), r("EA")], "#1 EL REGRESO", "CANCELADA... Y REVIVIDA",
    "Y el número uno: una serie cancelada terminó durando doce años. Después de 1974, el éxito en horario estelar de El Hombre Nuclear y de la serie de la Mujer Maravilla con actores hizo que ABC volviera a interesarse en los superhéroes. Los dieciséis episodios originales regresaron el 7 de febrero de 1976, recortados a media hora. Y en 1977 llegó La nueva hora de los Súper Amigos.")
seg([r("EA"), r("IN")], "#1 EL REGRESO", "ADIÓS, WENDY Y MARVIN",
    "Esa nueva serie fue un enorme éxito de audiencia. Pero Wendy, Marvin y el Perro Maravilla no volvieron: los reemplazaron los Gemelos Fantásticos, Zan y Jayna, con su mono espacial Gleek. En el cómic de Súper Amigos de DC, la portada del número siete mostraba literalmente a los gemelos empujando a un lado a Wendy y a Marvin, con la frase: su tiempo ya pasó, chicos.")
seg([r("EA"), r("EA")], "SÚPER AMIGOS (1973–1985)", "93 EPISODIOS",
    "Con distintos nombres y equipos, la serie siguió en ABC hasta 1985: nueve temporadas y noventa y tres episodios. Llegaron la Legión del Mal, Volcán Negro, Jefe Apache y Samurái. Y Wendy y Marvin tuvieron un destino extraño: en un cómic de los Jóvenes Titanes de 2006 regresaron como gemelos, y el Perro Maravilla resultó ser un demonio enviado a atacar a los Titanes.")
seg([r("IN"), r("FA")], "SÚPER AMIGOS (1973)", "¿CUÁL NO SABÍAS?",
    "Así que ya lo sabes: un cambio de nombre por política, un perro que hablaba sin explicación, y un cuartel copiado de una estación de tren de Cincinnati. ¿Cuál de estos quince datos no conocías? ¿Y quién era tu Súper Amigo favorito? Cuéntamelo en los comentarios. Y si te gustó, suscríbete y activa la campanita para más datos raros de las caricaturas que marcaron nuestra infancia. Mientras tanto, en el Salón de la Justicia... nos vemos en el próximo video.")

json.dump(S, open('/tmp/claude-0/s/699308201956/scratchpad/w/p03v41/script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
