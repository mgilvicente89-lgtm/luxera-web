/* LuXera Digital · Universo LuXera
   La película avanza con el scroll. Entre un fotograma y el siguiente se calcula el movimiento real, así que no va a saltos;
   tiene profundidad (se mueve con el cursor), polvo de estrellas que forma la X de LuXera y esferas de cristal que la refractan.
   Toda la página es de día, con luz clara. Al llegar al cierre anochece, y las estrellas dibujan la X.
   Sin WebGL2 va la versión sencilla, fotograma a fotograma. Con ahorro de datos o "reducir movimiento", una imagen fija. */
(function(){
'use strict';
var D=document,W=window,H=D.documentElement,cine=D.querySelector('.cine');if(!cine)return;
var cv=cine.querySelector('canvas'),im=cine.querySelector('img'),nc=navigator.connection||{};
var U=W.LXU={lentes:[],modo:'fija',p:0,meta:null,golpe:0};U.ve=function(k,g){if(U.modo==='fija')return;U.meta=k;U.golpe=g||0;if(mueve)mueve()};
function abre(){H.classList.remove('entra')}
function quieta0(){H.classList.add('fija')}   // sin estrellas: la X del cierre va como imagen
if(matchMedia('(prefers-reduced-motion: reduce)').matches||nc.saveData||/2g/.test(nc.effectiveType||'')){abre();quieta0();return}

/* ---------- qué trozo de película toca en cada punto de la página ---------- */
var ra=(cine.dataset.r||'0,141').split(',').map(Number),K0=ra[0],K1=ra[1],mq=matchMedia('(max-aspect-ratio: 4/5)'),movil=mq.matches,avif=true;
var FOCO=[0,.80,6,.74,12,.55,18,.61,24,.71,30,.62,36,.55,42,.78,48,.76,54,.60,60,.73,66,.76,72,.79,78,.80,84,.79,90,.75,96,.74,102,.68,108,.72,114,.74,120,.74,126,.68,132,.61,141,.62];
function foco(k){for(var i=0;i<FOCO.length-2;i+=2)if(k<=FOCO[i+2]){var t=(k-FOCO[i])/(FOCO[i+2]-FOCO[i]);t=t*t*(3-2*t);return FOCO[i+1]+(FOCO[i+3]-FOCO[i+1])*t}return .62}
var MAPA=[],ancla=[].slice.call(D.querySelectorAll('[data-f]')),vh=1;
function mapa(){vh=W.innerHeight;var y=W.scrollY,m=[[0,K0]];
  ancla.forEach(function(x){var r=x.getBoundingClientRect(),f=x.dataset.f.split(',').map(Number);if(!r.height)return;
    if(f.length>1){m.push([r.top+y-vh*.5,f[0]],[r.bottom+y-vh*.5,f[1]])}else m.push([r.top+y+Math.min(r.height,vh)/2-vh*.5,f[0]])});
  m.push([Math.max(1,H.scrollHeight-vh),K1]);m.forEach(function(a,i){if(i){a[0]=Math.max(a[0],m[i-1][0]+1);a[1]=Math.max(a[1],m[i-1][1])}});MAPA=m}
function sitio(y){for(var i=1;i<MAPA.length;i++)if(y<=MAPA[i][0]){var a=MAPA[i-1],b=MAPA[i];return a[1]+(b[1]-a[1])*Math.max(0,(y-a[0])/(b[0]-a[0]))}return K1}

/* ---------- descarga de fotogramas: primero lo cercano, luego lo grueso, luego todo ---------- */
var blob={},pide={},cola=[],enCurso=0,lento=/3g/.test(nc.effectiveType||'');
function tres(n){return('00'+n).slice(-3)}
function ruta(k,t){return avif?'/assets/v3/cine/'+t+'-'+tres(k)+'.avif':'/assets/cine/'+(movil?'m':'f')+'-'+tres(2*k+1)+'.webp'}
function ordena(){cola=[];var v={};(lento?[16,8,4]:[12,6,3]).forEach(function(s){for(var k=K0;k<=K1;k+=s)if(!v[k]){v[k]=1;cola.push(k)}});if(!v[K1])cola.push(K1)}
function baja(k){if(blob[k]||pide[k])return;pide[k]=1;enCurso++;var mv=movil;
  fetch(ruta(k,movil?'m':'n')).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){if(mv===movil)blob[k]=b},function(){}).then(function(){enCurso--;delete pide[k];sigueBajando();despierta()})}
function sigueBajando(){var c=Math.floor(p),i,k,tope=lento?3:6;
  if(!lento)for(i=-1;i<11&&enCurso<tope;i++){k=c+(dir<0?-i:i);if(k>=K0&&k<=K1&&!blob[k]&&!pide[k])baja(k)}
  while(enCurso<tope&&cola.length){k=cola.shift();if(!blob[k])baja(k)}}

/* ---------- estado ---------- */
var p=K0,meta=K0,dir=1,vel=0,ant=0,yAnt=W.scrollY,ultimo=0,raf=0,prox=0,hayMov=0,punt=[0,0],pun=[0,0],luz=[.5,.4],luzT=[.5,.4],fLuz=0,ultPun=-1e9,Z=0,t0=0;
function despierta(){if(!raf&&!D.hidden)raf=requestAnimationFrame(bucle)}
function mueve(){ultimo=performance.now();despierta()}
function avanza(n){var dt=Math.min(.05,Math.max(.001,(n-ant)/1000)),y=W.scrollY,v=(y-yAnt)/dt/vh;ant=n;yAnt=y;
  meta=Math.max(K0,Math.min(K1,Math.max(sitio(y),U.meta||0)));if(U.golpe){vel=U.golpe;U.golpe=0}if(n-ultimo>140&&Math.abs(meta-p)<.62)meta=Math.round(meta);
  var a=p;p+=(meta-p)*(1-Math.exp(-dt*9));if(Math.abs(meta-p)<.002)p=meta;if(p!==a)dir=p>a?1:-1;
  vel+=(Math.max(-1,Math.min(1,v*.11))-vel)*(1-Math.exp(-dt*7));if(Math.abs(vel)<.002)vel=0;U.p=p;U.vel=vel;return dt}

/* ================= versión completa: WebGL2 ================= */
var VS='#version 300 es\nin vec2 q;out vec2 v;void main(){v=vec2(q.x*.5+.5,.5-q.y*.5);gl_Position=vec4(q,0.,1.);}';
var FS='#version 300 es\nprecision highp float;in vec2 v;out vec4 o;uniform sampler2D A,B,M,G;uniform vec4 C,Q,P,E;uniform vec3 F;uniform vec2 X,Y;uniform vec4 L[14],K;uniform int N;uniform float ra,lod;'+
'float tr(float x){x=(x*255.-128.)/127.;return sign(x)*x*x*.2;}'+
'float ba(vec2 u,float n){vec2 q=clamp(u,vec2(.006,.011),vec2(.994,.989));return textureLod(M,(vec2(mod(n,21.),floor(n/21.))+q)/21.,0.).r;}'+
'vec3 peli(vec2 u,vec2 f,float t,float l){vec2 a=u-t*f,b=u+(1.-t)*f;a.x=(a.x-Q.x)/Q.z+.5;b.x=(b.x-Q.y)/Q.z+.5;vec3 c=textureLod(A,a,l).rgb;return t<.001?c:mix(c,textureLod(B,b,l).rgb,t);}'+
'float az(vec2 s){vec3 q=fract(vec3(s.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}'+
/* luz de día: la misma cuenta que --dia y .cine::after en css/lx.css, para que la foto y la película casen */
'vec3 dia(vec3 c){return mix(clamp(mat3(0.9297,0.0559,0.1113,0.2588,1.0605,0.1736,-0.0336,0.0386,0.8701)*c-0.0500,0.,1.),vec3(.847,.78,.733),.1);}'+
'vec3 noche(vec3 c){c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.25);return c*c*vec3(.50,.43,.41)+c*vec3(.10,.080,.073)+vec3(.060,.042,.034);}'+
'void main(){vec2 s=v;float le=0.,bo=0.,so=0.;'+
'for(int i=0;i<N;i++){vec4 l=L[i];vec2 d=(v-l.xy)*vec2(ra,1.);float r=length(d)/l.z;if(r<1.){float r2=r*r;vec2 n=l.xy+(v-l.xy)*(.60+.62*r2*r2);s=mix(s,n,l.w);le=l.w;bo=pow(r,5.)*l.w;so=(d.y/l.z*.5+.5)*l.w;}else if(r<1.5)so+=.0;}'+
'vec2 u=C.zw+s*C.xy,f=vec2(0.);float t=F.y,k=F.x*3.;'+
'if(F.z>.5){if(t>.001)f=vec2(tr(ba(u,k)),tr(ba(u,k+1.)));float z=mix(ba(u,k+2.),ba(u,k+5.),t);u+=P.xy*(z-.42)*C.xy*vec2(.034,.026);}'+
'vec3 c=vec3(0.);float w=abs(E.x);'+
'if(w>.05){vec2 ce=C.zw+vec2(.5,.46)*C.xy;float s1=0.,j=az(gl_FragCoord.xy);for(int i=0;i<6;i++){float q=(float(i)+j)/6.,h=1.-q*.6;c+=peli(mix(u,ce,q*E.x*.10),f,t,lod+q*w*1.5)*h;s1+=h;}c/=s1;}'+
'else{c=peli(u,f,t,lod+le*.6);if(Q.w>.001){vec2 g=vec2((u.x-Q.x)/Q.z+.5,u.y);c=mix(c,textureLod(G,g,max(0.,lod+F.z*0.+X.y)).rgb,Q.w);}}'+
/* n: 0 de día, 1 de noche; Y es la altura del horizonte y lo que tarda en anochecer */
'float n=smoothstep(Y.x,Y.x+Y.y,v.y);vec3 g=peli(u,f,t,5.5);c=n<.001?dia(c):n>.999?noche(c):mix(dia(c),noche(c),n);c+=max(g-.55,0.)*mix(vec3(.12),vec3(.26,.22,.205),n);'+
'float hz=(v.y-Y.x-Y.y*.42)/(Y.y*.55);c+=vec3(.15,.090,.088)*exp(-hz*hz)*.6;'+
'float dl=length((v-P.zw)*vec2(ra,1.));c+=mix(vec3(.10,.096,.092),c*vec3(.42,.36,.34),n)*exp(-dl*dl*9.)*E.w;'+
'float mx=max(c.r,max(c.g,c.b));if(mx>.93){float y=.93+.07*(1.-exp(-(mx-.93)*10.));c*=y/mx;}'+
'c*=1.-le*mix(.02,.13,n);c+=vec3(1.,.94,.91)*bo*.24+vec3(1.,.97,.95)*le*pow(1.-so,3.)*.12;'+
'vec2 vi=v-.5;c*=1.-dot(vi,vi)*mix(.05,.42,n);'+
'if(K.w>.001){vec2 kd=(v-K.xy)*vec2(ra,1.)/K.z;c=mix(c,mix(mix(c,vec3(.965,.930,.908),.66),c*vec3(.30,.25,.23),n),K.w*exp(-dot(kd,kd)));}'+
'if(E.z<1.){float d=length((v-K.xy)*vec2(ra,1.)),r=E.z*E.z*(ra+1.3)*.72;float a=1.-smoothstep(r*.72,r+.001,d);c=mix(vec3(.937,.902,.878)+vec3(.045,.060,.068)*exp(-d*d*4.5),c,a);c+=vec3(1.)*exp(-pow((d-r*.9)*9.,2.))*.30*smoothstep(0.,.12,E.z)*(1.-E.z);}'+
'c+=(az(gl_FragCoord.xy+fract(E.y)*61.)-.5)*.010;o=vec4(c,1.);}';
var VP='#version 300 es\nin vec2 q;in vec4 s;in vec3 h;uniform vec2 R,P,Y;uniform float T,Z,V;uniform vec4 X;out vec2 c;out vec4 k;out float w;'+
'void main(){float z=fract(s.z-Z*(.6+.8*s.w));vec2 a=s.xy*(.36/(.10+z*.9));a+=P*vec2(-.10,.08)*(1.-z);float al=smoothstep(1.,.72,z)*smoothstep(0.,.10,z);float ta=mix(.8,2.5,s.w*s.w*s.w)*(.55+.75*(1.-z));'+
'float m=smoothstep(h.z*.45,h.z*.45+.55,X.w);vec2 b=X.xy+h.xy*X.z*vec2(R.y/R.x,1.);b+=vec2(sin(T*1.1+s.z*40.),cos(T*.9+s.w*40.))*.004;vec2 pos=mix(a,b,m);pos.y=mix(a.y,b.y,m);'+
'float bri=.55+.45*sin(T*(.6+s.w*1.8)+s.z*60.);al=mix(al*bri*(.30+.45*min(1.,abs(V)*7.)),.55+.45*bri,m);ta=mix(ta,mix(.9,2.2,s.w),m);'+
'vec2 dn=normalize(a*vec2(R.x/R.y,1.)+1e-4);float es=1.+abs(V)*34.*(1.-z)*(1.-m);vec2 g=q*ta*3.;g.x*=es;vec2 of=dn*g.x+vec2(-dn.y,dn.x)*g.y;'+
/* de noche brillan (suman luz); de día son polvo de nácar y de espresso, que se ve sobre claro */
'float ny=smoothstep(Y.x,Y.x+Y.y,.5-pos.y*.5);vec3 kn=s.w>.64?vec3(1.,.83,.77):s.w>.14?vec3(1.,.91,.86):vec3(1.,.97,.94),kd=mix(s.w>.42?vec3(1.,.99,.98):vec3(.52,.37,.30),vec3(.20,.125,.09),m);'+
'w=1.-ny;c=q;k=vec4(mix(kd,kn,ny),al/(1.+abs(V)*3.));gl_Position=vec4(pos+of*2./R,0.,1.);}';
var FP='#version 300 es\nprecision mediump float;in vec2 c;in vec4 k;in float w;out vec4 o;void main(){float d=dot(c,c);if(d>1.)discard;float a=min(1.,(exp(-d*9.)+exp(-d*2.6)*.16*(1.-d))*k.a);o=vec4(k.rgb*a,a*w);}';
/* los dos trazos de la X del logotipo: x, y, grosor */
var EQ=[-.915,-.297,0,-.832,-.361,.011,-.73,-.405,.022,-.632,-.422,.034,-.523,-.416,.049,-.427,-.388,.063,-.337,-.342,.076,-.246,-.277,.087,-.171,-.208,.095,-.101,-.134,.099,-.028,-.049,.1,.038,.032,.099,.112,.12,.097,.183,.197,.093,.258,.268,.086,.345,.334,.077,.432,.382,.066,.526,.413,.053,.634,.425,.037,.733,.412,.023,.836,.369,.011,.92,.302,0,-1.076,.306,0,-.987,.373,.01,-.878,.419,.02,-.773,.437,.031,-.657,.431,.042,-.556,.404,.052,-.459,.36,.061,-.359,.297,.07,-.273,.228,.076,-.192,.154,.081,-.109,.068,.083,-.035,-.012,.084,.044,-.101,.082,.116,-.183,.079,.19,-.262,.074,.275,-.346,.067,.357,-.417,.059,.445,-.479,.049,.549,-.532,.037,.651,-.563,.026,.767,-.572,.013,.878,-.554,0];
var gl,pF,pP,uF={},uP={},T={},libres=[],haciendo={},pend=[],TF,atlas=0,fija={k:-1,m:0,t:null,pide:-1},w=1,h=1,R=1,esc=1,lodB=0,lodG=0,nP=0,vaF,vaP,X={m:0,t:0,x:0,y:0,s:.5},entrada=1,tE=0,lentes=[],med=[],eqs=[],fw,fh,cierre=D.querySelector('.fi:not(.cto)');
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
function prog(a,b,u,n){var r=gl.createProgram();gl.attachShader(r,sh(gl.VERTEX_SHADER,a));gl.attachShader(r,sh(gl.FRAGMENT_SHADER,b));gl.linkProgram(r);if(!gl.getProgramParameter(r,gl.LINK_STATUS)){if(W.LXdebug)console.error(gl.getProgramInfoLog(r),gl.getShaderInfoLog(gl.getAttachedShaders(r)[0]),gl.getShaderInfoLog(gl.getAttachedShaders(r)[1]));return null}n.split(' ').forEach(function(x){u[x]=gl.getUniformLocation(r,x)});return r}
function textura(a,b){var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);if(a)gl.texStorage2D(gl.TEXTURE_2D,Math.floor(Math.log2(Math.max(a,b)))+1,gl.RGBA8,a,b);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,a?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);return t}
function sube(t,b){gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,b);gl.generateMipmap(gl.TEXTURE_2D);if(b.close)b.close()}
function mapaBits(b){return createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}).catch(function(){return createImageBitmap(b)})}
function prepara(){try{gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:true})}catch(e){}
  if(!gl||!W.createImageBitmap||!avif)return false;
  /* sin tarjeta gráfica (la imita el procesador) la versión completa bloquearía la página */
  var ri=gl.getExtension('WEBGL_debug_renderer_info');if(!W.LXdebug&&/swiftshader|llvmpipe|softpipe|software|basic render/i.test(gl.getParameter(ri?ri.UNMASKED_RENDERER_WEBGL:gl.RENDERER)))return false;
  pF=prog(VS,FS,uF,'A B M G C Q P E F X Y L K N ra lod');pP=prog(VP,FP,uP,'R P Y T Z V X');if(!pF||!pP)return false;
  var bq=gl.createBuffer();vaF=gl.createVertexArray();gl.bindVertexArray(vaF);gl.bindBuffer(gl.ARRAY_BUFFER,bq);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);var l=gl.getAttribLocation(pF,'q');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  /* estrellas */
  var x=7;function az(){x=(x*16807)%2147483647;return x/2147483647}
  nP=movil?750:1700;var d=[];for(var i=0;i<nP;i++){var tr=az()<.5?0:66,q=az()*21,j=Math.floor(q),f=q-j,a=tr+j*3,b=a+3,an=az()*6.283,g=Math.sqrt(az()),r=(EQ[a+2]+(EQ[b+2]-EQ[a+2])*f)*g;
    d.push(az()*2-1,az()*2-1,az(),az(),EQ[a]+(EQ[b]-EQ[a])*f+Math.cos(an)*r,-(EQ[a+1]+(EQ[b+1]-EQ[a+1])*f)+Math.sin(an)*r,az())}
  vaP=gl.createVertexArray();gl.bindVertexArray(vaP);var bc=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bc);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);l=gl.getAttribLocation(pP,'q');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  var bp=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bp);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STATIC_DRAW);[['s',4,0],['h',3,16]].forEach(function(a){l=gl.getAttribLocation(pP,a[0]);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,a[1],gl.FLOAT,false,28,a[2]);gl.vertexAttribDivisor(l,1)});
  fotos();
  gl.useProgram(pF);['A','B','M','G'].forEach(function(n,i){gl.uniform1i(uF[n],i)});
  TF=textura();gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,1,1,0,gl.RED,gl.UNSIGNED_BYTE,new Uint8Array([128]));
  fetch('/assets/v3/cine/mov.avif').then(function(r){return r.blob()}).then(mapaBits).then(function(b){gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,TF);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,gl.RED,gl.UNSIGNED_BYTE,b);atlas=1;mueve()}).catch(function(){});
  cv.addEventListener('webglcontextlost',function(e){e.preventDefault();if(gl){rinde(1);mueve()}})   // si el equipo le quita la tarjeta gráfica, sigue con la sencilla
;
  return true}
function fotos(){Object.keys(T).forEach(function(k){gl.deleteTexture(T[k])});libres.forEach(function(t){gl.deleteTexture(t)});T={};libres=[];haciendo={};pend=[];fw=movil?720:1600;fh=movil?1280:900;for(var i=0;i<(movil?7:9);i++)libres.push(textura(fw,fh));if(fija.t)gl.deleteTexture(fija.t);fija={k:-1,m:0,t:null,pide:-1}}
function talla(){var cw=cine.clientWidth,ch=cine.clientHeight,mx=movil?2.6e6:8.3e6;R=Math.min(W.devicePixelRatio||1,movil?1.75:2)*esc;R=Math.min(R,Math.sqrt(mx/(cw*ch)));w=Math.round(cw*R);h=Math.round(ch*R);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  var a=cw/ch,ri=movil?fw/fh:16/9,al=a<ri?h:w/ri;lodB=Math.max(0,Math.log2(fh/al));lodG=Math.max(0,Math.log2(2160/al))-lodB}
function quiero(k,urge){if(k<K0||k>K1||T[k]||haciendo[k]||!blob[k])return;if(Object.keys(haciendo).length>(urge?3:1))return;haciendo[k]=1;var mv=movil;mapaBits(blob[k]).then(function(b){if(mv!==movil){b.close();return}pend.push([k,b])},function(){}).then(function(){delete haciendo[k];despierta()})}
function coloca(){var n=0;while(pend.length&&n<2){var a=pend.shift(),k=a[0];n++;if(T[k]){a[1].close();continue}var t=libres.pop();if(!t){var lej=-1,q=-1;for(var j in T){var d=Math.abs(+j-p-dir*.8);if(d>lej){lej=d;q=j}}if(Math.abs(k-p-dir*.8)>=lej){a[1].close();continue}t=T[q];delete T[q]}sube(t,a[1]);T[k]=t}}
function cerca(k){if(T[k])return k;for(var i=1;i<=K1-K0;i++){if(T[k-i])return k-i;if(T[k+i])return k+i}return -1}
function quieta(n,dt){var k=Math.round(p),ok=Math.abs(p-k)<.004&&Math.abs(vel)<.04&&n-ultimo>200;
  if(ok&&T[k]&&fija.k!==k&&fija.pide!==k&&Math.max(cine.clientWidth*devicePixelRatio/(movil?720:1600),cine.clientHeight*devicePixelRatio/(movil?1280:900))>1.12&&!lento){fija.pide=k;var mv=movil;
    fetch(ruta(k,movil?'h':'g')).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(mapaBits).then(function(b){if(fija.pide!==k||mv!==movil){b.close();return}if(!fija.t)fija.t=textura(b.width,b.height);sube(fija.t,b);fija.k=k;fija.m=0;fija.pide=-1;mueve0()}).catch(function(){})}
  var s=ok&&fija.k===k?1:0;fija.m+=(s-fija.m)*(1-Math.exp(-dt*(s?6:22)));if(fija.m<.004&&!s)fija.m=0}
function mueve0(){prox=0;despierta()}
function pinta(n,dt){var a=Math.floor(p+1e-4),t=p-a;if(t<.002)t=0;quiero(a,1);if(t)quiero(a+1,1);[1,2,3].forEach(function(i){quiero(a+(dir>0?i:-i),0)});coloca();
  var i0=a,i1=a+1;if(!T[a]||(t&&!T[a+1])||(t&&!atlas)){i0=i1=cerca(Math.round(p));t=0;if(i0<0)return false}
  if(!t)i1=i0;var fA=foco(i0),fB=foco(i1),fo=fA+(fB-fA)*t,cw=movil?.3164:1,a2=w/h,ri=movil?fw/fh:16/9,sx=(a2<ri?a2/ri:1)*cw*.95,sy=(a2<ri?1:ri/a2)*.95,cx=movil?fo:Math.max(sx/2+.02,Math.min(1-sx/2-.02,fo));if(!movil&&sx>.94)cx=.5;
  quieta(n,dt);var tm=(n-t0)/1000;
  gl.viewport(0,0,w,h);gl.disable(gl.BLEND);gl.useProgram(pF);gl.bindVertexArray(vaF);
  [T[i0],T[i1],TF,fija.t||T[i0]].forEach(function(x,i){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x)});
  gl.uniform4f(uF.C,sx,sy,cx-sx/2,.5-sy/2);gl.uniform4f(uF.Q,movil?fA:.5,movil?fB:.5,cw,fija.k===i0&&!t?fija.m:0);gl.uniform4f(uF.P,pun[0],pun[1],luz[0],luz[1]);gl.uniform4f(uF.E,vel,tm%97,entrada,fLuz);gl.uniform3f(uF.F,i0,t,atlas);gl.uniform2f(uF.X,0,lodG);var hy=cierre?cierre.getBoundingClientRect().top/cine.clientHeight:9,hf=Math.min(.24,190/cine.clientHeight);gl.uniform2f(uF.Y,hy,hf);gl.uniform1f(uF.ra,a2);gl.uniform1f(uF.lod,lodB);
  var ls=U.lentes.concat(lentes),nl=Math.min(14,ls.length),fl=new Float32Array(56),ch=cine.clientHeight,cwi=cine.clientWidth,fv=1-Math.min(1,Math.abs(vel)*5);for(var i=0;i<nl;i++){fl[i*4]=ls[i][0]/cwi;fl[i*4+1]=ls[i][1]/ch;fl[i*4+2]=ls[i][2]/ch;fl[i*4+3]=ls[i][3]*(ls[i][4]?1:fv)}gl.uniform4fv(uF.L,fl);gl.uniform1i(uF.N,nl);gl.uniform4f(uF.K,X.x*.5+.5,.5-X.y*.5,Math.max(.05,X.s*.62),entrada<1?0:X.m*.92);
  gl.drawArrays(gl.TRIANGLES,0,3);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.useProgram(pP);gl.bindVertexArray(vaP);gl.uniform2f(uP.Y,hy,hf);gl.uniform2f(uP.R,w/R,h/R);gl.uniform2f(uP.P,pun[0],pun[1]);gl.uniform1f(uP.T,tm);gl.uniform1f(uP.Z,Z%1000);gl.uniform1f(uP.V,vel+(entrada<1?Math.sin(Math.PI*Math.min(1,entrada*1.15))*.75:0));gl.uniform4f(uP.X,X.x,X.y,X.s,X.m);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,nP);
  return true}
/* la X de estrellas: al entrar por primera vez y en el cierre de cada página */
function equis(dt,n){var i,r,q=null,v=0;if(entrada<1){tE+=dt;entrada=tE<.55?0:Math.min(1,(tE-.55)/1.25);X.x=movil?0:.40;X.y=movil?.46:.10;X.s=movil?.42:.62;X.m=tE<.5?Math.min(1,.35+tE*1.6):Math.max(0,1-(tE-.5)/.55);return}
  for(i=0;i<eqs.length;i++)if(eqs[i].v){r=eqs[i].e.getBoundingClientRect();q=r;v=Math.max(0,Math.min(1,(vh*.92-r.top)/(vh*.62)))}
  if(q){X.x=(q.left+q.width/2)/cine.clientWidth*2-1;X.y=1-(q.top+q.height/2)/cine.clientHeight*2;X.s=q.width/cine.clientHeight}X.m+=((q?v:0)-X.m)*(1-Math.exp(-dt*3.2));if(X.m<.002)X.m=0}
function mira(){if(!W.IntersectionObserver)return;var io=new IntersectionObserver(function(es){es.forEach(function(x){x.target.LXv=x.isIntersecting});despierta()},{rootMargin:'10% 0px'});
  [].forEach.call(D.querySelectorAll('[data-lente]'),function(x){io.observe(x);lst.push(x)});[].forEach.call(D.querySelectorAll('[data-equis]'),function(x){var o={e:x,get v(){return x.LXv}};eqs.push(o);io.observe(x)})}
var lst=[];
function mideLentes(){lentes=[];for(var i=0;i<lst.length;i++)if(lst[i].LXv){var r=lst[i].getBoundingClientRect(),e=+(lst[i].dataset.lente||.7);if(r.width)lentes.push([r.left+r.width/2,r.top+r.height/2,r.width*e/2,+getComputedStyle(lst[i]).opacity,1])}}
/* si el equipo va justo, baja la resolución; si aun así va justo, o se atasca cinco fotogramas seguidos, pasa a la versión sencilla */
function rinde(si){if(W.LXdebug&&!si)return;U.modo='sencilla';gl=null;entrada=1;H.classList.remove('uni');quieta0();abre()}
function ritmo(d,seguido){malos=d>.11?malos+(d>.5?3:1):0;if(malos>4)return rinde();if(!seguido||n0++<20||entrada<1)return;med.push(d);if(med.length<45)return;med.sort(function(a,b){return a-b});var m=med[22];med=[];if(m>.030&&esc>.5){esc*=.72;talla()}else if(m>.050)rinde()}
var n0=0,malos=0,activo=0;
function bucle(n){raf=0;if(D.hidden)return;var act=n-ultimo<900||p!==meta||vel||entrada<1||fija.m>0&&fija.m<.99||X.m>0&&X.m<.99;
  if(!act&&n<prox){raf=requestAnimationFrame(bucle);return}prox=n+30;
  var real=(n-ant)/1000,dt=avanza(n);if(U.modo==='sencilla'){dibuja2d();if(p!==meta)raf=requestAnimationFrame(bucle);return}
  var au=n-ultPun>2600,tm=(n-t0)/1000;if(au){punt[0]=Math.sin(tm*.31)*.6;punt[1]=Math.cos(tm*.23)*.35}var ka=1-Math.exp(-dt*(au?.9:4));pun[0]+=(punt[0]-pun[0])*ka;pun[1]+=(punt[1]-pun[1])*ka;luz[0]+=(luzT[0]-luz[0])*(1-Math.exp(-dt*7));luz[1]+=(luzT[1]-luz[1])*(1-Math.exp(-dt*7));fLuz+=((au?0:1)-fLuz)*(1-Math.exp(-dt*2.5));
  Z+=dt*.010+vel*dt*1.1+(entrada<1?dt*.5*entrada:0);equis(dt,n);if(U.antes)U.antes(dt,n);mideLentes();ritmo(real,act&&activo);activo=act;if(!gl){dibujado=-1;mueve();return}
  if(pinta(n,dt)&&!cv.classList.contains('on')){cv.classList.add('on');H.classList.add('uni');abre()}
  raf=requestAnimationFrame(bucle)}

/* ================= versión sencilla: un fotograma cada vez ================= */
var cx,dibujado=-1,imgs={},DIA='saturate(.74) hue-rotate(-4deg) brightness(1.05) contrast(1.1)';   // los de --dia en css/lx.css
function dibuja2d(){if(gl===null&&!cx){var c=D.createElement('canvas');cv.replaceWith(c);cv=c}if(!cx){cx=cv.getContext('2d',{alpha:false});talla2d()}
  var k=Math.round(p),b=-1;for(var i=0;i<=K1-K0;i++){if(blob[k-i]){b=k-i;break}if(blob[k+i]){b=k+i;break}}if(b<0||b===dibujado)return;
  if(imgs[b]){var g=imgs[b];if(g===1)return;var iw=g.naturalWidth,ih=g.naturalHeight,W2=cv.width,H2=cv.height,e=Math.max(W2/iw,H2/ih),dw=iw*e,dh=ih*e,fx=movil?.5:foco(b),ox=Math.min(0,Math.max(W2-dw,W2/2-dw*fx));if('filter' in cx)cx.filter=DIA;else cv.style.filter=DIA;cx.drawImage(g,ox,(H2-dh)/2,dw,dh);if('filter' in cx)cx.filter='none';cx.fillStyle='rgba(216,199,187,.1)';cx.fillRect(0,0,W2,H2);dibujado=b;if(!cv.classList.contains('on')){cv.classList.add('on');abre()}return}
  imgs[b]=1;var x=new Image();x.src=URL.createObjectURL(blob[b]);x.decode().then(function(){imgs[b]=x;var ks=Object.keys(imgs);if(ks.length>14){var l=ks.sort(function(a,c){return Math.abs(c-p)-Math.abs(a-p)})[0];if(imgs[l]!==1){URL.revokeObjectURL(imgs[l].src);delete imgs[l]}}despierta()},function(){delete imgs[b]})}
function talla2d(){var r=Math.min(W.devicePixelRatio||1,1.5);cv.width=Math.round(cine.clientWidth*r);cv.height=Math.round(cine.clientHeight*r);dibujado=-1}

/* ---------- arranque: siempre después de que la página esté pintada ---------- */
function arranca(){avif=/\.avif/.test(im.currentSrc||'')||!im.currentSrc;ordena();mapa();meta=p=sitio(W.scrollY);t0=ant=performance.now();ultimo=t0;
  var completa=prepara();U.modo=completa?'completa':'sencilla';
  if(completa){talla();mira();entrada=H.classList.contains('entra')?0:1}else{gl=gl?null:undefined;quieta0();abre()}
  if(im.currentSrc&&p-K0<.5){fetch(im.currentSrc).then(function(r){return r.blob()}).then(function(b){blob[K0]=b;sigueBajando();despierta()},sigueBajando)}else sigueBajando();
  W.addEventListener('scroll',mueve,{passive:true});
  var rz;function re(){clearTimeout(rz);rz=setTimeout(function(){mapa();if(mq.matches!==movil){movil=mq.matches;blob={};pide={};imgs={};ordena();if(completa&&gl)fotos();sigueBajando()}if(gl)talla();else if(cx)talla2d();mueve()},120)}
  W.addEventListener('resize',re);if(W.ResizeObserver)new ResizeObserver(re).observe(D.body);
  W.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;ultPun=performance.now();punt[0]=(e.clientX/W.innerWidth-.5)*2;punt[1]=(e.clientY/W.innerHeight-.5)*2;luzT[0]=e.clientX/cine.clientWidth;luzT[1]=e.clientY/cine.clientHeight;despierta()},{passive:true});
  D.addEventListener('visibilitychange',function(){ant=performance.now();mueve()});mueve()}
function luego(){if(H.classList.contains('entra'))arranca();else if(W.requestIdleCallback)requestIdleCallback(arranca,{timeout:1200});else setTimeout(arranca,200)}
if(D.readyState==='complete')luego();else W.addEventListener('load',luego);
})();
