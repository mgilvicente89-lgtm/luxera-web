/* LuXera Digital · Universo LuXera
   La película avanza con el scroll. Usa los 283 fotogramas y siempre enseña uno solo: dos mezclados se ven borrosos. Entre uno y el
   siguiente se calcula el movimiento real, y al parar termina en un fotograma entero. Donde el original fundía dos escenas se abre una
   esfera de cristal y se entra por ella en la siguiente. En el móvil se ve la escena completa y, debajo, su reflejo.
   Tiene profundidad (se mueve con el cursor), polvo de estrellas que forma la X de LuXera y esferas de cristal que la refractan.
   Toda la página es de día, con luz clara. Al llegar al cierre anochece, y las estrellas dibujan la X.
   Sin WebGL2 va la versión sencilla, fotograma a fotograma. Con ahorro de datos o "reducir movimiento", una imagen fija. */
(function(){
'use strict';
var D=document,W=window,H=D.documentElement,cine=D.querySelector('.cine');if(!cine)return;
var cv=cine.querySelector('canvas'),im=cine.querySelector('img'),nc=navigator.connection||{};
var U=W.LXU={lentes:[],modo:'fija',p:0,meta:null,golpe:0};U.ve=function(k,g){U.meta=k;U.golpe=g||0;mueve()};
function abre(){H.classList.remove('entra')}
function quieta0(){H.classList.add('fija')}   // sin estrellas: la X del cierre va como imagen
if(matchMedia('(prefers-reduced-motion: reduce)').matches||nc.saveData||/2g/.test(nc.effectiveType||'')){abre();quieta0();return}

/* ---------- qué trozo de película toca en cada punto de la página ----------
   p va en pasos (0 a 141) y cada paso son dos fotogramas: j = 2p, de 0 a 282 */
var ra=(cine.dataset.r||'0,141').split(',').map(Number),K0=ra[0],K1=ra[1],J0=2*K0,J1=2*K1,mq=matchMedia('(max-aspect-ratio: 7/10) and (max-width: 700px)'),movil=mq.matches,avif=true;
/* dónde está lo importante de cada escena; el recorte del móvil (.36 del ancho) está hecho con esta misma tabla */
var FOCO=[0,.815,6,.76,9,.60,12,.55,18,.61,21,.68,24,.71,30,.62,36,.55,42,.78,48,.76,54,.60,60,.80,78,.80,84,.79,90,.76,96,.76,102,.68,105,.67,109,.745,114,.755,120,.755,126,.68,132,.61,141,.62];
function foco(k){for(var i=0;i<FOCO.length-2;i+=2)if(k<=FOCO[i+2]){var t=(k-FOCO[i])/(FOCO[i+2]-FOCO[i]);t=t*t*(3-2*t);return FOCO[i+1]+(FOCO[i+3]-FOCO[i+1])*t}return .62}
function centro(j){return movil?Math.max(.18,Math.min(.82,foco(j/2))):.5}   // centro del recorte guardado
/* dónde va la escena: en el móvil ocupa el 76 % del alto y debajo está su reflejo; en el resto empieza bajo la barra de arriba, para que no
   la tape. SUBE: qué parte del recorte vertical se quita por arriba. Son las mismas medidas que .cine picture y .cine img en css/lx.css */
var ALTO=.76,BARRA=78,SUBE=.4;
function marco(ch){return movil?[0,ALTO]:[BARRA/ch,1-BARRA/ch]}
/* las esferas de paso: a y b son los fotogramas limpios de cada lado, p0 y p1 el tramo que ocupan, x, y, r dónde nace la esfera (en el
   cuadro, con el radio respecto al ancho) y e cuánto más lejos se ve al principio la escena nueva */
var PASO=[{a:180,b:186,p0:88,p1:94,x:.7725,y:.438,r:.141,cx:.70,cy:.47,e:1.7},{a:228,b:236,p0:113,p1:119,x:.771,y:.585,r:.224,cx:.771,cy:.585,e:1}];
PASO=PASO.filter(function(q){return K0<=q.a/2&&K1>=q.p1});PASO.forEach(function(q){q.p0=Math.max(q.p0,K0)});
function paso(x){for(var i=0;i<PASO.length;i++)if(x>PASO[i].p0&&x<PASO[i].p1)return PASO[i];return null}
function mezclado(j){return j>180&&j<186||j>228&&j<236}   // fotogramas con dos escenas a la vez: no se usan nunca
function lim(x){return x<K0?K0:x>K1?K1:x}
function reposo(x,d){var q=paso(x);if(q)return d>0?q.p1:q.p0;x=lim(d>0?Math.ceil(x-.06):Math.floor(x+.06));return mezclado(2*x)?(x<100?90:114):x}
var MAPA=[],ancla=[].slice.call(D.querySelectorAll('[data-f]')),vh=1;
function mapa(){vh=W.innerHeight;var y=W.scrollY,m=[[0,K0]],i,n;
  ancla.forEach(function(x){var r=x.getBoundingClientRect(),f=x.dataset.f.split(',').map(Number);if(!r.height)return;
    if(f.length>1){m.push([r.top+y-vh*.5,f[0]],[r.bottom+y-vh*.5,f[1]])}else m.push([r.top+y+Math.min(r.height,vh)/2-vh*.5,f[0]])});
  m.push([Math.max(1,H.scrollHeight-vh),K1]);m.forEach(function(a,i){if(i){a[0]=Math.max(a[0],m[i-1][0]+1);a[1]=Math.max(a[1],m[i-1][1])}});
  /* la velocidad de la película cambia poco a poco de una sección a otra, sin escalones */
  n=m.length;function v(i){return(m[i+1][1]-m[i][1])/(m[i+1][0]-m[i][0])}
  for(i=0;i<n;i++){var a=i?v(i-1):v(0),b=i<n-1?v(i):v(n-2);m[i][2]=a>0&&b>0?2*a*b/(a+b):0}MAPA=m}
function sitio(y){if(y<=0)return K0;for(var i=1;i<MAPA.length;i++)if(y<=MAPA[i][0]){var a=MAPA[i-1],b=MAPA[i],h=b[0]-a[0],t=Math.max(0,(y-a[0])/h),q=t*t,c=q*t;return a[1]*(2*c-3*q+1)+a[2]*h*(c-2*q+t)+b[1]*(3*q-2*c)+b[2]*h*(c-q)}return K1}

/* ---------- descarga: lo que se ve, lo que viene en el sentido del scroll y uno de cada seis pasos de toda la página ---------- */
var blob={},pide={},cola=[],enCurso=0,lento=/3g/.test(nc.effectiveType||'');
function tres(n){return('00'+n).slice(-3)}
function ruta(j,t){return avif?'/assets/v3/cine/'+(t||(movil?'p':'o'))+'-'+tres(j)+'.avif':'/assets/cine/f-'+tres(j+1)+'.webp'}
function ordena(){cola=[];var v={};(lento?[32,16]:[24,12]).forEach(function(s){for(var j=J0;j<=J1;j+=s)if(!v[j]&&!mezclado(j)){v[j]=1;cola.push(j)}});if(!v[J1])cola.push(J1)}
function baja(j){pide[j]=1;enCurso++;var mv=movil;
  fetch(ruta(j)).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){if(mv===movil)blob[j]=b;delete pide[j]},function(){pide[j]=2}).then(function(){enCurso--;sigueBajando();despierta()})}
function sigueBajando(){var c=Math.floor(p*2),b=c-(c&1),rap=Math.abs(vp)*2,s=lento||rap>40?4:2,tope=lento?3:movil?6:8,d=dir<0?-1:1,lej=lento?24:16+Math.min(56,rap),i;
  function va(j){if(enCurso<tope&&j>=J0&&j<=J1&&!mezclado(j)&&!blob[j]&&!pide[j])baja(j)}
  va(b);va(b+2);PASO.forEach(function(q){if(p>q.p0-9&&p<q.p1+9){va(q.a);va(q.b)}});
  for(i=s;i<=lej;i+=s)va(d>0?b+2+i:b-i);
  while(enCurso<tope&&cola.length)va(cola.shift());
  if(!lento&&rap<16&&U.modo==='completa')for(i=1;i<(movil?6:14);i+=2)va(d>0?b+i:b+2-i)}

/* ---------- estado: la película sigue al scroll como un muelle que frena sin rebotar ---------- */
var p=K0,vp=0,meta=K0,des=0,sAnt=K0,sen=1,dir=1,vel=0,ant=0,yAnt=W.scrollY,ultimo=0,raf=0,prox=0,parado=0,punt=[0,0],pun=[0,0],luz=[.5,.4],luzT=[.5,.4],fLuz=0,ultPun=-1e9,Z=0,t0=0;
function despierta(){if(!raf&&U.modo!=='fija'&&!D.hidden)raf=requestAnimationFrame(bucle)}
function mueve(){ultimo=performance.now();despierta()}
function avanza(n){var dt=Math.min(.05,Math.max(.001,(n-ant)/1000)),y=W.scrollY,v=(y-yAnt)/dt/vh,s=sitio(y),ds=s-sAnt,o,r;ant=n;yAnt=y;sAnt=s;
  if(ds){sen=ds>0?1:-1;if(des)des-=(des>0?1:-1)*Math.min(Math.abs(des),Math.abs(ds)*.6)}
  o=lim(Math.max(s+des,U.meta||0));if(U.golpe){vel=U.golpe;sen=U.golpe>0?1:-1;U.golpe=0}
  /* al parar: sigue un poco en el mismo sentido hasta un fotograma entero, o hasta salir de la esfera de paso */
  if(n-ultimo>130){if(!parado){parado=1;r=reposo(o,sen);if(U.meta&&U.meta>=s+des)U.meta=r;else des=r-s;o=r}}else parado=0;
  meta=o;var a=p,x=p-meta,om=movil?15:10;if(parado)om=Math.max(5,Math.min(om,x?Math.abs(vp/x):0));var e=Math.exp(-om*dt),c=(vp+om*x)*dt;p=lim(meta+(x+c)*e);vp=(vp-om*c)*e;if(Math.abs(p-meta)<.003&&Math.abs(vp)<.03){p=meta;vp=0}if(W.LXdebug&&U.fuerza!=null){p=meta=U.fuerza;vp=0}if(p!==a)dir=p>a?1:-1;
  vel+=(Math.max(-1,Math.min(1,v*.11))-vel)*(1-Math.exp(-dt*7));if(Math.abs(vel)<.002)vel=0;U.p=p;U.vel=vel;return dt}

/* ================= versión completa: WebGL2 ================= */
var VS='#version 300 es\nin vec2 q;out vec2 v;void main(){v=vec2(q.x*.5+.5,.5-q.y*.5);gl_Position=vec4(q,0.,1.);}';
/* C recorte (ancho, alto, x, y) · Q centro del recorte guardado de A, B y G, y su ancho · P paralaje y luz · E velocidad, tiempo, entrada, luz ·
   F fotograma, avance, cruce, mapa (0 no hay, 1 o 2 fotogramas de salto) · J paso de A, paso de G, G en reposo, qué lado de la esfera lleva el movimiento ·
   O esfera de paso: centro, radio, avance · S acercamiento de fuera, escala de dentro, centro de la escena nueva · I tamaño de la imagen, alto de la escena, aparición */
var FS='#version 300 es\nprecision highp float;in vec2 v;out vec4 o;uniform sampler2D A,B,M,G,H;uniform vec4 C,Q,P,E,F,J,O,S,I,K,V,W,L[14];uniform vec2 Y;uniform int N;uniform float ra,lod;vec3 g;'+
'float tr(float x){x=(x*255.-128.)/127.;return sign(x)*x*x*.15;}'+
'float ba(vec2 u,float c,float r){vec2 q=clamp(u,vec2(.006,.011),vec2(.994,.989));return textureLod(M,(vec2(c,r)+q)/vec2(24.,30.),0.).r;}'+
'vec2 fl(vec2 u,float j){float b=floor(j/48.),i=j-48.*b,c=mod(i,24.),r=5.*b+floor(i/24.);return vec2(tr(ba(u,c,r)),tr(ba(u,c,r+2.)));}'+
'float pr(vec2 u,float k){float b=floor(k/24.);return ba(u,k-24.*b,5.*b+4.);}'+
/* ampliación bicúbica: conserva los bordes finos, que la normal emborrona */
'vec3 cr(sampler2D s,vec2 u){vec2 p=u*I.xy,c=floor(p-.5)+.5,f=p-c,f2=f*f,f3=f2*f,w0=f2-.5*(f3+f),w1=1.5*f3-2.5*f2+1.,w3=.5*(f3-f2),w2=1.-w0-w1-w3,w=w1+w2,a=(c-1.)/I.xy,b=(c+w2/w)/I.xy,d=(c+2.)/I.xy;float m=w.x*w.y;vec4 k=vec4(w.x*w0.y,w0.x*w.y,w3.x*w.y,w.x*w3.y);'+
'return max((textureLod(s,b,0.).rgb*m+textureLod(s,vec2(b.x,a.y),0.).rgb*k.x+textureLod(s,vec2(a.x,b.y),0.).rgb*k.y+textureLod(s,vec2(d.x,b.y),0.).rgb*k.z+textureLod(s,vec2(b.x,d.y),0.).rgb*k.w)/(m+k.x+k.y+k.z+k.w),0.);}'+
/* fuera del cuadro la imagen se refleja (si no, el borde se estira en rayas) y se desenfoca enseguida, como el canto de un cristal */
'vec3 pe(sampler2D s,vec2 u,float c,float l){u.x=(u.x-c)/Q.w+.5;vec2 z=abs(u-.5)-.5;l+=clamp((max(z.x,z.y)-.012)*70.,0.,5.);u=1.-abs(1.-abs(u));return l<.25?cr(s,u):textureLod(s,u,l-.35).rgb;}'+
/* un solo fotograma por punto: A desplazado hasta la mitad del camino y B desde ahí, con un cruce corto (F.z) */
'vec3 uno(vec2 u,float l){vec2 f=vec2(0.);if(F.w>.5&&F.y>0.){f=fl(u,F.x);if(F.w>1.5)f+=fl(u,F.x+1.);}vec3 a=vec3(0.);if(F.z<1.)a=pe(A,u-F.y*f,Q.x,l);if(F.z<=0.)return a;vec3 b=pe(B,u+(1.-F.y)*f,Q.y,l);return mix(a,b,F.z);}'+
/* de la pantalla al cuadro de la película, con el reflejo del agua por debajo de I.z */
'vec3 ve(vec2 s,bool par,float l){float y=(s.y-W.y)/I.z,r=max(0.,y-1.);if(r>0.){y=1.-r*1.05;s.x+=sin(y*78.+E.y*.9069+sin(s.x*6.+E.y*.4534)*1.3)*.0042*min(1.,r*9.)*(1.+r*4.);}'+
'vec2 u=C.zw+vec2(s.x,y)*C.xy;if(F.w>-.5){float z=par?mix(pr(u,floor(J.x)),pr(u,floor(J.x)+1.),fract(J.x)):pr(u,J.y);u+=P.xy*(z-.42)*C.xy*vec2(.026,.020);}vec3 c;'+
'if(par){c=uno(u,l);if(J.z>.001)c=mix(c,textureLod(G,1.-abs(1.-abs(u)),max(0.,l+.235)).rgb,J.z);g=mix(textureLod(A,vec2((u.x-Q.x)/Q.w+.5,u.y),5.5).rgb,textureLod(B,vec2((u.x-Q.y)/Q.w+.5,u.y),5.5).rgb,F.y);}'+
'else{c=pe(G,u,Q.z,l);g=textureLod(G,vec2((u.x-Q.z)/Q.w+.5,u.y),5.5).rgb;}return c*(1.-.10*min(1.,r*40.));}'+
'float az(vec2 s){vec3 q=fract(vec3(s.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}'+
/* luz de día: la misma cuenta que --dia y .cine::after en css/lx.css, para que la foto y la película casen */
'vec3 dia(vec3 c){return mix(clamp(mat3(0.9297,0.0559,0.1113,0.2588,1.0605,0.1736,-0.0336,0.0386,0.8701)*c-0.0500,0.,1.),vec3(.847,.78,.733),.1);}'+
'vec3 noche(vec3 c){c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.25);return c*c*vec3(.50,.43,.41)+c*vec3(.10,.080,.073)+vec3(.060,.042,.034);}'+
'void main(){vec2 s=v;float le=0.,bo=0.,so=0.;'+
'for(int i=0;i<N;i++){vec4 l=L[i];vec2 d=(v-l.xy)*vec2(ra,1.);float r=length(d)/l.z;if(r<1.){float r2=r*r;vec2 n=l.xy+(v-l.xy)*(.60+.62*r2*r2);s=mix(s,n,l.w);le=l.w;bo=pow(r,5.)*l.w;so=(d.y/l.z*.5+.5)*l.w;}}'+
'float l=lod+le*.6,en=0.,e=9.;vec3 c;bool pf=J.w<1.5;'+
'if(O.z>0.){e=length((s-O.xy)*vec2(ra,1.))/O.z;float x=max(e-1.,0.),t=1.-O.w,q=I.w*t;en=1.-smoothstep(1.-.0016/O.z,1.+.0016/O.z,e);c=vec3(0.);vec3 h=vec3(0.);'+
/* fuera: la escena de la que se sale se acerca y su luz se curva alrededor de la esfera; dentro: la escena a la que se entra */
'if(en*I.w<1.){c=ve(O.xy+(s-O.xy)/S.x*(1.-.24*q*exp(-x*3.2)),pf,l);h=g;}if(en*I.w>0.){vec2 n=mix(S.zw,O.xy,O.w)+(s-O.xy)*S.y*(1.+.5*t*pow(min(e,1.),7.));vec3 i=ve(n,!pf,l);c=mix(c,i,en*I.w);h=mix(h,g,en*I.w);}g=h;}'+
'else c=ve(s,true,l);'+
/* n: 0 de día, 1 de noche; Y es la altura del horizonte y lo que tarda en anochecer */
'float n=smoothstep(Y.x,Y.x+Y.y,v.y);c=n<.001?dia(c):n>.999?noche(c):mix(dia(c),noche(c),n);c+=max(g-.55,0.)*mix(vec3(.09),vec3(.26,.22,.205),n);'+
'if(O.z>0.){float k=I.w*smoothstep(0.,.25,1.-O.w),x=(e-1.)*O.z;c*=1.-.22*k*smoothstep(.80,1.,e)*en;c+=vec3(1.,.965,.93)*k*(exp(-x*x*52000.)*.75+exp(-abs(x)*30.)*(e<1.?.20:.30));vec2 d=(s-O.xy)*vec2(ra,1.)/O.z;c+=vec3(1.,.98,.96)*k*.34*exp(-pow(length(d)-.86,2.)*420.)*smoothstep(.72,1.,dot(normalize(d+1e-5),vec2(-.62,-.78)));}'+
'float hz=(v.y-Y.x-Y.y*.42)/(Y.y*.55);c+=vec3(.15,.090,.088)*exp(-hz*hz)*.6;'+
'float dl=length((v-P.zw)*vec2(ra,1.));c+=mix(vec3(.10,.096,.092),c*vec3(.42,.36,.34),n)*exp(-dl*dl*9.)*E.w;'+
'float mx=max(c.r,max(c.g,c.b));if(mx>.93){float y=.93+.07*(1.-exp(-(mx-.93)*10.));c*=y/mx;}'+
/* detrás de las letras sube el tono de fondo (V: hasta dónde y cuánto) y el dibujo de la película se conserva encima, con las sombras más suaves y,
   donde la letra es pequeña, con menos contraste (W: sombras, dónde empieza la escena, cuánto se calma) */
'vec2 hs=textureLod(H,v,0.).rg*(1.-n);float mt=hs.x*V.w;if(mt>.004){vec3 b=dia(g),t=b-V.rgb,d=(c-b)*(1.-W.z*hs.y);t=V.rgb+.5*(t+sqrt(t*t+.004));c=mix(c,max(t+mix(d*W.x,d*(1.-t)/max(1.-b,.05),smoothstep(-.04,.04,d)),V.rgb*.82),mt);}'+
'c*=1.-le*mix(.02,.13,n);c+=vec3(1.,.94,.91)*bo*.24+vec3(1.,.97,.95)*le*pow(1.-so,3.)*.12;'+
'vec2 vi=v-.5;c*=1.-dot(vi,vi)*mix(.05,.42,n);'+
'if(K.w>.001){vec2 kd=(v-K.xy)*vec2(ra,1.)/K.z;c=mix(c,mix(mix(c,vec3(.930,.876,.842),.66),c*vec3(.30,.25,.23),n),K.w*exp(-dot(kd,kd)));}'+
'if(E.z<1.){float d=length((v-K.xy)*vec2(ra,1.)),r=E.z*E.z*(ra+1.3)*.72;float a=1.-smoothstep(r*.72,r+.001,d);c=mix(vec3(.851,.773,.725)+vec3(.070,.085,.092)*exp(-d*d*4.5),c,a);c+=vec3(1.)*exp(-pow((d-r*.9)*9.,2.))*.30*smoothstep(0.,.12,E.z)*(1.-E.z);}'+
'c+=(az(gl_FragCoord.xy+fract(E.y)*61.)-.5)*.012;o=vec4(c,1.);}';
var VP='#version 300 es\nin vec2 q;in vec4 s;in vec3 h;uniform vec2 R,P,Y;uniform float T,Z,V;uniform vec4 X;out vec2 c;out vec4 k;out float w;'+
'void main(){float z=fract(s.z-Z*(.6+.8*s.w));vec2 a=s.xy*(.36/(.10+z*.9));a+=P*vec2(-.10,.08)*(1.-z);float al=smoothstep(1.,.72,z)*smoothstep(0.,.10,z);float ta=mix(.8,2.5,s.w*s.w*s.w)*(.55+.75*(1.-z));'+
'float m=smoothstep(h.z*.45,h.z*.45+.55,X.w);vec2 b=X.xy+h.xy*X.z*vec2(R.y/R.x,1.);b+=vec2(sin(T*1.1+s.z*40.),cos(T*.9+s.w*40.))*.004;vec2 pos=mix(a,b,m);pos.y=mix(a.y,b.y,m);'+
'float bri=.55+.45*sin(T*(.6+s.w*1.8)+s.z*60.);al=mix(al*bri*(.30+.45*min(1.,abs(V)*7.)),.55+.45*bri,m);ta=mix(ta,mix(.9,2.2,s.w),m);'+
'vec2 dn=normalize(a*vec2(R.x/R.y,1.)+1e-4);float es=1.+abs(V)*34.*(1.-z)*(1.-m);vec2 g=q*ta*3.;g.x*=es;vec2 of=dn*g.x+vec2(-dn.y,dn.x)*g.y;'+
/* de noche brillan (suman luz); de día son polvo de nácar, y la X se dibuja en espresso, que se ve sobre claro */
'float ny=smoothstep(Y.x,Y.x+Y.y,.5-pos.y*.5);vec3 kn=s.w>.64?vec3(1.,.83,.77):s.w>.14?vec3(1.,.91,.86):vec3(1.,.97,.94),kd=mix(s.w>.42?vec3(1.,.99,.98):vec3(1.,.93,.88),vec3(.20,.125,.09),m);'+
'w=1.-ny;c=q;k=vec4(mix(kd,kn,ny),al/(1.+abs(V)*3.));gl_Position=vec4(pos+of*2./R,0.,1.);}';
var FP='#version 300 es\nprecision mediump float;in vec2 c;in vec4 k;in float w;out vec4 o;void main(){float d=dot(c,c);if(d>1.)discard;float a=min(1.,(exp(-d*9.)+exp(-d*2.6)*.16*(1.-d))*k.a);o=vec4(k.rgb*a,a*w);}';
/* los dos trazos de la X del logotipo: x, y, grosor */
var EQ=[-.915,-.297,0,-.832,-.361,.011,-.73,-.405,.022,-.632,-.422,.034,-.523,-.416,.049,-.427,-.388,.063,-.337,-.342,.076,-.246,-.277,.087,-.171,-.208,.095,-.101,-.134,.099,-.028,-.049,.1,.038,.032,.099,.112,.12,.097,.183,.197,.093,.258,.268,.086,.345,.334,.077,.432,.382,.066,.526,.413,.053,.634,.425,.037,.733,.412,.023,.836,.369,.011,.92,.302,0,-1.076,.306,0,-.987,.373,.01,-.878,.419,.02,-.773,.437,.031,-.657,.431,.042,-.556,.404,.052,-.459,.36,.061,-.359,.297,.07,-.273,.228,.076,-.192,.154,.081,-.109,.068,.083,-.035,-.012,.084,.044,-.101,.082,.116,-.183,.079,.19,-.262,.074,.275,-.346,.067,.357,-.417,.059,.445,-.479,.049,.549,-.532,.037,.651,-.563,.026,.767,-.572,.013,.878,-.554,0];
var gl,pF,pP,uF={},uP={},T={},libres=[],haciendo={},nh=0,fallos=0,pend=[],TF,trozo={},fija={k:-1,m:0,t:null,pide:-1},w=1,h=1,R=1,esc=1,lodB=0,nP=0,vaF,vaP,X={m:0,t:0,x:0,y:0,s:.5},entrada=1,tE=0,lentes=[],eqs=[],fw,fh,cierre=D.querySelector('.fi:not(.cto)');
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
function prog(a,b){var r=gl.createProgram();gl.attachShader(r,sh(gl.VERTEX_SHADER,a));gl.attachShader(r,sh(gl.FRAGMENT_SHADER,b));gl.linkProgram(r);return r}
function usa(r,u,n){if(!gl.getProgramParameter(r,gl.LINK_STATUS)){if(W.LXdebug)console.error(gl.getProgramInfoLog(r),gl.getShaderInfoLog(gl.getAttachedShaders(r)[0]),gl.getShaderInfoLog(gl.getAttachedShaders(r)[1]));return null}n.split(' ').forEach(function(x){u[x]=gl.getUniformLocation(r,x)});return r}
function textura(a,b){var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);if(a)gl.texStorage2D(gl.TEXTURE_2D,Math.floor(Math.log2(Math.max(a,b)))+1,gl.RGBA8,a,b);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,a?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);return t}
/* los bloques con letras puestas directamente sobre la película (los que van en una tarjeta o en un botón ya tienen su fondo) */
function escritos(){var v=[];[].forEach.call(D.querySelectorAll(':is(.po,.ph,.pn,.ob-e,.cto,.s.a,.an)'),function(s){var t=D.createTreeWalker(s,4),n,e,x,b,c;
    while(n=t.nextNode()){if(!/\S/.test(n.nodeValue)||n.parentElement.closest('.ob-l'))continue;b=null;for(e=n.parentElement;e&&e!==s;e=e.parentElement){if(e===b)continue;c=getComputedStyle(e);x=/rgba\(.*,\s*([\d.]+)\)/.exec(c.backgroundColor);if(c.backgroundImage!=='none'||!x||+x[1]>.4){b=null;break}if(!b&&!/^inline/.test(c.display))b=e;if(v.indexOf(e)>=0){b=null;break}}
      if(b){v.push(b);s.classList.add('nt')}}});return v.concat([].slice.call(D.querySelectorAll('.nt .ob-f')))}   // la ficha de las esferas se rellena después
/* dónde están esas letras en la pantalla, renglón a renglón: una rejilla pequeña, con el borde muy ancho para que no se note */
var RX=48,RY=48,rej=new Uint8Array(RX*RY*2),rf=new Float32Array(RX*RY*2),TR,tex=[];
function renglones(e,r,n){var g=D.createRange(),o=[];g.selectNodeContents(e);[].forEach.call(g.getClientRects(),function(x){if(x.width>4&&x.height>4&&x.height<r.height*2+9)o.push([x.left-r.left,x.top-r.top,x.width,x.height])});return e.LXq={w:r.width,h:r.height,t:n,r:o,p:parseFloat(getComputedStyle(e).fontSize)<27}}
/* el borde es más ancho por la izquierda y más corto por la derecha, que es donde está lo importante de la escena */
function letras(cw,ch,n){rf.fill(0);var iz=movil?80:280,de=movil?80:170,ve=movil?90:200,mx=cw/RX,my=ch/RY;tex.forEach(function(e){if(!e.LXv)return;var r=e.getBoundingClientRect(),q=e.LXq;if(r.width<9||r.bottom<-ve||r.top>ch+ve)return;
    if(!q||Math.abs(q.w-r.width)>1||Math.abs(q.h-r.height)>1||n-q.t>700)q=renglones(e,r,n);
    q.r.forEach(function(k){var l=r.left+k[0],t=r.top+k[1],d=l+k[2],b=t+k[3],x,y,dx,dy,a,i,x0=Math.max(0,Math.floor((l-iz)/mx)),x1=Math.min(RX-1,(d+de)/mx),y1=Math.min(RY-1,(b+ve)/my);
      for(y=Math.max(0,Math.floor((t-ve)/my));y<=y1;y++){a=(y+.5)*my;dy=(a<t?t-a:a>b?a-b:0)/ve;if(dy>=1)continue;
        for(x=x0;x<=x1;x++){a=(x+.5)*mx;dx=a<l?(l-a)/iz:a>d?(a-d)/de:0;a=1-Math.sqrt(dx*dx+dy*dy);if(a<=0)continue;a=a*a*(3-2*a)*255;i=2*(y*RX+x);if(a>rf[i])rf[i]=a;if(q.p&&a>rf[i+1])rf[i+1]=a}}})});
  /* se difumina en las dos direcciones para que no queden esquinas */
  for(var v=0;v<6;v++)for(var s=v&1?2:RX*2,m=v&1?RX:RY,o=v&1?RY:RX,z=v&1?RX*2:2,c=0;c<o;c++)for(var e=0;e<2;e++){var i=c*z+e,a=rf[i],b=a,k;for(k=0;k<m;k++,i+=s){var d=k<m-1?rf[i+s]:b;rf[i]=(a+2*b+d)/4;a=b;b=d}}
  rej.set(rf)}
function sube(t,b){gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,b);gl.generateMipmap(gl.TEXTURE_2D);if(b.close)b.close()}
/* los fotogramas se abren en segundo plano, para que la página no dé tirones */
var OB=[],espera={},turno=0;
function directo(b){return createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}).catch(function(){return createImageBitmap(b)})}
function obreros(){try{var u=URL.createObjectURL(new Blob(["onmessage=function(e){var d=e.data;createImageBitmap(d.b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}).catch(function(){return createImageBitmap(d.b)}).then(function(m){postMessage({n:d.n,m:m},[m])},function(){postMessage({n:d.n})})}"],{type:'text/javascript'}));
  for(var i=0;i<2;i++){var o=new Worker(u);o.onmessage=function(e){var f=espera[e.data.n];delete espera[e.data.n];if(f)f(e.data.m)};o.onerror=function(){OB=[];for(var n in espera){var f=espera[n];delete espera[n];f()}};OB.push(o)}}catch(e){OB=[]}}
function mapaBits(b){return new Promise(function(si,no){if(!OB.length){directo(b).then(si,no);return}var n=++turno;espera[n]=function(m){if(m)si(m);else directo(b).then(si,no)};OB[n%OB.length].postMessage({n:n,b:b})})}
/* llama a fin(true) cuando la versión completa está lista, o a fin(false) si este equipo no puede con ella */
function prepara(fin){try{gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:true})}catch(e){}
  if(!gl||!W.createImageBitmap||!avif)return fin(false);
  /* sin tarjeta gráfica (la imita el procesador) la versión completa bloquearía la página */
  var ri=gl.getExtension('WEBGL_debug_renderer_info');if(!W.LXdebug&&/swiftshader|llvmpipe|softpipe|software|basic render/i.test(gl.getParameter(ri?ri.UNMASKED_RENDERER_WEBGL:gl.RENDERER)))return fin(false);
  /* la tarjeta gráfica prepara los programas por su cuenta; preguntar antes de tiempo dejaría la página parada */
  pF=prog(VS,FS);pP=prog(VP,FP);var ex=gl.getExtension('KHR_parallel_shader_compile'),n=0;
  (function va(){if(ex&&n++<250&&!gl.isContextLost()&&!(gl.getProgramParameter(pF,ex.COMPLETION_STATUS_KHR)&&gl.getProgramParameter(pP,ex.COMPLETION_STATUS_KHR)))setTimeout(va,16);else fin(monta())})()}
function monta(){pF=usa(pF,uF,'A B M G H C Q P E F J O S I V W Y L K N ra lod');pP=usa(pP,uP,'R P Y T Z V X');if(!pF||!pP)return false;
  var bq=gl.createBuffer();vaF=gl.createVertexArray();gl.bindVertexArray(vaF);gl.bindBuffer(gl.ARRAY_BUFFER,bq);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);var l=gl.getAttribLocation(pF,'q');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  /* estrellas */
  var x=7;function az(){x=(x*16807)%2147483647;return x/2147483647}
  nP=movil?750:1700;var d=[];for(var i=0;i<nP;i++){var tr=az()<.5?0:66,q=az()*21,j=Math.floor(q),f=q-j,a=tr+j*3,b=a+3,an=az()*6.283,g=Math.sqrt(az()),r=(EQ[a+2]+(EQ[b+2]-EQ[a+2])*f)*g;
    d.push(az()*2-1,az()*2-1,az(),az(),EQ[a]+(EQ[b]-EQ[a])*f+Math.cos(an)*r,-(EQ[a+1]+(EQ[b+1]-EQ[a+1])*f)+Math.sin(an)*r,az())}
  vaP=gl.createVertexArray();gl.bindVertexArray(vaP);var bc=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bc);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);l=gl.getAttribLocation(pP,'q');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  var bp=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bp);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STATIC_DRAW);[['s',4,0],['h',3,16]].forEach(function(a){l=gl.getAttribLocation(pP,a[0]);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,a[1],gl.FLOAT,false,28,a[2]);gl.vertexAttribDivisor(l,1)});
  obreros();fotos();
  gl.useProgram(pF);['A','B','M','G'].forEach(function(n,i){gl.uniform1i(uF[n],i)});gl.uniform1i(uF.H,5);TR=textura();gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.RG8,RX,RY,0,gl.RG,gl.UNSIGNED_BYTE,rej);
  /* mapa de movimiento y profundidad: 6 trozos de 24 pasos; cada página baja solo los suyos */
  TF=textura();gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,3072,2160,0,gl.RED,gl.UNSIGNED_BYTE,new Uint8Array(3072*2160).fill(128));
  var ts=[],c=Math.floor(p/24);for(i=Math.floor(K0/24);i<=Math.min(5,Math.floor(K1/24));i++)ts.push(i);ts.sort(function(a,b){return Math.abs(a-c)-Math.abs(b-c)});
  (function otro(){var c=ts.shift();if(c===undefined||!gl)return;fetch('/assets/v3/cine/mov-'+c+'.avif').then(function(r){if(!r.ok)throw 0;return r.blob()}).then(mapaBits).then(function(b){if(!gl)return;gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,TF);gl.texSubImage2D(gl.TEXTURE_2D,0,0,360*c,gl.RED,gl.UNSIGNED_BYTE,b);trozo[c]=1;mueve0()}).catch(function(){}).then(otro)})();
  cv.addEventListener('webglcontextlost',function(e){e.preventDefault();if(gl){rinde(1);mueve()}});   // si el equipo le quita la tarjeta gráfica, sigue con la sencilla
  return true}
function fotos(){Object.keys(T).forEach(function(k){gl.deleteTexture(T[k])});libres.forEach(function(t){gl.deleteTexture(t)});T={};libres=[];haciendo={};pend=[];fw=movil?1152:2560;fh=movil?1800:1440;
  /* cuántos fotogramas guarda abiertos: menos en equipos con poca memoria y en un móvil tumbado, que usa los grandes */
  for(var i=0,n=!movil&&Math.min(screen.width,screen.height)<700?5:navigator.deviceMemory<4?6:8;i<n;i++)libres.push(textura(fw,fh));if(fija.t)gl.deleteTexture(fija.t);fija={k:-1,m:0,t:null,pide:-1}}
function talla(){var cw=cine.clientWidth,ch=cine.clientHeight,al,b;R=Math.min(W.devicePixelRatio||1,movil?3:2,Math.sqrt((movil?3.4e6:8.3e6)/(cw*ch)))*esc;w=Math.round(cw*R);h=Math.round(ch*R);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  al=h*marco(ch)[1];b=w/al<fw/fh?al:w*fh/fw;lodB=Math.max(0,Math.log2(fh*.985/b))}
function quiero(j,urge){if(T[j]||haciendo[j]||!blob[j]||nh>(urge?5:2))return;haciendo[j]=1;nh++;var mv=movil;mapaBits(blob[j]).then(function(b){fallos=-1;if(mv===movil&&gl)pend.push([j,b]);else if(b.close)b.close()},function(){if(fallos>=0&&++fallos>3&&gl){rinde(1);mueve()}}).then(function(){nh--;delete haciendo[j];despierta()})}
function lejos(j){var q=paso(p);return q&&(j===q.a||j===q.b)?-1:Math.abs(j-p*2-dir*1.5)}
function coloca(tope){var n=0;while(pend.length&&n<tope){var a=pend.shift(),j=a[0],t,q,l=-2;if(T[j]){a[1].close();continue}t=libres.pop();if(!t){for(var i in T){var d=lejos(+i);if(d>l){l=d;q=i}}if(lejos(j)>=l){a[1].close();continue}t=T[q];delete T[q]}n++;sube(t,a[1]);T[j]=t}}
function cerca(x){var b=-1,l=1e9;for(var j in T){var d=Math.abs(j-x);if(d<l){l=d;b=+j}}return b}
/* los dos fotogramas entre los que cae x, lo avanzado entre ellos y cuántos hay de uno a otro */
function pareja(x){var a=Math.floor(x+1e-3),t=x-a,b;if(t<.01)t=0;if(T[a]&&(!t||T[a+1]))return[a,t?a+1:a,t,1];b=a-(a&1);t=(x-b)/2;if(T[b]&&T[b+2])return[b,b+2,t,2];b=cerca(x);return b<0?null:[b,b,0,1]}
/* en pantallas muy grandes, al parar entra el mismo fotograma en 4K */
function quieta(n,dt){var k=Math.round(p),ok=!movil&&!lento&&p===k&&Math.abs(vel)<.04&&n-ultimo>260&&!paso(p)&&T[2*k];
  if(ok&&fija.k!==k&&fija.pide!==k&&Math.max(w/fw,h/fh)>1.1){fija.pide=k;fetch(ruta(k,'g')).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(mapaBits).then(function(b){if(fija.pide!==k||movil||!gl){b.close();return}if(!fija.t)fija.t=textura(b.width,b.height);sube(fija.t,b);fija.k=k;fija.m=0;fija.pide=-1;mueve0()}).catch(function(){})}
  var s=ok&&fija.k===k?1:0;fija.m+=(s-fija.m)*(1-Math.exp(-dt*(s?6:22)));if(fija.m<.004&&!s)fija.m=0}
function mueve0(){prox=0;despierta()}
function sm(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
function pinta(n,dt){var x=p*2,a=Math.floor(x+1e-3),b=a-(a&1),q=paso(p),d=dir<0?-1:1,rap=Math.abs(vp)*2,par,G=-1,lado=1,i,j;
  if(q&&x>q.a&&x<q.b){quiero(q.a,1);quiero(q.b,1);quiero(d>0?q.b+2:q.a-2)}
  else{quiero(b,1);if(x>b)quiero(b+2,1);if(rap<30){quiero(a,1);if(x>a)quiero(a+1,1)}if(q)quiero(x<=q.a?q.b:q.a,1);for(i=1;i<7;i++){j=d>0?a+1+i:a-i;if(!(j&1&&rap>16))quiero(j)}}
  coloca(T[b]||T[a]?1:3);
  if(q){if(x>=q.b){par=pareja(x);G=q.a;lado=2}else{par=x<=q.a?pareja(x):T[q.a]?[q.a,q.a,0,1]:null;G=q.b}if(!par||!T[G]||(lado<2?par[1]>q.a:par[0]<q.b))q=null}
  if(!q){par=pareja(x);lado=1}if(!par)return false;
  var i0=par[0],i1=par[1],t=par[2],fA=centro(i0),fB=centro(i1),ff=foco(i0/2)+(foco(i1/2)-foco(i0/2))*t,a2=w/h,mc=marco(cine.clientHeight),y0=mc[0],hf=mc[1],cw=movil?.36:1,c=fw/fh,bx=a2/hf,sx=(bx<c?bx/c:1)*cw*.985,sy=(bx<c?1:c/bx)*.985,su=(1-sy)*(movil?.5:SUBE),cx=movil?fA+(fB-fA)*t:sx>.96?.5:Math.max(sx/2+.005,Math.min(1-sx/2-.005,ff));
  quieta(n,dt);var tm=(n-t0)/1000,O=[0,0,0,0],S=[1,1,0,0],ap=1;
  if(q){var av=(p-q.p0)/(q.p1-q.p0),e=sm(.14,1,av),ox=(q.x-cx+sx/2)/sx,oy=y0+(q.y-su)/sy*hf,r0=q.r/sx*a2,rf=1.04*Math.sqrt(Math.pow(Math.max(ox,1-ox)*a2,2)+Math.pow(Math.max(oy,1-oy),2)),z=q.e>1&&movil?1.2:q.e;
    ap=sm(0,.20,av);O=[ox,oy,r0*Math.pow(rf/r0,e),e];S=[1+.9*e,Math.pow(z,1-e),z>1?(movil?.5:(q.cx-cx+sx/2)/sx):ox,z>1?y0+(q.cy-su)/sy*hf:oy];fija.m=0}
  letras(cine.clientWidth,cine.clientHeight,n);gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,TR);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,RX,RY,gl.RG,gl.UNSIGNED_BYTE,rej);gl.viewport(0,0,w,h);gl.disable(gl.BLEND);gl.useProgram(pF);gl.uniform4fv(uF.V,W.LXVE||[.71,.642,.598,.95]);gl.uniform4f(uF.W,.42,marco(cine.clientHeight)[0],W.LXVR==null?.45:W.LXVR,0);gl.bindVertexArray(vaF);
  [T[i0],T[i1],TF,q?T[G]:fija.t||T[i0]].forEach(function(x,i){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x)});
  gl.uniform4f(uF.C,sx,sy,cx-sx/2,su);gl.uniform4f(uF.Q,fA,fB,q?centro(G):.5,cw);gl.uniform4f(uF.P,pun[0],pun[1],luz[0],luz[1]);gl.uniform4f(uF.E,vel,tm%97,entrada,fLuz);
  gl.uniform4f(uF.F,i0,t,sm(.30,.70,t),t&&trozo[Math.floor(i0/48)]?par[3]:0);gl.uniform4f(uF.J,(i0+(i1-i0)*t)/2,q?G/2:0,fija.k===i0/2&&!t?fija.m:0,lado);gl.uniform4fv(uF.O,O);gl.uniform4fv(uF.S,S);gl.uniform4f(uF.I,fw,fh,hf,ap);
  var hy=cierre?cierre.getBoundingClientRect().top/cine.clientHeight:9,ho=Math.min(.24,190/cine.clientHeight);gl.uniform2f(uF.Y,hy,ho);gl.uniform1f(uF.ra,a2);gl.uniform1f(uF.lod,lodB);
  var ls=U.lentes.concat(lentes),nl=Math.min(14,ls.length),fl=new Float32Array(56),ch=cine.clientHeight,cwi=cine.clientWidth,fv=1-Math.min(1,Math.abs(vel)*5);for(i=0;i<nl;i++){fl[i*4]=ls[i][0]/cwi;fl[i*4+1]=ls[i][1]/ch;fl[i*4+2]=ls[i][2]/ch;fl[i*4+3]=ls[i][3]*(ls[i][4]?1:fv)}gl.uniform4fv(uF.L,fl);gl.uniform1i(uF.N,nl);gl.uniform4f(uF.K,X.x*.5+.5,.5-X.y*.5,Math.max(.05,X.s*.62),entrada<1?0:X.m*.92);
  gl.drawArrays(gl.TRIANGLES,0,3);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.useProgram(pP);gl.bindVertexArray(vaP);gl.uniform2f(uP.Y,hy,ho);gl.uniform2f(uP.R,w/R,h/R);gl.uniform2f(uP.P,pun[0],pun[1]);gl.uniform1f(uP.T,tm);gl.uniform1f(uP.Z,Z%1000);gl.uniform1f(uP.V,vel+(entrada<1?Math.sin(Math.PI*Math.min(1,entrada*1.15))*.75:0));gl.uniform4f(uP.X,X.x,X.y,X.s,X.m);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,nP);
  if(W.LXdebug)U.ahora={par:par,G:G,q:q?1:0,O:O,w:w,h:h,lod:lodB,T:Object.keys(T).join(),esc:esc};
  return true}
/* la X de estrellas: al entrar por primera vez y en el cierre de cada página */
function equis(dt,n){var i,r,q=null,v=0;if(entrada<1){tE+=dt;entrada=tE<.55?0:Math.min(1,(tE-.55)/1.25);X.x=movil?0:.40;X.y=movil?.46:.10;X.s=movil?.42:.62;X.m=tE<.5?Math.min(1,.35+tE*1.6):Math.max(0,1-(tE-.5)/.55);return}
  for(i=0;i<eqs.length;i++)if(eqs[i].v){r=eqs[i].e.getBoundingClientRect();q=r;v=Math.max(0,Math.min(1,(vh*.92-r.top)/(vh*.62)))}
  if(q){X.x=(q.left+q.width/2)/cine.clientWidth*2-1;X.y=1-(q.top+q.height/2)/cine.clientHeight*2;X.s=q.width/cine.clientHeight}X.m+=((q?v:0)-X.m)*(1-Math.exp(-dt*3.2));if(X.m<.002)X.m=0}
function mira(){if(!W.IntersectionObserver)return;var io=new IntersectionObserver(function(es){es.forEach(function(x){x.target.LXv=x.isIntersecting});despierta()},{rootMargin:'10% 0px'});
  [].forEach.call(D.querySelectorAll('[data-lente]'),function(x){io.observe(x);lst.push(x)});
  function lee(){tex=tex.filter(function(e){return e.isConnected||io.unobserve(e)});escritos().forEach(function(x){if(tex.indexOf(x)<0){io.observe(x);tex.push(x)}});despierta()}lee();
  /* el diagnóstico y las pruebas cambian de pregunta sin cambiar de página: se vuelve a mirar dónde hay letras */
  if(W.MutationObserver)[].forEach.call(D.querySelectorAll('.an'),function(s){var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(lee,40)}).observe(s,{childList:true,subtree:true})});
  [].forEach.call(D.querySelectorAll('[data-equis]'),function(x){var o={e:x,get v(){return x.LXv}};eqs.push(o);io.observe(x)})}
var lst=[];
function mideLentes(){lentes=[];for(var i=0;i<lst.length;i++)if(lst[i].LXv){var r=lst[i].getBoundingClientRect(),e=+(lst[i].dataset.lente||.7);if(r.width)lentes.push([r.left+r.width/2,r.top+r.height/2,r.width*e/2,+getComputedStyle(lst[i]).opacity,1])}}
/* si el equipo va justo, baja la resolución. Un navegador en ahorro de batería dibuja a 30 por segundo aunque al equipo le sobre fuerza: si
   al bajarla no mejora, se devuelve y no se toca más. Si aun así va muy justo, o se atasca seis veces seguidas, pasa a la versión sencilla */
function rinde(si){if(W.LXdebug&&!si)return;U.modo='sencilla';gl=null;entrada=1;H.classList.remove('uni');quieta0();abre()}
var med=[],n0=0,malos=0,activo=0,mAnt=0,eAnt=1,listo=0,t1=0;
function ritmo(d,seguido,n){malos=d>.11&&n-t1>2500?malos+1:0;if(malos>5)return rinde();if(!seguido||n0++<20||entrada<1||listo)return;med.push(d);if(med.length<40)return;med.sort(function(a,b){return a-b});var m=med[20];med=[];n0=12;
  if(mAnt&&m>mAnt*.88){esc=eAnt;listo=1;mAnt=0;talla();if(m>.055)rinde();return}mAnt=0;
  if(m>.024){if(esc>.5){mAnt=m;eAnt=esc;esc*=.78;talla()}else if(m>.055)rinde()}}
function bucle(n){raf=0;if(D.hidden)return;var act=n-ultimo<900||p!==meta||vel||entrada<1||fija.m>0&&fija.m<.99||X.m>0&&X.m<.99;
  if(!act&&n<prox){raf=requestAnimationFrame(bucle);return}prox=n+30;
  var real=(n-ant)/1000,dt=avanza(n);if(U.modo==='sencilla'){dibuja2d(n);if(p!==meta||!parado||n-ultimo<2600)raf=requestAnimationFrame(bucle);return}
  var au=n-ultPun>2600,tm=(n-t0)/1000;if(au){punt[0]=Math.sin(tm*.31)*.6;punt[1]=Math.cos(tm*.23)*.35}var ka=1-Math.exp(-dt*(au?.9:4));pun[0]+=(punt[0]-pun[0])*ka;pun[1]+=(punt[1]-pun[1])*ka;luz[0]+=(luzT[0]-luz[0])*(1-Math.exp(-dt*7));luz[1]+=(luzT[1]-luz[1])*(1-Math.exp(-dt*7));fLuz+=((au?0:1)-fLuz)*(1-Math.exp(-dt*2.5));
  Z+=dt*.010+vel*dt*1.1+(entrada<1?dt*.5*entrada:0);equis(dt,n);if(U.antes)U.antes(dt,n);mideLentes();ritmo(real,act&&activo,n);activo=act;if(!gl){dibujado=-1;mueve();return}
  sigueBajando();if(pinta(n,dt)&&!cv.classList.contains('on')){cv.classList.add('on');H.classList.add('uni');abre();t1=n}
  raf=requestAnimationFrame(bucle)}

/* ================= versión sencilla: un fotograma cada vez, con las sombras aclaradas detrás de las letras ================= */
var cx,fx,mx,dibujado=-1,yd=-1,td=0,sd=0,imgs={},DIA='saturate(.74) hue-rotate(-4deg) brightness(1.05) contrast(1.1)';   // los de --dia en css/lx.css
function lienzo(a,b){var c=D.createElement('canvas');c.width=a;c.height=b;return c.getContext('2d')}
function dibuja2d(n){if(gl===null&&!cx){var c=D.createElement('canvas');cv.replaceWith(c);cv=c}if(!cx){cx=cv.getContext('2d',{alpha:false});mx=lienzo(RX,RY);talla2d()}
  var b=-1,l=1e9,j,i,nuevo=0;for(j in blob){var d=Math.abs(j-p*2);if(d<l){l=d;b=+j}}
  if(b>=0&&b!==dibujado){if(!imgs[b])carga(b);else if(imgs[b]!==1){fotograma(imgs[b],b);dibujado=b;nuevo=1}}
  if(dibujado<0||!nuevo&&yd===W.scrollY&&n-td<400)return;yd=W.scrollY;td=n;   // aunque no haya scroll, repasa dónde están las letras que acaban de entrar
  letras(cine.clientWidth,cine.clientHeight,n);var s=0;for(i=0;i<RX*RY*2;i+=2)s=s*31+rej[i]|0;if(!nuevo&&s===sd)return;sd=s;   // y si nada ha cambiado, no vuelve a pintar
  cx.drawImage(fx.canvas,0,0);
  var m=mx.createImageData(RX,RY),q=m.data;for(i=0;i<RX*RY;i++){q[i*4]=184;q[i*4+1]=167;q[i*4+2]=155;q[i*4+3]=rej[i*2]*.95}mx.putImageData(m,0,0);
  cx.globalCompositeOperation='lighten';cx.drawImage(mx.canvas,0,0,cv.width,cv.height);cx.globalCompositeOperation='source-over';
  if(!cv.classList.contains('on')){cv.classList.add('on');H.classList.add('sua');abre()}}
function fotograma(g,b){var iw=g.naturalWidth,ih=g.naturalHeight,a=cv.width,h=cv.height,r=h/cine.clientHeight,y0=movil?0:Math.round(BARRA*r),al=movil?Math.round(h*ALTO):h-y0,e=Math.max(a/iw,al/ih)*1.0153,dw=iw*e,dh=ih*e,f=movil&&iw<ih||dw<a*1.04?.5:foco(b/2),ox=Math.min(0,Math.max(a-dw,a/2-dw*f)),oy=y0+(al-dh)*(movil?.5:SUBE);
  fx.fillStyle='#a99180';fx.fillRect(0,0,a,h);if('filter' in fx)fx.filter=DIA;else cv.style.filter=DIA;fx.drawImage(g,ox,oy,dw,dh);
  if(movil){fx.save();fx.beginPath();fx.rect(0,al,a,h-al);fx.clip();fx.translate(0,2*al);fx.scale(1,-1);fx.drawImage(g,ox,oy,dw,dh);fx.restore()}   // el reflejo
  if('filter' in fx)fx.filter='none';fx.fillStyle='rgba(216,199,187,.1)';fx.fillRect(0,0,a,h);if(movil){var d=fx.createLinearGradient(0,al,0,al*1.05);d.addColorStop(0,'rgba(74,56,47,0)');d.addColorStop(1,'rgba(74,56,47,.12)');fx.fillStyle=d;fx.fillRect(0,al,a,h-al)}}
function carga(b){imgs[b]=1;var x=new Image();x.src=URL.createObjectURL(blob[b]);x.decode().then(function(){imgs[b]=x;var ks=Object.keys(imgs);if(ks.length>10){var l=ks.sort(function(a,c){return Math.abs(c-p*2)-Math.abs(a-p*2)})[0];if(imgs[l]!==1){URL.revokeObjectURL(imgs[l].src);delete imgs[l]}}despierta()},function(){delete imgs[b]})}
function talla2d(){var r=Math.min(W.devicePixelRatio||1,2);cv.width=Math.round(cine.clientWidth*r);cv.height=Math.round(cine.clientHeight*r);fx=lienzo(cv.width,cv.height);dibujado=-1}

/* ---------- arranque: siempre después de que la página esté pintada ---------- */
function arranca(){avif=/\.avif/.test(im.currentSrc||'')||!im.currentSrc;ordena();mapa();meta=p=sAnt=sitio(W.scrollY);
  if(im.currentSrc&&p-K0<.5){var mv=movil;fetch(im.currentSrc).then(function(r){return r.blob()}).then(function(b){if(mv===movil)blob[J0]=b;sigueBajando();despierta()},sigueBajando)}else sigueBajando();
  prepara(function(completa){mapa();meta=p=sAnt=sitio(yAnt=W.scrollY);ultimo=t0=ant=t1=performance.now();U.modo=completa?'completa':'sencilla';
    if(completa){talla();entrada=H.classList.contains('entra')?0:1}else{gl=gl?null:undefined;quieta0();abre()}
    mira();sigueBajando();mueve()});
  W.addEventListener('scroll',mueve,{passive:true});
  var rz;function re(){clearTimeout(rz);rz=setTimeout(function(){mapa();sAnt=sitio(W.scrollY);if(mq.matches!==movil){movil=mq.matches;blob={};pide={};imgs={};ordena();if(gl&&U.modo==='completa')fotos();sigueBajando()}if(gl&&U.modo==='completa')talla();else if(cx)talla2d();mueve()},120)}
  W.addEventListener('resize',re);if(W.ResizeObserver)new ResizeObserver(re).observe(D.body);
  W.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;ultPun=performance.now();punt[0]=(e.clientX/W.innerWidth-.5)*2;punt[1]=(e.clientY/W.innerHeight-.5)*2;luzT[0]=e.clientX/cine.clientWidth;luzT[1]=e.clientY/cine.clientHeight;despierta()},{passive:true});
  D.addEventListener('visibilitychange',function(){ant=performance.now();mueve()})}
function luego(){if(H.classList.contains('entra'))arranca();else if(W.requestIdleCallback)requestIdleCallback(arranca,{timeout:1200});else setTimeout(arranca,200)}
if(D.readyState==='complete')luego();else W.addEventListener('load',luego);
})();
