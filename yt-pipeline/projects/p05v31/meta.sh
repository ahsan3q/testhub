S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; cd $S
(cd p05v31 && python3 mkcred.py)
CRED=$(cat p05v31/credits.txt)
python3 mkmeta.py p05v31 "12 Cosas de los Viajes en Auto de los Años 50 y 60 que Ya Desaparecieron" \
"Empleados que te limpiaban el parabrisas, mapas de carretera gratis, estampillas verdes S&H, los versos de Burma-Shave, el nacimiento del motel, el gran letrero de Holiday Inn, la Ruta 66, el autocinema y su altavoz en la ventanilla, viajar sin cinturón, el asiento que miraba hacia atrás en la camioneta familiar, las aletas traseras y la vieja carretera de dos carriles: así eran los viajes en auto en Estados Unidos en los años cincuenta y sesenta, contados con películas auténticas de la época." \
"💬 ¿Llegaste a viajar así, o te lo contaron tus padres o tus abuelos? Cuéntanos en los comentarios.

🔔 Suscríbete para más recuerdos de los días dorados de América.

Películas de archivo de la época (Internet Archive): Give Yourself the Green Light (1954), How to Go Places (1954), Tomorrow's Drivers (1954), Midwest Holiday (1952) y Design for Dreaming (1956), de Prelinger Archives; películas caseras de viajes por la Ruta 66 de los años cincuenta (Periscope Film y colecciones de la comunidad); anuncios de intermedio de autocinemas; más fragmentos breves de comerciales de televisión de los años cincuenta y sesenta (Chevrolet, Texaco, S&H Green Stamps), usados con fines de comentario, crítica y educación, sin su audio original. Fotografías de Wikimedia Commons (créditos abajo). Este video no está afiliado a ninguna de las marcas mencionadas. Música y efectos de sonido originales, creados para este canal.

Créditos de fotografías (Wikimedia Commons):
$CRED

#ruta66 #años50 #nostalgia #autocinema" \
"viajes en auto,años 50,años 60,ruta 66,autocinema,motel,holiday inn,burma-shave,estampillas verdes,s&h green stamps,gasolinera,station wagon,aletas traseras,cadillac 1959,cinturón de seguridad,nostalgia,historia de estados unidos,días dorados de américa"
mv p05v31/meta.json.tmp p05v31/meta.json
