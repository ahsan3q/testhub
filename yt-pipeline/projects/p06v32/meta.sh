S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v32 && python3 mkcred.py)
CRED=$(cat p06v32/credits.txt)
python3 mkmeta.py p06v32 "Todos los Tipos de Salsas, Explicados" \
"Las cinco salsas madre de la cocina francesa, bechamel, velouté, española, holandesa y bearnesa, salsa de tomate, mayonesa y alioli, pesto, chimichurri, pico de gallo, salsa verde, guacamole, mole, salsa de soya, salsa inglesa, Tabasco, cátsup, barbecue, sriracha y tzatziki. Todos los tipos de salsas explicados: de dónde vienen, quién las inventó y las leyendas detrás de cada una, desde las monjas de Puebla hasta el barril olvidado de Worcester. ¿Cuál es tu favorita?" \
"💬 ¿Cuál es tu salsa favorita? ¿Cuál no puede faltar en tu mesa? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Internet Archive): Tina, a Girl of Mexico (1946); películas caseras y de viajes de México de los años cuarenta y cincuenta (Periscope Film); Japanese Family Life (1956); Around the World in New York (1940, Prelinger Archives); The Magic Shelf, película promocional de Campbell de los años cincuenta (Periscope Film); más fragmentos breves de comerciales de televisión de los años cincuenta (Chef Boyardee, Hellmann's), usados con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#salsas #comida #explicado #mole" \
"salsas,tipos de salsas,todos los tipos de salsas,salsas madre,bechamel,velouté,salsa española,salsa holandesa,bearnesa,salsa de tomate,mayonesa,alioli,pesto,chimichurri,pico de gallo,salsa verde,guacamole,mole,mole poblano,salsa de soya,salsa inglesa,worcestershire,tabasco,cátsup,ketchup,barbecue,sriracha,tzatziki,explicado"
mv p06v32/meta.json.tmp p06v32/meta.json
