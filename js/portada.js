/* LuXera Digital · Portada viva.
   La imagen fija es la que se ve primero (y la única si se pide menos movimiento o no hay WebGL).
   Encima, una capa WebGL mezcla tres luces del mismo render y mueve el agua: la luz sigue al cursor. */
(function(){
'use strict';
var c=document.querySelector('.po-i canvas'),im=document.querySelector('.po-i img');
if(!c||!im||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var nc=navigator.connection;if(nc&&(nc.saveData||/2g/.test(nc.effectiveType||'')))return;
function va(){
  var gl=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'});if(!gl)return;
  var V='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
  var F='precision mediump float;varying vec2 v;uniform sampler2D A,I,E,M;uniform vec4 K;uniform vec2 P;uniform float T,G;'+
  'void main(){vec2 u=v*K.xy+K.zw;float d=texture2D(M,u).r;vec2 q=u+P*vec2(-.011,-.006)*(d-.28);float w=texture2D(M,q).g;'+
  'float n=smoothstep(G,1.,q.y);float y=(q.y-G);float a=sin(y*(420.-250.*n)-T*1.7+sin(q.x*17.+T*.6)*1.7);float b=sin(y*170.+T*1.15+q.x*38.);'+
  'vec2 o=vec2(a*.62+b*.38,a*.16)*w*(.0005+.0046*n);vec2 s=q+o;float k=texture2D(M,s).g;s=mix(q,s,k);'+
  'vec3 m=texture2D(A,s).rgb;vec3 z=P.x<0.?texture2D(I,s).rgb:texture2D(E,s).rgb;vec3 r=mix(m,z,smoothstep(0.,1.,abs(P.x))*.92);'+
  'float br=smoothstep(.985,1.,sin(q.x*3.1-q.y*1.4-T*.33));r+=vec3(1.,.82,.55)*br*texture2D(M,s).b*.16*dot(r,vec3(.4));'+
  'r+=(fract(sin(dot(v*937.+T,vec2(12.9,78.2)))*43758.5)-.5)*.012;gl_FragColor=vec4(r,1.);}';
  function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
  var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,V));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,F));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;gl.useProgram(pr);
  var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);var lp=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
  function U(n){return gl.getUniformLocation(pr,n)}
  var movil=im.currentSrc.indexOf('-m')>-1,b='/assets/v3/portada-'+(movil?'m':'d'),fs=[im.currentSrc,b+'-izq.webp',b+'-der.webp',b+'-mapa.webp'],iw=1,ih=1,falta=4;
  fs.forEach(function(f,i){var g=new Image();g.decoding='async';g.onload=function(){gl.activeTexture(gl.TEXTURE0+i);var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,g);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    if(!i){iw=g.naturalWidth;ih=g.naturalHeight}if(!--falta)arranca()};g.src=f});
  gl.uniform1i(U('A'),0);gl.uniform1i(U('I'),1);gl.uniform1i(U('E'),2);gl.uniform1i(U('M'),3);gl.uniform1f(U('G'),movil?.415:.405);
  var uK=U('K'),uP=U('P'),uT=U('T'),px=0,py=0,tx=0,ty=0,ult=-1e9,raf=0,ve=true,t0=performance.now();
  function mide(){var r=Math.min(devicePixelRatio||1,1.5),w=c.clientWidth,h=c.clientHeight,e=Math.min(1,1920/(w*r));c.width=Math.round(w*r*e);c.height=Math.round(h*r*e);gl.viewport(0,0,c.width,c.height);
    var op=getComputedStyle(im).objectPosition.split(' '),ox=parseFloat(op[0])/100,oy=parseFloat(op[1])/100,ra=w/h,ri=iw/ih,sx=ra<ri?ra/ri:1,sy=ra<ri?1:ri/ra;gl.uniform4f(uK,sx,sy,(1-sx)*ox,(1-sy)*oy)}
  function pinta(n){raf=0;if(!ve||document.hidden)return;var t=(n-t0)/1000,au=n-ult>2600;if(au){tx=Math.sin(t*.32)*.85;ty=Math.cos(t*.23)*.4}px+=(tx-px)*(au?.012:.055);py+=(ty-py)*(au?.012:.055);gl.uniform2f(uP,px,py);gl.uniform1f(uT,t%600);gl.drawArrays(gl.TRIANGLES,0,3);raf=requestAnimationFrame(pinta)}
  function sigue(){if(!raf)raf=requestAnimationFrame(pinta)}
  function arranca(){mide();sigue();requestAnimationFrame(function(){c.classList.add('on')});
    addEventListener('resize',function(){mide();sigue()});addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;ult=performance.now();tx=(e.clientX/innerWidth-.5)*2;ty=(e.clientY/innerHeight-.5)*2},{passive:true});
    new IntersectionObserver(function(x){ve=x[0].isIntersecting;if(ve)sigue()}).observe(c);document.addEventListener('visibilitychange',sigue);
    c.addEventListener('webglcontextlost',function(e){e.preventDefault();c.classList.remove('on');ve=false})}
}
function luego(){window.requestIdleCallback?requestIdleCallback(va,{timeout:3000}):setTimeout(va,600)}
if(document.readyState==='complete')luego();else addEventListener('load',luego);
})();
