S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v29 && python3 mkcred.py)
CRED=$(cat p06v29/credits.txt)
python3 mkmeta.py p06v29 "Todos los Tipos de Chocolate, Explicados" \
"Pasta de cacao, manteca de cacao, cacao en polvo y cacao holandés; chocolate para hornear, negro, con leche, blanco, rubí, rubio y de cobertura; gianduja, trufas, pralinés y chispas de chocolate; champurrado, chocolate de Módica, brigadeiro y chocolate caliente: todos los tipos de chocolate explicados, desde el cacao domesticado hace más de 5,300 años en Ecuador hasta el chocolate rubí de 2017. ¿Cuál es tu favorito?" \
"💬 ¿Cuál es tu chocolate favorito? ¿Cuál faltó en la lista? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Chocolate from the Bean to the Bar, años setenta, Periscope Film; The Great American Chocolate Factory, años setenta; Making the Finest Chocolate in America, Prelinger Archives; Internet Archive), más fragmentos breves de comerciales de televisión de los años cincuenta y sesenta (Baker's Chocolate, Nestlé, Chunky), usados con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#chocolate #cacao #explicado #comida" \
"chocolate,tipos de chocolate,todos los tipos de chocolate,chocolate negro,chocolate con leche,chocolate blanco,chocolate rubí,chocolate rubio,cobertura,gianduja,trufas de chocolate,pralinés,chispas de chocolate,champurrado,chocolate de módica,brigadeiro,cacao,historia del chocolate,explicado"
mv p06v29/meta.json.tmp p06v29/meta.json
