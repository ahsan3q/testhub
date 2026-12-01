S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v31 && python3 mkcred.py)
CRED=$(cat p06v31/credits.txt)
python3 mkmeta.py p06v31 "Todos los Tipos de Galletas, Explicados" \
"Shortbread, digestive, María, Graham, galletas de jengibre, Lebkuchen, speculoos, macarons, amaretti, biscotti, pizzelle, alfajores, polvorones, Hydrox y Oreo, chispas de chocolate, snickerdoodles, galletas de Navidad y galletas de la fortuna. Todos los tipos de galletas explicados: de dónde vienen, quién las inventó y las leyendas detrás de cada una, desde los monjes de Franconia hasta la boda real que le dio nombre a la galleta María. ¿Cuál es tu favorita?" \
"💬 ¿Cuál es tu galleta favorita? ¿Cuál se come en tu casa en Navidad? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Frean and Co.'s Biscuit Works, 1906; Bread, película educativa de 1960, Periscope Film; Internet Archive), más fragmentos breves de comerciales de televisión de los años cincuenta y sesenta (Nabisco, Betty Crocker, Hydrox), usados con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#galletas #navidad #explicado #comida" \
"galletas,tipos de galletas,todos los tipos de galletas,galleta maría,alfajores,polvorones,mantecados,oreo,hydrox,macarons,shortbread,galletas de jengibre,lebkuchen,speculoos,biscoff,biscotti,amaretti,pizzelle,galletas de navidad,galleta de la fortuna,chispas de chocolate,snickerdoodle,galleta graham,digestive,explicado"
mv p06v31/meta.json.tmp p06v31/meta.json
