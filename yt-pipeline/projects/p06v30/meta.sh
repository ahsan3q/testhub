S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v30 && python3 mkcred.py)
CRED=$(cat p06v30/credits.txt)
python3 mkmeta.py p06v30 "Todos los Tipos de Arroz, Explicados" \
"Arroz blanco, integral, basmati, jazmín, glutinoso, arborio, bomba, de sushi, negro, rojo, salvaje (que en realidad no es arroz), vaporizado, instantáneo e inflado; y los grandes platos: paella, risotto, chaufa, biryani, arroz con pollo, gallo pinto, arroz a la mexicana y arroz con leche. Todos los tipos de arroz explicados, desde su domesticación en China hace unos 9,000 años hasta Uncle Ben's, Minute Rice y Rice Krispies. ¿Cuál es tu favorito?" \
"💬 ¿Cuál es tu arroz favorito? ¿Cuál faltó en la lista? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Reisbau am Fujijama, años treinta; From Rice Fields to Rice Pudding, años veinte; Discovery '67: Hong Kong New Territories; Rice Farmer in Thailand, 1969; Internet Archive / Periscope Film), más fragmentos breves de comerciales de televisión de los años cincuenta y sesenta (Rice Krispies, Minute Rice), usados con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#arroz #comida #explicado #paella" \
"arroz,tipos de arroz,todos los tipos de arroz,arroz basmati,arroz jazmín,arroz glutinoso,arroz arborio,arroz bomba,arroz integral,arroz negro,arroz rojo,arroz salvaje,arroz vaporizado,arroz instantáneo,paella,risotto,arroz chaufa,biryani,arroz con pollo,gallo pinto,arroz a la mexicana,arroz con leche,explicado"
mv p06v30/meta.json.tmp p06v30/meta.json
