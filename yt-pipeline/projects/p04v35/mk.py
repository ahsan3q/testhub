import json
T = "OSWALD"
S = [
 dict(src=["TT@40-110", "MC@40-110"], label=T, cap="",
      txt="Antes de Mickey Mouse, Walt Disney tuvo otro personaje estrella. Un conejo de orejas largas, travieso y valiente, que en 1927 se convirtió en el mayor éxito de Universal. Se llamaba Oswald, el conejo de la suerte. Y un día, Walt Disney lo perdió. Durante casi ochenta años, el conejo que dio origen a Mickey estuvo en manos de otra compañía."),
 dict(src=["GG@40-110", "OT@40-110"], label=T, cap="EL CONEJO DE LA SUERTE",
      txt="Hoy Oswald vuelve a estar de moda. Disney prepara una serie con él para 2027, y sus primeras caricaturas ya son de dominio público. Pero su historia es mucho más extraña de lo que parece: incluye una traición, un ratón de reemplazo, películas perdidas que aparecieron en Japón e Inglaterra, y hasta un locutor deportivo que fue cambiado por un conejo. Estos son diez datos increíbles sobre Oswald."),

 dict(src=["TT@120-200", "AW@40-110"], label="DATO 1", cap="NACIÓ ANTES QUE MICKEY",
      txt="Dato número uno: Oswald nació antes que Mickey Mouse. En 1927, Walt Disney y su animador principal, Ub Iwerks, terminaron de trabajar en sus Alice Comedies. Por esas fechas, el productor Charles Mintz supo que Universal Pictures quería entrar al negocio de las caricaturas. Mintz le pidió a Disney un personaje nuevo para vendérselo a Universal."),
 dict(src=["OH@40-110", "GG@120-200"], label="DATO 1", cap="¿POR QUÉ UN CONEJO?",
      txt="¿Y por qué un conejo? Porque en ese momento había demasiados personajes gatos asociados con la compañía de Winkler, la que producía las caricaturas. Así nació Oswald. El contrato con Universal se firmó el cuatro de marzo de 1927 y garantizaba veintiséis caricaturas. Disney trabajaba en su estudio de la avenida Hyperion, y los Winkler producían las películas."),
 dict(src=["MC@120-200", "TT@210-290"], label="DATO 1", cap="WALT Y UB IWERKS",
      txt="Los creadores oficiales de Oswald son Walt Disney y Ub Iwerks. Ese detalle es importante, porque Iwerks también sería el gran dibujante detrás del primer Mickey Mouse. En otras palabras, el conejo y el ratón salieron de las mismas manos, con apenas un año de diferencia."),

 dict(src=["PP@30-110", "PP@120-200"], label="DATO 2", cap="RECHAZADO",
      txt="Dato número dos: la primera caricatura de Oswald fue rechazada. Se llamaba Poor Papa. Disney la terminó a comienzos del verano de 1927, pero a los ejecutivos de Universal no les gustó. Dijeron que la calidad era mala y que Oswald se veía demasiado viejo y demasiado gordo. Esperaban un personaje más parecido a Charlie Chaplin."),
 dict(src=["PP@210-290", "PP@40-120"], label="DATO 2", cap="TREINTA BEBÉS",
      txt="En Poor Papa, Oswald espera nervioso afuera de una habitación mientras su esposa da a luz. Las cigüeñas no dejan de llegar, y al final tiene más de treinta bebés. Desesperado, sube al techo con un rifle y pone un letrero de no hay vacantes. La película se guardó y no se estrenó hasta 1928."),
 dict(src=["PP@150-230", "MC@210-290"], label="DATO 2", cap="RECICLADA PARA MICKEY",
      txt="Y aquí viene lo curioso: la historia de Poor Papa no se desperdició. Cinco años después, Disney la reutilizó en una caricatura de Mickey Mouse llamada Mickey's Nightmare, la pesadilla de Mickey. La idea que Universal rechazó para el conejo terminó en manos del ratón."),

 dict(src=["TT@40-120", "TT@130-210"], label="DATO 3", cap="TROLLEY TROUBLES",
      txt="Dato número tres: su verdadero debut fue un éxito enorme. Para el segundo intento, Disney e Iwerks dibujaron un Oswald más joven y más limpio. La caricatura se llamó Trolley Troubles, problemas en el tranvía, y se estrenó el cinco de septiembre de 1927. Fue el mayor éxito de Universal hasta ese momento."),
 dict(src=["TT@220-300", "TT@290-340"], label="DATO 3", cap="LA PATA DE LA SUERTE",
      txt="En Trolley Troubles, Oswald maneja un tranvía lleno de pasajeros. Una vaca terca se para en las vías y no se mueve, una cabra tiene que empujar el tranvía cuesta arriba, y en la bajada todo se descontrola. Oswald se quita su propia pata, la besa y se la frota en la cabeza para tener suerte. Al final, el tranvía termina en el río."),
 dict(src=["OT@120-200", "AW@120-200"], label="DATO 3", cap="UNA CADA DOS SEMANAS",
      txt="A la prensa le encantó la nueva serie, y Oswald se volvió muy popular. Desde entonces se estrenaba una caricatura nueva cada dos semanas. Oswald llegó a competir con las grandes estrellas animadas de la época, como el Gato Félix y Koko el Payaso."),

 dict(src=["KN@40-120", "MC@40-120"], label="DATO 4", cap="UN PERSONAJE CON ALMA",
      txt="Dato número cuatro: con Oswald, Disney empezó a buscar algo nuevo, la animación de personalidad. La idea era que el personaje se definiera por su forma de moverse y de actuar, y no solo por su dibujo. Walt lo resumió así: quiero que los personajes sean alguien; no quiero que sean solo un dibujo."),
 dict(src=["KN@130-210", "GG@210-290"], label="DATO 4", cap="DOUGLAS FAIRBANKS",
      txt="Walt describió al nuevo Oswald como un personaje joven, animado, alerta, descarado y aventurero. Su carácter valiente se inspiró en el actor Douglas Fairbanks, como se ve en Oh, What a Knight. Y para aprender a construir chistes a partir de la personalidad, Disney estudió a Laurel y Hardy, Harold Lloyd, Charlie Chaplin y Buster Keaton."),
 dict(src=["MC@130-210", "OH@130-210"], label="DATO 4", cap="LA VACA MECÁNICA",
      txt="Oswald usaba su cuerpo como herramienta. Podía estirarse como si fuera de goma, y convertía cualquier cosa en un aparato. En The Mechanical Cow, la vaca mecánica, de 1927, despierta a su vaca robot, la monta sobre patines para vender leche, y le estira el cuello como unas tijeras para rescatar a su novia, que unos osos se habían llevado en un auto."),

 dict(src=["BL@40-120", "RR@40-120"], label="DATO 5", cap="QUINIENTOS DÓLARES",
      txt="Dato número cinco: Oswald le dio a Disney su primer dinero de verdad. Gracias a la serie, el estudio creció hasta casi veinte empleados. Walt ganaba cien dólares a la semana, y su hermano Roy, sesenta y cinco. Los hermanos cobraban quinientos dólares por cada caricatura de Oswald y se repartían las ganancias de fin de año."),
 dict(src=["BL@130-210", "RR@130-210"], label="DATO 5", cap="UN TERRENO EN EL DESIERTO",
      txt="Walt se quedaba con el sesenta por ciento, cinco mil trescientos sesenta y un dólares, y Roy con el cuarenta, tres mil quinientos setenta y cuatro. Con ese dinero compraron diez acres de terreno en el desierto e invirtieron en un negocio de perforación de petróleo. Ub Iwerks, por su parte, invirtió en molinos para moler pigmentos de pintura."),
 dict(src=["BL@220-300", "SS@40-120"], label="DATO 5", cap="UNA BARRA DE CHOCOLATE",
      txt="Oswald también tuvo productos. Universal vendió una barra de malvavisco cubierta de chocolate con su imagen, un juego de plantillas para dibujar y un botón con alfiler. Y por su éxito, en febrero de 1928 Universal y Winkler firmaron otro contrato que garantizaba tres años más de caricaturas de Oswald."),

 dict(src=["RR@220-300", "OM@40-120"], label="DATO 6", cap="LA TRAICIÓN",
      txt="Dato número seis: Disney perdió a Oswald en una sola reunión. Con el tiempo, Walt empezó a temer que Charles Mintz no renovara el contrato. Ub Iwerks le avisó que George Winkler, el hermano de la productora, había estado contratando a escondidas a varios de sus animadores durante sus viajes para recoger las películas."),
 dict(src=["OM@130-210", "SS@130-210"], label="DATO 6", cap="FEBRERO DE 1928",
      txt="En febrero de 1928, Walt viajó a Nueva York para pedir un contrato mejor. Pero Mintz le propuso lo contrario: un recorte del veinte por ciento, con la promesa de mejorar si las finanzas crecían. Antes de la reunión, Walt había buscado otros distribuidores. Contó después que caminó por Broadway con dos copias de Oswald bajo el brazo, sintiéndose como un pueblerino."),
 dict(src=["RR@40-120", "RR@130-210"], label="DATO 6", cap="EL ESTRENO EN BROADWAY",
      txt="En ese viaje, Walt y su esposa Lillian buscaron otros distribuidores, como Fox y MGM. Walt fue a ver a Fred Quimby, de MGM, con sus dos copias de Oswald. Y durante esos días, la pareja asistió al estreno de Rival Romeos, una caricatura de Oswald, en el cine Colony, en la calle Cincuenta y Tres y Broadway. Walt veía a su conejo triunfar en Broadway, mientras temía perderlo."),

 dict(src=["SS@220-300", "TB@40-120"], label="DATO 6", cap="EL CONEJO NO ERA SUYO",
      txt="El problema era que el personaje no le pertenecía a Disney. En 1928, Universal tomó el control de Oswald, y la mayoría de los animadores de Disney se quedaron con Mintz. Walt se fue del estudio con Ub Iwerks, Johnny Cannon y el entintador Les Clark, entre otros, para crear en secreto una serie nueva."),

 dict(src=["SW@20-100", "SW@120-200"], label="DATO 7", cap="EL RATÓN DE REEMPLAZO",
      txt="Dato número siete: Mickey Mouse nació para reemplazar a Oswald. Disney se asoció con Pat Powers para producir las caricaturas del nuevo ratón. La primera caricatura de Mickey, Steamboat Willie, llevó el sonido sincronizado a los dibujos animados y fue un éxito enorme. Columbia Pictures tomó después la serie, en 1930."),
 dict(src=["SW@210-290", "TT@130-210"], label="DATO 7", cap="¿SE PARECEN?",
      txt="Si los ves uno al lado del otro, notarás el parecido en el dibujo: los dos nacieron del mismo lápiz. El historiador de Disney David Gerstein explicó la diferencia así: imagina a Mickey si fuera un poco más egocéntrico y menos perfecto, o imagina a Bugs Bunny si hablara mucho pero no fuera tan bueno para cumplir."),
 dict(src=["SW@300-380", "GG@300-380"], label="DATO 7", cap="EL RATÓN GANÓ",
      txt="Con el tiempo, Mickey superó por mucho a Oswald en popularidad. El conejo siguió en los cines muchos años más, pero ya nunca volvió a ser la estrella número uno. Y Disney tendría que esperar casi ochenta años para recuperarlo."),

 dict(src=["SU@40-120", "HL@40-120"], label="DATO 8", cap="LA ERA DE WALTER LANTZ",
      txt="Dato número ocho: después de Disney, Oswald tuvo una vida muy larga. Carl Laemmle, el jefe de Universal, terminó el contrato con Winkler y decidió producir las caricaturas en el propio estudio. Eligió a Walter Lantz y a Bill Nolan. Lantz hizo ciento cuarenta y dos caricaturas de Oswald, de un total de ciento noventa y cuatro."),
 dict(src=["SU@130-210", "HL@130-210"], label="DATO 8", cap="LA VOZ DE MICKEY ROONEY",
      txt="La primera caricatura de Oswald con sonido fue Hen Fruit, de 1929. Bill Nolan le puso voz en Cold Turkey, en 1930, y después vino Pinto Colvig. Y aquí va un dato sorprendente: cuando Colvig se fue, el actor infantil Mickey Rooney fue la voz de Oswald hasta comienzos de 1932."),
 dict(src=["KJ@20-100", "HL@220-300"], label="DATO 8", cap="EL PRIMER COLOR",
      txt="Oswald también hizo historia con el color. Apareció en la secuencia animada de la película The King of Jazz, de 1930, la primera animación con sonido y color de dos tonos Technicolor. Y a Walt Disney le gustó cómo Lantz manejó la serie: los dos mantuvieron una rivalidad amistosa durante muchos años."),
 dict(src=["SU@220-300", "KJ@100-170"], label="DATO 8", cap="UN CONEJO BLANCO",
      txt="Con los años, Oswald cambió mucho. El animador Manuel Moreno le puso guantes blancos, zapatos, ojos más grandes y orejas más cortas. Después lo convirtió en un conejo blanco y tierno, perdiendo casi todo lo que lo hacía especial. Su última caricatura en los cines fue The Egg Cracker Suite, de 1943, con la voz de June Foray."),

 dict(src=["HL@300-370", "SU@300-370"], label="DATO 8", cap="SU ÚLTIMO CAMEO",
      txt="Después de 1943, Oswald casi desapareció de la pantalla. Su última aparición en una caricatura fue un pequeño cameo en The Woody Woodpecker Polka, de 1951, ya en Technicolor. Un año después apareció en un comercial para cines de la compañía Electric Autolite, con la voz de Dick Beals. Y ahí terminó su carrera en el cine durante más de sesenta años."),

 dict(src=["TB@130-210", "OM@220-290"], label="DATO 9", cap="PELÍCULAS PERDIDAS",
      txt="Dato número nueve: varias caricaturas de Oswald se perdieron, y algunas aparecieron en lugares increíbles. De las veintiséis de la época de Disney, durante mucho tiempo solo se conocían diecinueve. En 2015 se descubrió que el Instituto de Cine Británico guardaba Sleigh Bells, de 1928, y Disney la restauró junto con ese instituto."),
 dict(src=["TB@220-300", "BL@300-380"], label="DATO 9", cap="ENCONTRADA EN JAPÓN",
      txt="Y la historia más increíble: en 2017, el animador de Disney David Bossert publicó un libro sobre la búsqueda de las caricaturas perdidas de Oswald. Un japonés llamado Yasushi Watanabe lo leyó y se dio cuenta de que tenía en su casa una de ellas, Neck and Neck, de 1928. La había guardado desde que era adolescente."),
 dict(src=["RR@300-370", "KN@220-300"], label="DATO 9", cap="UN NOMBRE MALDITO",
      txt="Oswald también siguió vivo en los cómics durante décadas. Pero hubo un golpe inesperado: después del asesinato de John F. Kennedy en 1963 a manos de Lee Harvey Oswald, el nombre Oswald empezó a tener connotaciones negativas en Estados Unidos."),

 dict(src=["RR@40-120", "KN@40-120"], label="DATO 9", cap="SUS NOVIAS",
      txt="Oswald también tenía vida amorosa. Su primera novia fue Fanny Cottontail, una coneja a la que después dejó. Su novia más conocida fue una gata que tuvo varios nombres según la época: Sadie, Fanny, Kitty y, en los proyectos modernos de Disney, Ortensia. En algunas versiones, Ortensia es su esposa."),

 dict(src=["AW@210-290", "TT@40-120"], label="DATO 10", cap="CAMBIADO POR UN LOCUTOR",
      txt="Dato número diez: Disney recuperó a Oswald gracias a un cambio insólito. En febrero de 2006, el director de Disney, Bob Iger, hizo un trato con NBCUniversal. Disney dejó ir al famoso locutor deportivo Al Michaels, que quería ir a trabajar a NBC, y a cambio recibió los derechos de Oswald y las veintisiete caricaturas en las que trabajó Walt."),
 dict(src=["AW@300-380", "GG@40-120"], label="DATO 10", cap="UNA PREGUNTA DE TRIVIA",
      txt="El propio Al Michaels bromeó sobre el trato. Comparándolo con un cambio de la NFL de esos días, dijo que Oswald definitivamente valía más que una selección de cuarta ronda, y que algún día él sería la respuesta de una pregunta de trivia. Diane Disney Miller, la hija de Walt, dijo que tener a Oswald de vuelta iba a ser muy divertido."),
 dict(src=["OH@220-300", "MC@300-369"], label="DATO 10", cap="EPIC MICKEY",
      txt="El regreso fue grande. En el videojuego Epic Mickey, de 2010, Oswald gobierna un mundo de personajes olvidados y siente celos de Mickey, igual que en la vida real. En 2013 apareció en el corto Get a Horse, su primera aparición en una producción animada en ochenta y cinco años, y en 2022 protagonizó un corto nuevo dirigido por Eric Goldberg."),
 dict(src=["TT@290-340", "AW@40-120"], label="DATO 10", cap="DOMINIO PÚBLICO",
      txt="Hoy, las caricaturas de Oswald hechas antes de 1931, incluidas las de la época de Disney, son de dominio público. En septiembre de 2023, Disney estrenó en Disney+ versiones restauradas de Trolley Troubles y All Wet. Y para febrero de 2027 está prevista una serie de Jon Favreau que mezcla acción real y animación, con Steve Martin y Kathryn Hahn en el reparto."),

 dict(src=["BL@300-380", "OT@220-300"], label="DATO 10", cap="SU PROPIA GASOLINERA",
      txt="Oswald también volvió a los parques. En 2010 tuvo una carroza de Pascua en Tokyo Disneyland. En 2012, en Disney California Adventure, abrió Oswald's Filling Station, una tienda con forma de gasolinera de los años veinte que vende sus famosas orejas. Curiosamente, el creador de Kingdom Hearts, Tetsuya Nomura, pidió usarlo en Kingdom Hearts III, y Disney le respondió que sería demasiado difícil."),

 dict(src=["GG@300-380", "TT@210-290"], label=T, cap="EL CONEJO QUE VOLVIÓ",
      txt="Oswald fue el primer gran éxito de Walt Disney, el personaje que perdió en una sola reunión y el que lo obligó a inventar a Mickey Mouse. Casi ochenta años después, volvió a casa a cambio de un locutor deportivo. Pocas caricaturas tienen una historia tan increíble."),
 dict(src=["OH@300-369", "BL@40-120"], label=T, cap="",
      txt="¿Tú conocías a Oswald antes de este video? ¿Crees que hoy sería tan famoso como Mickey si Disney no lo hubiera perdido? Déjanos tu opinión en los comentarios. Y si te gustan las historias de las caricaturas clásicas, suscríbete al canal y activa la campanita para no perderte el próximo video."),
]
# safe windows (seconds) chosen from contact sheets: no title/end cards, no "Mlle Zulu" poster (BL), no possible caricatures (HL, BL end)
SAFE = {"TT": [(30, 290)], "OT": [(20, 340)], "GG": [(20, 395)], "MC": [(20, 345)], "AW": [(25, 390)], "OH": [(20, 355)],
        "PP": [(15, 305)], "BL": [(150, 300), (330, 410)], "RR": [(20, 365)], "OM": [(20, 295)], "KN": [(20, 335)],
        "SS": [(20, 320)], "TB": [(30, 440)], "HL": [(60, 135), (195, 300)], "SU": [(25, 405)], "KJ": [(25, 175)], "SW": [(15, 440)]}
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
