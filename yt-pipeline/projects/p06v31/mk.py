import json
MARIA1 = 'Ahora, una galleta que en España y en América Latina está en todas las casas: la galleta María. Y nació en Londres. La creó la panadería Peek Freans en 1874 para conmemorar la boda de la gran duquesa María Alexandrovna de Rusia con el duque de Edimburgo. Por eso se llama María. Se hace con harina de trigo, azúcar y aceite, y a diferencia de otras galletas parecidas, suele llevar sabor a vainilla.'
MARIA2 = 'Se volvió popular en toda Europa, sobre todo en Portugal y en España, donde después de la Guerra Civil se convirtió en símbolo de la recuperación económica, cuando las panaderías produjeron cantidades enormes para aprovechar un excedente de trigo. Su sabor sencillo la hace perfecta para mojar en café o en leche. En España se sirve encima de las natillas, y en Brasil se usa para hacer el pavê, un postre en capas.'
SPEC1 = 'De Bélgica y los Países Bajos vienen el speculaas y el speculoos. En holandés se distinguen dos: el speculaas, la versión más tradicional con mezcla de especias, que hoy es más popular en los Países Bajos, y el speculoos belga, más acaramelado. Este último se ha vuelto famoso en todo el mundo en el siglo veintiuno con la marca Biscoff, de Lotus, un nombre que junta las palabras en inglés biscuit y coffee.'
SPEC2 = 'El speculaas surgió en el siglo dieciocho como sucesor de unos pasteles que se comían en las fiestas de San Nicolás, Sinterklaas, en el Ámsterdam del siglo diecisiete. Las versiones más tradicionales son galletas planas y crujientes, hechas en moldes con figuras. Y antiguamente se regalaban muñecos de speculaas como declaración de amor durante esas fiestas.'
AMA1 = 'Los amaretti di Saronno son galletas agridulces tradicionales de la ciudad italiana de Saronno. Son los únicos amaretti hechos con semilla de chabacano; los demás suelen llevar almendra. Y tienen leyenda: a principios del siglo dieciocho, un obispo de Milán visitó por sorpresa la ciudad, y una joven pareja lo recibió con galletas improvisadas de azúcar, claras de huevo y semillas de chabacano. Al obispo le gustaron tanto que bendijo a la pareja con un matrimonio feliz, y la receta se guardó en secreto por generaciones.'
CHIP1 = 'La galleta con chispas de chocolate se le atribuye por lo general a Ruth Wakefield, que con su esposo Kenneth tenía el Toll House Inn, un hotel y restaurante en Whitman, Massachusetts. Según los relatos, partía una barra de chocolate semiamargo de Nestlé con un picahielo y la mezclaba con una masa de azúcar morena. La receta se publicó en su libro de 1938, y para febrero de 1939 los periódicos de Boston ya las llamaban galletas con chispas de chocolate.'
XMAS1 = 'Las galletas de Navidad modernas vienen de las recetas de la Europa medieval, cuando llegaron a occidente ingredientes como la canela, el jengibre, la pimienta negra, las almendras y las frutas secas. Para el siglo dieciséis ya eran populares en toda Europa: el Lebkuchen en Alemania, las pepparkakor en Suecia y las krumkake en Noruega. Y los primeros ejemplos en Estados Unidos los llevaron los holandeses a principios del siglo diecisiete.'
XMAS2 = 'En Estados Unidos, las galletas navideñas con formas se pusieron de moda a finales del siglo diecinueve, cuando llegaron cortadores baratos importados de Alemania, muchos con figuras para colgar del árbol. Hoy suelen ser galletas de azúcar decoradas con glaseado. Y desde los años treinta, los niños de Estados Unidos y Canadá le dejan a Santa Claus galletas y un vaso de leche en Nochebuena, aunque muchos adultos terminan comiéndoselas.'
R = json.load(open('ranges.json'))
L = 'TODOS LOS TIPOS DE GALLETAS'
S = [
 dict(label=L, cap='',
      txt='Hay galletas para el café de la mañana, galletas para mojar en leche y galletas que solo aparecen en Navidad. Algunas nacieron en monasterios medievales, otras en cocinas de reinas, otras en fábricas gigantes, y una de las más famosas del mundo empezó como imitación de otra. Hoy vamos a recorrer todos los tipos de galletas, explicados, de dónde vienen y qué las hace únicas.'),
 dict(label=L, cap='GALLETA O BISCUIT',
      txt='Primero, una aclaración. En inglés británico se dice biscuit y en Estados Unidos cookie. La palabra biscuit viene del francés antiguo, y comparte origen con la palabra italiana biscotti, que viene del latín medieval y significa cocido dos veces. Así se hacían los panes secos que se podían guardar por mucho tiempo y servían en los viajes y en las guerras, y que fueron alimento básico de las legiones romanas.'),
 dict(label=L, cap='FÁBRICA DE GALLETAS, 1906',
      txt='Lo que estás viendo es una fábrica de galletas británica filmada en 1906: masas aplanadas con máquinas, galletas cortadas en serie y filas de trabajadores empacándolas a mano. Para entonces las galletas ya eran un producto industrial, y muchas de las que vamos a ver hoy nacieron justamente en fábricas como esta.'),
 # SHORTBREAD
 dict(label='SHORTBREAD', cap='ESCOCIA',
      txt='Empecemos por Escocia, con el shortbread. Su receta tradicional es casi un secreto a la vista: una parte de azúcar, dos partes de mantequilla y tres o cuatro partes de harina. Nada más. El resultado es una galleta que se deshace en la boca, y en Escocia está muy asociada con la Navidad y con Hogmanay, la celebración del Año Nuevo.'),
 dict(label='SHORTBREAD', cap='MARÍA ESTUARDO',
      txt='La tradición popular le atribuye el perfeccionamiento del shortbread a María Estuardo, reina de Escocia en el siglo dieciséis, aunque las pruebas de esa conexión son escasas. Las porciones en forma de triángulo se conocen como colas de enagua, petticoat tails, y esa presentación quedó especialmente asociada a la reina.'),
 # DIGESTIVE
 dict(label='DIGESTIVE', cap='1839',
      txt='También de Escocia viene la digestive. Fue desarrollada en 1839 por dos médicos para ayudar a la digestión. Se llamaba así porque en esa época se creía que tenía propiedades antiácidas, gracias al bicarbonato de sodio de la receta. Spoiler: no es un remedio, pero sí es deliciosa.'),
 dict(label='DIGESTIVE', cap='MCVITIE\'S, 1892',
      txt='La compañía McVitie\'s la empezó a fabricar en 1892 con una receta secreta de Sir Alexander Grant, y hoy su digestive es la galleta más vendida del Reino Unido. En 1925 le pusieron una capa de chocolate, y esa versión suele quedar como el bocadillo favorito del Reino Unido. En una encuesta de 2009, la digestive de chocolate quedó en primer lugar como la galleta favorita de los británicos para mojar en el té, y la sencilla en cuarto.'),
 # MARIA
 dict(label='GALLETA MARÍA', cap='LONDRES, 1874',
      txt=MARIA1),
 dict(label='GALLETA MARÍA', cap='ESPAÑA Y AMÉRICA LATINA',
      txt=MARIA2),
 dict(label='GALLETA MARÍA', cap='PEEK FREANS, 1857',
      txt='¿Y quiénes eran Peek Freans? En 1857, el comerciante de té James Peek quería un negocio para dos de sus hijos, que no querían entrar al negocio familiar, y les propuso hacer galletas. Para dirigirlo llamó a George Hender Frean, un molinero que hacía galletas para barcos y que se había casado con su sobrina. Así nació Peek, Frean y Compañía, en Londres, que en 1870 llegó a surtir galletas al ejército francés durante la guerra franco-prusiana.'),
 # GRAHAM
 dict(label='GALLETA GRAHAM', cap='SYLVESTER GRAHAM',
      txt='Cruzamos a Estados Unidos con la galleta Graham. Se inspiró en las prédicas de Sylvester Graham, un reformador del siglo diecinueve que formaba parte del movimiento por la templanza. Sus seguidores, los grahamitas, formaron uno de los primeros movimientos vegetarianos del país, y para ellos se crearon la harina, el pan y las galletas Graham.'),
 dict(label='GALLETA GRAHAM', cap='DESDE 1898',
      txt='Lo curioso es que Graham ni inventó ni ganó dinero con esos productos. La galleta se desarrolló comercialmente desde alrededor de 1880 y se empezó a producir en masa en 1898 por la National Biscuit Company. Hoy suele llevar miel o canela, y es la base de las cortezas para pays de queso y pasteles.'),
 # GINGERBREAD
 dict(label='JENGIBRE', cap='EL HOMBRE DE JENGIBRE',
      txt='Ahora, las galletas de jengibre. Se dice que el pan de jengibre llegó a Europa en el año 992 gracias a un monje armenio, Gregorio de Nicópolis, y que pudo llegar a Europa occidental desde el Mediterráneo oriental en el siglo once. Y los famosos hombrecitos de jengibre se atribuyen a la corte de la reina Isabel Primera de Inglaterra, que los regalaba a los dignatarios extranjeros.'),
 dict(label='JENGIBRE', cap='CORAZONES, ESTRELLAS Y CASITAS',
      txt='Además de hombrecitos, se cortan en forma de corazones, estrellas y animales, y las casitas de jengibre son muy populares en Navidad. Y en los años cincuenta ya se vendían en Estados Unidos mezclas listas para hornear pan de jengibre en casa, como la que anuncia este comercial de 1956.'),
 # LEBKUCHEN
 dict(label='LEBKUCHEN', cap='NÚREMBERG, 1395',
      txt='En Alemania, el primo del jengibre es el Lebkuchen. Fue inventado por monjes en Franconia en el siglo trece, y hay registros de panaderos de Lebkuchen en Ulm desde 1296 y en Núremberg desde 1395. Hoy Núremberg es su exportador más famoso, y en esa ciudad solo los miembros del gremio de panaderos podían hornearlas.'),
 dict(label='LEBKUCHEN', cap='4.000 NIÑOS Y UN EMPERADOR',
      txt='La historia local cuenta que en 1487 el emperador Federico Tercero invitó a los niños de Núremberg a un evento especial y les regaló Lebkuchen con su retrato impreso a casi cuatro mil niños. Y desde 1808, una variedad hecha sin harina se llama Elisenlebkuchen, aunque nadie sabe si Elisa era la hija de un panadero o la esposa de un margrave.'),
 # SPECULOOS
 dict(label='SPECULOOS', cap='BÉLGICA Y PAÍSES BAJOS',
      txt=SPEC1),
 dict(label='SPECULOOS', cap='GALLETA DE MOLDE',
      txt=SPEC2),
 # MACARON
 dict(label='MACARON', cap='LAS HERMANAS DEL MACARON',
      txt='Francia nos regaló el macaron, un dulce a base de merengue hecho con clara de huevo, azúcar glas, azúcar y harina de almendra. Su historia viene de pasteles de almendra mucho más antiguos. En la década de 1790, durante la Revolución Francesa, dos monjas carmelitas refugiadas en Nancy los hornearon y vendieron para pagar su alojamiento, y se ganaron el apodo de las hermanas del macaron.'),
 dict(label='MACARON', cap='EL MACARON DE PARÍS',
      txt='El macaron que conocemos hoy, dos discos de merengue de almendra rellenos de crema de mantequilla, mermelada o ganache, fue creado en París por Claude Gerbet, y originalmente se llamaba el Gerbet o macaron de París. Ojo: no hay que confundirlo con el macaroon de coco, que es otra galleta distinta. Y el nombre viene del italiano, igual que la palabra macarrones.'),
 # AMARETTI
 dict(label='AMARETTI', cap='ITALIA',
      txt=AMA1),
 # BISCOTTI
 dict(label='BISCOTTI', cap='COCIDOS DOS VECES',
      txt='Los biscotti, que en la Toscana se conocen como cantucci, se hornean dos veces. Por eso son alargados, secos y crujientes. En Italia se acostumbra mojarlos en vino santo, un vino dulce de postre. Y ojo, porque en italiano la palabra biscotti sirve para cualquier tipo de galleta, no solo para estas.'),
 # PIZZELLE
 dict(label='PIZZELLE', cap='ORTONA, ABRUZOS',
      txt='Las pizzelle son consideradas una de las galletas más antiguas del mundo, y se cree que vienen del crustulum de la antigua Roma. Nacieron en Ortona, en la región de los Abruzos, y de ahí pasaron a Molise y al Lacio. Se hacen en una plancha especial, parecida a una wafflera pequeña, y según la región también se llaman ferratelle, nevole o cancelle. En los Abruzos están reconocidas oficialmente como producto agroalimentario tradicional.'),
 # ALFAJOR
 dict(label='ALFAJOR', cap='DE AL-ÁNDALUS',
      txt='Ahora vamos con una favorita de nuestro mundo hispano: el alfajor. Mucha gente cree que nació en América, pero en realidad llegó a la península ibérica durante el dominio de al-Ándalus. Según el filólogo Manuel Alvar, la palabra alfajor es una variante andaluza de alajú, que viene del árabe y significa lujoso.'),
 dict(label='ALFAJOR', cap='CON DULCE DE LECHE',
      txt='Hoy se encuentra en Argentina, Uruguay, Perú, Chile, Venezuela, Colombia y muchos países más. El alfajor tradicional de Argentina, Perú, Uruguay y Venezuela son dos galletas redondas unidas con dulce de leche, que en Perú se llama manjar blanco y en Venezuela arequipe. Y las versiones industriales vienen bañadas en chocolate negro o blanco, o cubiertas de azúcar glas.'),
 # POLVORON
 dict(label='POLVORONES Y MANTECADOS', cap='ANDALUCÍA',
      txt='Y no podían faltar los polvorones, reyes de la Navidad en España. Se producen sobre todo en Andalucía, donde hay unas setenta fábricas agrupadas en un sindicato que produce polvorones y mantecados. Son un dulce navideño en toda España, en América Latina y en Filipinas.'),
 dict(label='POLVORONES Y MANTECADOS', cap='MANTECA Y POLVO',
      txt='¿Y cuál es la diferencia? Mantecado es el nombre de una familia de galletas españolas, que incluye al polvorón. Se llaman mantecados porque se hacen con manteca, normalmente de cerdo ibérico. Y el polvorón se llama así porque se desmorona fácilmente, casi en polvo, en la mano o en la boca.'),
 # HYDROX / OREO
 dict(label='HYDROX Y OREO', cap='HYDROX, 1908',
      txt='Llegamos a la que su propio fabricante llamó la galleta más vendida del mundo: la Oreo. Pero antes hay que hablar de Hydrox. La Hydrox, una galleta de chocolate rellena de crema, apareció en Estados Unidos en 1908, y fue fabricada durante más de noventa años por Sunshine Biscuits. Su relleno era menos dulce y su galleta más crujiente, y no se deshacía tanto al mojarla en leche.'),
 dict(label='HYDROX Y OREO', cap='OREO, 1912',
      txt='Cuatro años después, en 1912, la National Biscuit Company, hoy Nabisco, lanzó la Oreo como una imitación de la Hydrox. La primera Oreo se vendió el seis de marzo de 1912 a un tendero de Hoboken, Nueva Jersey. Con el tiempo superó por mucho a la Hydrox, tanto que hoy mucha gente cree que la Hydrox es la copia.'),
 dict(label='HYDROX Y OREO', cap='EL REGRESO DE HYDROX',
      txt='La Hydrox fue casi descontinuada en 1999, tres años después de que Keebler comprara Sunshine. Pero en septiembre de 2015 la marca Leaf Brands la volvió a lanzar al mercado. Mientras tanto, la Oreo pertenece desde 2012 a Mondelez International, y se calcula que en su primer siglo se vendieron más de cuatrocientos cincuenta mil millones. Para 2017 ya se producían más de cuarenta mil millones al año en dieciocho países.'),
 # CHOCOLATE CHIP
 dict(label='CHISPAS DE CHOCOLATE', cap='TOLL HOUSE',
      txt=CHIP1),
 # SNICKERDOODLE
 dict(label='SNICKERDOODLE', cap='AZÚCAR Y CANELA',
      txt='La snickerdoodle es una galleta de harina, grasa, azúcar y sal, que se pasa por azúcar con canela antes de hornearla. Se parece a la galleta de azúcar, pero esa se cubre con azúcar blanca, y la snickerdoodle lleva además cremor tártaro, que le da su textura y su sabor característico. Y su nombre, según el libro Joy of Cooking, probablemente viene del alemán Schneckennudel.'),
 # SUGAR / CHRISTMAS
 dict(label='GALLETAS DE NAVIDAD', cap='',
      txt=XMAS1),
 dict(label='GALLETAS DE NAVIDAD', cap='DECORADAS A MANO',
      txt=XMAS2),
 # FORTUNE
 dict(label='GALLETA DE LA FORTUNA', cap='NO ES CHINA',
      txt='Y terminamos con una sorpresa: la galleta de la fortuna. Se sirve como postre en los restaurantes chinos de Estados Unidos, Canadá y Australia, pero no es de origen chino. Lo más probable es que venga de galletas hechas por inmigrantes japoneses en Estados Unidos a finales del siglo diecinueve o principios del veinte.'),
 dict(label='GALLETA DE LA FORTUNA', cap='KIOTO',
      txt='Desde el siglo diecinueve, en Kioto, Japón, se hacía una galleta muy parecida, llamada tsujiura senbei. Es un poco más grande, de masa más oscura, lleva ajonjolí y miso, y se comía con té. Hasta alrededor de la Segunda Guerra Mundial, en Estados Unidos se les llamaba pastelitos de té de la fortuna, un recuerdo de ese origen japonés.'),
 dict(label='GALLETA DE LA FORTUNA', cap='SAN FRANCISCO',
      txt='Varios grupos de inmigrantes en California se disputan haberlas popularizado. Se dice que Makoto Hagiwara, del Jardín de Té Japonés del parque Golden Gate en San Francisco, fue de los primeros en servirlas en Estados Unidos. Y hoy el mensajito de adentro a veces trae una frase en chino con su traducción o una lista de números de la suerte.'),
 # FACTORY / AD ERA
 dict(label=L, cap='LA ERA DE LOS COMERCIALES',
      txt='En los años cincuenta y sesenta, las galletas llegaron a la televisión. Los anuncios estaban llenos de dibujos animados, cocinas impecables y niños comiendo galletas con un vaso de leche. Lo que estás viendo son algunos de esos anuncios de la época.'),
 dict(label=L, cap='',
      txt='Shortbread, digestive, María, Graham, jengibre, Lebkuchen, speculoos, macarons, amaretti, biscotti, pizzelle, alfajores, polvorones, Hydrox y Oreo, chispas de chocolate, snickerdoodles, galletas de Navidad y galletas de la fortuna. Cada una cuenta un pedacito de la historia de su país, y casi todas tienen una leyenda detrás.'),
 dict(label=L, cap='',
      txt='¿Cuál es tu galleta favorita? ¿Eres más de María con café, de alfajor o de Oreo con leche? ¿Y cuál se come en tu casa en Navidad? Cuéntanos en los comentarios. Y si te gustó este recorrido, suscríbete, porque en el próximo video vamos a explicar todos los tipos de otro de tus alimentos favoritos.'),
]
assert len(S) == len(R), (len(S), len(R))
S = [dict(src=r, label=s['label'], cap=s['cap'], txt=s['txt']) for s, r in zip(S, R)]
json.dump(S, open('script.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), sum(len(s['txt'].split()) for s in S))
