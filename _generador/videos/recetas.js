/* Recetas de los vídeos: qué se ve y cuándo (en fotogramas, 25 por segundo). Las dibuja motor.html.
   esc: escenas en orden · av = el vídeo original con lo nuevo encima · fs = pantalla nueva sobre el universo · ini/fin = apertura y cierre
   el: tarjetas, títulos, esferas… · subs: [desde, hasta, frase] · «|» = salto de línea */
const V={};

V['14']={subs:[[7,29,'Tu negocio puede llegar'],[29,53,'mucho más lejos de'],[53,67,'lo que imaginas,'],[80,98,'pero para conectar con'],[98,140,'clientes internacionales, no basta'],[140,167,'con traducir tu contenido.'],[185,233,'Necesitas comunicar, posicionar y'],[233,264,'transmitir confianza en cada'],[264,276,'mercado.']],
 esc:[
 {z:'av',a:0,b:76,el:[{z:'logo',x:40,y:44},{z:'tar',x:432,y:556,w:268,h:480,al:'c',pv:44,ph:20,a:-20,ta:4,i:'globo',ic:1,is:150,t:'Escala|global',fs:48,s:'Tu marca,|en cada mercado',fss:25}]},
 {z:'fs',a:76,b:122,bg:72,by:-70,bdy:-30,el:[{z:'tit',x:52,y:640,w:616,t:'Traducir',t2:'no es suficiente',fs:112,fs2:60,a:80,b:150},{z:'chip',x:60,y:150,t:'Hola',a:82,b:150,fl:6},{z:'chip',x:250,y:262,t:'Hello',a:86,b:150,fl:6,tono:'c'},{z:'chip',x:86,y:388,t:'Bonjour',a:90,b:150,fl:6},{z:'chip',x:330,y:496,t:'Hallo',a:94,b:150,fl:6},{z:'chip',x:470,y:140,t:'Hoi',a:98,b:150,fl:6}]},
 {z:'fs',a:122,b:175,bg:54,by:-60,bdy:-20,el:[{z:'tit',x:52,y:104,w:616,t:'Llegar a otro|mercado',fs:72,a:123,b:200},{z:'tar',x:40,y:330,w:640,h:320,tono:'v',i:'asistentes',is:138,t:'Matices|culturales',fs:50,s:'Para que cada mensaje|suene de allí',fss:29,a:127,b:200,ta:131},{z:'tar',x:40,y:686,w:640,h:320,tono:'v',i:'publicidad',is:138,t:'Tu sitio en|el mercado',fs:50,s:'Dónde competir|y cómo crecer',fss:29,a:138,b:200,ta:142}]},
 {z:'av',a:175,b:282,el:[{z:'logo',x:40,y:44},{z:'tar',x:-34,y:700,w:392,h:270,ph:50,pv:26,a:177,ta:185,fs:38,gl:20,lis:[[196,'Comunicar'],[214,'Posicionar'],[242,'Dar confianza']]}]},
 {z:'fin',a:282,b:327,t:'Tu marca|no tiene fronteras',rt:5}]};
if(typeof module!=='undefined')module.exports=V;
