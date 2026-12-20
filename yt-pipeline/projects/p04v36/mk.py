import json
T = "ELMER GRUÑÓN"
S = [
 dict(src=["WS@90-160", "CC@60-90"], label=T, cap="",
      txt="Seguramente lo conoces como el cazador calvo que persigue a Bugs Bunny con su escopeta y no puede pronunciar la erre. Elmer Gruñón. Pero su origen no es el que te contaron. Antes de Bugs, antes de la escopeta y antes de su famosa voz, Elmer fue un personaje muy distinto. Y en el camino tuvo un hermano misterioso, otra voz, y hasta otro cuerpo."),
 dict(src=["FH@90-160", "DZ@150-200"], label=T, cap="EL ORIGEN REAL",
      txt="Además, varias de sus caricaturas clásicas hoy son de dominio público, y por eso podemos mostrarte escenas originales de aquella época. Estos son diez datos increíbles que probablemente no sabías sobre el verdadero origen de Elmer Gruñón."),

 dict(src=["HN@40-110", "DZ@25-90"], label="DATO 1", cap="EGGHEAD",
      txt="Dato número uno: casi todos los historiadores empiezan la historia con otro personaje, Egghead, cabeza de huevo. Tex Avery lo presentó en la caricatura Egghead Rides Again, estrenada el diecisiete de julio de 1937. Egghead tenía una nariz bulbosa, una cabeza en forma de huevo y una voz que imitaba al comediante de radio Joe Penner. Se la ponía un imitador llamado Danny Webb."),
 dict(src=["DZ@90-150", "HN@240-300"], label="DATO 1", cap="UN VAQUERO FRACASADO",
      txt="En esa primera caricatura, Egghead quiere ser vaquero. Lo echan de su departamento por escandaloso, ve un anuncio de un rancho en Wyoming que busca vaqueros y, literalmente, se manda a sí mismo por correo. Falla todas las pruebas, y al final le dan trabajo como conserje del rancho. Egghead fue el primer personaje recurrente creado para la serie Merrie Melodies."),
 dict(src=["HN@300-360", "DZ@200-260"], label="DATO 1", cap="¿SE CONVIRTIÓ EN ELMER?",
      txt="Durante años se repitió que Egghead se fue transformando poco a poco hasta convertirse en Elmer Gruñón. Muchos historiadores de la animación lo creen así. Egghead apareció también junto al pato Lucas en Daffy Duck and Egghead, de 1938. Pero hay un experto que dice que esa historia está equivocada."),

 dict(src=["HN@380-440", "DZ@260-320"], label="DATO 2", cap="EL HERMANO DE EGGHEAD",
      txt="Dato número dos: según el historiador Michael Barrier, Elmer y Egghead siempre fueron personajes distintos. Su prueba es curiosa: una hoja de publicidad de Warner para la caricatura Cinderella Meets Fella, registrada en la Biblioteca del Congreso, describe al primer Elmer como el hermano de Egghead."),
 dict(src=["DZ@320-380", "HN@60-120"], label="DATO 2", cap="UNA HISTORIA ENREDADA",
      txt="Barrier lo resumió así: la historia de Egghead y Elmer es un poco enredada, y su impresión es que la mayoría de la gente involucrada, ya fuera haciendo las películas o promocionándolas, no solo tenía problemas para distinguir a los personajes, sino que no tenía idea de por qué debía molestarse en hacerlo."),
 dict(src=["HN@90-150", "DZ@100-160"], label="DATO 2", cap="EL FINAL DE EGGHEAD",
      txt="Tex Avery terminó dejando a Egghead de lado para quedarse con Elmer. Otro director, Cal Dalton, siguió usando a Egghead en caricaturas como A-Lad-In Bagdad y Count Me Out, de 1938. Cuando Friz Freleng regresó al estudio, el elegido fue Elmer Gruñón. Décadas después, Egghead volvió en la película Daffy Duck's Quackbusters, ya rediseñado para parecerse a Elmer."),

 dict(src=["DZ@150-210", "HN@110-165"], label="DATO 3", cap="EL HÉROE DEL BUZÓN",
      txt="Dato número tres: el primer Elmer apareció en 1937 en Little Red Walking Hood, una parodia de Caperucita Roja dirigida por Tex Avery y estrenada el seis de noviembre. Ahí era un personaje misterioso que aparecía silbando por todas partes. Sale de un buzón, le indica al lobo un atajo y se cuela en su limusina sin que nadie lo note."),
 dict(src=["DZ@210-270", "HN@250-310"], label="DATO 3", cap="EL PROTAGONISTA",
      txt="Al final de la caricatura, cuando el lobo persigue a Caperucita, el hombrecito misterioso los interrumpe, anuncia que él es el protagonista de la película, le pega al lobo con un mazo y besa a Caperucita. Llevaba bombín, ojos pequeños, nariz rojiza, cuello alto y ropa verde. Muy lejos del cazador que conocemos hoy."),
 dict(src=["HN@320-380", "DZ@270-330"], label="DATO 3", cap="LA PRIMERA VOZ",
      txt="Y un detalle que casi nadie sabe: la primera voz de ese Elmer no era la que todos recordamos. En Little Red Walking Hood lo interpretó Mel Blanc, el mismo actor que también le daba voz a Bugs Bunny."),

 dict(src=["HN@40-100", "HN@240-300"], label="DATO 4", cap="EL CHISTE QUE SE REPETÍA",
      txt="Dato número cuatro: durante dos años, Elmer fue básicamente un chiste que se repetía. Avery lo metía como aparición sorpresa en otras caricaturas para interrumpirlas: The Isle of Pingo Pongo, Cinderella Meets Fella, Hamateur Night y Believe It or Else, entre otras. Aparecía cuando menos lo esperabas y arruinaba la escena."),
 dict(src=["HN@110-165", "HN@300-360"], label="DATO 4", cap="HAMATEUR NIGHT",
      txt="En Hamateur Night, de 1939, hay un concurso de aficionados en un teatro. Elmer interrumpe una y otra vez cantando desafinado She'll Be Coming 'Round the Mountain, y cada vez lo sacan del escenario con un gancho de pastor. Y el remate: al final, cuando el público vota, el ganador es Elmer, porque toda la zona central del teatro está llena de Elmers."),
 dict(src=["DZ@330-410", "DZ@150-210"], label="DATO 4", cap="EL LEÓN",
      txt="En A Day at the Zoo, también de 1939, Elmer se pasa la caricatura molestando a un león en su jaula. El narrador le pide que se aleje, y él vuelve una y otra vez. En el cuarto intento, el león se lo come. Esta caricatura hoy es de dominio público, porque United Artists, que entonces tenía los derechos, no renovó el copyright a tiempo en 1967."),

 dict(src=["HN@380-445", "DZ@25-90"], label="DATO 5", cap="ELMER FUDD, PACIFICADOR",
      txt="Dato número cinco: su nombre apareció en pantalla por primera vez en A Feud There Was, de 1938. Elmer llega en una motoneta que dice Elmer Fudd, Peacemaker, el pacificador, para detener una pelea entre dos familias de montañeses. Al final los deja inconscientes a todos. La versión original de esa caricatura se considera perdida, porque se reestrenó en 1943 y en 1952 con títulos nuevos de la serie Blue Ribbon."),
 dict(src=["DZ@90-150", "HN@40-100"], label="DATO 5", cap="UN HOMENAJE",
      txt="¿Y de dónde salió el nombre? Según la historia del personaje, Elmer fue nombrado en honor a Elmer Wait, uno de los animadores de Avery, que murió poco después de convertirse en animador principal en 1938. Por eso, detrás del nombre de este personaje tan cómico hay una historia triste."),
 dict(src=["HN@240-300", "DZ@200-260"], label="DATO 5", cap="PRODUCTOS Y LIBROS",
      txt="En 1938 y 1939, Elmer ya aparecía en productos y libros de Looney Tunes, aunque en las películas todavía era un personaje secundario. En sus primeras apariciones lo hicieron sonar con varias voces distintas, incluidas la de Mel Blanc y la de Danny Webb, el mismo imitador de Egghead."),

 dict(src=["WS@140-210", "WS@220-290"], label="DATO 6", cap="ARTHUR Q. BRYAN",
      txt="Dato número seis: la voz que hizo famoso a Elmer era de un tenor de Brooklyn. Arthur Q. Bryan nació en Nueva York en 1899. Cantaba en iglesias, trabajó como empleado de una compañía de seguros y después fue cantante y locutor de radio. En 1936 se mudó a Hollywood para escribir guiones para Paramount."),
 dict(src=["WS@290-360", "FH@100-170"], label="DATO 6", cap="WEALMENTE DEWICIOSO",
      txt="Bryan empezó a ponerle voz a Elmer en 1940 y la hizo hasta su muerte. Su forma de hablar cambiaba la erre y la ele por una u doble, y los guionistas se aprovechaban escribiéndole frases llenas de esas letras, como en Elmer's Candid Camera, donde dice que su pierna de cordero estaba weawmente dewiciosa. En inglés, su famosa frase es que está cazando wabbits, conejos."),
 dict(src=["WS@360-430", "CC@60-90"], label="DATO 6", cap="EL ÁNGEL CLARENCE",
      txt="Bryan también fue una estrella de la radio. Hizo durante años al doctor Gamble en el famoso programa Fibber McGee and Molly. Y en 1949 interpretó al ángel Clarence en una versión radial de Qué bello es vivir, junto al mismísimo James Stewart, que repetía su papel de George Bailey."),

 dict(src=["WS@60-130", "FH@240-310"], label="DATO 6", cap="LA VOZ DE ELMER EN LA RADIO",
      txt="Su trabajo en las caricaturas llamó la atención de los productores de radio. En el programa The Great Gildersleeve le dieron el papel de Lucius Llewellyn, un secretario que hablaba exactamente con la voz de Elmer. Y en el cine hizo muchos papeles pequeños, como el editor furioso de un periódico en la película de terror The Devil Bat, con Bela Lugosi."),

 dict(src=["FH@170-240", "WS@60-120"], label="DATO 7", cap="ELMER'S CANDID CAMERA",
      txt="Dato número siete: el Elmer moderno nació en 1940 con Elmer's Candid Camera, dirigida por Chuck Jones y estrenada el dos de marzo. Elmer lee un libro sobre cómo fotografiar animales salvajes y sale con su cámara nueva. Ahí se encuentra con un conejo que se divierte burlándose de él: un antecesor de Bugs Bunny."),
 dict(src=["FH@240-310", "WS@120-180"], label="DATO 7", cap="UN CORTO QUE SU DIRECTOR RECHAZÓ",
      txt="Se considera que la actuación de Arthur Q. Bryan en esta caricatura fijó la personalidad y los gestos de Elmer para todas las que vinieron después, y lo convirtió en un protagonista en lugar de un simple chiste. Curiosamente, Chuck Jones la hizo intentando imitar el estilo lento de Disney, y años después renegó de ella en su autobiografía, Chuck Amuck."),

 dict(src=["WS@240-300", "FH@40-110"], label="DATO 7", cap="UN CONEJO SIN NOMBRE",
      txt="El conejo de Elmer's Candid Camera todavía no se llamaba Bugs: era el cuarto cortometraje con un personaje que después recibiría ese nombre. Ese mismo año, Elmer apareció en otras caricaturas con nombres y estilos distintos: en Confederate Honey se llamaba Ned Cutler, y en The Hardship of Miles Standish todavía tenía el aspecto y la voz de Little Red Walking Hood. En 1941, Chuck Jones lo usó una vez más en Elmer's Pet Rabbit."),

 dict(src=["FH@310-385", "WS@180-240"], label="DATO 8", cap="A WILD HARE",
      txt="Dato número ocho: Elmer estuvo en el debut oficial de Bugs Bunny. A Wild Hare, dirigida por Tex Avery, se estrenó el veintisiete de julio de 1940, y Warner la considera el debut oficial de Bugs. Elmer busca conejos, y el conejo que encuentra le amarra la escopeta como un moño y lo engaña una y otra vez."),
 dict(src=["FH@40-110", "WS@240-300"], label="DATO 8", cap="EL TRAJE DE CAZADOR",
      txt="En A Wild Hare, Elmer estrenó una figura más delgada, diseñada por Bob Givens, y su clásica ropa de cazador. Ese es el diseño que más se ha usado desde entonces. Y en 1941, Mel Blanc y Arthur Q. Bryan hicieron una adaptación de la caricatura en vivo para el programa de radio de Al Pearce."),

 dict(src=["WS@180-240", "CC@90-150"], label="DATO 8", cap="EL ETERNO RIVAL",
      txt="Desde entonces, el papel de Elmer casi nunca cambió: el cazador ingenuo al que Bugs Bunny siempre engaña. Sus caricaturas más famosas llegaron después, como What's Opera, Doc?, donde canta mata al conejo con la música de Wagner, The Rabbit of Seville, la parodia de Rossini, y la trilogía de la temporada de caza con el pato Lucas: Rabbit Fire, Rabbit Seasoning y Duck! Rabbit, Duck!"),
 dict(src=["WW@180-250", "FH@310-385"], label="DATO 8", cap="ELMER VEGETARIANO",
      txt="Y tuvo detalles sorprendentes. En Rabbit Fire, Elmer dice que es vegetariano y que solo caza por deporte. Su nombre completo, Elmer J. Fudd, aparece en Hare Brush, de 1956. Y aunque casi siempre pierde, a veces le gana a Bugs: en The Hare-Brained Hypnotist, de 1942, lo hipnotiza y lo convence de que es un avión."),

 dict(src=["WS@60-130", "WW@40-110"], label="DATO 9", cap="EL ELMER GORDO",
      txt="Dato número nueve: durante un tiempo, Elmer fue gordo. En la temporada de 1941 y 1942, Tex Avery lo rediseñó como un hombre robusto y de gran barriga, copiando el físico real de Arthur Q. Bryan, para hacerlo más gracioso. Este Elmer gordo apareció en cinco caricaturas, empezando por Wabbit Twouble."),
 dict(src=["WS@300-370", "WS@370-440"], label="DATO 9", cap="TRES MILLONES",
      txt="En The Wabbit Who Came to Supper, de 1942, Elmer recibe un telegrama: heredará tres millones de dólares de su tío Louie, siempre que no lastime a ningún animal, en especial a los conejos. Bugs se aprovecha y se instala en su casa. Al final, después de impuestos y gastos legales, Elmer termina debiéndole un dólar con noventa y ocho centavos al abogado."),
 dict(src=["WW@110-180", "WW@200-270"], label="DATO 9", cap="ORO EN EL DESIERTO",
      txt="En The Wacky Wabbit, también de 1942, Elmer busca oro en el desierto para ayudar a la victoria de los Aliados en la Segunda Guerra Mundial, y Bugs le hace todo tipo de bromas. Y en Fresh Hare, del mismo año, Elmer es un policía montado de Canadá que quiere arrestar a Bugs. Fresh Hare fue la última caricatura del Elmer gordo."),
 dict(src=["FH@170-240", "WW@280-350"], label="DATO 9", cap="NO FUNCIONÓ",
      txt="El cambio no le gustó al público, y Warner volvió rápido al Elmer delgado. En Wabbit Twouble, además, los créditos estaban escritos a propósito con el defecto de pronunciación de Elmer, cambiando letras en los nombres del director, del animador y del compositor. Fue la primera de varias caricaturas que hicieron esa broma."),

 dict(src=["CC@60-90", "CC@70-260"], label="DATO 10", cap="DOMINIO PÚBLICO",
      txt="Dato número diez: varias de las caricaturas de Elmer son de dominio público. Hamateur Night, A Day at the Zoo, The Wabbit Who Came to Supper, The Wacky Wabbit, Fresh Hare y A Corny Concerto están en la lista de películas animadas de dominio público en Estados Unidos, porque sus dueños no renovaron el copyright."),
 dict(src=["CC@90-150", "CC@260-320"], label="DATO 10", cap="A CORNY CONCERTO",
      txt="En A Corny Concerto, de 1943, Elmer hace de presentador de un concierto, con un frac que no le queda y anteojos, en una parodia de la película Fantasía de Disney. Es el único personaje que habla en toda la caricatura. Y ojo: aunque estas películas sean libres, Bugs, Porky y Elmer como personajes no lo son, porque no debutaron en ellas."),
 dict(src=["CC@320-390", "WW@350-420"], label="DATO 10", cap="SU ÚLTIMA CARICATURA",
      txt="Arthur Q. Bryan murió el treinta de noviembre de 1959. Elmer siguió en las caricaturas clásicas hasta Crows' Feat, de 1962, y después tuvo muchas otras voces. Así que el Elmer que todos conocemos no salió de un solo personaje: es la mezcla de un hombrecito misterioso de Tex Avery, la voz de un tenor de Brooklyn y muchos años de pruebas."),

 dict(src=["CC@150-215", "WW@300-370"], label="DATO 10", cap="DESPUÉS DE LOS CINES",
      txt="Después de los cines, Elmer apareció en especiales de televisión en los años setenta y ochenta, y tuvo un pequeño cameo en la escena final de Who Framed Roger Rabbit, de 1988. En la serie Tiny Toon Adventures fue profesor de la escuela Acme Looniversity, y era el maestro favorito de Elmyra, una alumna que lo admiraba y que se le parece en el nombre, en la forma de la cabeza y en lo despistada."),
 dict(src=["DZ@330-410", "HN@300-360"], label=T, cap="EL VERDADERO ORIGEN",
      txt="Entonces, ¿de dónde viene Elmer Gruñón? No de un solo personaje. Empezó como un hombrecito misterioso que aparecía donde nadie lo llamaba. Convivió con Egghead, un personaje tan parecido que hasta el propio estudio los confundía. Encontró su voz en un tenor de Brooklyn, engordó, adelgazó y terminó convertido en el rival eterno del conejo más famoso del mundo."),

 dict(src=["WS@430-470", "CC@390-450"], label=T, cap="",
      txt="¿Tú sabías que Elmer tuvo un hermano llamado Egghead, o que durante un tiempo fue gordo? ¿Cuál es tu caricatura favorita de Elmer y Bugs? Déjanos tu respuesta en los comentarios. Y si te gustan estas historias de las caricaturas clásicas, suscríbete al canal y activa la campanita."),
]
# safe windows from contact sheets: HN swami trick (170-225) avoided; FH minstrel ending (395+) avoided; title/end cards avoided
SAFE = {"HN": [(40, 165), (230, 445)], "DZ": [(25, 415)], "FH": [(40, 390)], "CC": [(60, 215), (240, 450)],
        "WS": [(45, 475)], "WW": [(30, 420)]}
use = {}
def fix(sp):
    k, r = sp.split("@"); a, b = map(float, r.split("-")); W = SAFE[k]
    for lo, hi in W:
        if a >= lo and b <= hi: return sp
    i = use.get(k, 0); use[k] = i + 1; lo, hi = W[i % len(W)]
    L = min(b - a, hi - lo); off = (a * 7 + i * 37) % max(1, (hi - lo - L))
    return f"{k}@{int(lo + off)}-{int(lo + off + L)}"
for s_ in S: s_["src"] = [fix(x) for x in s_["src"]]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "segs", sum(len(s["txt"].split()) for s in S), "words")
