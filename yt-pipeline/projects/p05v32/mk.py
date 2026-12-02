import json
T = 'LA COCINA DE LOS AÑOS 50'
S = [
 (T,'',['WW@40-130','YM@37-120'],
  'Imagina una cocina de color rosa pastel, con un refrigerador redondeado, una estufa llena de botones, una mesa con cubierta de plástico brillante y una cafetera que burbujea sobre la barra. Así soñaban las familias de Estados Unidos con su cocina en los años cincuenta. Hoy vamos a recordar doce cosas de aquellas cocinas que ya desaparecieron o que cambiaron para siempre.'),
 (T,'PELÍCULAS DE LA ÉPOCA',['YM@120-212','WW@130-240'],
  'Casi todo lo que vas a ver son películas reales de la época: cortos patrocinados por compañías eléctricas, películas sobre cómo remodelar la cocina, y comerciales de televisión de entonces. Eran películas hechas para vender un sueño, el de la casa moderna llena de aparatos eléctricos, y hoy son una ventana a cómo vivían y cómo querían vivir millones de familias.'),
 # 1 Frigidaire
 ('#1 EL FRIGIDAIRE','UN NOMBRE QUE SE VOLVIÓ PALABRA',['FR@30-80','HT@555-600'],
  'Número uno: el Frigidaire. La compañía nació en Fort Wayne, Indiana, como Guardian Frigerator Company, y desarrolló el primer refrigerador autónomo, inventado por Nathaniel Wales y Alfred Mellowes en 1916. En 1918, William Durant, uno de los fundadores de General Motors, invirtió personalmente en la empresa, y en 1919 adoptó el nombre de Frigidaire.'),
 ('#1 EL FRIGIDAIRE','PRODUCTO DE GENERAL MOTORS',['FR@80-129','F8@1-30'],
  'La marca fue tan conocida que muchos estadounidenses le decían Frigidaire a cualquier refrigerador, sin importar la marca, y es posible que haya influido en la palabra fridge, como hoy se le dice al refrigerador en inglés. Entre 1919 y 1979 la compañía perteneció a General Motors, y su logotipo decía con orgullo: producto de General Motors.'),
 # 2 colores
 ('#2 LOS ELECTRODOMÉSTICOS DE COLORES','',['WW@240-330','YM@487-560'],
  'Número dos: los electrodomésticos de colores. Entre los logros que Frigidaire se atribuye está el de los colores coordinados para los aparatos del hogar. Y en películas como esta se ve la idea: refrigerador, estufa y gabinetes combinados en el mismo tono, como si la cocina fuera un escaparate.'),
 ('#2 LOS ELECTRODOMÉSTICOS DE COLORES','UNA PALABRA A LAS ESPOSAS, 1955',['WW@487-600','WW@700-735'],
  'Esta película de 1955 se llama A Word to the Wives, una palabra a las esposas, y es justamente sobre eso: convencer a una familia de remodelar su vieja cocina. Al final, la película presume que la cocina y el cuarto de lavado que aparecen en ella fueron presentados en la revista Woman’s Home Companion, una revista para amas de casa.'),
 # 3 lechero
 ('#3 EL LECHERO','',['FR@50-75','YM@560-640'],
  'Número tres: el lechero. Durante buena parte del siglo veinte, en muchos países la leche llegaba a la puerta de la casa. Como no había buena refrigeración, la leche se echaba a perder rápido y se repartía todos los días. Antes de las botellas, el lechero llevaba grandes tambos y llenaba las jarras de los clientes con una medida.'),
 ('#3 EL LECHERO','ADIÓS A LAS BOTELLAS EN LA PUERTA',['HT@345-375','FR@100-128'],
  'Pero los supermercados modernos y los refrigeradores en las casas hicieron posible comprar la leche y guardarla cuando uno quisiera. Con mejores empaques y un refrigerador en cada cocina, el reparto fue desapareciendo: de entregas diarias se pasó a tres por semana o menos. Para 2005, apenas alrededor del cero punto cuatro por ciento de los consumidores de Estados Unidos recibía su leche a domicilio.'),
 # 4 TV dinner
 ('#4 LA CENA DE TV','SWANSON, 1953',['SW@1-40','YM@137-212'],
  'Número cuatro: la cena de televisión. El término TV dinner se usó por primera vez para una marca de comidas empacadas que lanzó en 1953 la compañía C. A. Swanson e Hijos. La primera era una comida de Acción de Gracias: pavo, relleno de pan de maíz, chícharos congelados y camote, cada cosa en su propio compartimento de una charola de aluminio.'),
 ('#4 LA CENA DE TV','98 CENTAVOS',['SW@40-78','HT@225-260'],
  'Se calentaba en el horno unos veinticinco minutos, cabía en una mesita plegable frente al televisor y se comía directo de la charola. Costaba noventa y ocho centavos, y la primera producción fue de cinco mil cenas. El nombre se lo atribuyó Gerry Thomas, un ejecutivo de Swanson, aunque su versión ha sido cuestionada por la familia Swanson y antiguos empleados, que le dan el crédito a los hermanos Swanson.'),
 ('#4 LA CENA DE TV','LA CHAROLA DE ALUMINIO',['SW@5-35','MC@445-480'],
  'Con los años llegaron otros platos, como pollo frito, espagueti y bistec Salisbury, y competidores como Banquet y Morton. En 1960 Swanson agregó postres en una nueva charola de cuatro compartimentos. Y la famosa charola de aluminio duró hasta 1986, cuando llegaron las charolas aptas para el horno de microondas. Para entonces, la cena de televisión ya era otra cosa.'),
 # 5 Tupperware
 ('#5 LAS FIESTAS TUPPERWARE','EARL TUPPER, 1938',['TP@1-40','WW@262-312'],
  'Número cinco: las fiestas de Tupperware. La compañía la fundó Earl Tupper en 1938 en South Grafton, Massachusetts, y se hizo famosa por sus recipientes de plástico para guardar comida, tan famosos que hoy muchos le dicen Tupperware a cualquier recipiente de plástico. Pero el verdadero secreto de su éxito no estaba en las tapas, sino en una mujer.'),
 ('#5 LAS FIESTAS TUPPERWARE','BROWNIE WISE',['TP@40-76','YM@87-137'],
  'Se llamaba Brownie Wise. Vendía productos en reuniones caseras, y empezó a vender Tupperware en fiestas, donde demostraba los productos e incluso lanzaba los recipientes para mostrar lo resistentes que eran. En 1949 ella y su equipo vendieron más de ciento cincuenta mil dólares, más que cualquier tienda. Y en 1951 Tupper la nombró vicepresidenta de Tupperware Home Parties.'),
 ('#5 LAS FIESTAS TUPPERWARE','SOLO EN FIESTAS',['TP@10-70','HT@675-720'],
  'Por sugerencia suya, Tupperware se retiró de las tiendas y se vendió exclusivamente en fiestas. En 1952 las ventas superaron los dos millones de dólares, y en 1954 fue la primera mujer en aparecer en la portada de la revista BusinessWeek. Organizaba convenciones anuales con premios para las mejores vendedoras, como una excavación donde se podían desenterrar joyas y televisores.'),
 ('#5 LAS FIESTAS TUPPERWARE','EL FINAL',['TP@20-60','YM@762-812'],
  'Pero su fama la distanció de Tupper. En enero de 1958 la sacó de la compañía; ella demandó y terminó aceptando treinta mil dólares. Tupper borró su nombre de la historia de la empresa e incluso enterró las copias restantes de su autobiografía en un hoyo cerca de la sede. Ese mismo año vendió la compañía a Rexall por dieciséis millones de dólares.'),
 # 6 Jell-O
 ('#6 LAS ENSALADAS DE GELATINA','',['JO@1-30','BC@2-38'],
  'Número seis: las ensaladas de gelatina. Jell-O nació en 1897 en Le Roy, Nueva York, cuando Pearle Wait y su esposa May le agregaron sabores de fresa, frambuesa, naranja y limón a la gelatina en polvo con azúcar. Para 1930 ya estaban de moda las ensaladas cuajadas, y la compañía lanzó la gelatina de lima para acompañarlas.'),
 ('#6 LAS ENSALADAS DE GELATINA','SABOR APIO',['JO@30-57','MC@450-475'],
  'Las recetas populares llevaban col, apio, pimiento verde y hasta pasta cocida. Y en los años cincuenta las ensaladas de gelatina eran tan populares que Jell-O lanzó sabores salados y de verduras: apio, italiano, verduras mixtas y tomate sazonado. Todos esos sabores ya se descontinuaron. En los sesenta, la marca tenía hasta comerciales con Alvin y las Ardillas.'),
 # 7 Percolator
 ('#7 LA CAFETERA PERCOLADORA','',['WW@62-110','YM@137-187'],
  'Número siete: la cafetera percoladora. Funciona haciendo circular una y otra vez el agua hirviendo, o casi hirviendo, a través del café molido, gracias a la gravedad, hasta lograr la fuerza deseada. El café va en una canastilla de metal perforada, en lo alto de un tubo que sube desde el fondo de la olla, la parte más cercana al fuego.'),
 ('#7 LA CAFETERA PERCOLADORA','',['HT@700-735','WW@137-187'],
  'Las percoladoras fueron enormemente populares, pero a principios de los años setenta las desplazaron las cafeteras automáticas de goteo. Sus críticos dicen que el método expone el café a temperaturas demasiado altas y vuelve a pasar el café ya hecho por los granos, por lo que es fácil que salga amargo. Sus fans dicen que todo depende de controlarla bien.'),
 # 8 Betty Crocker
 ('#8 BETTY CROCKER','UNA MUJER QUE NUNCA EXISTIÓ',['BC@1-20','WW@540-600'],
  'Número ocho: Betty Crocker, la consejera de cocina más famosa del país, que en realidad nunca existió. El personaje lo creó en 1921 la compañía Washburn-Crosby, después de una promoción en la que recibió miles de rompecabezas y cientos de cartas con preguntas de cocina. Para contestarlas, inventaron a una mujer que firmara las respuestas.'),
 ('#8 BETTY CROCKER','LA CUCHARA ROJA, 1954',['BC@24-60','BC@63-90'],
  'El nombre Betty se eligió porque sonaba alegre y muy estadounidense, y el apellido Crocker fue en honor a William Crocker, un directivo de la compañía. En 1936 se encargó el primer retrato del personaje, que se ha actualizado siete veces. Y en 1954 General Mills introdujo la cuchara roja con su firma, en la harina, en Bisquick y en las cajas de harina para pastel.'),
 # 9 Formica
 ('#9 LA FÓRMICA','',['WW@262-340','YM@537-590'],
  'Número nueve: la Fórmica. El material lo inventaron en 1912 Daniel O’Conor y Herbert Faber en la compañía Westinghouse, como sustituto de la mica en aislantes eléctricos; por eso se llama Fórmica, por mica. En 1927 la compañía patentó una lámina que permitía imprimirle vetas de madera o de mármol, y así nació su fama como material decorativo.'),
 ('#9 LA FÓRMICA','LIMPIAR DE UNA PASADA',['WW@337-410','YM@587-640'],
  'En 1938 se desarrolló la resina de melamina, que resistía mejor el calor, el desgaste y la humedad y permitía más colores. El resultado es el producto por el que hoy se conoce a la marca: una lámina decorativa de papel y resina de melamina que resiste el calor y se limpia con un trapo, y que se usa, por ejemplo, en las barras de cocina.'),
 # 10 Pyrex
 ('#10 EL PYREX','',['F8@1-25','MC@450-480'],
  'Número diez: el refractario Pyrex. En 1908 los científicos de Corning desarrollaron un vidrio que resistía cambios bruscos de temperatura, pensado para linternas de ferrocarril. Y un día, el científico Jesse Littleton le dio a su esposa Bessie un frasco de batería recortado para usarlo como cazuela, después de que su plato de cerámica se rompiera en el horno.'),
 ('#10 EL PYREX','DESDE 1915',['YM@487-540','WW@612-662'],
  'Funcionó tan bien que Corning le quitó el plomo al vidrio y creó su primer producto de cocina, un molde para pay. Pyrex se presentó al público en 1915, y en los años treinta la marca se amplió a otros productos de cocina. En 1998 Corning separó su división de artículos de cocina, y desde entonces los refractarios Pyrex los fabrican otras compañías.'),
 # 11 Dishwasher
 ('#11 EL LAVAPLATOS','JOSEPHINE COCHRANE',['FD@20-70','YM@637-690'],
  'Número once: el lavaplatos. El modelo manual más exitoso lo inventó en 1886 Josephine Cochrane, con el mecánico George Butters, en su cobertizo de Shelbyville, Illinois. Cochrane era una mujer adinerada, y lo que quería era proteger su vajilla fina, que se dañaba cuando los sirvientes la lavaban. Su invento se presentó en la Feria Mundial de Chicago de 1893.'),
 ('#11 EL LAVAPLATOS','UN LUJO DE LA POSGUERRA',['FD@70-140','HT@640-675'],
  'Pero los lavaplatos solo se vendieron con éxito como aparatos domésticos en el auge de la posguerra de los años cincuenta, y aun así solo para los ricos. Al principio eran aparatos sueltos o portátiles, y con las barras de altura estándar empezaron a integrarse debajo de la cubierta. Para los años setenta ya eran comunes en América del Norte y Europa occidental.'),
 # 12 Kitchen Debate
 ('#12 EL DEBATE DE LA COCINA','MOSCÚ, 1959',['KD@20-120','MD@100-200'],
  'Y el número doce: la cocina se volvió un arma de la Guerra Fría. El 24 de julio de 1959, en la Exposición Nacional Estadounidense en Moscú, el vicepresidente Richard Nixon y el líder soviético Nikita Jrushchov tuvieron una serie de discusiones improvisadas que pasaron a la historia como el Debate de la Cocina.'),
 ('#12 EL DEBATE DE LA COCINA','UNA CASA PARTIDA A LA MITAD',['MD@200-330','KD@120-230'],
  'Los estadounidenses construyeron una casa entera que, según decían, cualquier trabajador de Estados Unidos podía pagar, llena de aparatos para ahorrar trabajo. Más de cuatrocientas cincuenta compañías mandaron productos. Y la discusión principal ocurrió en la cocina de una casa modelo partida a la mitad para que el público pudiera verla, con lavaplatos, refrigerador y estufa.'),
 ('#12 EL DEBATE DE LA COCINA','¿UNA MÁQUINA QUE NOS META LA COMIDA?',['MD@330-470','KD@230-330'],
  'Jrushchov se burló de los aparatos. Criticó un exprimidor de limones para el té, diciendo que era más fácil exprimirlo a mano, y preguntó con sarcasmo si no tenían una máquina que les metiera la comida en la boca y se la empujara. Nixon admitió que algunos productos todavía eran prototipos que no habían llegado al mercado.'),
 ('#12 EL DEBATE DE LA COCINA','LA VIDA MÁS FÁCIL',['MD@470-620','KD@330-430'],
  'Señalando el lavaplatos, Nixon dijo que esos aparatos harían la vida más fácil para las mujeres. Jrushchov respondió que esa actitud capitalista hacia las mujeres no existía bajo el comunismo. Y Nixon contestó que esa actitud era universal, que lo que querían era hacerles la vida más fácil a las amas de casa.'),
 ('#12 EL DEBATE DE LA COCINA','EN VIDEO A COLOR',['MD@620-840','KD@430-500'],
  'El debate se grabó en videocinta a color, y las tres grandes cadenas de Estados Unidos lo transmitieron el 25 de julio. En Moscú se transmitió el 27, tarde en la noche y con las palabras de Nixon traducidas solo en parte. En los cuarenta y dos días de la feria, más de dos punto siete millones de visitantes con boleto pasaron por la exposición.'),
 # epilogue microwave
 (T,'EL FIN DE UNA ERA',['HT@555-640','F8@26-59'],
  'Y la cocina de los cincuenta tuvo un sucesor que nadie imaginaba. El primer horno de microondas comercial, el Radarange de Raytheon, se vendió desde 1947, pero era enorme. Una versión para el hogar salió en 1956, todavía demasiado grande y cara. En 1967 Amana presentó el microondas de cubierta, y a finales de los setenta los precios bajaron lo suficiente para entrar a las casas.'),
 (T,'',['YM@37-87','WW@162-212'],
  'Refrigeradores Frigidaire, electrodomésticos de colores, el lechero, la cena de televisión, las fiestas de Tupperware, las ensaladas de gelatina, la percoladora, Betty Crocker, la Fórmica, el Pyrex, el lavaplatos de lujo y una cocina en medio de la Guerra Fría. Algunas cosas desaparecieron, otras se volvieron tan comunes que ya ni las notamos.'),
 (T,'',['WW@737-787','YM@812-862'],
  'Detrás de cada aparato había una promesa: menos trabajo, más tiempo libre y una vida más moderna. Algunas se cumplieron y otras se quedaron en los comerciales. Pero aquellas cocinas de colores, con su cafetera burbujeando y su refrigerador redondeado, siguen siendo para muchos el símbolo de una época.'),
 (T,'',['WW@12-37','YM@137-162'],
  '¿Cuál de estas cosas había en la cocina de tus padres o de tus abuelos? ¿Llegaste a ver una fiesta de Tupperware o una ensalada de gelatina con apio? Cuéntanos en los comentarios. Y si te gustó este viaje a los días dorados de América, suscríbete para no perderte el próximo.'),
]
out = [dict(src=s, label=l, cap=c, txt=t) for (l, c, s, t) in S]
json.dump(out, open('script.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), sum(len(s['txt'].split()) for s in out))
