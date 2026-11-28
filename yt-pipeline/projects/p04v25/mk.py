import json
L = "MEL BLANC"
S = [
 dict(src=["FH@20-385", "GR@20-440"], label=L, cap="",
      txt="Enero de 1961. En un hospital de Los Ángeles, un hombre lleva casi dos semanas sin responder. Su familia lo llama por su nombre una y otra vez, y no pasa nada. Entonces un médico prueba algo distinto. No le habla al hombre. Le habla a un conejo. ¿Cómo te sientes hoy, Bugs Bunny? Y desde esa cama, con una voz muy débil, alguien contesta."),
 dict(src=["DC@20-430", "MJ@20-410"], label=L, cap="EL HOMBRE DE LAS MIL VOCES",
      txt="El paciente era Mel Blanc, el hombre que le daba voz a Bugs Bunny, al Pato Lucas, a Porky, a Piolín y a Silvestre. Hoy te cuento su historia: cómo un muchacho al que un maestro llamó un don nadie se convirtió en el actor de voz más famoso del mundo, cómo estuvo a punto de perderlo todo en una curva de Sunset Boulevard, y cómo sus personajes lo ayudaron a regresar."),

 dict(src=["GR@20-200", "CD@20-95"], label="PORTLAND", cap="MELVIN BLANK",
      txt="Nació el treinta de mayo de 1908 en San Francisco, con el nombre de Melvin Jerome Blank. Creció en Portland, Oregón, donde estudió en la secundaria Lincoln. Desde los diez años le encantaba imitar voces y acentos. Y contaba que, a los dieciséis, un maestro le dijo que nunca llegaría a nada, que sería como su apellido: un blank, una hoja en blanco. Así que le cambió una letra. Blank se convirtió en Blanc."),
 dict(src=["GR@200-440", "CD@140-300"], label="PORTLAND", cap="LA RADIO · 1927",
      txt="A los diecinueve años, en 1927, debutó en la radio de Portland, en un programa llamado The Hoot Owls, donde llamó la atención porque podía hacer varios personajes él solo. En 1932 se fue a probar suerte a Los Ángeles. No consiguió gran cosa, pero conoció a Estelle Rosenbaum. Se casaron el cuatro de enero de 1933, y estuvieron juntos hasta el final de su vida."),
 dict(src=["CD@300-440", "MJ@100-300"], label="PORTLAND", cap="COBWEB AND NUTS · 1933",
      txt="De regreso en Portland, Mel y Estelle condujeron juntos un programa de radio en la estación KEX. Se llamaba Cobweb and Nuts, se estrenó el quince de junio de 1933 y salía al aire de noche, de lunes a sábado. Fue ella quien lo animó a volver a Hollywood. Y en 1935 Mel regresó a Los Ángeles, a una estación de radio que pertenecía a Warner Brothers."),

 dict(src=["GR@40-300", "MJ@20-200"], label="WARNER BROS. · 1936", cap="LA PRIMERA PUERTA",
      txt="En diciembre de 1936 entró a Leon Schlesinger Productions, el estudio que hacía las caricaturas de Warner Brothers. El sonidista Treg Brown, que acababa de quedar a cargo de las voces, se lo presentó a los directores Tex Avery, Bob Clampett, Friz Freleng y Frank Tashlin. Y a los cuatro les encantaron sus voces."),
 dict(src=["GR@150-440", "GR@60-250"], label="WARNER BROS. · 1936", cap="UN TORO BORRACHO",
      txt="Su primer trabajo fue curioso. En Picador Porky, de 1937, hizo las voces de los amigos borrachos de Porky que se disfrazan de toro. Poco después le dieron su primer papel protagonista: reemplazó a Joe Dougherty como la voz de Porky en Porky's Duck Hunt. Esa misma caricatura fue el debut de un pato muy loco, al que también le puso voz. El Pato Lucas."),
 dict(src=["DC@40-250", "CD@150-440"], label="WARNER BROS. · 1936", cap="ESO ES TODO, AMIGOS",
      txt="Y fue con la voz de Porky que Mel hizo famosa la despedida que cerraba las caricaturas de Warner entre 1937 y 1946. Esa frase tartamudeada que todos conocemos: eso es todo, amigos. Años después, esa misma frase tendría un lugar muy especial en su historia. Pero vamos por partes."),

 dict(src=["FH@60-300", "FH@150-385"], label="BUGS BUNNY · 1940", cap="¿QUÉ HAY DE NUEVO, VIEJO?",
      txt="En 1940 llegó el personaje de su vida. Bugs Bunny debutó con la voz de Mel Blanc en A Wild Hare. Y con él llegó la frase más famosa de la animación: ¿qué hay de nuevo, viejo? Para que se escuchara a Bugs comiendo, Mel mordía una zanahoria de verdad y luego escupía el pedazo. Durante años se contó que era alérgico a las zanahorias. Él mismo lo negó."),
 dict(src=["FH@30-200", "DC@100-330"], label="BUGS BUNNY · 1940", cap="UN NOMBRE EN PANTALLA",
      txt="En esa época, los actores de voz casi nunca aparecían en los créditos. Según su autobiografía, cuando el jefe del estudio le negó un aumento de sueldo, Mel pidió otra cosa: su nombre en la pantalla. Y lo consiguió. Para 1944 su contrato decía voice characterization by Mel Blanc, caracterización de voz por Mel Blanc. Al principio solo en las caricaturas de Bugs. A finales de 1946, ya en todas."),
 dict(src=["SN@20-140", "DC@200-430"], label="BUGS BUNNY · 1940", cap="EL SOLDADO SNAFU",
      txt="Su voz llegó hasta lugares inesperados. Le dio la voz y la risa al Pájaro Loco en sus primeras cuatro caricaturas, antes de firmar en exclusiva con Warner, y esa risa se siguió usando hasta 1951. En Pinocchio, de Disney, grabó al gato Gideon, pero el personaje terminó siendo mudo, y de su trabajo solo quedó un hipo. Y durante la Segunda Guerra Mundial fue el Soldado Snafu, en las caricaturas con que se entrenaba a los reclutas."),

 dict(src=["MJ@100-410", "CD@140-440"], label="LA RADIO", cap="EL PROGRAMA DE JACK BENNY",
      txt="Y mientras tanto, estaba en todas partes de la radio. En el programa de Jack Benny era el loro Polly, el maestro de violín, el oso polar Carmichael, el anunciador de los trenes y el viejo automóvil Maxwell, que nunca arrancaba bien. Ese papel nació de un accidente: una noche, la grabación del motor no sonó a tiempo, y Mel tomó el micrófono e hizo los ruidos él mismo, en vivo. Al público le encantó, y Benny decidió quedarse con él."),
 dict(src=["GR@20-440", "MJ@20-300"], label="LA RADIO", cap="MÁS DE QUINCE PROGRAMAS",
      txt="Una revista de radio escribió en 1942 que dominaba más de cincuenta y siete voces, dialectos y efectos de sonido. Para 1946 aparecía en más de quince programas. Ese mismo año tuvo hasta su propio programa en la cadena CBS. Y en 1960, cuando terminó su contrato exclusivo con Warner, empezó a trabajar también con Hanna-Barbera. Fue Pablo Mármol en Los Picapiedra, y el señor Júpiter en Los Supersónicos."),

 dict(src=["CD@20-95", "MJ@300-410"], label="24 DE ENERO DE 1961", cap="SUNSET BOULEVARD",
      txt="Y entonces llegó el veinticuatro de enero de 1961. Mel Blanc manejaba solo su auto deportivo por Sunset Boulevard, en Los Ángeles, cuando sufrió un choque de frente. Fue en una curva tan peligrosa que la gente la llamaba la Curva del Hombre Muerto. En los dos años anteriores había habido veintiséis accidentes en ese mismo lugar."),
 dict(src=["MJ@200-410", "DC@330-430"], label="24 DE ENERO DE 1961", cap="EN COMA",
      txt="Mel tenía las piernas y la pelvis fracturadas. Lo llevaron al centro médico de la Universidad de California, en Los Ángeles. Y lo peor no eran los huesos. Estaba en coma, sin responder a nada. Su esposa Estelle y su hijo Noel se quedaban junto a la cama. Le hablaban, lo llamaban por su nombre. Y él no contestaba."),
 dict(src=["GR@300-440", "CD@300-440"], label="24 DE ENERO DE 1961", cap="UNA VOZ EN SILENCIO",
      txt="Piensa en lo que eso significaba. Un hombre que había construido toda su vida con su voz, que hacía reír a millones de niños cada semana, estaba ahora en silencio. Los médicos podían arreglar los huesos rotos. Pero nadie sabía si volvería a despertar, ni si volvería a hablar."),

 dict(src=["FH@150-385", "FH@60-250"], label="EL DESPERTAR", cap="¿CÓMO TE SIENTES, BUGS?",
      txt="Unas dos semanas después del choque, uno de sus neurólogos intentó algo distinto. En lugar de hablarle a Mel, le habló a uno de sus personajes. Le preguntó: ¿cómo te sientes hoy, Bugs Bunny? Hubo una pequeña pausa. Y con una voz muy débil, contestó Bugs: eh, muy bien, doc, ¿y usted cómo está?"),
 dict(src=["FH@200-385", "CD@140-300"], label="EL DESPERTAR", cap="YO VI UN LINDO GATITO",
      txt="El médico siguió. Preguntó si Piolín también estaba ahí. Y la respuesta fue la frase más famosa del canario: me pareció ver un lindo gatito. El hombre que no respondía a su propio nombre había respondido con la voz de sus personajes. Fue el primer paso de regreso. Mel Blanc estaba vivo, y sus voces también."),

 dict(src=["GR@20-250", "MJ@100-300"], label="LA RECUPERACIÓN", cap="A CASA · 17 DE MARZO",
      txt="Mel regresó a su casa el diecisiete de marzo, todavía muy lastimado. Cuatro días después presentó una demanda de quinientos mil dólares contra la ciudad de Los Ángeles por aquella curva. Su accidente fue uno de los veintiséis ocurridos allí en dos años, y la ciudad terminó pagando para cambiar el diseño de las curvas. Su choque ayudó a que otros no tuvieran el mismo destino."),
 dict(src=["DC@40-250", "FH@20-200"], label="LA RECUPERACIÓN", cap="NADIE QUISO OCUPAR SU LUGAR",
      txt="Mientras tanto, las caricaturas no podían esperar. Años después, su hijo Noel reveló que él mismo hizo algunas de las voces de su padre en ciertas caricaturas durante la recuperación. Warner le pidió al comediante Stan Freberg que hiciera las voces de Bugs y de Porky, pero Freberg dijo que no, por respeto a Mel. Y en Los Picapiedra, Daws Butler, la voz del Oso Yogui, hizo de Pablo Mármol en unos cuantos episodios."),
 dict(src=["MJ@20-200", "CD@300-440"], label="LA RECUPERACIÓN", cap="UN ESTUDIO EN EL HOSPITAL",
      txt="Pero la ausencia de Mel duró poco. Los productores de Los Picapiedra instalaron equipo de grabación en su cuarto del hospital, y después en su casa, para que pudiera trabajar desde ahí. Algunas grabaciones las hizo enyesado de pies a cabeza, acostado boca arriba, con los demás actores del programa reunidos a su alrededor. No podía ir al estudio, así que el estudio fue a él."),

 dict(src=["GR@100-440", "DC@100-330"], label="EL REGRESO", cap="NAVIDAD · 1961",
      txt="Y ese mismo año volvió al lugar donde había empezado tanto de su fama. Para el especial de Navidad de 1961 regresó al programa de Jack Benny, moviéndose con muletas y en silla de ruedas. Menos de un año antes, los médicos no sabían si despertaría. Ahora estaba otra vez frente a las cámaras, haciendo reír al público."),
 dict(src=["CD@140-440", "MJ@200-410"], label="EL REGRESO", cap="PADRE E HIJO",
      txt="El veintinueve de enero de 1962, Mel y su hijo Noel fundaron juntos una compañía, Blanc Communications. Entre los dos produjeron más de cinco mil comerciales y anuncios de servicio público, y trabajaron con estrellas como Kirk Douglas, Lucille Ball y Vincent Price. Y Mel siguió dándole voz a Bugs, al Pato Lucas y a Porky durante casi tres décadas más."),
 dict(src=["FH@60-385", "DC@20-250"], label="EL REGRESO", cap="¿QUIÉN ENGAÑÓ A ROGER RABBIT? · 1988",
      txt="En 1988 regresó a la pantalla grande en ¿Quién engañó a Roger Rabbit?, con varios de sus personajes de siempre: Bugs, el Pato Lucas, Porky, Piolín y Silvestre. Fue una de las pocas veces que trabajó en un proyecto de Disney. Y un año después, en 1989, grabó por última vez a los personajes de Looney Tunes en un especial de televisión de Bugs Bunny."),

 dict(src=["GR@300-440", "MJ@300-410"], label="EL LEGADO", cap="10 DE JULIO DE 1989",
      txt="En mayo de 1989, su familia lo llevó al hospital porque tosía mucho mientras filmaba un comercial. Había fumado durante gran parte de su vida, y los médicos encontraron una enfermedad pulmonar y problemas en el corazón. Mel Blanc murió el diez de julio de 1989, a los ochenta y un años. Según su familia, le habló a su hijo por última vez con la voz de Sam Bigotes, para decirle que lo quería."),
 dict(src=["CD@20-95", "GR@20-200"], label="EL LEGADO", cap="ESO ES TODO, AMIGOS",
      txt="¿Recuerdas la frase de Porky? Mel pidió en su testamento que su lápida dijera exactamente eso. Y así está, en el cementerio Hollywood Forever: eso es todo, amigos. La despedida que cerró cientos de caricaturas se convirtió en la despedida de su propia vida."),
 dict(src=["FH@20-385", "DC@100-430"], label="EL LEGADO", cap="UNAS CUERDAS VOCALES ÚNICAS",
      txt="Mel decía que Silvestre era el personaje más fácil, porque era su voz normal con una rociada al final. Y que Sam Bigotes era el más difícil, por lo fuerte y ronco que era. Un médico que le revisó la garganta encontró que tenía unas cuerdas vocales muy gruesas y poderosas, y las comparó con las del tenor Enrico Caruso. Y el crítico Leonard Maltin escribió que era asombroso pensar que Piolín y Sam Bigotes eran el mismo hombre."),
 dict(src=["SN@20-140", "MJ@20-300"], label="EL LEGADO", cap="EL PRIMERO EN LOS CRÉDITOS",
      txt="Hoy se le considera el actor de voz más prolífico de la historia del entretenimiento, y fue el primero en recibir crédito en pantalla. Cuando murió, ningún actor tomó su lugar completo. Sus personajes se repartieron entre varios actores distintos, porque nadie podía hacerlos todos. Y su voz se siguió escuchando, porque había grabado cientos de sonidos y frases que todavía se usan."),
 dict(src=["FH@150-385", "GR@150-440"], label=L, cap="",
      txt="Así que la próxima vez que escuches ¿qué hay de nuevo, viejo?, acuérdate de aquella habitación de hospital en 1961. Un hombre que no podía responder como él mismo, y que regresó gracias a uno de sus personajes. ¿Sabías esta historia? ¿Cuál era tu voz favorita de Mel Blanc? Cuéntanos en los comentarios, y suscríbete para más secretos de la animación clásica."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
