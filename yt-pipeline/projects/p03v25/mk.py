import json
L = "CARICATURAS DE 1966"
M = "EL MUNDO EN 1966"
S = [
 dict(src=["ST@170-260", "HH@60-150"], label=L, cap="",
      txt="En 1966, el Coyote construyó un robot gigante para atrapar al Correcaminos, y el robot terminó comiéndose al Coyote. Una brujita pelirroja con un diente de menos se metió en problemas con un dragón. Y un caballero con anteojos salió a pelear contra otro dragón que solo quería hacer un día de campo. ¿Los recuerdas? Tal vez los viste de niño en la tele, sin saber de qué año eran."),
 dict(src=["SB@60-150", "SS@40-140"], label=L, cap="6 CARICATURAS OLVIDADAS",
      txt="Seguimos nuestro viaje año por año por las caricaturas que casi nadie recuerda, y llegamos a 1966. Ya en el canal te hablamos de las series de televisión de ese año. Esta vez volvemos al cine, con seis cortos que se proyectaban antes de las películas. Cuatro son de Warner Brothers, y dos de un estudio que hoy casi nadie nombra: el de Paramount. Primero, como siempre, un poco de contexto."),

 dict(src=["GE@15-140", "GE@140-210"], label=M, cap="GÉMINIS 8",
      txt="El dieciséis de marzo de 1966 despegó la nave Géminis 8, con dos astronautas a bordo: Neil Armstrong y David Scott. Su misión era histórica. Tenían que alcanzar en órbita a otra nave sin tripulación, llamada Agena, que había despegado ese mismo día, y unirse a ella. Nunca antes dos naves estadounidenses se habían acoplado en el espacio. En esta película de la NASA ves a los astronautas camino a la nave, y el despegue."),
 dict(src=["GE@330-400", "GE@400-470"], label=M, cap="EL PRIMER ACOPLAMIENTO",
      txt="Y lo lograron. Fue el primer acoplamiento de dos naves en la historia de Estados Unidos. Pero poco después, las dos naves unidas empezaron a girar sin control. Armstrong se separó de la Agena, y entonces la cápsula giró todavía más rápido. El problema era un pequeño propulsor de su propia nave, el número ocho, que se había quedado encendido. Armstrong logró estabilizarla usando otros propulsores, pero gastó casi tres cuartas partes del combustible para el regreso. La misión, planeada para tres días, se tuvo que cancelar."),
 dict(src=["GE@540-600", "GE@600-654"], label=M, cap="RESCATE EN EL PACÍFICO",
      txt="La cápsula cayó al océano Pacífico, al este de la isla de Okinawa, y no en el Atlántico, como estaba planeado. Tres horas después, un barco de la Marina, el Leonard F. Mason, subió a bordo a los dos astronautas y a la nave. Aquí los ves llegar, agotados pero sanos. Tres años después, ese mismo Neil Armstrong sería el primer hombre en pisar la Luna."),
 dict(src=["SB@15-40", "HH@15-40"], label=M, cap="UN ESTUDIO EN CAMBIO",
      txt="Y en el mundo de la animación, 1966 fue un año de cambios. El estudio de caricaturas de Paramount, el que antes se llamaba Famous Studios y había hecho a Casper y a Popeye, estaba probando personajes nuevos. Su jefe de muchos años, Seymour Kneitel, había muerto en 1964, y los nuevos directores querían algo distinto. Y en Warner Brothers, que ya no tenía su propio estudio de animación, las caricaturas las seguía haciendo por encargo otra compañía: DePatie-Freleng. Así que vamos con la cuenta regresiva, del número seis al número uno."),

 dict(src=["OR@15-60", "OR@60-130"], label="#6 OUT AND OUT ROUT", cap="UNA MERRIE MELODIE",
      txt="Número seis: Out and Out Rout, de 1966. Es una caricatura del Coyote y el Correcaminos que salió bajo el nombre de Merrie Melodies, la serie hermana de los Looney Tunes. En los créditos aparecen los nombres de David DePatie y Friz Freleng como productores. Y la dirigió Rudy Larriva, en un estudio pequeño llamado Format Films. Empieza como siempre: el Coyote con hambre, y el Correcaminos pasando como una bala."),
 dict(src=["OR@80-200", "OR@190-260"], label="#6 OUT AND OUT ROUT", cap="LIBROS Y AUTOS",
      txt="Aquí el Coyote vuelve a estudiar antes de atacar. Consulta un libro, y después busca piezas en un montón de chatarra para armarse un vehículo de carreras. Más adelante prueba hasta con un carrito de vela, como si el desierto fuera el mar. En una escena ves el tablero de un auto de carreras, con un botón que dice paracaídas de frenado, de los que usan los autos de arrancones. Y ya sabes lo que pasa con los inventos del Coyote: funcionan perfecto, pero siempre en su contra."),
 dict(src=["OR@260-330", "OR@330-370"], label="#6 OUT AND OUT ROUT", cap="LA ERA LARRIVA",
      txt="¿Por qué casi nadie la recuerda? Porque los cortos de Larriva tenían algo distinto. En lugar de una partitura nueva, usaban música ya grabada, que no siempre seguía la acción. Larriva dirigió once caricaturas del Correcaminos entre 1965 y 1966, y muchos fans las consideran las más flojas de la serie. Pero si las viste de niño, seguro te reíste igual. Y esta es una de las últimas."),

 dict(src=["CC@15-60", "CC@40-110"], label="#5 CLIPPETY CLOBBERED", cap="CRÉDITOS CON AUCH",
      txt="Número cinco: Clippety Clobbered, también de 1966 y también dirigida por Rudy Larriva. El título es un juego de palabras con clippety clop, el sonido de los cascos de un caballo, y clobbered, que en inglés significa apaleado. Y desde los créditos ya te avisan lo que viene: los nombres aparecen sobre un fondo lleno de la palabra ouch, la forma de decir auch en inglés."),
 dict(src=["CC@90-200", "CC@200-300"], label="#5 CLIPPETY CLOBBERED", cap="PINTURA INVISIBLE",
      txt="En este corto, el Coyote prueba de todo. Le llega una caja en paracaídas, se esconde detrás de un muro de ladrillos, y en una escena saca un bote de pintura invisible. La idea parece perfecta: si nadie lo ve, el Correcaminos no tendrá a dónde escapar. Pero el desierto tiene sus propias reglas, y en este mundo una roca, un precipicio o un camión siempre aparecen en el peor momento."),
 dict(src=["CC@300-345", "CC@340-370"], label="#5 CLIPPETY CLOBBERED", cap="EL CAMIÓN FINAL",
      txt="Como en casi todas las caricaturas de la pareja, el Coyote nunca dice una palabra, y el Correcaminos solo hace su famoso bip bip. Todo el humor está en las caídas, en las explosiones y en esa mirada del Coyote justo antes del golpe. Y aunque esta etapa casi no se recuerda por su nombre, estos cortos se repitieron durante años en la televisión."),

 dict(src=["SB@15-60", "SB@80-150"], label="#4 A BALMY KNIGHT", cap="SIR BLUR",
      txt="Número cuatro, y aquí cambiamos de estudio. A Balmy Knight, de 1966, hecha por Paramount. La estrella es Sir Blur, un caballero de armadura, bigote rojo y unos anteojos enormes. Y en inglés su nombre ya es un chiste: blur significa borroso. Por eso, cuando sale a buscar aventuras montado en su burro, lo que más le cuesta es ver bien qué tiene enfrente."),
 dict(src=["SB@100-230", "SB@230-330"], label="#4 A BALMY KNIGHT", cap="UN DRAGÓN DE PICNIC",
      txt="Su enemigo es un dragón. Pero no un dragón cualquiera: este dragón verde está tranquilo, haciendo un día de campo con un amigo, con su canasta y su parrilla. Sir Blur llega con su lanza y su espada dispuesto a pelear, y todo le sale al revés. Termina colgado de un árbol, tirado en el pasto, y el dragón, más que asustarse, parece divertirse."),
 dict(src=["SB@330-379", "SB@150-230"], label="#4 A BALMY KNIGHT", cap="LA PARAMOUNT OLVIDADA",
      txt="¿Por qué casi nadie la recuerda? Por una razón muy concreta. Las caricaturas que Paramount hizo entre 1962 y 1967 nunca se vendieron a otra compañía. Paramount se quedó con ellas todo este tiempo, y casi nunca salieron en video. Por eso, mientras Casper y Popeye se repetían sin parar, caballeros como Sir Blur se quedaron guardados en una bodega."),

 dict(src=["HH@15-60", "HH@60-150"], label="#3 BAGGIN' THE DRAGON", cap="HONEY HALFWITCH",
      txt="Número tres, también de Paramount: Baggin' the Dragon, de 1966, con Honey Halfwitch. Su nombre se podría traducir como Miel Mediabruja. Es una brujita aprendiz, con pelo rojo, sombrero negro gigante y un diente de menos. Nació en 1965, en un corto llamado Poor Little Witch Girl, y tuvo su propia serie hasta 1967. Nació bajo la dirección de Howard Post, un veterano de las historietas que llegó a dirigir el estudio en 1964."),
 dict(src=["HH@140-260", "HH@240-300"], label="#3 BAGGIN' THE DRAGON", cap="UNA POCIÓN MÁGICA",
      txt="En esta aventura, Honey tiene que enfrentarse a un dragón. Ves su casa de bruja, con su caldero, y a una bruja mayor que lee el periódico en su silla. Aparece también un mago con una poción en un tubo de ensayo, y la magia se convierte en el centro de la historia. Porque Honey, como dice su nombre, es apenas media bruja: todavía está aprendiendo el oficio."),
 dict(src=["HH@290-370", "HH@233-388"], label="#3 BAGGIN' THE DRAGON", cap="ANIMADORES VETERANOS",
      txt="En los créditos aparecen nombres veteranos. La animación es de Al Eugster, que desde los años cincuenta dirigía uno de los equipos de animación del estudio, y la historia es de Jack Mendelsohn, un dibujante de tiras cómicas. Y mira el final: el dragón sale caminando con correa, como si fuera una mascota. Honey Halfwitch hoy es casi un misterio, pero en 1966 era una de las caras nuevas de Paramount."),

 dict(src=["ST@40-110", "ST@100-170"], label="#2 THE SOLID TIN COYOTE", cap="BREA Y ESPEJO",
      txt="Número dos: The Solid Tin Coyote, estrenada el diecinueve de febrero de 1966, otra vez dirigida por Rudy Larriva. Empieza con el Coyote cubriendo la carretera de brea. El Correcaminos pasa sin problema, y el Coyote termina atrapado en su propia trampa, y aplastado por un camión. Después coloca un espejo en una curva, al borde de una montaña, y descubre que su reflejo se burla de él."),
 dict(src=["ST@160-250", "ST@200-300"], label="#2 THE SOLID TIN COYOTE", cap="EL ROBOT GIGANTE",
      txt="Y entonces cae en un basurero, y ahí tiene una idea. Con chatarra, construye un coyote robot, por lo menos cinco veces más alto que él. Lo maneja con un control remoto, con perillas que dicen camina, alto, baja la mano, caza y ataca. El problema es que el robot obedece todo, pero a su manera: no se detiene a tiempo, y termina aplastando a su propio creador."),
 dict(src=["ST@290-350", "ST@330-371"], label="#2 THE SOLID TIN COYOTE", cap="ROBOT CON CARÁCTER",
      txt="Lo mejor viene al final. El robot por fin atrapa al Correcaminos, y el Coyote le da la orden de comer. Como no obedece, el Coyote mueve una perilla y le agrega la palabra estúpido. El robot se ofende, abre la boca y se come al Coyote. El Correcaminos escapa, y al final robot y Coyote caen juntos a un barranco. Hoy este corto aparece en DVD, en la colección Supergenius Hijinks."),

 dict(src=["SS@15-90", "SS@90-140"], label="#1 SUGAR AND SPIES", cap="UN MALETÍN DE ESPÍA",
      txt="Y llegamos al número uno: Sugar and Spies, estrenada el cinco de noviembre de 1966. El título juega con sugar and spice, azúcar y especias. En plena persecución, al Coyote le cae encima un maletín que lanzó desde su auto un agente enemigo que huía de la policía. Adentro hay un equipo completo de espía, con gabardina negra y sombrero. Y el Coyote se los pone durante toda la caricatura."),
 dict(src=["SS@120-210", "SS@130-180"], label="#1 SUGAR AND SPIES", cap="UNA BOMBA POR CORREO",
      txt="Prueba un gas para dormir, pero el Correcaminos se lo regresa de un soplido, y el Coyote cae dormido por un precipicio. Luego le envía una bomba de tiempo por correo. Pero el Correcaminos, disfrazado de cartero, se la devuelve porque le faltan estampillas. Y el Coyote, muy obediente, se la lleva a su cueva para ponerle otra estampilla. Ya te imaginas lo que pasa."),
 dict(src=["SS@210-300", "SS@290-345"], label="#1 SUGAR AND SPIES", cap="EL AUTO ESPÍA",
      txt="Después viene un viejo Ford Modelo T convertido en auto de espía, con ametralladoras, asiento eyector y cañón. Las balas rebotan en una roca, el asiento lo lanza de cabeza, y el cañón empuja el auto hacia atrás, justo encima de él. Y al final, unas bombas voladoras con control remoto. El Correcaminos le cambia el destino al control, y lo manda directo a la Luna."),
 dict(src=["SS@340-376", "SS@40-90"], label="#1 SUGAR AND SPIES", cap="LA ÚLTIMA CARRERA",
      txt="¿Por qué es la número uno? Porque es una despedida. La dirigió Robert McKimson, y fue apenas su segundo y último Correcaminos. Fue el único con música de Walter Greene. Y fue la última aparición del Coyote y el Correcaminos en la época dorada de la animación en los cines. Por eso, el humo que deja el Correcaminos al irse forma las palabras The End. Fin. Literalmente."),

 dict(src=["OR@130-200", "CC@200-260"], label="UNA ACLARACIÓN", cap="LOS QUE DEJAMOS FUERA",
      txt="Una aclaración. En 1966, Warner estrenó varios cortos más, muchos de ellos con Speedy González y el Pato Lucas. Los dejamos fuera de esta lista, porque se apoyan en estereotipos que hoy no queremos repetir. Y un dato más: al año siguiente, Warner volvió a hacer sus propias caricaturas, con un equipo nuevo. Y Paramount, que ya tenía nuevos dueños, cerró su estudio de animación en diciembre de 1967."),

 dict(src=["ST@200-260", "HH@233-388"], label=L, cap="",
      txt="Seis caricaturas de 1966. El año en que Neil Armstrong hizo el primer acoplamiento en el espacio y sobrevivió a una nave que giraba sin control. El año del coyote robot, de la brujita media bruja y del caballero que no veía bien. Y el año en que el Coyote y el Correcaminos se despidieron de los cines de su época. ¿Cuál de estas recordabas? Cuéntanos en los comentarios. Y suscríbete, porque la serie sigue con 1967."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
