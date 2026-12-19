import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from optb import *
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def svg(body,defs=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2000 -2000 4000 4000"><defs>{defs}</defs><g id="c">{body}</g></svg>'
I={}
I['satellite']=svg(satellite(0,0,1.0))
I['drone']=svg(drone(0,0,1.6))
I['in-situ-station']=svg(station(0,0,1.0))
I['data-layers']=svg(layers(0,0,1.0))
d,b=globe(0,0,300,'gc'); I['globe-with-orbits']=svg(b,d)
d,b=globe(0,0,300,'gc2'); b=b.split('<circle cx="0" cy="0" r="370"')[0]; I['globe']=svg(b,d)
I['network']=svg(mesh([(0,80),(80,0),(150,70),(230,15),(300,80)]))
gr='<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1200" y2="0"><stop offset="0" stop-color="#71ACB2"/><stop offset="0.5" stop-color="#0060A9"/><stop offset="1" stop-color="#008B7B"/></linearGradient>'
I['data-stream']=svg(wave(0,300,1200,0,16,'g',amp=60),gr)
I['core-node']=svg(f'<circle cx="0" cy="0" r="16" fill="#FFFFFF" stroke="{BLUE}" stroke-width="3"/><circle cx="0" cy="0" r="6" fill="{GREEN}"/>')
for n,c in [('teal',TEAL),('blue',BLUE),('green',GREEN)]: I['node-'+n]=svg(node(0,0,c,7))
for k,v in I.items(): open(f'{out}/{k}.svg','w').write(v)
print(len(I))
