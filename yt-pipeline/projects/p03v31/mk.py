import json
L = "CARICATURAS DE 1972"
M = "EL MUNDO EN 1972"
S = [
 dict(src=["PH@45-120", "RI@50-125"], label=L, cap="",
      txt="En 1972, un pájaro carpintero llenó de agujeros todos los postes de luz de un pueblo. Un pingüino se encontró con un barco que quería perforar su hogar de hielo. Un oso intentó arreglar una tubería y terminó enredado en ella. Y una maestra muy estricta tuvo que enfrentarse al alumno más travieso del mundo. ¿Los recuerdas? Tal vez los viste de niño, una y otra vez, sin saber que fueron de los últimos de su clase."),
 dict(src=["GD@50-130", "UP@45-120"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1972. En el video anterior te contamos que al estudio de Walter Lantz le quedaba muy poco tiempo. Pues bien: 1972 fue su último año. Hoy veremos seis cortos de ese año final, del pájaro loco, de Chilly Willy y de la familia Beary, y te contaremos cómo terminó una época. Pero primero, como siempre, un poco de contexto."),

 dict(src=["AP@50-130", "AP@135-200"], label=M, cap="APOLO 17",
      txt="El siete de diciembre de 1972, a las doce y treinta y tres de la madrugada, hora del este de Estados Unidos, despegó la misión Apolo 17. Fue el único lanzamiento del programa Apolo que se retrasó en la plataforma, por un problema técnico. Y fue la undécima y última misión tripulada del programa. En nuestro video de 1971 te contamos del Apolo 15. Esta vez, el comandante era Gene Cernan, el piloto del módulo lunar era Harrison Schmitt, y el piloto del módulo de mando, Ronald Evans. Estas imágenes son de una película de la NASA sobre la misión."),
 dict(src=["AP@300-380", "AP@495-560"], label=M, cap="UN GEÓLOGO EN LA LUNA",
      txt="Cernan y Schmitt alunizaron en el valle de Taurus-Littrow, y Evans se quedó en órbita. Schmitt fue el único geólogo profesional que pisó la Luna: lo eligieron en lugar de Joe Engle, porque la NASA estaba bajo presión para enviar a un científico. Los dos hicieron tres caminatas, recogieron muestras y usaron el tercer vehículo lunar del programa. Y en el cráter Shorty encontraron algo que nadie esperaba: suelo de color naranja, que resultó ser de origen volcánico."),
 dict(src=["AP@560-640", "AP@700-770"], label=M, cap="LOS ÚLTIMOS EN LA LUNA",
      txt="La misión rompió varios récords: fue el alunizaje tripulado más largo, con doce días y catorce horas, el que pasó más tiempo en la superficie, unas setenta y cinco horas, y el que trajo más muestras, cerca de ciento quince kilos. La nave volvió a la Tierra el diecinueve de diciembre. Fue la sexta y la más reciente vez que un ser humano caminó sobre la Luna. Y, mientras tanto, en los cines, otra época también estaba llegando a su fin."),

 dict(src=["LC@45-120", "LC@60-130"], label="#6 LET CHARLIE DO IT", cap="LA FAMILIA BEARY",
      txt="Número seis. Let Charlie Do It, deja que Charlie lo haga, de la familia Beary, de 1972. Si no conoces a esta familia de osos, te la presento: Charlie Beary es el papá, terco y bastante torpe; Bessie es su esposa, que vive regañándolo; y Junior es el hijo adolescente, un poco distraído. Al principio también estaban Suzy, la hija menor, y su mascota, Goose Beary, pero con el tiempo la serie se concentró en Charlie y en Junior."),
 dict(src=["LC@125-200", "LC@200-270"], label="#6 LET CHARLIE DO IT", cap="EL PLOMERO DE LA CASA",
      txt="En este corto, hay un problema con la tubería, y Charlie, en lugar de llamar a un plomero, decide arreglarlo él mismo. Con un destapador en la mano, primero en el patio y después en la cocina, se mete con el fregadero, con el desagüe y con un cable larguísimo que termina enrollado en él mismo. Y por ahí aparece un vecino que solo quería darse un baño tranquilo."),
 dict(src=["LC@270-325", "UP@100-160"], label="#6 LET CHARLIE DO IT", cap="PAUL FREES",
      txt="La serie la creó Jack Hannah, que venía de Disney, pero él solo dirigió los dos primeros cortos. Después tomó el mando Paul J. Smith, que la dirigió hasta el final. A Charlie y a Junior les daba voz el veterano actor Paul Frees, y a Bessie, Grace Stafford, la misma actriz que hacía la voz del pájaro loco. En 1972 se estrenaron cuatro cortos de la familia: Let Charlie Do It, A Fish Story, Rain, Rain, Go Away y Unlucky Potluck."),

 dict(src=["GD@45-125", "GD@130-200"], label="#5 GOLD DIGGIN' WOODPECKER", cap="EL PÁJARO LOCO",
      txt="Número cinco. Gold Diggin' Woodpecker, el pájaro carpintero buscador de oro, estrenada el primero de febrero de 1972. Fue el corto número ciento ochenta y nueve del pájaro loco. Woody aparece en el desierto, montado en un caballo blanco, entre cactus y montañas rojas. Y muy cerca, un minero de sombrero y pañuelo rojo anda buscando fortuna."),
 dict(src=["GD@130-205", "GD@205-260"], label="#5 GOLD DIGGIN' WOODPECKER", cap="LA MINA ABANDONADA",
      txt="Hay una mina abandonada, un carrito lleno de pepitas de oro, cartuchos de dinamita y una explosión que llena todo de humo. Y al final, la oficina de ensayos del pueblo, donde se pesa el oro, y unas bolsas llenas que pasan de mano en mano. Como en casi todos los cortos de Woody, el que intenta aprovecharse de él termina pagándolo caro."),
 dict(src=["GD@260-330", "GD@100-160"], label="#5 GOLD DIGGIN' WOODPECKER", cap="ADIÓS AL VIEJO OESTE",
      txt="Ese caballo blanco se llama Sugarfoot, y había aparecido por primera vez en un corto de Woody en 1958, en Half Empty Saddles. Gold Diggin' Woodpecker fue su última aparición en la serie. Y también fue la última caricatura del pájaro loco ambientada en el Viejo Oeste. Después de catorce años de cabalgatas, Woody se bajaba del caballo para siempre."),

 dict(src=["RI@45-120", "RI@60-140"], label="#4 THE RUDE INTRUDER", cap="CHILLY WILLY",
      txt="Número cuatro. The Rude Intruder, el intruso grosero, de Chilly Willy, estrenada el primero de enero de 1972. Un barco llega al Ártico, con un capitán gritón de uniforme azul y un marinero armado con un taladro. Quieren levantar una enorme torre de acero en medio del hielo. Y justo ahí viven Chilly Willy, el pingüino, y su amigo Maxie, el oso polar."),
 dict(src=["RI@125-210", "RI@210-270"], label="#4 THE RUDE INTRUDER", cap="UNA GUERRA EN EL HIELO",
      txt="Lo que sigue es una guerra: un megáfono, un cañón que dispara bolas negras, un iglú con una puerta de reja y una torre de acero que se viene abajo. Y hasta un avión hecho de alambre. El capitán no entiende que, en este pedazo de hielo, los intrusos son ellos."),
 dict(src=["RI@270-330", "RI@50-110"], label="#4 THE RUDE INTRUDER", cap="EL ÚLTIMO PINGÜINO",
      txt="Este corto fue el último de Chilly Willy. Fue también la última aparición de Maxie, el oso polar, y de Gooney, el albatros. Y el último corto de Chilly que dirigió Paul J. Smith, el mismo que había creado al pingüino en 1953. En diecinueve años, Chilly Willy protagonizó cincuenta cortos para el cine. Y fue la última caricatura del estudio Lantz que no era ni del pájaro loco ni de la familia Beary."),

 dict(src=["RI@140-200", "RI@230-290"], label="#4 THE RUDE INTRUDER", cap="MÁS DESPEDIDAS",
      txt="Y hubo más despedidas en este corto. Fue la última caricatura con el nombre de Sid Marcus en los créditos de la historia, y la última que usó el tema musical de Chilly Willy que se había estrenado en 1970. El pingüino del gorro rojo, que pasaba la vida buscando calor y comida, se despidió de los cines peleando por su pedazo de hielo, como lo había hecho tantas veces."),

 dict(src=["PH@45-125", "PH@125-190"], label="#3 PECKING HOLES IN POLES", cap="LOS POSTES DE LUZ",
      txt="Número tres. Pecking Holes in Poles, haciendo agujeros en los postes, del pájaro loco, estrenada el primero de marzo de 1972. El título lo dice todo: Woody se dedica a picotear los postes de luz del campo hasta dejarlos como queso suizo. Y la compañía eléctrica manda a un empleado de casco blanco a ponerle fin al problema."),
 dict(src=["PH@190-255", "PH@255-320"], label="#3 PECKING HOLES IN POLES", cap="UN GLOBO Y UN COHETE",
      txt="El empleado lo intenta todo: un lazo, un rifle disparado desde un globo aerostático y hasta un cohete atado a la espalda. Pero cada plan termina peor que el anterior. En algún momento aparece también otro pájaro carpintero, con un hacha en la mano. Y al final, el jefe de la compañía, al teléfono, a punto de perder la paciencia."),
 dict(src=["PH@60-110", "LC@200-260"], label="#3 PECKING HOLES IN POLES", cap="PAUL J. SMITH",
      txt="Los ocho cortos del pájaro loco de 1972 los dirigió Paul J. Smith. Ese año, Woody estrenó Indian Corn, Gold Diggin' Woodpecker, Pecking Holes in Poles, Chili Con Corny, Show Biz Beagle, For the Love of Pizza, The Genie with the Light Touch y Bye, Bye, Blackboard. Y desde hacía años, cada uno empezaba con la tercera versión de la canción del pájaro loco: un tema con xilófono, trompeta y flauta, que sonó hasta el último corto, en 1972."),

 dict(src=["UP@45-120", "UP@120-190"], label="#2 UNLUCKY POTLUCK", cap="UNA COMIDA DESAFORTUNADA",
      txt="Número dos. Unlucky Potluck, de la familia Beary, de 1972. El título juega con la palabra potluck, que en inglés es una comida donde cada invitado lleva algo, y unlucky, que quiere decir desafortunado. Bessie da las órdenes desde el principio, Junior sale con una cubeta, y Charlie se pasa el día al teléfono. Y en la entrada de la casa hay un letrero que dice: pintura fresca."),
 dict(src=["UP@140-215", "UP@215-290"], label="#2 UNLUCKY POTLUCK", cap="EL INVITADO",
      txt="Llega un invitado muy elegante, de traje azul y bigote, y desde que pone un pie en la casa, todo le sale mal. Se cae, lo empujan, lo jalan de la corbata. Y mientras tanto, Charlie corta un pavo enorme con un cuchillo gigante. Como siempre en esta serie, Charlie cree que lo tiene todo bajo control, y no es así."),
 dict(src=["UP@290-330", "LC@130-190"], label="#2 UNLUCKY POTLUCK", cap="LA ÚLTIMA FAMILIA",
      txt="Unlucky Potluck fue el último corto de la familia Beary. La serie duró de 1962 a 1972, con veintiocho cortos en total, y terminó cuando cerró el estudio. Así, con un pavo, un invitado maltratado y un letrero de pintura fresca, la familia de osos se despidió de los cines."),

 dict(src=["BB@45-125", "BB@90-160"], label="#1 BYE, BYE, BLACKBOARD", cap="LA ESCUELA",
      txt="Y el número uno. Bye, Bye, Blackboard, adiós, pizarrón, del pájaro loco, estrenada el primero de septiembre de 1972. Fue el corto número ciento noventa y cinco de Woody. La historia pasa en una escuelita rosada de campo, y la maestra es la señora Meany, alta, flaca y muy estricta, con una regla en la mano. Y el alumno, claro, es Woody."),
 dict(src=["BB@125-200", "BB@200-270"], label="#1 BYE, BYE, BLACKBOARD", cap="EL ALUMNO TRAVIESO",
      txt="Woody llega corriendo, y desde ese momento la maestra no tiene un minuto de paz. Hay un piano, un pupitre que se cierra como una trampa, un frasco de tinta que termina en la nariz de la maestra y un gorro de burro para el castigo. Y en algún momento, Woody sube hasta la campana del techo de la escuela."),
 dict(src=["BB@270-335", "BB@60-120"], label="#1 BYE, BYE, BLACKBOARD", cap="EL ÚLTIMO CORTO",
      txt="Bye, Bye, Blackboard fue la última aparición del pájaro loco en la serie original, y la última de la señora Meany, que había aparecido por primera vez en 1963, y de Duffy, el perro, que llegó en 1964. Fue también el último corto de Woody dirigido por Paul J. Smith. Y fue el último de la serie original antes de que el estudio cerrara sus puertas para siempre. El título no pudo ser más adecuado: adiós."),

 dict(src=["GD@100-150", "PH@120-170"], label="EL FIN DEL ESTUDIO LANTZ", cap="UN ALMUERZO DE DESPEDIDA",
      txt="¿Por qué cerró el estudio? Walter Lantz explicó después que, para entonces, ya era económicamente imposible seguir: la inflación se comía sus ganancias, y Universal podía cubrir la demanda reestrenando cortos viejos. Cuando supo que sus cortos tardarían una década en dar ganancias, decidió cerrar. El diez de marzo de 1972 lo anunció en un almuerzo de despedida con su equipo, y les regaló relojes del pájaro loco."),
 dict(src=["LC@60-120", "GD@60-120"], label="EL FIN DEL ESTUDIO LANTZ", cap="DE CHOFER A PRODUCTOR",
      txt="Para entender lo que se perdía, hay que ir al principio. Walter Lantz había empezado en los años diez, en el periódico de William Randolph Hearst, y a mediados de los veinte ya dirigía caricaturas. En 1928 se mudó a Hollywood, y mientras buscaba trabajo llegó a ser el chofer de Carl Laemmle, el dueño de Universal Pictures. Ese mismo año nació el estudio de caricaturas de Universal, con Lantz a cargo. En 1935 logró comprarlo y quedarse con los derechos de sus personajes."),
 dict(src=["PH@190-240", "BB@200-250"], label="EL FIN DEL ESTUDIO LANTZ", cap="EL PRIMER CIERRE",
      txt="No era la primera vez que el estudio cerraba. En 1949 ya había cerrado una vez, después de pelear con Universal por los derechos de sus personajes. Pero en 1950 volvió a abrir sus puertas, y lo primero que hizo fue una breve escena del pájaro loco para la película Destination Moon, un viaje a la Luna. Veintidós años después, el estudio cerraba para siempre el mismo año en que el ser humano visitaba la Luna por última vez."),
 dict(src=["UP@60-120", "LC@200-260"], label="EL FIN DEL ESTUDIO LANTZ", cap="LA TELEVISIÓN",
      txt="Lantz ya había visto venir el final. A mediados de los cincuenta, la única forma de pagar los cortos nuevos era vender los viejos a la televisión. Al principio no le entusiasmaba: llegó a decir que lo habían forzado a entrar a la tele, y que las caricaturas para el cine pronto se extinguirían. El tres de octubre de 1957 se estrenó en la cadena ABC The Woody Woodpecker Show, con sus caricaturas y segmentos en los que el propio Lantz explicaba cómo se hacían. Quince años después, su predicción se cumplió."),
 dict(src=["RI@130-190", "UP@200-260"], label="EL FIN DEL ESTUDIO LANTZ", cap="TRECE CORTOS FINALES",
      txt="Para la temporada de 1972 se terminaron trece cortos: uno de Chilly Willy, cuatro de la familia Beary y ocho del pájaro loco. Desde 1969, solo dos estudios seguían haciendo caricaturas para el cine: el de Lantz y el de DePatie-Freleng. En 1985, Lantz le vendió todo a MCA, que siguió enviando sus cortos a los cines hasta 1990. Ya retirado, Lantz se dedicó a pintar paisajes y cuadros de sus personajes."),

 dict(src=["BB@300-335", "RI@290-330"], label=L, cap="",
      txt="Seis caricaturas de 1972. El año del Apolo 17, del suelo naranja en la Luna y de los últimos pasos humanos sobre ella. El año del plomero torpe, del último viaje de Sugarfoot, del último pingüino, de los postes llenos de agujeros, del invitado desafortunado y del alumno que se despidió del pizarrón. ¿Cuál de estas recordabas? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1973."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
