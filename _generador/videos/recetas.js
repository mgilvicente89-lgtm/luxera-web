/* Recetas de los vídeos: qué se ve y cuándo (en fotogramas, 25 por segundo). Las dibuja motor.html.
   esc: escenas en orden · av = el vídeo original con lo nuevo encima · fs = pantalla nueva sobre el universo · ini/fin = apertura y cierre
   el: tarjetas, títulos, esferas… · subs: [desde, hasta, frase] · «|» = salto de línea */
const V={};
if(typeof module!=='undefined')globalThis.S=require('./subs.js');

/* piezas que se repiten */
const LO=(x=40,y=44,q={})=>({z:'logo',x,y,...q});                                                    // logo de la web en su pastilla
const MAR=(x,y,w,h,q={})=>({z:'tar',x,y,w,h,al:'c',ic:1,ig:4,i:'equis',is:Math.round(Math.min(w*.66,h*.55)),logo:Math.round(w*.72),ph:14,pv:20,a:-30,ta:-30,...q}); // esfera de la X y logo
const TI=(t,q={})=>({z:'tit',x:48,y:96,w:624,t,fs:88,...q});                                          // titular grande
const FI=(y,h,i,t,s,a,q={})=>({z:'tar',x:40,y,w:640,h,tono:'v',i,is:Math.min(140,h-30),t,s,a,ta:a+4,fs:44,fss:28,...q}); // fila de cristal con su esfera
const CU=(x,y,w,h,i,t,ta,q={})=>({z:'tar',x,y,w,h,al:'c',ic:1,ig:2,i,is:Math.round(h*.52),t,fs:30,ph:10,pv:12,ta,...q});  // cuadro pequeño
const L='/w/assets/lx/',F3='/w/assets/v3/';

V['01']={esc:[
 {z:'av',a:0,b:60,el:[LO(),{z:'tar',x:76,y:890,w:568,h:198,a:-20,i:'auditoria',is:132,fs:58,fk:27,cam:[[3,{k:'What everyone counts',t:'Likes'}],[32,{k:'What really matters',t:'Clients'}]]}]},
 {z:'fs',a:60,b:187,bg:54,by:-60,bdy:-26,el:[TI('Measure|what works',{a:61}),FI(338,214,'seo','What attracts','The channels that|bring people in',72),FI(572,214,'publicidad','What converts','The moment they|decide to write',103),FI(806,214,'calculo','What pays off','Where your budget|actually works',128)]},
 {z:'fin',a:187,b:252,t:'Stop posting.|Start measuring.'}]};

V['02']={esc:[
 {z:'ini',a:0,b:25,t:'Your whole business,|connected',fs:46},
 {z:'av',a:25,b:107,cp:[[222,785,90,9],[408,785,90,9],[222,979,90,9],[408,979,90,9]],el:[LO(),CU(10,697,226,186,'pluma','Email',28),CU(484,697,226,186,'asistentes','WhatsApp',32),CU(10,895,226,190,'cita','Calendar',36),CU(484,895,226,190,'calculo','Spreadsheet',40)]},
 {z:'fs',a:107,b:232,bg:6,by:-60,bdy:-30,el:[TI('Everything|connected',{a:108}),{z:'traz',d:'M190 470 C230 560 250 600 300 640',a:122,du:16,pu:0,gr:3},{z:'traz',d:'M540 520 C520 580 480 610 430 650',a:132,du:16,pu:0,gr:3},{z:'traz',d:'M190 900 C230 850 260 820 300 780',a:142,du:16,pu:0,gr:3},{z:'traz',d:'M540 930 C510 860 470 820 430 780',a:152,du:16,pu:0,gr:3},{z:'esf',i:'integraciones',x:360,y:712,s:320,a:112},{z:'chip',x:48,y:400,t:'Enquiries',a:118,fl:5,h:76,fs:34},{z:'chip',x:672,al:'r',y:452,t:'Calendar',a:128,fl:5,h:76,fs:34,tono:'c'},{z:'chip',x:48,y:900,t:'Follow-up',a:138,fl:5,h:76,fs:34,tono:'c'},{z:'chip',x:672,al:'r',y:932,t:'Payments',a:148,fl:5,h:76,fs:34},{z:'tar',x:40,y:1050,w:640,h:150,al:'c',t:'One clear view',fs:50,a:166}]},
 {z:'av',a:232,b:336,el:[LO(),{z:'tar',x:384,y:682,w:326,h:470,pie:62,ph:26,pv:20,ic:1,i:'integraciones',is:158,fs:34,lis:[[240,'Connected'],[266,'Automated'],[309,'Room to grow']]}]},
 {z:'fin',a:336,b:364,t:'Your tools should|work as one',fs:48,ra:-4,rt:0,rw:2}]};

V['03']={esc:[
 {z:'av',a:0,b:52,el:[LO(),{z:'tar',x:26,y:896,w:440,h:200,a:-20,ta:2,t:'Luxury is|a feeling',fs:52}]},
 {z:'fs',a:52,b:196,bg:36,by:-60,bdy:-34,el:[TI('Every|interaction',{a:53}),{z:'traz',d:'M300 370 C300 520 440 500 440 610 C440 730 290 720 290 850 C290 950 420 940 430 1010',a:62,du:104,gr:4,pu:8},{z:'tar',tono:'v',x:40,y:336,w:470,h:156,i:'asistentes',is:118,t:'The first|message',fs:36,a:66},{z:'tar',tono:'v',x:210,y:512,w:470,h:156,i:'web',is:118,t:'The website',fs:36,a:92},{z:'tar',tono:'v',x:40,y:688,w:470,h:156,i:'cita',is:118,t:'The booking',fs:36,a:118},{z:'tar',tono:'v',x:210,y:864,w:470,h:156,i:'estrella',is:118,t:'The welcome',fs:36,a:144}]},
 {z:'av',a:196,b:267,el:[LO(),{z:'tar',x:246,y:838,w:458,h:314,pie:62,ta:200,t:'The same care,|every time',fs:44}]},
 {z:'fin',a:267,b:331,t:'Luxury is in|every detail'}]};

V['04']={esc:[
 {z:'av',a:0,b:57,el:[LO(),{z:'tar',x:22,y:506,w:676,h:314,a:-20,ta:2,i:'web',is:190,ph:34,t:'Your website|speaks first',fs:56}]},
 {z:'fs',a:57,b:165,bg:90,by:-70,bdy:-26,el:[TI('The first|impression',{a:58}),{z:'pant',x:40,y:350,w:640,h:561,img:'/g/img/web-en.jpg',a:64},{z:'pant',marco:'mov',x:424,y:640,w:240,h:494,img:'/g/img/mov-en.jpg',a:84},{z:'chip',x:48,y:968,t:'Clear message',a:102,h:76,fs:32},{z:'chip',x:48,y:1064,t:'One next step',a:116,h:76,fs:32,tono:'c'}]},
 {z:'av',a:165,b:272,el:[LO(),{z:'tar',x:80,y:764,w:560,h:388,pie:62,ph:40,k:'Make it count',fk:28,fs:42,gl:14,lis:[[172,'A clear design'],[214,'Trust'],[240,'Visitors into clients']]}]},
 {z:'fin',a:272,b:316,t:'Your website speaks|before you do',fs:46}]};

V['05']={esc:[
 {z:'av',a:0,b:41,el:[LO(30,28),{z:'tar',x:12,y:112,w:242,h:400,a:-20,ta:1,al:'c',ic:1,i:'demo',is:160,ph:12,t:'24/7',fs:62,s:'Always|answering',fss:26}]},
 {z:'fs',a:41,b:142,bg:18,by:-60,bdy:-24,el:[{z:'tit',x:48,y:92,w:624,t:'11:42 pm',t2:'Your business answers',fs:104,fs2:42,a:42},{z:'tar',x:40,y:350,w:480,h:148,r:40,s:'Hi! Are you open|on Saturday?',fss:33,a:48,ph:36},{z:'tar',x:180,y:510,w:500,h:148,r:40,tono:'c',s:'Yes, from 10 am.|Shall I book you in?',fss:33,a:64,ph:36},{z:'tar',x:40,y:668,w:330,h:96,r:40,s:'11 am, please',fss:33,a:86,ph:36},{z:'tar',x:180,y:782,w:500,h:148,r:40,tono:'c',s:'Done. See you on|Saturday at 11.',fss:33,a:104,ph:36},{z:'chip',x:360,al:'c',y:960,t:'Example conversation',fs:24,h:52,ph:26,a:52}]},
 {z:'fs',a:142,b:207,bg:78,by:-70,bdy:-20,el:[TI('While|you sleep',{fs:104,a:143}),FI(376,200,'asistentes','Enquiry answered',null,150),FI(596,200,'cita','Appointment booked',null,160,{fs:40}),FI(816,200,'voz','Reminder sent',null,170)]},
 {z:'av',a:207,b:246,el:[LO(),{z:'tar',x:60,y:944,w:600,h:208,pie:52,al:'c',t:'Your time is yours',fs:48,ta:209}]},
 {z:'fin',a:246,b:311,t:'Your business|never has to stop',fs:48}]};

V['06']={esc:[
 {z:'av',a:0,b:56,el:[LO(),{z:'tar',x:18,y:146,w:240,h:196,a:-20,ta:1,al:'c',ph:14,t:'Una foto|normal',fs:42}]},
 {z:'fs',a:56,b:116,bg:36,by:-60,el:[{z:'tit',x:40,y:78,w:640,al:'c',t:'De foto normal|a campaña',fs:60,a:57},{z:'cmp',x:80,y:236,w:560,h:842,antes:F3+'foto-antes.webp',desp:F3+'foto-ia.webp',la:'Tu foto',lb:'Con IA',a:52,mov:[[62,94],[98,10],[116,6]]}]},
 {z:'av',a:116,b:190,el:[LO(),{z:'tar',x:28,y:898,w:516,h:200,i:'pluma',is:128,ph:26,t:'Comenta FOTO',s:'Te envío el prompt',fs:40,fss:28,ta:138}]},
 {z:'fin',a:190,b:233,t:'Donde las marcas|se vuelven excepcionales',fs:44}]};

V['07']={esc:[
 {z:'av',a:0,b:90,el:[LO(),{z:'tar',x:18,y:750,w:684,h:402,a:-20,ta:2,pie:62,ph:36,i:'asistentes',is:200,k:'ChatGPT',fk:30,t:'4 claves para|mejores|respuestas',fs:50}]},
 {z:'fs',a:90,b:240,bg:66,by:-60,bdy:-30,el:[TI('Dale cuatro|cosas',{y:84,a:91}),FI(312,176,'guia','Contexto','Qué pasa y quién eres',118),FI(502,176,'publicidad','Objetivo','Qué quieres conseguir',139),FI(692,176,'redes','Público','A quién va dirigido',153),FI(882,176,'pluma','Formato','Cómo lo quieres recibir',171)]},
 {z:'av',a:240,b:307,el:[{z:'tar',x:120,y:930,w:480,h:156,al:'c',k:'Comenta',fk:28,t:'PLANTILLA',fs:54,gap:4,pv:14,ta:250},{z:'logo',x:592,y:1112,w:122,h:140,r:32,lw:94,sin:false},LO(40,44,{sin:true})]}]};

V['08']={esc:[
 {z:'ini',a:0,b:50,t:'Premium no es|decoración'},
 {z:'av',a:50,b:165,el:[LO(),{z:'tar',x:256,y:774,w:456,h:254,al:'c',fs:48,cam:[[54,{t:'Clientes|premium'}],[106,{t:'Premium no es|decoración'}]]}]},
 {z:'fs',a:165,b:317,bg:102,by:-60,bdy:-26,el:[TI('El lujo|no está aquí',{fs:84,a:166}),FI(344,206,'estrella','Poner dorado',null,198),FI(570,206,'pluma','Una letra elegante',null,224),FI(796,206,'voz','Decir “exclusivo”',null,268),{z:'traz',d:'M206 449 H566',a:217,du:9,gr:7,pu:0,col:'#a4684a'},{z:'traz',d:'M206 675 H640',a:252,du:9,gr:7,pu:0,col:'#a4684a'},{z:'traz',d:'M206 901 H620',a:298,du:9,gr:7,pu:0,col:'#a4684a'}]},
 {z:'av',a:317,b:408,el:[LO(),{z:'tar',x:24,y:786,w:290,h:288,al:'c',ph:14,ta:322,t:'Cómo te|perciben',fs:46}]},
 {z:'fs',a:408,b:552,bg:36,by:-60,bdy:-26,el:[TI('El lujo|se nota',{fs:96,a:409}),FI(350,216,'voz','Cómo comunicas','Con palabras claras',413),FI(586,216,'web','Cómo te presentas','Con una imagen cuidada',446),FI(822,216,'estrella','La experiencia','En cada contacto',491)]},
 {z:'fs',a:552,b:683,bg:126,by:-60,bdy:-20,el:[TI('Una marca|premium',{fs:88,a:553}),{z:'foto',x:28,y:330,w:404,h:758,sx:0,sy:404,sw:373,a:540,zo:0},{z:'tar',x:452,y:440,w:240,h:330,al:'c',ph:14,fs:33,a:590,cam:[[602,{t:'No necesita|decirlo'}],[652,{t:'Lo|demuestra'}]]},LO(469,800,{a:560})]}]};

V['09']={esc:[
 {z:'av',a:0,b:103,el:[LO(),{z:'foto',x:494,y:220,w:216,h:356,img:L+'sec-villa.webp',pos:'62% 50%',a:-20},{z:'tar',x:12,y:664,w:480,h:172,a:-20,ta:2,ph:30,pv:14,t:'Más que|fotografías',fs:54}]},
 {z:'fs',a:103,b:168,bg:42,by:-60,el:[TI('Una experiencia|a su altura',{fs:70,a:104}),{z:'foto',x:40,y:296,w:640,h:470,img:L+'sec-inmo.webp',a:106},{z:'foto',x:40,y:788,w:310,h:250,img:L+'sec-yate.webp',a:114},{z:'foto',x:370,y:788,w:310,h:250,img:L+'sec-golf.webp',a:120}]},
 {z:'fs',a:168,b:234,bg:90,by:-70,el:[TI('Una web|que enamora',{fs:86,a:169}),{z:'pant',x:40,y:344,w:640,h:521,img:'/g/img/inmo-es.jpg',a:172},{z:'pant',marco:'mov',x:440,y:612,w:224,h:460,img:'/g/img/mov-es.jpg',a:186}]},
 {z:'fs',a:234,b:283,bg:36,by:-60,el:[TI('Contenido|visual',{fs:96,a:235}),{z:'foto',x:40,y:356,w:640,h:470,img:L+'sec-villa.webp',a:237},{z:'foto',x:290,y:770,w:390,h:290,img:L+'sec-beach.webp',a:246},{z:'esf',i:'video',x:166,y:916,s:230,a:250}]},
 {z:'fs',a:283,b:347,bg:60,by:-60,bdy:-30,el:[TI('Compradores|internacionales',{fs:74,a:284}),{z:'chip',x:60,y:340,t:'English',a:288,fl:6,h:78,fs:34},{z:'chip',x:660,al:'r',y:440,t:'Deutsch',a:293,fl:6,h:78,fs:34,tono:'c'},{z:'chip',x:90,y:560,t:'Français',a:298,fl:6,h:78,fs:34,tono:'c'},{z:'chip',x:640,al:'r',y:680,t:'Nederlands',a:303,fl:6,h:78,fs:34},{z:'chip',x:60,y:800,t:'Español',a:308,fl:6,h:78,fs:34},{z:'esf',i:'globo',x:470,y:920,s:250,a:290}]},
 {z:'av',a:347,b:473,el:[MAR(-14,96,284,366,{is:160,logo:178}),{z:'tar',x:-14,y:482,w:284,h:332,al:'c',fs:36,ph:32,cam:[[354,{t:'No mostramos|propiedades'}],[411,{t:'Creamos|experiencias'}]]}]}]};

V['10']={esc:[
 {z:'ini',a:0,b:110,t:'A brand|with soul',fs:64},
 {z:'av',a:110,b:251,el:[LO(),{z:'tar',x:50,y:944,w:620,h:270,pie:108,al:'c',fs:54,cam:[[114,{t:'Welcome'}],[160,{t:'Quiet confidence'}],[190,{t:'Thoughtful detail'}],[218,{t:'Modern luxury'}]]}]},
 {z:'av',a:251,b:421,el:[LO()]},
 {z:'av',a:421,b:597,el:[LO(),MAR(392,862,322,378,{pie:150,is:132,logo:190})]},
 {z:'av',a:597,b:773,el:[LO()]},
 {z:'av',a:773,b:956,rec:[52,30,668],el:[LO(),{z:'tar',x:-24,y:880,w:330,h:390,pie:166,ph:58,fs:42,cam:[[784,{t:'Softer|ambition'}],[832,{t:'Clarity'}],[853,{t:'Craft'}],[880,{t:'A point|of view'}],[916,{t:'Personality'}]]}]},
 {z:'av',a:956,b:1095,el:[LO()]},
 {z:'fin',a:1095,b:1182,t:'Made to be felt,|remembered and lived in',fs:46}]};

V['11']={esc:[
 {z:'av',a:0,b:227,fb:225,el:[MAR(500,30,214,222),{z:'chip',x:44,y:548,w:252,h:92,t:'Google',fs:38,a:80},{z:'chip',x:298,y:678,w:384,h:92,t:'AI answers',fs:38,a:80,tono:'c'},{z:'chip',x:64,y:806,w:308,h:92,t:'Google Maps',fs:38,a:80},{z:'tar',x:36,y:544,w:648,h:390,a:-20,b:106,i:'seo',is:200,ph:36,fs:62,cam:[[3,{t:'People|now ask AI'}],[54,{t:'Does AI|name you?'}]]}]},
 {z:'fin',a:227,b:326,t:'Strategic visibility|for a new digital era',fs:46,rt:32,rw:44}]};

V['12']={esc:[
 {z:'av',a:0,b:54,el:[MAR(6,60,226,330)]},
 {z:'fs',a:54,b:110,bg:90,by:-70,el:[TI('More than|looks',{fs:104,a:55}),{z:'pant',x:40,y:376,w:640,h:561,img:'/g/img/web-en.jpg',a:56},{z:'pant',marco:'mov',x:436,y:612,w:228,h:468,img:'/g/img/mov-en.jpg',a:70}]},
 {z:'fs',a:110,b:212,bg:48,by:-60,bdy:-26,el:[TI('It should',{fs:104,a:111}),FI(286,232,'escudo','Build trust',null,124,{fs:54}),FI(538,232,'estrella','Show your value',null,143,{fs:46}),FI(790,232,'asistentes','Bring clients',null,172,{fs:52})]},
 {z:'av',a:212,b:314,el:[LO(),{z:'tar',x:254,y:808,w:458,h:344,pie:60,al:'c',fs:52,ph:20,cam:[[210,{t:'Design with|purpose'}],[238,{t:'Grow with|strategy'}],[281,{logo:340}]]}]}]};

V['13']={esc:[
 {z:'av',a:0,b:72,el:[LO(),{z:'tar',x:20,y:602,w:680,h:302,a:-20,ta:2,i:'integraciones',is:200,ph:32,t:'Un negocio|más inteligente',fs:50}]},
 {z:'fs',a:72,b:202,bg:18,by:-60,bdy:-26,el:[TI('La IA|puede',{fs:104,a:73}),FI(346,212,'calculo','Automatizar tareas','Las que se repiten a diario',111,{fs:41}),FI(578,212,'integraciones','Conectar procesos','Sin copiar datos a mano',145,{fs:41}),FI(810,212,'cita','Liberar tu tiempo','Para lo que importa',171,{fs:41})]},
 {z:'fs',a:202,b:234,bg:78,by:-70,bdy:-14,el:[{z:'tit',x:40,y:430,w:640,al:'c',t:'No es|el futuro',fs:116,a:203}]},
 {z:'av',a:234,b:290,el:[{z:'tar',x:-14,y:402,w:274,h:420,al:'c',ph:32,fs:36,t:'La tecnología|trabaja',s:'Tú haces crecer|tu negocio',fss:27,logo:170,gap:24,ta:237}]}]};

V['14']={
 esc:[
 {z:'av',a:0,b:76,el:[{z:'logo',x:40,y:44},{z:'tar',x:432,y:556,w:268,h:480,al:'c',pv:44,ph:20,a:-20,ta:4,i:'globo',ic:1,is:150,t:'Escala|global',fs:48,s:'Tu marca,|en cada mercado',fss:25}]},
 {z:'fs',a:76,b:122,bg:72,by:-70,bdy:-30,el:[{z:'tit',x:52,y:640,w:616,t:'Traducir',t2:'no es suficiente',fs:112,fs2:60,a:80,b:150},{z:'chip',x:60,y:150,t:'Hola',a:82,b:150,fl:6},{z:'chip',x:250,y:262,t:'Hello',a:86,b:150,fl:6,tono:'c'},{z:'chip',x:86,y:388,t:'Bonjour',a:90,b:150,fl:6},{z:'chip',x:330,y:496,t:'Hallo',a:94,b:150,fl:6},{z:'chip',x:470,y:140,t:'Hoi',a:98,b:150,fl:6}]},
 {z:'fs',a:122,b:175,bg:54,by:-60,bdy:-20,el:[{z:'tit',x:52,y:104,w:616,t:'Llegar a otro|mercado',fs:72,a:123,b:200},{z:'tar',x:40,y:330,w:640,h:320,tono:'v',i:'asistentes',is:138,t:'Matices|culturales',fs:50,s:'Para que cada mensaje|suene de allí',fss:29,a:127,b:200,ta:131},{z:'tar',x:40,y:686,w:640,h:320,tono:'v',i:'publicidad',is:138,t:'Tu sitio en|el mercado',fs:50,s:'Dónde competir|y cómo crecer',fss:29,a:138,b:200,ta:142}]},
 {z:'av',a:175,b:282,el:[{z:'logo',x:40,y:44},{z:'tar',x:-34,y:700,w:392,h:270,ph:50,pv:26,a:177,ta:185,fs:38,gl:20,lis:[[196,'Comunicar'],[214,'Posicionar'],[242,'Dar confianza']]}]},
 {z:'fin',a:282,b:327,t:'Tu marca|no tiene fronteras',rt:5}]};

V['15']={esc:[
 {z:'ini',a:0,b:45,t:'The silent leak',fs:58},
 {z:'av',a:45,b:108,el:[LO(),{z:'tar',x:32,y:752,w:656,h:330,i:'auditoria',is:200,ph:32,t:'Clients you|never hear from',fs:46,ta:62}]},
 {z:'fs',a:108,b:217,bg:102,by:-60,bdy:-24,el:[TI('Why people|leave',{a:109}),FI(342,216,'web','Confusing website','They can’t find the way',112,{fs:40}),FI(578,216,'cita','Slow replies','They write to someone else',138),FI(814,216,'asistentes','Mixed messages','They stop trusting',160)]},
 {z:'fin',a:217,b:325,t:'Every interaction|matters',fs:52}]};

V['16']={esc:[
 {z:'av',a:0,b:101,el:[LO(),{z:'tar',x:48,y:734,w:624,h:258,a:-20,ta:2,al:'c',t:'Your business is|not a template',fs:56}]},
 {z:'fs',a:101,b:156,bg:18,by:-40,bdy:-16,el:[TI('Your|vision',{fs:130,y:110,a:102})]},
 {z:'fs',a:156,b:240,bg:60,by:-60,bdy:-26,el:[TI('Built around|your goals',{fs:76,a:157}),{z:'esf',i:'equis',x:360,y:690,s:340,a:158},{z:'chip',x:50,y:400,t:'Website',a:163,fl:6,h:78,fs:33},{z:'chip',x:670,al:'r',y:430,t:'AI assistants',a:168,fl:6,h:78,fs:33,tono:'c'},{z:'chip',x:36,y:560,t:'Apps',a:173,fl:6,h:78,fs:33,tono:'c'},{z:'chip',x:684,al:'r',y:590,t:'Video',a:178,fl:6,h:78,fs:33},{z:'chip',x:44,y:860,t:'Social media',a:183,fl:6,h:78,fs:33},{z:'chip',x:676,al:'r',y:900,t:'Google and ads',a:188,fl:6,h:78,fs:33,tono:'c'}]},
 {z:'av',a:240,b:315,el:[MAR(4,804,230,322)]}]};

V['17']={esc:[
 {z:'av',a:0,b:37,el:[LO(),{z:'tar',x:10,y:782,w:700,h:370,a:-20,ta:1,pie:62,ph:34,i:'web',is:210,t:'Being online|is not enough',fs:54}]},
 {z:'fs',a:37,b:83,bg:90,by:-70,bdy:-16,el:[TI('A clear|position',{fs:112,y:110,a:38}),{z:'esf',i:'publicidad',x:360,y:760,s:400,a:40}]},
 {z:'fs',a:83,b:150,bg:126,by:-50,bdy:-20,el:[TI('A distinctive|identity',{fs:78,y:110,a:84}),{z:'chip',x:56,y:900,t:'Voice',a:98,fl:5,h:80,fs:36},{z:'chip',x:360,al:'c',y:980,t:'Image',a:106,fl:5,h:80,fs:36,tono:'c'},{z:'chip',x:664,al:'r',y:900,t:'Message',a:114,fl:5,h:80,fs:36}]},
 {z:'av',a:150,b:182,fb:177,el:[{z:'tar',x:46,y:744,w:628,h:408,pie:66,al:'c',t:'A reason to be|remembered',fs:58,logo:250,gap:30,ta:151}]}]};

V['19']={esc:[
 {z:'av',a:0,b:73,el:[LO(),{z:'tar',x:26,y:688,w:668,h:464,a:-20,pie:60,al:'c',ic:1,ig:8,i:'integraciones',is:190,fs:54,cam:[[1,{t:'Your business|isn’t generic'}],[37,{t:'Why should your|technology be?'}]]}]},
 {z:'fs',a:73,b:200,bg:48,by:-60,bdy:-28,el:[TI('Made|to fit',{fs:120,y:84,a:74}),{z:'tar',x:40,y:384,w:640,h:168,tono:'c',al:'c',t:'One size fits all',fs:52,a:78},{z:'traz',d:'M110 468 H610',a:99,du:9,gr:7,pu:0,col:'#d9b3a0'},{z:'tar',x:40,y:576,w:640,h:188,al:'c',t:'Fits your business',fs:54,a:106},CU(40,790,200,240,'integraciones','Process',138,{a:132}),CU(260,790,200,240,'asistentes','Clients',148,{a:142}),CU(480,790,200,240,'cita','Pace',158,{a:152})]},
 {z:'av',a:200,b:246,el:[MAR(504,48,212,326)]}]};

V['20']={esc:[
 {z:'fs',a:0,b:51,bg:102,by:-60,el:[TI('Leads are|not clients',{a:-30,ta:-20}),FI(352,206,'web','Website form','Waiting for a reply',-12),FI(578,206,'asistentes','WhatsApp message','Waiting for a reply',-6,{fs:40}),FI(804,206,'voz','Missed call','Waiting for a reply',0)]},
 {z:'av',a:51,b:106,el:[LO(),{z:'tar',x:462,y:692,w:254,h:460,pie:62,al:'c',ic:1,i:'integraciones',is:150,ph:12,t:'Nobody|forgotten',fs:36,ta:55}]},
 {z:'fs',a:106,b:198,bg:54,by:-60,bdy:-24,el:[TI('One path,|every lead',{a:107}),{z:'traz',d:'M118 420 V1000',a:114,du:52,gr:5,pu:0},FI(336,164,'asistentes','Enquiry',null,111),FI(516,164,'demo','Quick reply',null,122),FI(696,164,'cita','Follow-up',null,134),FI(876,164,'estrella','Client',null,148)]},
 {z:'fs',a:198,b:264,bg:72,by:-70,bdy:-22,el:[{z:'tit',x:48,y:330,w:624,t:'Build|the system.',fs:104,a:199},{z:'tit',x:48,y:640,w:624,t:'Turn leads|into clients.',fs:84,a:222}]},
 {z:'fin',a:264,b:329,t:'Leads become clients|with a system',fs:44}]};

V['21']={esc:[
 {z:'av',a:0,b:77,el:[LO(),{z:'tar',x:10,y:434,w:700,h:376,a:-20,ta:2,ph:34,i:'globo',is:240,t:'Miami',t2:'New perspectives',fs:104,fs2:38},{z:'tar',x:10,y:820,w:280,h:304,a:-20,ta:8,al:'c',ic:1,ig:2,ph:12,pv:16,i:'formacion',is:150,t:'Always|learning',fs:34}]},
 {z:'fs',a:77,b:177,bg:66,by:-60,bdy:-28,el:[{z:'tit',x:48,y:110,w:624,t:'Learning',t2:'from the best',fs:116,fs2:60,a:78},{z:'traz',d:'M60 1040 C180 900 210 760 360 700 S600 520 660 400',a:84,du:70,gr:5,pu:11},{z:'esf',i:'formacion',x:360,y:700,s:360,a:82},{z:'chip',x:50,y:420,t:'New ideas',a:100,fl:6,h:78,fs:34},{z:'chip',x:670,al:'r',y:950,t:'Good people',a:124,fl:6,h:78,fs:34,tono:'c'}]},
 {z:'fs',a:177,b:217,bg:36,by:-60,el:[TI('Surrounded|by the best',{fs:84,a:178}),{z:'foto',x:76,y:310,w:568,h:850,sx:76,sy:284,sw:568,a:160,zo:0,fa:190}]},
 {z:'fin',a:217,b:262,t:'Grow with people|who inspire you',fs:46}]};

V['22']={esc:[
 {z:'av',a:0,b:61,el:[MAR(506,28,206,178,{is:90,pv:12}),{z:'tar',x:4,y:188,w:240,h:382,a:-20,ta:2,al:'c',ph:10,t:'You’re|using AI|wrong',fs:46}]},
 {z:'fs',a:61,b:163,bg:18,by:-60,bdy:-22,el:[TI('Tell it|three things',{fs:84,a:62}),FI(342,216,'demo','A role','Who it should be',70),FI(578,216,'publicidad','Your goal','What you want to get',84),FI(814,216,'pluma','The format','How you want it',99)]},
 {z:'av',a:163,b:322,el:[LO(484,50,{w:230,h:110}),{z:'tar',x:34,y:834,w:652,h:318,pie:62,al:'c',t:'Comment PROMPT',s:'Get my free template',fs:52,fss:31,ta:166}]}]};
for(const q of [0,1])Object.assign(S['22'][q][3],{sy:1192,mi:676});S['22'][0][0]=-14;

V['23']={esc:[
 {z:'av',a:0,b:47,el:[MAR(506,28,206,170,{is:84,pv:12}),{z:'tar',x:20,y:656,w:680,h:368,a:-20,ta:2,ph:32,i:'redes',is:220,t:'¿Visitas|pero no|clientes?',fs:56}]},
 {z:'fs',a:47,b:145,bg:42,by:-60,bdy:-22,el:[TI('Que ChatGPT|mire tu perfil',{fs:74,y:90,a:48}),{z:'tar',x:44,y:316,w:336,h:716,r:54,tono:'c',a:52},{z:'tar',x:56,y:328,w:312,h:692,r:44,a:52},{z:'esf',i:'estrella',x:118,y:408,s:96,a:56,fl:0},{z:'caja',x:182,y:378,w:150,h:18,a:58},{z:'caja',x:182,y:412,w:104,h:14,a:59},{z:'caja',x:80,y:482,w:262,h:13,a:60},{z:'caja',x:80,y:508,w:214,h:13,a:61},{z:'caja',x:80,y:534,w:240,h:13,a:62},...[0,1,2,3,4,5,6,7,8,9,10,11].map(k=>({z:'caja',x:78+(k%3)*91,y:586+Math.floor(k/3)*105,w:84,h:97,r:14,a:62+k,col:['#d8c0b0','#c4a490','#e5d3c6','#b39480'][(k*7)%4]})),CU(404,316,276,226,'guia','Tu bio',114,{a:108,fs:36}),CU(404,561,276,226,'video','Contenido',122,{a:118,fs:36}),CU(404,806,276,226,'tienda','Conversión',132,{a:128,fs:36})]},
 {z:'av',a:145,b:207,el:[MAR(506,12,206,198,{is:100,pv:14}),{z:'tar',x:46,y:850,w:628,h:302,pie:62,al:'c',t:'Comenta BIO',s:'Y te envío el prompt',fs:58,fss:31,ta:150}]}]};

V['24']={esc:[
 {z:'av',a:0,b:46,el:[LO(),{z:'tar',x:20,y:480,w:680,h:112,a:-20,ta:1,al:'c',pv:10,ph:20,t:'Attract the right clients',fs:46}]},
 {z:'fs',a:46,b:110,bg:90,by:-70,bdy:-20,el:[TI('It starts with|your position',{fs:74,a:47}),FI(330,330,'publicidad','A clear|position','You know who|you are for',52,{is:220,fs:54,fss:30}),FI(690,330,'redes','The right|clients','They see it|is for them',80,{is:220,fs:54,fss:30})]},
 {z:'av',a:110,b:160,el:[LO(),{z:'tar',x:334,y:890,w:380,h:262,pie:58,al:'c',ph:14,t:'Worth|investing in',fs:46,ta:112}]},
 {z:'fin',a:160,b:247,t:'Not every client|is your client',t2:'Attract the right ones',fs:52,fs2:34}]};

V['25']={esc:[
 {z:'av',a:0,b:43,el:[LO(506,40,{h:118,r:36}),{z:'tar',x:-10,y:758,w:280,h:284,a:-20,ta:1,al:'c',ph:16,t:'Mil cosas|en la|cabeza',fs:44}]},
 {z:'fs',a:43,b:183,bg:6,by:-60,bdy:-28,el:[TI('De tu voz|a un plan',{y:84,a:44}),{z:'tar',x:40,y:308,w:640,h:172,tono:'c',a:47},{z:'esf',i:'voz',x:122,y:394,s:130,a:49,fl:0},{z:'onda',x:206,y:346,w:356,h:96,n:34,a:49,ta:52,du:62},{z:'tit',x:584,y:374,w:80,t:'0:12',fs:30,col:'#f6f0e6',a:50},FI(504,178,'guia','Tareas','Lo que hay que hacer',126),FI(700,178,'estrella','Prioridades','Lo que va primero',138),FI(896,178,'publicidad','Plan de acción','Por dónde empezar',160)]},
 {z:'av',a:183,b:222,el:[MAR(502,38,212,252),{z:'tar',x:62,y:934,w:596,h:218,pie:52,pv:14,al:'c',t:'Comenta PROCESO',s:'Te enseño cómo hacerlo',fs:48,fss:28,gap:4,ta:184}]}]};

V['26']={esc:[
 {z:'fs',a:0,b:76,bg:36,by:-60,el:[TI('One photo.|A whole campaign.',{fs:64,w:640,a:-30,ta:-20}),{z:'foto',x:316,y:300,w:376,h:780,sx:364,sy:380,sw:352,a:-20,zo:0},{z:'foto',x:28,y:430,w:264,h:440,img:F3+'foto-antes.webp',a:6},{z:'chip',x:160,al:'c',y:892,t:'Your photo',fs:28,h:62,a:12}]},
 {z:'fs',a:76,b:142,bg:84,by:-60,el:[{z:'tit',x:40,y:78,w:640,al:'c',t:'From photo|to campaign',fs:64,a:77},{z:'cmp',x:80,y:236,w:560,h:842,antes:F3+'foto-antes.webp',desp:F3+'foto-ia.webp',la:'Your photo',lb:'With AI',a:72,mov:[[82,94],[116,10],[142,6]]}]},
 {z:'av',a:142,b:200,el:[LO(),{z:'tar',x:66,y:846,w:588,h:306,pie:62,al:'c',t:'Comment VISUAL',s:'I’ll send you my prompt',fs:52,fss:30,ta:148}]}]};

V['27']={esc:[
 {z:'av',a:0,b:57,el:[/* la hoja de la pared, detrás de María, llevaba letras de antes: queda en blanco */{z:'caja',x:79,y:286,w:152,h:118,r:6,bl:5,col:'linear-gradient(97deg,rgb(200,190,184),rgb(204,194,189) 50%,rgb(208,199,196))',zo:[.8468,30.7,50.2,0,15]},LO(),{z:'tar',x:-20,y:420,w:760,h:148,r:0,a:-20,ta:2,al:'c',ph:50,pv:14,t:'AI should work for you',fs:54}]},
 {z:'fs',a:57,b:143,bg:54,by:-60,bdy:-22,el:[TI('More done,|less time',{a:58}),FI(342,206,'asistentes','Inbox','Answered and sorted',68),FI(568,206,'guia','Data entry','Typed only once',84),FI(794,206,'cita','Calendar','No more clashes',98)]},
 {z:'fs',a:143,b:300,bg:6,by:-60,bdy:-30,el:[TI('Technology that|works for you',{fs:68,a:144}),FI(302,234,'integraciones','Smarter|workflows',null,154,{fs:46}),FI(556,234,'demo','Automated|processes',null,180,{fs:46}),FI(810,234,'estrella','Better|experiences',null,211,{fs:46})]},
 {z:'av',a:300,b:402,el:[{z:'caja',x:121,y:304,w:129,h:100,r:6,bl:5,col:'linear-gradient(97deg,rgb(200,190,184),rgb(204,194,189) 50%,rgb(208,199,196))'},LO(),{z:'tar',x:-26,y:606,w:380,h:218,ph:48,fs:42,cam:[[303,{t:'AI works|for you'}],[368,{t:'Not the other|way around'}]]}]},
 {z:'fin',a:402,b:423,t:'Smart strategy.|Intelligent growth.',fs:48,ra:-8,rt:-2,rw:0}]};

const HU=(y,a,mv)=>[{z:'tar',x:40,y,w:640,h:136,tono:'v',a,mv},{z:'caja',x:66,y:y+28,w:80,h:80,r:22,a:a+2,mv},{z:'caja',x:172,y:y+40,w:260,h:20,a:a+2,mv},{z:'caja',x:172,y:y+78,w:380,h:15,a:a+2,mv}];
V['28']={esc:[
 {z:'av',a:0,b:83,el:[MAR(14,36,230,212),{z:'tar',x:8,y:798,w:318,h:252,a:-20,ta:2,ph:30,k:'Marbella',fk:28,t:'Local|visibility',fs:48}]},
 {z:'fs',a:83,b:235,bg:78,by:-70,bdy:-26,el:[TI('Will they|find you?',{a:84}),{z:'tar',x:40,y:334,w:640,h:112,r:56,ph:30,i:'seo',is:78,s:'your services in Marbella',fss:33,a:90},...HU(476,98,[[142,0,0],[164,0,156]]),...HU(632,102,[[142,0,0],[164,0,156]]),...HU(788,106,[[142,0,0],[164,0,156]]),{z:'tar',x:40,y:944,w:640,h:136,i:'estrella',is:112,t:'Your business',fs:46,a:110,mv:[[138,0,0],[166,0,-468]]}]},
 {z:'av',a:235,b:318,el:[LO(302,30,{w:216,h:116}),{z:'tar',x:12,y:838,w:696,h:252,i:'seo',is:180,ph:34,t:'Be found.|Be chosen.',fs:64,ta:238}]}]};

V['29']={esc:[
 {z:'av',a:0,b:56,el:[LO(),{z:'tar',x:2,y:444,w:386,h:608,a:-20,ph:34,al:'c',sp:1,ic:1,i:'redes',is:220,fs:54,cam:[[1,{lis:[[2,'Views'],[8,'Likes'],[14,'Shares']]}],[28,{t:'And the|results?'}]]}]},
 {z:'fs',a:56,b:208,bg:48,by:-60,bdy:-30,el:[TI('What really|counts',{a:57}),FI(342,226,'asistentes','Qualified|enquiries',null,72,{fs:46}),FI(588,226,'cita','Booked|appointments',null,104,{fs:46}),FI(834,226,'tienda','Sales',null,136,{fs:54})]},
 {z:'fs',a:208,b:317,bg:36,by:-60,el:[TI('Attention|into growth',{fs:86,a:209}),{z:'foto',x:120,y:468,w:480,h:840,sx:120,sy:468,sw:480,a:180,zo:0,quieta:1},{z:'tar',x:6,y:644,w:282,h:200,al:'c',ph:10,t:'Qualified|leads',fs:38,ta:214},{z:'tar',x:6,y:932,w:474,h:220,pie:52,al:'c',t:'Loyal clients',fs:44,logo:190,gap:16,pv:16,ta:222}]}]};

V['30']={sy:1131,esc:[
 {z:'ini',a:0,b:23,t:'Automate the process,|not the relationship',fs:44},
 {z:'av',a:23,b:97,el:[LO(),{z:'tar',x:104,y:874,w:512,h:257,pie:46,i:'redes',is:130,ph:24,t:'The human|touch',fs:46,ta:27}]},
 {z:'fs',a:97,b:155,bg:54,by:-60,el:[TI('Let technology|handle it',{fs:74,a:98}),FI(300,220,'cita','Confirmations',null,102,{fs:48}),FI(540,220,'voz','Reminders',null,112,{fs:48}),FI(780,220,'asistentes','Follow-ups',null,122,{fs:48})]},
 {z:'av',a:155,b:215,el:[LO(),{z:'tar',x:78,y:716,w:564,h:415,pv:16,pie:50,al:'c',ic:1,i:'asistentes',is:180,t:'Time for|your clients',fs:52,ta:159}]},
 {z:'fin',a:215,b:258,t:'Automate the process,|not the relationship',fs:44}]};

V['31']={esc:[
 {z:'av',a:0,b:54,el:[LO(),{z:'tar',x:466,y:586,w:250,h:426,a:-20,ta:1,al:'c',ic:1,i:'globo',is:170,ph:12,t:'Hello|Hallo|Hola',fs:42}]},
 {z:'fs',a:54,b:141,bg:72,by:-70,bdy:-26,el:[TI('Same care,|every language',{fs:74,a:55}),{z:'tar',x:40,y:330,w:470,h:140,r:40,ph:36,s:'Hello! Could we|arrange a call?',fss:33,a:60},{z:'tar',x:180,y:490,w:500,h:140,r:40,ph:36,tono:'c',s:'Guten Tag! Wie|können wir helfen?',fss:33,a:76},{z:'tar',x:40,y:650,w:470,h:140,r:40,ph:36,s:'Bonjour ! Comment|vous aider ?',fss:33,a:92},{z:'tar',x:180,y:810,w:500,h:140,r:40,ph:36,tono:'c',s:'Buenos días. ¿En qué|podemos ayudarle?',fss:33,a:108},{z:'chip',x:360,al:'c',y:990,t:'Example messages',fs:24,h:52,ph:26,a:64}]},
 {z:'av',a:141,b:222,el:[LO(),{z:'tar',x:2,y:508,w:294,h:276,al:'c',ph:12,t:'Understood|everywhere',fs:40,ta:148}]},
 {z:'fin',a:222,b:287,t:'Your market is bigger|than your language',fs:44}]};

/* Miami (Sobre nosotros): se rehace con las fotos reales que ya están en la web; del original solo quedan la voz, la música y las tomas sin rótulos.
   Sin subtítulos incrustados: la página ya los pone en cada idioma. 24 fotogramas por segundo. */
const AVI=(y,a,b)=>({z:'chip',x:360,al:'c',y,t:'Avatar de María, hecho con IA',fs:26,h:58,ph:26,tono:'c',a,b});
const MI='/w/assets/autoridad/',FO=(img,pos,a,b,q={})=>({z:'foto',x:60,y:330,w:600,h:740,img:MI+img+'-miami.webp',pos,a,b,...q});
V.miami={subs:null,esc:[
 {z:'fs',a:0,b:120,bg:102,by:-60,bdy:-30,el:[TI('Miami',{fs:118,y:84,t2:'LuXera Digital presenta',fs2:34,a:-20}),{z:'foto',x:60,y:330,w:600,h:640,sx:0,sy:36,sw:720,fr:58,a:-20,b:70},{z:'foto',x:60,y:330,w:600,h:640,sx:0,sy:90,sw:720,fa:64,fb:118,a:63},AVI(888,66)]},
 {z:'fs',a:120,b:255,bg:60,by:-70,bdy:-26,el:[TI('18 de|noviembre',{y:84,fs:84,t2:'Miami, Florida',fs2:34}),{z:'foto',x:60,y:366,w:600,h:720,sx:0,sy:20,sw:720,fa:121,fb:253,a:120,zo:0},AVI(1004,128)]},
 {z:'fs',a:255,b:360,bg:84,by:-60,bdy:-30,el:[TI('Una cita|muy especial',{y:84,fs:84,t2:'Miami · 18.11',fs2:34}),FO('vilma-ai','50% 40%',255,390,{y:366,h:720,esp:1})]},
 {z:'fs',a:360,b:552,bg:36,by:-60,bdy:-34,el:[TI('Una masterclass|con Vilma Núñez',{y:84,fs:66,t2:'Marketing · Negocios · Innovación',fs2:32}),FO('aula','30% 50%',360,464,{x:30,y:380,w:660,h:560}),{...FO('','50% 40%',457,582,{y:340,h:740}),img:MI+'taller-miami-2.webp'}]},
 {z:'fs',a:552,b:706,bg:18,by:-70,bdy:-24,el:[TI('Entre los mejores,|aprende de los mejores',{y:84,fs:54}),FO('certificado','50% 30%',552,736,{y:290,h:790})]},
 {z:'fs',a:706,b:849,bg:48,by:-60,bdy:-40,el:[TI('Learn',{y:90,fs:112,a:706,b:749}),TI('Connect',{y:90,fs:112,a:753,b:802}),TI('Evolve',{y:90,fs:112,a:806,b:875}),FO('aula','92% 50%',706,758,{y:290,h:790}),FO('ponencia','56% 40%',751,811,{y:290,h:790}),FO('certificado','50% 50%',804,879,{y:290,h:790,zb:1.6,or:'57% 72%'})]},
 {z:'fs',a:849,b:935,bg:66,by:-70,bdy:-26,el:[TI('Siempre|en evolución',{y:84,fs:84,t2:'LuXera Digital',fs2:34}),{z:'foto',x:60,y:366,w:600,h:720,sx:0,sy:20,sw:720,fa:856,fb:933,a:849,zo:0},AVI(1004,857)]},
 {z:'fs',a:935,b:1002,bg:78,by:-60,bdy:-30,el:[TI('Learn. Connect.|Evolve.',{y:84,fs:78}),{z:'foto',x:30,y:360,w:660,h:488,sx:0,sy:300,sw:720,fa:938,fb:1000,a:935,zo:0}]},
 {z:'fin',a:1002,b:1087,t:'Miami · 18 de noviembre',t2:'con Vilma Núñez',fs:42}]};

/* franja «estirada» que el original trae arriba al empezar algunas escenas (alto en píxeles, fotograma a fotograma): ver bd en motor.html */
const BD={
'01':{0:[49,39,30,22,13]},'04':{0:[47,37,27,18]},'05':{0:[53,43,36,23,17,14]},
'07':{0:[117,110,103,95,88,81,74,67,60,53,46,39,32,25,18,12]},
'09':{0:[117,110,103,95,88,81,74,67,60,53,46,39,32,25,18,12],347:[118,112,105,98,90,83,78,72,66,60,50,43,37,31,25,19]},
'11':{0:[117,110,103,95,88,81,74,67,60,56,56,50,43,37,31,24,15]},
'12':{0:[58,52,42,34,27,22,15]},
'13':{0:[117,110,103,95,88,81,74,67,60,53,46,39,32,25,18,12],234:[116,106,96,76,66,56,46,36,26,8]},
'17':{0:[119,105,92,78,63,51,36,23,12]},
'21':{0:[46,39,32,25,18,11]},'22':{0:[57,57,50,38,36,34,28,20]},'23':{0:[50,42,32,23,14]},'24':{0:[48,34,21]},
'27':{0:[52,44,37,30,24,18,13]},'28':{0:[48,42,36,29,23,17,12],235:[48,39,23,14]},'29':{0:[46,36,26,17]},
'30':{23:[51,43,36,28,22,15,12]},'31':{0:[48,38,29,19]}};
for(const k in BD)for(const a in BD[k]){const s=V[k].esc.find(s=>s.a==a&&s.z==='av');if(!s)throw Error('BD '+k+' '+a);s.bd=BD[k][a];if(k==='07')s.bk=34;if(k==='13')s.bk=20}
/* fotograma de la portada de cada vídeo: se dibuja sin subtítulo, así que tiene que ser un momento en el que el original tampoco lo lleve */
const PO={'01':58,'02':105,'03':50,'04':270,'05':136,'06':54,'07':214,'08':163,'09':101,'10':249,'11':219,'12':274,'13':70,'14':74,'15':106,'16':99,'17':180,'19':71,'20':104,'21':200,'22':59,'23':45,'24':158,'25':176,'26':198,'27':55,'28':316,'29':54,'30':94,'31':48,miami:100};
for(const k in PO)V[k].po=PO[k];
if(typeof module!=='undefined'){for(const k in V)if(V[k].subs===undefined)V[k].subs=S[k];module.exports=V}
