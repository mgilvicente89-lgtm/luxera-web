"""Mapa orientativo de la Costa del Sol, dibujado con coordenadas reales (sin imágenes ni servicios externos)."""
from base import *
import math
LO0,LO1,LA0,LA1=-5.335,-4.335,36.262,36.772; AN=1200; AL=round(AN*(LA1-LA0)/((LO1-LO0)*math.cos(math.radians(36.5))))
def xy(la,lo): return (round((lo-LO0)/(LO1-LO0)*AN,1),round((LA1-la)/(LA1-LA0)*AL,1))
COSTA=[(36.255,-5.312),(36.272,-5.298),(36.288,-5.279),(36.301,-5.264),(36.312,-5.246),(36.334,-5.234),(36.355,-5.228),(36.374,-5.223),(36.388,-5.207),(36.402,-5.182),(36.413,-5.160),(36.4215,-5.146),(36.428,-5.128),(36.440,-5.103),(36.451,-5.075),(36.458,-5.045),(36.464,-5.015),(36.470,-4.990),(36.4765,-4.968),(36.4835,-4.9525),(36.492,-4.934),(36.502,-4.908),(36.5065,-4.885),(36.5055,-4.858),(36.501,-4.826),(36.492,-4.790),(36.4845,-4.762),(36.4835,-4.742),(36.4855,-4.715),(36.494,-4.690),(36.504,-4.669),(36.511,-4.648),(36.523,-4.630),(36.539,-4.6205),(36.556,-4.609),(36.571,-4.592),(36.579,-4.566),(36.586,-4.541),(36.594,-4.518),(36.603,-4.505),(36.616,-4.496),(36.632,-4.483),(36.653,-4.466),(36.676,-4.450),(36.697,-4.4395),(36.7115,-4.4275),(36.7175,-4.410),(36.7215,-4.388),(36.7195,-4.362),(36.7155,-4.330),(36.714,-4.32)]
# clave: lat, lon, dx, dy, alineación de la etiqueta
PU={'sotogrande':(36.2886,-5.2860,20,6,'s'),'estepona':(36.4256,-5.1459,20,26,'s'),'benahavis':(36.5236,-5.0460,-20,-12,'e'),'puerto-banus':(36.4865,-4.9535,14,34,'s'),'marbella':(36.5101,-4.8825,0,-24,'m'),'san-pedro-alcantara':(36.4866,-4.9898,-18,8,'e'),
    'mijas':(36.5957,-4.6373,-18,-14,'e'),'fuengirola':(36.5415,-4.6235,22,12,'s'),'benalmadena':(36.5940,-4.5250,22,16,'s'),'malaga':(36.7190,-4.4180,-20,-14,'e')}
# la etiqueta de la zona activa es mayor: en estas tres se saldría del mapa y va en otro sitio
AC={'benalmadena':(10,-58,'e'),'fuengirola':(-28,-25,'e'),'benahavis':(0,-42,'m')}
CORTO={'san-pedro-alcantara':'San Pedro'}   # en el mapa, el nombre corto
VI=AL/1.05   # ancho que se ve en el móvil, donde el recuadro es 1:1,05
def curva(ps):
    'curva suave que pasa por los puntos'
    o=f'M{ps[0][0]} {ps[0][1]}'
    for i in range(len(ps)-1):
        a=ps[max(i-1,0)]; p=ps[i]; q=ps[i+1]; z=ps[min(i+2,len(ps)-1)]
        o+=f'C{p[0]+(q[0]-a[0])/6:.1f} {p[1]+(q[1]-a[1])/6:.1f} {q[0]-(z[0]-p[0])/6:.1f} {q[1]-(z[1]-p[1])/6:.1f} {q[0]} {q[1]}'
    return o
def mapa(l,act='marbella',enlaces=True):
    c=curva([xy(*p) for p in COSTA]); tierra=c+f'L{AN+40} -40L-40 -40L-40 {AL+40}Z'
    olas=''.join(f'<path d="{c}" transform="translate({d*.62:.0f} {d})" stroke-opacity="{.85-.105*n:.2f}"/>' for n,d in enumerate((16,36,62,96,138,190,252)))
    o=''; ca={}
    for k,n in ZONAS:   # qué ocupa cada punto con su etiqueta
        n=CORTO.get(k,n)
        la,lo,dx,dy,al=PU[k]; x,y=xy(la,lo); si=k==act; w=total(n)*40 if si else len(n)*14.4
        if si: dx,dy,al=AC.get(k,(dx*1.3,dy*1.15,al))
        tx=x+dx; a,z=(tx,tx+w) if al=='s' else (tx-w/2,tx+w/2) if al=='m' else (tx-w,tx)
        ca[k]=(min(a,x-16),max(z,x+16),tx,y+dy,al)
    cx=(ca[act][0]+ca[act][1])/2; v0=min(max(cx-VI/2,0),AN-VI); fi,fd=v0>0,v0<AN-VI
    for k,n in ZONAS:
        n=CORTO.get(k,n); la,lo=PU[k][:2]; x,y=xy(la,lo); si=k==act; a,z,tx,ty,al=ca[k]
        fu=not si and (a<v0+(56 if fi else 6) or z>v0+VI-(56 if fd else 6))   # en el móvil no cabría entera: se quita
        t=(f'<circle cx="{x}" cy="{y}" r="{46 if si else 30}" fill="transparent"/>'+(f'<circle class="ond" cx="{x}" cy="{y}" r="34"/>' if si else '')+f'<circle class="pt" cx="{x}" cy="{y}" r="{13 if si else 7}"/>'
           f'<text x="{tx:.0f}" y="{ty:.0f}"{"" if al=="s" else " text-anchor=middle" if al=="m" else " text-anchor=end"}>{e(n)}</text>')
        o+=(f'<a href="{r(f"/zonas/{k}/",l)}" class="{"si" if si else "fu" if fu else ""}"{" aria-current=page" if si and enlaces==2 else ""}>{t}</a>' if enlaces else f'<g class="{"si" if si else "fu" if fu else ""}">{t}</g>')
    ax,ay=xy(*PU[act][:2])
    return (f'<div class="mapa" style="--mx:{cx/AN:.3f};--fi:{.95 if fi else 0:g};--fd:{.95 if fd else 0:g}"><svg viewBox="0 0 {AN} {AL}" preserveAspectRatio="xMidYMid slice" role="group" aria-label="{e(("Mapa orientativo de la Costa del Sol","Approximate map of the Costa del Sol","Übersichtskarte der Costa del Sol","Overzichtskaart van de Costa del Sol","Carte indicative de la Costa del Sol")[ix(l)])}">'
            f'<defs><linearGradient id="mt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf1e9"/><stop offset=".55" stop-color="#ecdcd1"/><stop offset="1" stop-color="#dcc7ba"/></linearGradient><radialGradient id="ms" cx="{ax/AN:.2f}" cy="{min(ay/AL+.12,1):.2f}" r=".7"><stop offset="0" stop-color="#e3d2c7"/><stop offset=".45" stop-color="#c4ac9f"/><stop offset="1" stop-color="#a98f82"/></radialGradient></defs>'
            f'<rect width="{AN}" height="{AL}" fill="url(#ms)"/><g fill="none" stroke="#fff" stroke-width="1.6">{olas}</g><path d="{tierra}" fill="url(#mt)"/><path d="{c}" fill="none" stroke="#8d6453" stroke-width="2.4"/>{o}</svg></div>')
