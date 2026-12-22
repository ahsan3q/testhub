import json
T = "HERMAN Y KATNIP"
D = lambda n: f"DATO {n}"
S = [
 dict(src=["NM@36-70", "NM@98-130"], label=T, cap="",
      txt="Un granero en el campo. Un grupo de ratoncitos tiene una lista pegada en la pared: la patrulla del queso. Y del otro lado de la puerta los espera un gato negro, enorme, con los dientes afilados. Parece el comienzo de una caricatura de Tom y Jerry. Pero no lo es. Esta es otra historia, la de un ratón y un gato que muchos llaman la copia."),
 dict(src=["HC@60-100", "CC@92-125"], label=T, cap="10 DATOS INCREÍBLES",
      txt="Se llaman Herman y Katnip. Un ratón listo, con voz de muchacho de Brooklyn, y un gato que siempre, siempre, termina perdiendo. Durante años sus caricaturas se repitieron sin parar en la televisión y en videos baratos de dominio público. Estos son diez datos increíbles sobre Herman y Katnip, la supuesta copia de Tom y Jerry, que probablemente no sabías."),

 dict(src=["HR@30-60", "HR@62-92"], label=D(1), cap="HERMAN NACIÓ EN 1944",
      txt="Dato número uno: Herman llegó antes que Katnip, y mucho antes. Su primera aparición fue el 18 de febrero de 1944, en una caricatura llamada The Henpecked Rooster, algo así como El gallo dominado. Era parte de la serie Noveltoons, del estudio Famous Studios, la división de animación de Paramount Pictures, la misma que en esos años hacía las caricaturas de Popeye."),
 dict(src=["HR@122-150", "HR@182-212"], label=D(1), cap="EL GALLO Y LA GALLINA",
      txt="En esa primera caricatura Herman no pelea con ningún gato. Ayuda a un gallo llamado Henry, que vive dominado por su esposa Bertha, una gallina enorme que lo pone a hacer todo el trabajo de la casa y lo amenaza con golpearlo. Pero Bertha tiene un punto débil: le tiene pánico a los ratones. Y ahí entra Herman."),
 dict(src=["HR@236-266", "HR@340-370"], label=D(1), cap="TRES CORTOS CON HENRY",
      txt="Cada vez que Herman aparece, Bertha grita, salta y pierde el control. Así, con la ayuda del ratón, Henry intenta que su esposa lo trate mejor. Herman y Henry hicieron juntos tres caricaturas: The Henpecked Rooster, en 1944, Scrappily Married, en 1945, y Sudden Fried Chicken, en 1946. Y en las historietas de la época el gallo incluso cambió de nombre: se llamó Héctor."),

 dict(src=["SF@38-70", "SF@86-116"], label=D(2), cap="LA VOZ DE TOP CAT",
      txt="Dato número dos: la voz de Herman es una voz que seguramente ya escuchaste. Es la de Arnold Stang, un actor de Nueva York, bajito, de lentes, con una voz chillona y un acento de Brooklyn inconfundible. Años después, en 1961, Arnold Stang le dio voz a otro personaje muy famoso de la televisión: Top Cat, el jefe de la pandilla de gatos de Hanna-Barbera."),
 dict(src=["SF@242-270", "SF@298-330"], label=D(2), cap="70 AÑOS DE CARRERA",
      txt="Stang empezó en la radio cuando tenía apenas nueve años, y trabajó en radio, teatro, cine y televisión durante unos setenta años. Actuó junto a Frank Sinatra en la película El hombre del brazo de oro, y apareció en la comedia El mundo está loco, loco, loco. Murió en diciembre de 2009, a los noventa y un años. Y durante quince años fue la voz de este ratón."),

 dict(src=["CB@26-56", "CB@62-92"], label=D(3), cap="EL LADRÓN DE QUESO",
      txt="Dato número tres: la primera caricatura en la que Herman fue el protagonista absoluto se llama Cheese Burglar, El ladrón de queso, de 1946, dirigida por Isadore Sparber. Ahí Herman ya no ayuda a nadie: va directo a robar comida en una cocina, y en su camino se encuentra con un perro y un gato que no logran atraparlo."),
 dict(src=["CB@128-158", "CB@206-236"], label=D(3), cap="UN RATÓN CON ACTITUD",
      txt="Y aquí se nota algo importante. Herman no es un ratoncito tierno que huye asustado. Es un ratón con actitud, que habla con los ojos entrecerrados, que se burla y que siempre tiene un plan. Esa personalidad, la del pequeño que se cree el más listo del lugar, es lo que lo iba a separar de Jerry, el ratón de MGM, que casi nunca habla."),
 dict(src=["CB@290-320", "CB@344-374"], label=D(3), cap="UNA COPIA DESTEÑIDA",
      txt="Por cierto, si notas que los colores de esta caricatura se ven rojizos y deslavados, no es un error del video. Muchas copias que sobrevivieron de estas caricaturas vienen de rollos viejos de televisión, que perdieron color con los años. Por eso a veces una misma caricatura se ve brillante en una copia y desteñida en otra."),

 dict(src=["NM@36-70", "NM@74-104"], label=D(4), cap="NAUGHTY BUT MICE (1947)",
      txt="Dato número cuatro: el gato apareció mucho antes de tener nombre. En 1947, en la caricatura Naughty But Mice, Herman se enfrenta por primera vez a un gato negro sin nombre. Y esa caricatura estableció la fórmula de todo lo que vino después: un gato que molesta a los ratones, y un Herman que llega a rescatarlos con trucos cada vez más locos."),
 dict(src=["NM@140-170", "NM@182-212"], label=D(4), cap="EL CAMPEÓN CAZARRATONES",
      txt="En esta caricatura, el gato hasta tiene un cartel que lo presenta como campeón cazador de ratones. Los ratoncitos del granero forman una patrulla para conseguir queso, y Herman se enfrenta al gato junto a un pozo, con cuerdas, cubetas y trampas. Los historiadores llaman a este gato el proto-Katnip: todavía no es Katnip, pero ya se parece mucho."),
 dict(src=["NM@236-266", "NM@296-330"], label=D(4), cap="CATNIP DE ACCIÓN RÁPIDA",
      txt="Fíjate en este detalle: en una escena aparece una caja que dice Catnip, de acción rápida, cien grados. El catnip, o hierba gatera, es la planta que vuelve locos a los gatos. Y años después el gato de Herman se llamaría justamente así, Katnip, pero escrito con K. Es una coincidencia muy curiosa, o tal vez una pista de lo que venía."),

 dict(src=["HC@30-60", "HC@62-92"], label=D(5), cap="HEP CAT SYMPHONY (1949)",
      txt="Dato número cinco: el proto-Katnip tuvo su propia caricatura sin Herman. Se llama Hep Cat Symphony, de 1949. Ahí el gato negro es un músico de jazz que vive en un departamento y quiere tocar en paz su contrabajo, su tambor y su clarinete. Pero en el piso de abajo vive una orquesta entera de ratones que no lo deja ensayar."),
 dict(src=["HC@128-158", "HC@182-212"], label=D(5), cap="LA ORQUESTA DE RATONES",
      txt="El ratón director de orquesta se para sobre una caja de queso y dirige a todos sus músicos. El gato intenta de todo para callarlos: los persigue, rompe el piso y hasta usa su contrabajo como arma. Y lo curioso es que esta fue la única aparición en solitario de este gato: después de esta caricatura, ya nunca volvió a tener una película sin Herman."),
 dict(src=["HC@260-290", "HC@300-330"], label=D(5), cap="EL FLAUTISTA DE HAMELIN",
      txt="Y el final tiene un truco muy ingenioso. El gato lee el cuento del flautista de Hamelin, el músico que se llevó a todas las ratas del pueblo con su flauta. Así que se pone un sombrero, toma una flauta y trata de llevarse a todos los ratones hasta el muelle, junto al mar. Pero, como siempre en estas caricaturas, el plan del gato termina saliendo al revés."),

 dict(src=["CC@30-60", "CC@74-104"], label=D(6), cap="KATNIP: 1950",
      txt="Dato número seis: el gato recibió su nombre oficial en noviembre de 1950, en la caricatura Mice Meeting You. Ahí nació Katnip, con K. Y dos años después, en 1952, Herman y Katnip por fin tuvieron su propia serie, que empezó con la caricatura Mice-Capades. Ya no eran parte de las Noveltoons: ahora la serie llevaba sus nombres."),
 dict(src=["CC@110-140", "CC@152-182"], label=D(6), cap="LA VOZ DE BABY HUEY",
      txt="La voz de Katnip fue la de Sid Raymond, un comediante de Nueva York que también es recordado por darle voz a otro personaje de Famous Studios: Baby Huey, el pato gigante. Según el historiador Don Markstein, Sid Raymond hacía a Katnip con una voz parecida a la del famoso comediante Jack Benny. Y su Katnip era un perdedor que nunca aprendía la lección."),
 dict(src=["CC@188-218", "CC@254-284"], label=D(6), cap="33 CORTOS JUNTOS",
      txt="En total, Herman y Katnip aparecieron juntos en treinta y tres caricaturas durante la época de oro de la animación. La última fue Katnip's Big Day, el gran día de Katnip, estrenada el 30 de octubre de 1959. Y durante esa década también los acompañaron los primos de Herman, Reuben, Dubin y Louie, tres ratones grises de shorts rojos."),

 dict(src=["CC@44-74", "CC@218-248"], label=D(6), cap="UN GENIO DE DISNEY",
      txt="Y otro dato que pocos conocen: dos de las caricaturas de Herman que ves aquí, Sudden Fried Chicken, de 1946, y Campus Capers, de 1949, fueron dirigidas por Bill Tytla, uno de los animadores más admirados de Disney. Tytla animó al terrible demonio Chernabog en Fantasía y al titiritero Stromboli en Pinocho. Y después, en Famous Studios, terminó dirigiendo a un ratón de Brooklyn."),
 dict(src=["HR@92-122", "HR@300-330"], label=D(6), cap="EL YERNO DE FLEISCHER",
      txt="Y la primera caricatura de Herman, The Henpecked Rooster, la dirigió Seymour Kneitel, que había empezado en los estudios de Max Fleischer, los creadores de Betty Boop, y que además era parte de la familia Fleischer por matrimonio. Kneitel dirigió también la primera caricatura de Herman contra el gato, Naughty But Mice. Así que Kneitel estuvo presente en el nacimiento de los dos personajes."),

 dict(src=["CC@296-326", "CC@332-362"], label=D(7), cap="HERMAN SIEMPRE GANA",
      txt="Dato número siete: la fórmula era casi siempre la misma. Katnip ataca a los primos de Herman mientras ellos comen o descansan. Los ratones corren a su agujero. Y entonces aparece Herman, que con su ingenio vence al gato. Herman ganaba siempre. Solo en dos caricaturas, You Said a Mouseful y Katnip's Big Day, Katnip compartió la victoria con Herman."),
 dict(src=["NM@302-332", "NM@356-386"], label=D(7), cap="LA CANCIÓN DE LA VICTORIA",
      txt="Y muchas veces, al final, Herman y los ratones cantaban una canción de victoria mientras veían a Katnip sufrir. La serie tenía su propio tema musical, Skiddle Diddle Dee, escrito por Hal David y Leon Carr. Sí, el mismo Hal David que años después escribiría grandes éxitos del pop junto a Burt Bacharach. Los arreglos eran de Winston Sharples, el compositor de Famous Studios."),
 dict(src=["HC@332-366", "CC@362-392"], label=D(7), cap="700 CARICATURAS",
      txt="Winston Sharples merece su propio dato. En sus treinta y cinco años de carrera, compuso la música de más de setecientas caricaturas para Paramount y Famous Studios. Empezó a cantar en el vodevil a los ocho años, aprendió piano solo, y su música es la que escuchas en Popeye, en Gasparín y, por supuesto, en Herman y Katnip."),

 dict(src=["CB@236-266", "CB@366-395"], label=D(8), cap="MÁS VIOLENTO QUE TOM Y JERRY",
      txt="Dato número ocho: Herman y Katnip era más violento que Tom y Jerry. La mayoría de las caricaturas fueron supervisadas por el animador Dave Tendlar, conocido dentro del estudio por sus gags violentos, más que cualquier otro director de Famous. Los historiadores dicen que la violencia de esta serie superaba a la de Tom y Jerry y a la de los Looney Tunes."),
 dict(src=["HR@256-290", "HR@440-470"], label=D(8), cap="POBRE KATNIP",
      txt="En algunas caricaturas, Katnip terminaba comido por tiburones, aplastado por muebles o electrocutado por una máquina. Y en otras, directamente perdía la vida, y volvía como fantasma. Por eso algunos historiadores dicen que es difícil sentir simpatía por Herman: a veces parece más cruel que el propio gato. En Tom y Jerry, la rivalidad era más pareja."),
 dict(src=["NM@182-212", "NM@236-266"], label=D(8), cap="DAVE TENDLAR",
      txt="Dave Tendlar no era un improvisado. Nació en Dayton, Ohio, en 1909, y empezó en los estudios Fleischer en 1931, animando a Betty Boop y a Popeye. Cuando Paramount se quedó con el estudio y lo convirtió en Famous Studios, él se quedó. Y más tarde trabajó en Terrytoons, en Filmation y en Hanna-Barbera. Su carrera duró más de cincuenta años."),

 dict(src=["HC@92-122", "HC@182-212"], label=D(9), cap="¿COPIA DE TOM Y JERRY?",
      txt="Dato número nueve: ¿de verdad era una copia de Tom y Jerry? Tom y Jerry nació en 1940, en el estudio MGM, creado por William Hanna y Joseph Barbera, con la caricatura Puss Gets the Boot. Ganó siete premios Óscar, más que casi cualquier otra serie animada. Y como el gato contra ratón era un éxito, otros estudios quisieron tener el suyo."),
 dict(src=["NM@104-134", "HC@230-260"], label=D(9), cap="ORIGINAL VS. COPIA",
      txt="Por eso Herman y Katnip suele ser considerado un clon de Tom y Jerry. Pero hay diferencias: Herman nació en 1944 y no hablaba como Jerry; su primer gato apareció en 1947; y Katnip no tuvo nombre hasta 1950. El historiador Leonard Maltin lo describe como el ejemplo típico de las violentas peleas de gato contra ratón de Hollywood."),
 dict(src=["CB@316-346", "CB@350-380"], label=D(9), cap="TÚ DECIDES",
      txt="Entonces, ¿copia o no? Lo que es seguro es que Famous Studios quería algo parecido al éxito de MGM, y lo hizo con su propio estilo, más barato, más ruidoso y más violento. Tom y Jerry ganó los Óscar. Herman y Katnip ganó otra cosa: años y años de repeticiones en la televisión. Tú decides cuál es la copia y cuál el original."),

 dict(src=["HR@370-400", "HR@404-434"], label=D(10), cap="INSPIRÓ A ITCHY Y SCRATCHY",
      txt="Dato número diez: Herman y Katnip inspiró a una de las parodias más famosas de la televisión. Mike Reiss, guionista y productor de Los Simpson, contó que Itchy y Scratchy, el ratón y el gato ultraviolentos que ven Bart y Lisa, están basados en Herman y Katnip, a quienes llamó una imitación barata y ultraviolenta de Tom y Jerry."),
 dict(src=["SF@100-130", "SF@270-298"], label=D(10), cap="TAN MALA QUE ES BUENA",
      txt="Y el director de Los Simpson David Silverman lo confirmó con una frase muy divertida: dijo que Herman y Katnip es graciosísima, precisamente porque es mala. Así que, aunque nunca ganó un Óscar, esta serie terminó influyendo en Los Simpson, una de las series animadas más exitosas de todos los tiempos. No está nada mal para una copia."),
 dict(src=["CC@30-60", "CC@374-404"], label=D(10), cap="EL CAMEO PERDIDO",
      txt="Y hay más: Herman y Katnip iban a aparecer en ¿Quién engañó a Roger Rabbit?, en una escena del funeral de Marvin Acme, asustándose al ver llegar a Gasparín. Pero esa escena se eliminó de la película. Katnip sí regresó en 1995, en la serie The Baby Huey Show, como un gato arrepentido de todo lo que hizo en el pasado."),

 dict(src=["HR@150-180", "HR@212-242"], label=T, cap="¿POR QUÉ SON LIBRES?",
      txt="Y una última curiosidad: ¿por qué las caricaturas de este video pueden verse libremente? Porque casi todas las Noveltoons estrenadas antes de 1950 no renovaron sus derechos de autor y pasaron al dominio público. Por eso aquí te mostramos las primeras aventuras de Herman y de su gato sin nombre, de 1944 a 1949: las que dieron origen a todo."),
 dict(src=["CB@92-122", "CB@164-194"], label=T, cap="HARVEY COMICS",
      txt="Las caricaturas posteriores siguieron otro camino. En 1955, Paramount vendió para la televisión las caricaturas de Herman de 1944 a 1950. Y en 1958 la editorial Harvey Comics compró a Herman, a Katnip y a los demás personajes originales de Famous Studios, y los promovió con el nombre de Harveytoons. En 2011 salió en DVD la colección completa de Herman y Katnip."),
 dict(src=["SF@110-140", "SF@242-270"], label=T, cap="LOS PRIMOS DE HERMAN",
      txt="Además, en los años cincuenta Herman tuvo tres sobrinos, que aparecieron por primera vez en 1954 en Of Mice and Menace, y Katnip tuvo un sobrino gatito llamado Kitnip, con la voz de Mae Questel, la misma voz de Betty Boop. Y los dos siguieron en las historietas de Harvey Comics durante los años cincuenta, sesenta y setenta."),
 dict(src=["NM@330-360", "HC@300-330"], label=T, cap="¿LOS CONOCÍAS?",
      txt="Diez datos de Herman y Katnip: el ratón que nació en 1944 ayudando a un gallo, con la voz de Top Cat; el gato que no tuvo nombre hasta 1950; la serie más violenta que Tom y Jerry, que terminó inspirando a Itchy y Scratchy. ¿Tú qué piensas, es una copia o un clásico? Cuéntanos en los comentarios, y suscríbete para más datos de caricaturas clásicas."),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
