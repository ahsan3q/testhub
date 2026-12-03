S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p06v34 && python3 mkcred.py)
CRED=$(cat p06v34/credits.txt)
python3 mkmeta.py p06v34 "Todos los Tipos de Té, Explicados" \
"Té negro, Assam, Darjeeling, té verde, matcha, oolong, té blanco, pu'er, Earl Grey, masala chai, té con leche, té helado, sweet tea, la bolsita de té, el té de burbujas, la manzanilla, el rooibos, la yerba mate y el té de menta. Todos los tipos de té explicados: de dónde vienen, cómo se hacen y las historias detrás de cada uno, desde la leyenda del emperador Shennong hasta el motín del té de Boston. ¿Cuál es tu favorito?" \
"💬 ¿Cuál es tu té favorito? ¿Lo tomas caliente, helado o con leche? Cuéntanos en los comentarios.

🔔 Suscríbete para más comidas y bebidas explicadas.

Fotografías de Wikimedia Commons con licencia libre y películas de archivo (Internet Archive): Song of Ceylon (1934, dominio público); películas de viaje de 1930 (Darjeeling) y 1955 (Ceilán) de la colección del Penn Museum; Kyoto Home and City Life (1946, Archivos Nacionales de Estados Unidos, dominio público); Arranging the Tea Table, de Prelinger Archives; más fragmentos breves de comerciales de té de Salada (1960) y Lipton (1964), usados con fines de comentario, crítica y educación, sin su audio original. Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#té #tea #explicado #matcha" \
"té,tipos de té,todos los tipos de té,té negro,té verde,matcha,oolong,té blanco,pu'er,earl grey,masala chai,chai,té helado,sweet tea,bolsita de té,té de burbujas,boba,manzanilla,rooibos,yerba mate,té de menta,darjeeling,assam,explicado,bebidas del mundo"
mv p06v34/meta.json.tmp p06v34/meta.json
