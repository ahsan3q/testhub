S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v33 && python3 mkcred.py)
CRED=$(cat p06v33/credits.txt)
python3 mkmeta.py p06v33 "Todos los Tipos de Sopas, Explicados" \
"Gazpacho, minestrone, sopa de cebolla francesa, borscht, gulash, bouillabaisse, clam chowder, gumbo, la sopa de lata de Campbell's, sopa de pollo, sopa de miso, ramen, pho, tom yum, pozole, sopa de tortilla, ajiaco y sancocho. Todos los tipos de sopas explicados: de dónde vienen, qué llevan y las historias detrás de cada una, desde los pescadores de Marsella hasta los pastores de Hungría. ¿Cuál es tu favorita?" \
"💬 ¿Cuál es tu sopa favorita? ¿Cuál te preparaban cuando estabas enfermo? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Internet Archive): The Magic Shelf (1952, película de cocina de Campbell's, Periscope Film); Japanese Family Life (1956); Around the World in New York (ca. 1940), Dinner Party (1945) y New England: Yesterday and Today (1938), de Prelinger Archives; Tina, a Girl of Mexico (1946); más un fragmento breve de un comercial de Campbell's de 1961, usado con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#sopas #comida #explicado #pozole" \
"sopas,tipos de sopas,todos los tipos de sopas,gazpacho,minestrone,sopa de cebolla,borscht,gulash,goulash,bouillabaisse,clam chowder,gumbo,campbell's,sopa de pollo,sopa de miso,ramen,pho,tom yum,pozole,sopa de tortilla,ajiaco,sancocho,explicado,comida del mundo"
mv p06v33/meta.json.tmp p06v33/meta.json
