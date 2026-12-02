/* Fondo de vídeo por scroll (versión ligera para páginas interiores) */
(function(){var b=document.querySelector('.cine');if(!b||!b.querySelector('canvas'))return;
var R=document.documentElement;R.classList.add('cine-lite');
var cv=b.querySelector('canvas'),x=cv.getContext('2d'),N=+b.dataset.n||283,P=b.dataset.p,ST=3;
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches,port=innerWidth<innerHeight*1.2,pre=port?'m-':'f-';
var fr={},ok={},W=0,H=0,last=-1,q=0;
function src(i){return P+pre+('00'+(i+1)).slice(-3)+'.webp'}
function load(i){i=Math.max(0,Math.min(N-1,i-i%ST));if(fr[i])return;var im=new Image();im.decoding='async';im.onload=function(){ok[i]=1;req()};im.src=src(i);fr[i]=im}
function size(){var d=Math.min(devicePixelRatio||1,2);W=cv.width=Math.round(innerWidth*d);H=cv.height=Math.round(innerHeight*d);last=-1;req()}
function idx(){var m=R.scrollHeight-innerHeight,p=m>0?scrollY/m:0;var i=Math.round(p*(N-1));return i-i%ST}
function near(i){for(var k=0;k<N;k+=ST){if(ok[i-k])return i-k;if(ok[i+k])return i+k}return -1}
function req(){if(!q){q=1;requestAnimationFrame(draw)}}
function draw(){q=0;var c=near(rm?0:idx());if(c<0||c===last)return;last=c;var im=fr[c],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),dw=im.naturalWidth*s,dh=im.naturalHeight*s;x.drawImage(im,(W-dw)/2,(H-dh)/2,dw,dh)}
load(0);var order=[],i;for(i=0;i<N;i+=ST*6)order.push(i);for(i=0;i<N;i+=ST)if(order.indexOf(i)<0)order.push(i);
var j=0;function pump(){for(var k=0;k<4&&j<order.length;k++)load(order[j++]);if(j<order.length)setTimeout(pump,150)}
if(!rm)setTimeout(pump,400);
addEventListener('scroll',function(){load(idx());req()},{passive:true});addEventListener('resize',size);size();})();
