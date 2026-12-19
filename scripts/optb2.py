import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from optb import *
OUT=sys.argv[1]
def grad(W): return f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0"><stop offset="0" stop-color="{TEAL}"/><stop offset="0.5" stop-color="{BLUE}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>'
def svg(W,H,defs,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{body}</svg>'
def bundle(x0,y0,x1,y1,n,amp=25,sp=6,sw=1.6):
    out=''
    for i in range(n):
        pts=[]
        for j in range(101):
            t=j/100; x=x0+(x1-x0)*t; e=t*t*(3-2*t)
            y=y0+(y1-y0)*e+amp*math.sin(t*math.pi*2+i*0.15)*(1-t)+(i-n/2)*sp*(1-0.75*e)
            pts.append((x,y))
        out+=f'<path d="{path(pts)}" fill="none" stroke="url(#g)" stroke-width="{sw}" stroke-opacity="{0.6+0.4*(1-abs(i-n/2)/(n/2)):.2f}"/>'
    return out

# ---- generic key visual (1920x1080): Earth arc + data stream + nodes only
def generic():
    W,H=1920,1080
    d,gb=globe(1560,1500,820,'gc')
    b=wave(0,1080,1250,760,18,'g',amp=70)+gb
    for t in [0.3,0.5,0.7,0.88]:
        x,y=wavept(0,1080,1250,760,t,amp=70,i=9,n=18); b+=node(x,y,[TEAL,BLUE,GREEN][int(t*2.99)])
    for x,y in [(1240,960),(1500,880),(1760,950)]: b+=node(x,y,GREEN,6)
    # a few linked nodes rising off the arc
    pts=[(1180,620),(1330,540),(1490,590),(1640,520)]
    for a,c in zip(pts,pts[1:]): b+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{c[0]}" y2="{c[1]}" stroke="{BLUE}" stroke-width="1.6" stroke-opacity="0.55"/>'
    for x,y in pts: b+=node(x,y,BLUE,6)
    open(os.path.join(OUT,'optb-generic.svg'),'w').write(svg(W,H,grad(W)+d,b))

W,H=1920,552
# ---- D1: in-situ station and project streams merging into one flow toward the Earth
def d1():
    d,gb=globe(1900,1000,640,'gc')
    b=''
    for k,(x0,y0) in enumerate([(380,300),(140,420),(620,520)]):
        b+=bundle(x0,y0,1720,430,7,amp=22)
        b+=node(x0,y0+(0-3.5)*6,TEAL,6)
    b+=gb
    b+=station(250,540,0.95)
    for x,y in [(1560,470),(1760,440)]: b+=node(x,y,GREEN,6)
    open(os.path.join(OUT,'optb-d1.svg'),'w').write(svg(W,H,grad(W)+d,b))

# ---- D2: one stream feeding large stacked data layers on a regular grid
def d2():
    b=''
    # dot grid (machine-readable)
    for gx in range(1180,1900,40):
        for gy in range(80,540,40):
            b+=f'<circle cx="{gx}" cy="{gy}" r="2.2" fill="{BLUE}" fill-opacity="{0.15+0.5*min(1,(gx-1180)/600):.2f}"/>'
    b+=bundle(0,500,1180,300,14,amp=40,sp=7)
    b+=node(1180,300,BLUE,8)
    b+=layers(1480,250,1.55)
    for x,y in [(300,452),(620,400),(900,330)]: b+=node(x,y,TEAL,6)
    open(os.path.join(OUT,'optb-d2.svg'),'w').write(svg(W,H,grad(W),b))

# ---- D3: the Earth as backbone, ringed by a sustained network of linked stations
def d3():
    cx,cy,r=1060,1180,820
    d,gb=globe(cx,cy,r,'gc')
    b=bundle(0,520,960,420,12,amp=20)
    b+=gb
    R=r+110; pts=[]
    for a in range(-62,63,11):
        th=math.radians(a-90); x=cx+R*math.cos(th); y=cy+R*math.sin(th)
        sx=cx+r*math.cos(th); sy=cy+r*math.sin(th)
        if y<H-10: pts.append((x,y,sx,sy))
    ring=[(x,y) for x,y,_,_ in pts]
    b+=f'<path d="{path(ring)}" fill="none" stroke="{GREEN}" stroke-width="2.6"/>'
    for k,(x,y,sx,sy) in enumerate(pts):
        b+=f'<line x1="{f(sx)}" y1="{f(sy)}" x2="{f(x)}" y2="{f(y)}" stroke="{GREEN}" stroke-width="2"/>'
        b+=f'<circle cx="{f(sx)}" cy="{f(sy)}" r="3.5" fill="{GREEN}"/>'
        b+=node(x,y,[TEAL,GREEN,BLUE][k%3],7)
    open(os.path.join(OUT,'optb-d3.svg'),'w').write(svg(W,H,grad(W)+d,b))

# ---- D4: every source linked into one network
def d4():
    d,gb=globe(1000,1250,820,'gc')
    b=wave(0,560,900,470,12,'g',amp=30)+gb
    hubs=[(205,300),(560,200),(900,120),(1260,150),(1480,250),(1760,200)]
    b+=station(205,520,0.85)
    b+=drone(560,230,0.8)
    b+=layers(1480,320,0.8)
    b+=satellite(1760,130,0.6)
    core=(1000,300)
    links=[(0,1),(1,2),(2,3),(3,4),(4,5),(0,6),(1,6),(2,6),(3,6),(4,6),(5,6)]
    P=hubs[:]
    P[0]=(205,300); P[1]=(560,250); P[2]=(860,190); P[3]=(1170,180); P[4]=(1480,250); P[5]=(1760,175)
    P.append(core)
    for a,c in links: b+=f'<line x1="{P[a][0]}" y1="{P[a][1]}" x2="{P[c][0]}" y2="{P[c][1]}" stroke="{BLUE}" stroke-width="1.6" stroke-opacity="0.5"/>'
    for k,(x,y) in enumerate(P[:-1]): b+=node(x,y,[TEAL,TEAL,BLUE,BLUE,GREEN,GREEN][k],6)
    b+=f'<circle cx="{core[0]}" cy="{core[1]}" r="16" fill="#FFFFFF" stroke="{BLUE}" stroke-width="3"/><circle cx="{core[0]}" cy="{core[1]}" r="6" fill="{GREEN}"/>'
    for x,y in [(820,520),(1100,480),(1340,530)]: b+=node(x,y,GREEN,6)
    open(os.path.join(OUT,'optb-d4.svg'),'w').write(svg(W,H,grad(W)+d,b))
generic(); d1(); d2(); d3(); d4()
