import math, sys, os
TEAL,BLUE,GREEN='#71ACB2','#0060A9','#008B7B'
T30,B30,G30='#D4E6E8','#B2CFE5','#B2DCD7'
def f(v): return f'{v:.1f}'
def path(pts): return 'M'+' L'.join(f'{f(x)} {f(y)}' for x,y in pts)

def globe(cx,cy,r,cid):
    s=f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    defs=s; b=''
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{BLUE}" stroke-width="3"/>'
    g=f'<g clip-path="url(#{cid})" fill="none">'
    # latitudes as tilted perspective ellipses
    for k in range(-5,6):
        yy=cy+k*r/6.0
        rx=math.sqrt(max(r*r-(yy-cy)**2,0))
        g+=f'<ellipse cx="{cx}" cy="{f(yy)}" rx="{f(rx)}" ry="{f(rx*0.14)}" stroke="{TEAL}" stroke-width="1.6" stroke-opacity="0.75"/>'
    for k in range(1,7):
        rx=r*k/6.5
        g+=f'<ellipse cx="{cx}" cy="{cy}" rx="{f(rx)}" ry="{r}" stroke="{GREEN}" stroke-width="1.5" stroke-opacity="0.6"/>'
    g+='</g>'
    b+=g
    # orbits
    for dr,op in [(70,0.5),(150,0.3)]:
        b+=f'<circle cx="{cx}" cy="{cy}" r="{r+dr}" fill="none" stroke="{TEAL}" stroke-width="1.4" stroke-opacity="{op}" stroke-dasharray="2 10" stroke-linecap="round"/>'
    return defs,b

def wave(x0,y0,x1,y1,n,gid,amp=60,sp=7):
    out=''
    for i in range(n):
        pts=[]
        for t in [j/120 for j in range(121)]:
            x=x0+(x1-x0)*t
            base=y0+(y1-y0)*(t*t*(3-2*t))
            y=base+amp*math.sin(t*math.pi*2.2+0.6+i*0.07)*(1-t*0.5)+(i-n/2)*sp*(1-0.6*t)
            pts.append((x,y))
        out+=f'<path d="{path(pts)}" fill="none" stroke="url(#{gid})" stroke-width="1.8" stroke-opacity="{0.55+0.45*(1-abs(i-n/2)/(n/2)):.2f}"/>'
    return out

def wavept(x0,y0,x1,y1,t,amp=60,i=0,n=1,sp=7):
    x=x0+(x1-x0)*t; base=y0+(y1-y0)*(t*t*(3-2*t))
    return x, base+amp*math.sin(t*math.pi*2.2+0.6+i*0.07)*(1-t*0.5)+(i-n/2)*sp*(1-0.6*t)

def node(x,y,c,r=7): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#FFFFFF" stroke="{c}" stroke-width="2.6"/>'

def station(x,y,s=1.0):
    c=BLUE; w=2.4
    h=230*s
    b=f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">'
    b+=f'<line x1="{x}" y1="{y}" x2="{x}" y2="{f(y-h)}"/>'
    b+=f'<line x1="{f(x-26*s)}" y1="{y}" x2="{x}" y2="{f(y-60*s)}"/><line x1="{f(x+26*s)}" y1="{y}" x2="{x}" y2="{f(y-60*s)}"/>'
    # anemometer
    ty=y-h
    b+=f'<line x1="{f(x-34*s)}" y1="{f(ty)}" x2="{f(x+34*s)}" y2="{f(ty)}"/>'
    for dx in (-34,34): b+=f'<path d="M{f(x+dx*s)} {f(ty)} a{f(9*s)} {f(9*s)} 0 0 {1 if dx>0 else 0} 0 {f(-14*s)}"/>'
    # wind vane
    b+=f'<line x1="{x}" y1="{f(ty-6*s)}" x2="{x}" y2="{f(ty-26*s)}"/><path d="M{f(x-18*s)} {f(ty-26*s)} L{f(x+16*s)} {f(ty-26*s)} M{f(x+16*s)} {f(ty-26*s)} l{f(-8*s)} {f(-6*s)} M{f(x-18*s)} {f(ty-26*s)} l{f(6*s)} {f(-8*s)}"/>'
    # sensor box
    b+=f'<rect x="{f(x-40*s)}" y="{f(y-150*s)}" width="{f(26*s)}" height="{f(34*s)}" rx="3" fill="{T30}"/><line x1="{f(x-14*s)}" y1="{f(y-133*s)}" x2="{x}" y2="{f(y-133*s)}"/>'
    # solar panel
    b+=f'<path d="M{f(x+6*s)} {f(y-95*s)} L{f(x+62*s)} {f(y-112*s)} L{f(x+70*s)} {f(y-82*s)} L{f(x+14*s)} {f(y-65*s)} Z" fill="{B30}"/><line x1="{f(x+34*s)}" y1="{f(y-103*s)}" x2="{f(x+42*s)}" y2="{f(y-73*s)}"/><line x1="{x}" y1="{f(y-80*s)}" x2="{f(x+10*s)}" y2="{f(y-80*s)}"/>'
    b+='</g>'
    return b

def drone(x,y,s=1.0):
    c=BLUE
    b=f'<g fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round">'
    b+=f'<rect x="{f(x-18*s)}" y="{f(y-8*s)}" width="{f(36*s)}" height="{f(16*s)}" rx="{f(6*s)}" fill="{B30}"/>'
    for dx in (-1,1):
        b+=f'<line x1="{f(x+dx*18*s)}" y1="{f(y-2*s)}" x2="{f(x+dx*52*s)}" y2="{f(y-12*s)}"/>'
        b+=f'<line x1="{f(x+dx*52*s)}" y1="{f(y-12*s)}" x2="{f(x+dx*52*s)}" y2="{f(y-20*s)}"/>'
        b+=f'<ellipse cx="{f(x+dx*52*s)}" cy="{f(y-22*s)}" rx="{f(22*s)}" ry="{f(4*s)}" stroke="{TEAL}"/>'
    b+=f'<circle cx="{x}" cy="{f(y+14*s)}" r="{f(5*s)}" fill="{T30}"/><line x1="{f(x-10*s)}" y1="{f(y+8*s)}" x2="{f(x-14*s)}" y2="{f(y+20*s)}"/><line x1="{f(x+10*s)}" y1="{f(y+8*s)}" x2="{f(x+14*s)}" y2="{f(y+20*s)}"/>'
    b+='</g>'; return b

def satellite(x,y,s=1.0,ang=-18):
    b=f'<g transform="translate({x} {y}) rotate({ang}) scale({s})" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-linejoin="round">'
    b+='<rect x="-22" y="-30" width="44" height="60" rx="8" fill="#FFFFFF"/><circle cx="0" cy="38" r="7" fill="'+T30+'"/>'
    for sx in (-1,1):
        x0=-150 if sx<0 else 34
        b+=f'<line x1="{22*sx}" y1="0" x2="{34*sx if sx>0 else -34}" y2="0"/>'
        b+=f'<rect x="{x0}" y="-20" width="116" height="40" fill="{B30}"/>'
        for k in range(1,4): b+=f'<line x1="{x0+k*29}" y1="-20" x2="{x0+k*29}" y2="20"/>'
        b+=f'<line x1="{x0}" y1="0" x2="{x0+116}" y2="0"/>'
    b+='</g>'; return b

def layers(x,y,s=1.0):
    cols=[(GREEN,G30),(BLUE,B30),(TEAL,T30)]
    b=''
    w,h=170*s,62*s
    for k,(c,fl) in enumerate(cols):
        yy=y+k*36*s
        b+=f'<path d="M{f(x)} {f(yy-h)} L{f(x+w)} {f(yy)} L{f(x)} {f(yy+h)} L{f(x-w)} {f(yy)} Z" fill="{fl}" fill-opacity="0.85" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>'
    # tiny grid on top layer
    yy=y
    for k in range(1,4):
        t=k/4
        b+=f'<line x1="{f(x-w+w*t)}" y1="{f(yy-h*t)}" x2="{f(x+w*t)}" y2="{f(yy+h-h*t)}" stroke="{GREEN}" stroke-width="1" stroke-opacity="0.6"/>'
    return b

def mesh(pts,c=BLUE):
    b=''
    for a,bb in [(0,1),(1,2),(0,2),(2,3),(1,3),(3,4)]:
        b+=f'<line x1="{f(pts[a][0])}" y1="{f(pts[a][1])}" x2="{f(pts[bb][0])}" y2="{f(pts[bb][1])}" stroke="{c}" stroke-width="1.6" stroke-opacity="0.6"/>'
    for x,y in pts: b+=node(x,y,BLUE,6)
    return b

def compose(W,H,cfg):
    defs=f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0"><stop offset="0" stop-color="{TEAL}"/><stop offset="0.5" stop-color="{BLUE}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>'
    cx,cy,r=cfg['globe']
    d,gb=globe(cx,cy,r,'gc'); defs+=d
    body=''
    # hills (two simple ridge lines) on left
    for k,(op,dy) in enumerate([(0.45,0),(0.3,40)]):
        pts=[(x, cfg['hill']+dy-70*math.sin(x/cfg['hw']*math.pi+0.3+k)*math.exp(-x/cfg['hw']/1.6)) for x in range(0,int(cfg['hw']*1.6),8)]
        body+=f'<path d="{path(pts)}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-opacity="{op}"/>'
    wx0,wy0,wx1,wy1=cfg['wave']
    body+=wave(wx0,wy0,wx1,wy1,16,'g',amp=cfg.get('amp',60))
    body+=gb
    # nodes along wave & onto globe
    for t in cfg['wnodes']:
        x,y=wavept(wx0,wy0,wx1,wy1,t,amp=cfg.get('amp',60),i=8,n=16)
        body+=node(x,y,[TEAL,BLUE,GREEN][int(t*2.99)])
    for (x,y) in cfg['gnodes']: body+=node(x,y,GREEN,6)
    sx,sy,ss=cfg['station']; body+=station(sx,sy,ss)
    dx,dy,ds=cfg['drone']; body+=drone(dx,dy,ds)
    body+=mesh(cfg['mesh'])
    lx,ly,ls=cfg['layers']
    tx,ty,ts=cfg['sat']
    # beam from satellite to layers
    body+=f'<path d="M{f(tx)} {f(ty+40*ts)} L{f(lx-120*ls)} {f(ly-30*ls)} M{f(tx)} {f(ty+40*ts)} L{f(lx+120*ls)} {f(ly-30*ls)}" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="3 7" stroke-linecap="round" fill="none"/>'
    body+=layers(lx,ly,ls)
    body+=satellite(tx,ty,ts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{body}</svg>'

if __name__=='__main__':
    wide=dict(globe=(1560,1500,820),hill=820,hw=560,wave=(0,1080,1250,760),amp=70,
              wnodes=[0.3,0.5,0.7,0.88],gnodes=[(1240,960),(1500,880),(1760,950)],
              station=(250,880,1.0),drone=(640,620,1.0),
              mesh=[(930,640),(1010,560),(1080,630),(1160,575),(1230,640)],
              layers=(1520,560,0.95),sat=(1640,250,0.9))
    sq=dict(globe=(800,1520,700),hill=880,hw=380,wave=(0,1080,700,880),amp=50,
            wnodes=[0.25,0.55,0.85],gnodes=[(560,1000),(820,900),(1040,960)],
            station=(170,940,0.85),drone=(420,770,0.8),
            mesh=[(560,730),(620,670),(680,720),(740,680),(790,740)],
            layers=(860,700,0.7),sat=(930,500,0.65))
    open(os.path.join(sys.argv[1],'optb-wide.svg'),'w').write(compose(1920,1080,wide))
    open(os.path.join(sys.argv[1],'optb-square.svg'),'w').write(compose(1080,1080,sq))
