import json
T = 'UN DÓLAR EN 1972'
S = [
 dict(src=['SM@120-330', 'SI@20-260'], label=T, cap='',
      txt='Imagina que es 1972 y tienes un solo billete de un dólar en el bolsillo. Entras al supermercado del barrio, empujas un carrito de metal y miras las etiquetas de precio en cada producto. ¿Hasta dónde te alcanzaba ese dólar? Mucha gente responde de memoria, y la memoria suele exagerar. Hoy vamos a responder con los números reales.'),
 dict(src=['SI@260-500', 'SM@340-420'], label=T, cap='PRECIOS OFICIALES',
      txt='Todos los precios de comida de este video vienen de la misma fuente: los promedios nacionales que publicaba la Oficina de Estadísticas Laborales de Estados Unidos, recopilados en el Anuario Estadístico de Estados Unidos de 1974. Los de la gasolina vienen de la Administración de Información Energética, y los de la estampilla, del propio Servicio Postal. Nada de recuerdos borrosos.'),
 dict(src=['SM@430-470', 'SI@500-700'], label=T, cap='$1.60 LA HORA',
      txt='Pero antes, un dato para poner todo en perspectiva. En 1972, el salario mínimo federal era de un dólar con sesenta centavos por hora, la cifra que había alcanzado en febrero de 1968. Eso quiere decir que un trabajador con el salario mínimo necesitaba unos treinta y siete minutos y medio de trabajo para ganarse ese billete de un dólar. Vamos a ver qué compraba.'),
 # 1 pan
 dict(src=['WB@8-60', 'SI@130-200'], label='#1 EL PAN', cap='24.7 CENTAVOS LA LIBRA',
      txt='Empezamos con lo más básico: el pan blanco. En 1972, el precio promedio era de veinticuatro centavos y siete décimas por libra. Con un dólar te llevabas cuatro libras de pan y todavía te sobraba poco más de un centavo. Para un trabajador con el salario mínimo, una libra de pan costaba unos nueve minutos de trabajo.'),
 dict(src=['WB@160-215', 'WB@64-125'], label='#1 EL PAN', cap='EL PAN DE CADA DÍA',
      txt='Eran los años de las grandes marcas de pan de molde, el pan suave y rebanado que llenaba las loncheras de los niños y las tostadoras de cada mañana. En la televisión, las panaderías competían con comerciales como estos, prometiendo el pan más fresco y más esponjoso. Y aun así, comprar pan casi nunca era una decisión difícil para el presupuesto familiar.'),
 # 2 leche
 dict(src=['SI@280-460', 'SS@40-120'], label='#2 LA LECHE', cap='59.8 CENTAVOS EL MEDIO GALÓN',
      txt='Ahora la leche, y aquí viene la primera sorpresa. Mucha gente recuerda que el galón de leche costaba unos sesenta centavos en 1972, pero los datos oficiales dicen otra cosa. Esos casi sesenta centavos, exactamente cincuenta y nueve con ocho, eran el precio de medio galón en la tienda. El galón completo rondaba entonces un dólar con veinte.'),
 dict(src=['SW@120-180', 'SS@230-330'], label='#2 LA LECHE', cap='EL LECHERO',
      txt='Y otro detalle que dice mucho de la época: en 1972 el gobierno todavía medía el precio de la leche entregada a domicilio. El medio galón que dejaba el lechero en la puerta de la casa costaba sesenta y nueve centavos, casi diez centavos más que en la tienda. Con tu dólar comprabas un medio galón y te sobraban unos treinta o cuarenta centavos.'),
 # 3 huevos
 dict(src=['SM@470-545', 'SI@20-120'], label='#3 LOS HUEVOS', cap='52.4 CENTAVOS LA DOCENA',
      txt='Seguimos con los huevos. Una docena de huevos grandes de grado A costaba en promedio cincuenta y dos centavos y cuatro décimas. Con un dólar comprabas una docena y te sobraban casi cuarenta y ocho centavos, pero no te alcanzaba para la segunda: te faltaban menos de cinco centavos. Para el salario mínimo, una docena equivalía a unos veinte minutos de trabajo.'),
 dict(src=['SI@600-760', 'SS@120-230'], label='#3 LOS HUEVOS', cap='EL GRAN SALTO DE 1973',
      txt='Disfruta ese precio, porque no duró. Al año siguiente, en 1973, la misma docena de huevos subió a setenta y ocho centavos en promedio, casi un cincuenta por ciento más en solo un año. Como vamos a ver, 1972 fue el último año en que muchos precios de la comida se mantuvieron tranquilos antes de la gran inflación de los setenta.'),
 dict(src=['SM@340-430', 'SI@760-860'], label='MINUTOS DE TRABAJO', cap='LA CUENTA REAL',
      txt='Hagamos una pausa para traducir estos precios a tiempo de trabajo, que es la comparación más justa. Con el salario mínimo de 1972, una libra de pan costaba unos nueve minutos. Una docena de huevos, unos veinte minutos. Medio galón de leche, unos veintidós. Una libra de carne molida, unos veintiocho. Y una lata de café de una libra, casi treinta y cinco minutos de trabajo.'),
 # 4 cafe
 dict(src=['SW@1560-1625', 'SI@200-300'], label='#4 EL CAFÉ', cap='92.7 CENTAVOS LA LIBRA',
      txt='Ahora, el café. Una lata de café molido de una libra, de las que se sellaban al vacío, costaba en promedio noventa y dos centavos y siete décimas. Con tu dólar te llevabas la lata entera y te sobraban siete centavos. Y si preferías el café instantáneo, el frasco de seis onzas costaba un dólar con nueve centavos: ese ya no te alcanzaba.'),
 dict(src=['SW@1565-1630', 'SS@40-180'], label='#4 EL CAFÉ', cap='LA GUERRA DEL CAFÉ',
      txt='En la televisión, las marcas de café peleaban por la mesa del desayuno con comerciales como estos, llenos de cocinas soleadas, cafeteras humeantes y vecinas dando consejos. El café era un gasto diario en millones de hogares, y por menos de un dólar tenías café para varias semanas.'),
 # 5 carne
 dict(src=['HM@20-200', 'MB@200-330'], label='#5 LA CARNE', cap='74.4 CENTAVOS LA LIBRA',
      txt='Pasamos al mostrador de la carnicería. La carne molida de res costaba setenta y cuatro centavos y cuatro décimas por libra, así que con un dólar te llevabas una libra de carne para hamburguesas y te sobraban veinticinco centavos. Pero si querías un buen bistec, el dólar ya no alcanzaba: el bistec de res promediaba un dólar con cuarenta y ocho centavos por libra.'),
 dict(src=['HM@240-560', 'HM@600-940'], label='#5 LA CARNE', cap='CÓMO COMPRAR CARNE',
      txt='Estas imágenes vienen de una película del Departamento de Agricultura de Estados Unidos de alrededor de 1970, Cómo comprar carne, en la que un especialista explica cómo elegir la carne usando los grados de calidad oficiales. Y tenía sentido: la carne era de lo más caro del carrito. En 1973, la carne molida ya costaba noventa y cinco centavos y siete décimas por libra, casi treinta por ciento más.'),
 # 6 pollo
 dict(src=['MB@600-760', 'MB@40-200'], label='#6 EL POLLO', cap='41.4 CENTAVOS LA LIBRA',
      txt='Si la carne de res se ponía cara, siempre quedaba el pollo. Un pollo entero para freír costaba en promedio cuarenta y un centavos y cuatro décimas por libra. Con un dólar te llevabas casi dos libras y media de pollo. Era, por mucho, la carne más barata del mostrador. Pero también subió: en 1973, la libra de pollo ya costaba cincuenta y nueve centavos y seis décimas, casi cuarenta y cuatro por ciento más que el año anterior.'),
 # 7 tocino
 dict(src=['MB@1150-1400', 'SW@960-1060'], label='#7 TOCINO Y SALCHICHAS', cap='96.2 CENTAVOS LA LIBRA',
      txt='¿Y el desayuno de fin de semana? Una libra de tocino rebanado costaba noventa y seis centavos y dos décimas, así que tu dólar alcanzaba justo para una libra, con menos de cuatro centavos de cambio. Las salchichas tipo frankfurt, las de los hot dogs, costaban ochenta y ocho centavos y ocho décimas por libra. Un año después, el tocino ya pasaba de un dólar con treinta.'),
 # 8 mantequilla
 dict(src=['SW@1470-1550', 'SI@500-640'], label='#8 MANTEQUILLA O MARGARINA', cap='87.1 CONTRA 33.1',
      txt='En la mesa también había una batalla: mantequilla contra margarina. La mantequilla costaba ochenta y siete centavos y una décima por libra, mientras que la margarina costaba solo treinta y tres centavos y una décima. Con un dólar te llevabas tres libras de margarina, o una sola de mantequilla. La diferencia era enorme: la mantequilla costaba más del doble y medio que la margarina.'),
 # 9 despensa
 dict(src=['SI@20-200', 'SS@180-330'], label='#9 LA DESPENSA', cap='HARINA, AZÚCAR Y ARROZ',
      txt='Ahora, la despensa. Aquí es donde el dólar de 1972 realmente rendía. La harina de trigo costaba once centavos y nueve décimas por libra: con un dólar te llevabas ocho libras. El azúcar costaba trece centavos y nueve décimas: siete libras por un dólar. Y el arroz, diecinueve centavos y seis décimas: cinco libras, con dos centavos de cambio.'),
 dict(src=['SM@340-420', 'SW@30-110'], label='#9 LA DESPENSA', cap='COCINAR EN CASA',
      txt='Piénsalo así: con tres dólares podías llenar la alacena con veinte libras de harina, azúcar y arroz. Por eso la cocina casera era la norma. Un pastel, unas galletas o una olla de arroz con pollo salían por unos centavos. Al año siguiente, el arroz ya costaba veintiséis centavos la libra, un tercio más.'),
 # 10 cereal
 dict(src=['SI@100-280', 'SW@750-810'], label='#10 EL CEREAL', cap='31.2 CENTAVOS LA CAJA',
      txt='Para los niños, el pasillo más importante era el del cereal. Una caja de doce onzas de hojuelas de maíz costaba en promedio treinta y un centavos y dos décimas. Con un dólar comprabas tres cajas y te sobraban seis centavos. Y en la televisión, los comerciales de cereal no paraban, sobre todo para los niños.'),
 # 11 atun
 dict(src=['SW@30-100', 'SI@380-560'], label='#11 EL ATÚN', cap='45.5 CENTAVOS LA LATA',
      txt='Y para la comida rápida de la casa, el atún. Una lata de seis onzas y media costaba cuarenta y cinco centavos y cinco décimas. Con un dólar te llevabas dos latas, suficientes para varios sándwiches o una cazuela de atún con fideos para toda la familia.'),
 # 12 cena de TV
 dict(src=['SW@1060-1140', 'SI@440-640'], label='#12 EL CARRITO COMPLETO', cap='UN BILLETE DE 20 DÓLARES',
      txt='Ahora veamos el carrito completo. El mismo anuario de 1974 publicó en qué se iba, en promedio, cada billete de veinte dólares gastado en supermercados y tiendas de abarrotes en 1973. La carne fresca se llevaba tres dólares con ochenta y dos centavos. Las frutas y verduras, dos dólares con veinte. Los alimentos congelados, incluidos los helados, un dólar con cinco.'),
 dict(src=['SW@330-400', 'SW@510-560'], label='#12 EL CARRITO COMPLETO', cap='CERVEZA, TABACO Y DULCES',
      txt='Y aquí vienen los detalles curiosos. De esos veinte dólares, noventa y tres centavos eran para la cerveza, más que lo que se gastaba en pan y pasteles. Ochenta centavos se iban en tabaco, cincuenta en dulces, chicles y galletas, cuarenta y cinco en refrescos, y apenas veintitrés centavos en cereales para el desayuno.'),
 dict(src=['CS@36-124', 'SS@40-330'], label='#12 EL CARRITO COMPLETO', cap='MENOS COSAS QUE NO SE COMEN',
      txt='Y la misma tabla muestra cómo cambió la manera de comprar. En 1965, de cada billete de veinte dólares gastado en el supermercado, tres dólares con cincuenta y siete centavos se iban en productos que no eran comida. En 1973, ya solo un dólar con noventa y dos. Los productos de limpieza, como los de estos comerciales, se llevaban cincuenta y cinco centavos. Y los artículos de salud y belleza subieron de sesenta y dos a ochenta y cinco centavos.'),
 # 13 gasolina
 dict(src=['T1@5-52', 'T4@3-55'], label='#13 LA GASOLINA', cap='36.1 CENTAVOS EL GALÓN',
      txt='Salimos del supermercado y llegamos a la gasolinera. En 1972, el galón de gasolina regular costaba en promedio treinta y seis centavos y una décima, según la Administración de Información Energética. Con un dólar cargabas casi dos galones y tres cuartos. Para un trabajador con el salario mínimo, un galón costaba unos trece minutos y medio de trabajo.'),
 dict(src=['T2@18-56', 'T3@3-28'], label='#13 LA GASOLINA', cap='UN TANQUE: $7.20',
      txt='Haz la cuenta: a ese precio, llenar un tanque de veinte galones costaba unos siete dólares con veinte centavos. Y con un salario mínimo de un dólar con sesenta, eran unas cuatro horas y media de trabajo. Pocos imaginaban lo que estaba a punto de pasar.'),
 dict(src=['EC@240-430', 'EC@520-650'], label='#13 LA GASOLINA', cap='OCTUBRE DE 1973',
      txt='Todo cambió en octubre de 1973. Los países árabes exportadores de petróleo anunciaron un embargo contra los países que habían apoyado a Israel en la guerra de Yom Kipur. El precio promedio del galón pasó de treinta y ocho centavos y ocho décimas en 1973 a cincuenta y tres centavos y dos décimas en 1974. Las filas en las gasolineras se hicieron interminables, y la era de la gasolina barata terminó.'),
 # 14 cigarrillos
 dict(src=['SM@620-1100', 'SM@30-110'], label='#14 LOS CIGARRILLOS', cap='DE 29 A 51 CENTAVOS',
      txt='Hay un producto que hoy sorprende ver en esta lista: los cigarrillos. Según los datos históricos de impuestos al tabaco que publica el gobierno de Estados Unidos, en 1972 el precio promedio de una cajetilla iba de veintinueve centavos en Carolina del Norte a cincuenta y un centavos en Connecticut. En casi todos los estados, un dólar alcanzaba para dos cajetillas.'),
 dict(src=['SM@1100-1300', 'SS@340-600'], label='#14 LOS CIGARRILLOS', cap='SIN ANUNCIOS EN TV',
      txt='Eso sí, en 1972 ya no había comerciales de cigarrillos en la televisión. La prohibición entró en vigor el dos de enero de 1971, después de un acuerdo que permitió a las cadenas transmitir los últimos anuncios durante los partidos de fútbol americano universitario del día de Año Nuevo. Fumar seguía siendo normal, pero ya no en la pantalla.'),
 # 15 estampilla
 dict(src=['SS@600-900', 'SM@1300-1500'], label='#15 LA ESTAMPILLA', cap='8 CENTAVOS',
      txt='Y no podemos olvidar el correo. Desde el dieciséis de mayo de 1971, mandar una carta de primera clase costaba ocho centavos. Con un dólar comprabas doce estampillas y te sobraban cuatro centavos. Doce cartas para la abuela, doce cuentas pagadas o doce tarjetas de cumpleaños, por un solo billete.'),
 dict(src=['SS@900-1287', 'SM@1500-1590'], label='#15 LA ESTAMPILLA', cap='10 CENTAVOS EN 1974',
      txt='El precio de ocho centavos aguantó casi tres años. El dos de marzo de 1974 la estampilla subió a diez centavos, y a finales de 1975 llegó a trece. En menos de cinco años, mandar una carta costó más de cincuenta por ciento más. Otra señal de que el dólar de 1972 estaba a punto de cambiar para siempre.'),
 # cierre: inflacion
 dict(src=['SI@600-860', 'SM@470-590'], label='EL ÚLTIMO AÑO BARATO', cap='1972 CONTRA 1973',
      txt='Si juntamos todo, la conclusión es clara. Entre 1972 y 1973, según la misma tabla oficial, los huevos subieron casi cincuenta por ciento, el tocino casi cuarenta, el arroz un tercio, la harina más de una cuarta parte y la carne molida casi treinta por ciento. Por eso 1972 se recuerda como el último año del dólar que alcanzaba para todo.'),
 dict(src=['HM@560-940', 'MB@760-1060'], label='EL ÚLTIMO AÑO BARATO', cap='¿TODO ERA MEJOR?',
      txt='Claro que hay que ser justos. Los salarios también eran mucho más bajos, y con un dólar con sesenta por hora, muchas familias contaban cada centavo. La carne era un lujo para algunas casas, y la gasolina barata venía con autos que contaminaban mucho más. Pero la sensación de que unas pocas monedas abrían la puerta a la vida diaria era real.'),
 dict(src=['SI@20-430', 'WB@64-125'], label=T, cap='',
      txt='Cuatro libras de pan, medio galón de leche, una docena de huevos, una lata de café, una libra de carne molida, ocho libras de harina, tres cajas de cereal, casi tres galones de gasolina o doce estampillas. Todo eso, por separado, cabía en un solo billete de un dólar en 1972.'),
 dict(src=['WB@160-215', 'SM@1400-1590'], label=T, cap='',
      txt='¿Tú o tus papás recuerdan algún precio de aquellos años? ¿Qué compraban con un dólar? Cuéntanos en los comentarios. Y si te gustó este viaje a 1972, suscríbete para más recuerdos de los días dorados de América.'),
]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
