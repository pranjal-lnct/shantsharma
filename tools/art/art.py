import random, math
W,H=2000,1125
def mix(a,b,t):
    a=[int(a[i:i+2],16) for i in(1,3,5)]; b=[int(b[i:i+2],16) for i in(1,3,5)]
    return "#%02x%02x%02x"%tuple(round(x+(y-x)*t) for x,y in zip(a,b))
class Art:
    def __init__(s,seed): s.o=[]; s.d=[]; s.r=random.Random(seed); s.n=0
    def a(s,x): s.o.append(x); return s
    def id(s): s.n+=1; return f"i{s.n}"
    def grad(s,stops,x1=0,y1=0,x2=0,y2=1,rad=None):
        i=s.id(); st="".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{q}"/>' for o,c,q in [(*t,1)[:3] if len(t)==2 else t for t in stops])
        s.d.append(f'<radialGradient id="{i}" cx="{rad[0]}" cy="{rad[1]}" r="{rad[2]}" gradientUnits="userSpaceOnUse">{st}</radialGradient>' if rad else f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>'); return f"url(#{i})"
    def sky(s,*st): return s.a(f'<rect width="{W}" height="{H}" fill="{s.grad(st)}"/>')
    def ridge(s,y,amp,step=20,rough=1.0,tilt=0):
        ph=[s.r.uniform(0,6.3) for _ in range(6)]; f=[.0016,.0034,.0071,.015,.031,.06]; w=[1,.55,.3,.13*rough,.07*rough,.035*rough]
        return [(x,y+tilt*(x-W/2)+amp*sum(w[k]*math.sin(x*f[k]+ph[k]) for k in range(6))) for x in range(-40,W+61,step)]
    def land(s,p,fill,bottom=H): 
        s.a('<path d="M'+" L".join(f"{x:.0f} {y:.1f}" for x,y in p)+f' L{W+60} {bottom} L-40 {bottom}Z" fill="{fill}"/>'); return p
    def y(s,p,x):
        for (a,b),(c,d) in zip(p,p[1:]):
            if a<=x<=c: return b+(d-b)*(x-a)/(c-a)
        return p[-1][1]
    def forest(s,p,col,hi,n=160,sz=(9,22),x0=-20,x1=W+20,dens=None):
        for _ in range(n):
            x=s.r.uniform(x0,x1)
            if dens and s.r.random()>dens(x): continue
            y=s.y(p,x)+s.r.uniform(0,sz[1]*.6); z=s.r.uniform(*sz)
            s.a(f'<ellipse cx="{x:.0f}" cy="{y-z*.6:.0f}" rx="{z*.9:.1f}" ry="{z:.1f}" fill="{mix(col,hi,s.r.random()*.55)}"/>')
    def tree(s,x,y,h,trunk,dark,light,lx=-1,spread=1.0,n=95,leaves=True):
        t=h*.055; g=[]
        g.append(f'<path d="M{x-t*1.7} {y}Q{x-t*.7} {y-h*.2} {x-t*.8} {y-h*.5}L{x+t*.7} {y-h*.5}Q{x+t*.8} {y-h*.2} {x+t*2} {y}Z" fill="{trunk}"/>')
        for k in range(7):
            an=math.radians(-155+k*21+s.r.uniform(-7,7)); L=h*s.r.uniform(.28,.42)*(1 if abs(k-3)>1 else 1.1); ex=x+math.cos(an)*L*spread; ey=y-h*.45+math.sin(an)*L
            g.append(f'<path d="M{x} {y-h*.42}Q{x+(ex-x)*.35} {y-h*.55} {ex:.0f} {ey:.0f}" stroke="{trunk}" stroke-width="{t*s.r.uniform(.5,.95):.1f}" fill="none" stroke-linecap="round"/>')
        if leaves:
            B=[]
            for k in range(n):
                an=s.r.uniform(0,6.28); q=math.sqrt(s.r.random()); B.append((x+math.cos(an)*q*h*.46*spread,y-h*.74+math.sin(an)*q*h*.27,h*s.r.uniform(.05,.1)))
            B.sort(key=lambda b:(b[0]-x)*lx*.6-b[1]*1.0 if False else -(((b[0]-x)*lx)/h-(b[1]-(y-h*.74))/h*1.3))
            B.sort(key=lambda b:((b[0]-x)*lx)/h*.7-(b[1]-(y-h*.74))/h*1.5)
            for i,(a,b,c) in enumerate(B):
                f=i/len(B); g.append(f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{c*1.25:.0f}" ry="{c*.85:.0f}" fill="{mix(dark,light,max(0,f*1.05-.12))}"/>')
            for k in range(int(n*2.2)):
                a,b,c=B[s.r.randrange(len(B)//3,len(B))]; g.append(f'<ellipse cx="{a+s.r.uniform(-c,c)*1.2:.0f}" cy="{b+s.r.uniform(-c,c):.0f}" rx="{h*.013:.1f}" ry="{h*.006:.1f}" transform="rotate({s.r.uniform(20,80):.0f} {a:.0f} {b:.0f})" fill="{mix(dark,light,s.r.uniform(.6,1.2) if s.r.random()<.7 else .1) if True else 0}"/>')
        s.a("<g>"+"".join(g)+"</g>")
    def hut(s,x,y,w,wall,shade,roof,roof2,door="#2a1a14",lamp=None):
        h=w*.36; e=w*.08; rh=w*.3
        s.a(f'<path d="M{x} {y-h}H{x+w*.68}V{y}H{x}Z" fill="{wall}"/><path d="M{x+w*.68} {y-h}L{x+w} {y-h*.96}V{y-h*.05}L{x+w*.68} {y}Z" fill="{shade}"/><path d="M{x} {y-h*.16}H{x+w*.68}V{y}H{x}Z" fill="{shade}" opacity=".55"/>')
        s.a(f'<rect x="{x+w*.27}" y="{y-h*.74}" width="{w*.13}" height="{h*.74}" fill="{lamp or door}"/><rect x="{x+w*.5}" y="{y-h*.66}" width="{w*.08}" height="{h*.24}" fill="{lamp or door}"/>')
        s.a(f'<path d="M{x-e} {y-h*.9}L{x+w*.12} {y-h-rh}H{x+w*.8}L{x+w*.68+e*.4} {y-h*.9}Z" fill="{roof}"/><path d="M{x+w*.8} {y-h-rh}L{x+w+e*.8} {y-h*.86}L{x+w*.68+e*.4} {y-h*.9}Z" fill="{roof2}"/>')
        for k in range(1,6):
            t=k/6; yy=y-h*.9-(rh+h*.1)*t; xa=x-e+(w*.12+e)*t; xb=x+w*.68+e*.4+(w*.12-e*.4)*t; s.a(f'<path d="M{xa:.0f} {yy:.0f}H{xb:.0f}" stroke="{roof2}" stroke-width="{max(1,w*.008):.1f}" opacity=".7"/>')
        for k in range(1,16):
            t=k/16; s.a(f'<path d="M{x-e+(w*.68+e*1.4)*t:.0f} {y-h*.9:.0f}L{x+w*.12+w*.68*t:.0f} {y-h-rh:.0f}" stroke="{roof2}" stroke-width="{max(.7,w*.004):.1f}" opacity=".45"/>')
    def fig(s,x,y,h,inner,flip=1): s.a(f'<g transform="translate({x:.1f} {y:.1f}) scale({h/100*flip:.3f} {h/100:.3f})">{inner}</g>')
    def cloud(s,x,y,w,h,cols,n=60,blur=10):
        i=s.id(); s.d.append(f'<filter id="{i}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{blur}"/></filter>'); g=[]
        P=sorted(((s.r.gauss(0,.34),s.r.gauss(0,.3)) for _ in range(n)),key=lambda p:-p[1])
        for k,(a,b) in enumerate(P):
            q=w*s.r.uniform(.07,.17); g.append(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{q:.0f}" ry="{q*.55:.0f}" fill="{mix(cols[0],cols[1],k/n)}"/>')
        s.a(f'<g filter="url(#{i})">{"".join(g)}</g>')
    def glow(s,x,y,r,c,o=.9): s.a(f'<rect width="{W}" height="{H}" fill="{s.grad([(0,c,o),(.35,c,o*.45),(1,c,0)],rad=(x,y,r))}"/>')
    def haze(s,y,h,c,o): s.a(f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="{s.grad([(0,c,0),(.5,c,o),(1,c,0)])}"/>')
    def rain(s,n,c,L=(30,90),slant=.22,o=(.12,.5),w=(1,2.6)):
        s.a(f'<g stroke="{c}" stroke-linecap="round">'+"".join((lambda x,y,l:f'<path d="M{x:.0f} {y:.0f}l{-l*slant:.0f} {l:.0f}" stroke-width="{s.r.uniform(*w):.1f}" opacity="{s.r.uniform(*o):.2f}"/>')(s.r.uniform(0,W+200),s.r.uniform(-90,H),s.r.uniform(*L)) for _ in range(n))+"</g>")
    def grass(s,p,cols,n,h=(8,26),x0=0,x1=W,dy=(0,40)):
        g=[]
        for _ in range(n):
            x=s.r.uniform(x0,x1); y=(s.y(p,x) if p else 0)+s.r.uniform(*dy); q=s.r.uniform(*h); b=s.r.uniform(-.4,.4)
            g.append(f'<path d="M{x:.0f} {y:.0f}q{b*q*.3:.1f} {-q*.6:.1f} {b*q:.1f} {-q:.1f}" stroke="{s.r.choice(cols)}" stroke-width="{max(1,q*.09):.1f}"/>')
        s.a(f'<g fill="none" stroke-linecap="round">{"".join(g)}</g>')
    def furrows(s,p,c,n=16,gap=22,o=.35,grow=1.13,w=3):
        d=10; g=gap
        for k in range(n):
            s.a('<path d="M'+" L".join(f"{x:.0f} {y+d+5*math.sin(x*.008+k):.1f}" for x,y in p[::3])+f'" fill="none" stroke="{c}" stroke-width="{w*(1+k*.12):.1f}" opacity="{o}"/>'); d+=g; g*=grow
    def pond(s,cx,cy,rx,ry,top,bot,bank,bank2,shine="#ffffff",o=.5,n=26):
        def blob(k,dy=0,f=1.0):
            q=[]
            for a in range(0,360,12):
                t=math.radians(a); m=1+.05*math.sin(3*t+cx)+.035*math.sin(5*t+1.3); q.append(f"{cx+math.cos(t)*rx*k*m:.0f} {cy+dy+math.sin(t)*ry*k*m*f:.0f}")
            return "M"+" L".join(q)+"Z"
        s.a(f'<path d="{blob(1.13,ry*.05,1.12)}" fill="{bank2}"/><path d="{blob(1.075,-ry*.03,1.06)}" fill="{bank}"/><path d="{blob(1)}" fill="{s.grad([(0,top),(1,bot)])}"/>')
        i=s.id(); s.d.append(f'<clipPath id="{i}"><path d="{blob(1)}"/></clipPath>'); g=[]
        for _ in range(n):
            y=s.r.uniform(-.9,.95); L=rx*s.r.uniform(.05,.3)*(.6+y*.3); x=s.r.uniform(-.8,.8)*rx; g.append(f'<path d="M{cx+x-L:.0f} {cy+y*ry:.0f}q{L:.0f} {ry*.02:.1f} {2*L:.0f} 0" stroke="{shine}" stroke-width="{1.5+2.5*(y+1)/2:.1f}" opacity="{s.r.uniform(.15,o):.2f}"/>')
        s.a(f'<g clip-path="url(#{i})" fill="none" stroke-linecap="round">{"".join(g)}</g>'); return i
    def out(s,f,grain=.16,vig=.35):
        svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{"".join(s.d)}<radialGradient id="vg" cx=".5" cy=".48" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0806" stop-opacity="{vig}"/></radialGradient><filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".72" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 1.6 0 0 0 -.35"/></filter><filter id="gr2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="9"/><feColorMatrix type="saturate" values="0"/></filter></defs>{"".join(s.o)}<rect width="{W}" height="{H}" filter="url(#gr2)" opacity=".16" style="mix-blend-mode:soft-light"/><rect width="{W}" height="{H}" filter="url(#gr)" opacity="{grain}" style="mix-blend-mode:overlay"/><rect width="{W}" height="{H}" fill="url(#vg)"/></svg>'''
        open(f"/tmp/art/{f}.svg","w").write(svg)
# ---- people and animals, 100 units tall, feet at 0,0, facing right ----
SK="#6b4128"
def limb(p,c,w): return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def officer(shirt="#d9cfb8",tr="#4a4238",bag="#b5723a",hair="#1c1512",umb=False):
    return limb("M-2 -46L-13 -22L-17 -3",tr,9)+limb("M2 -46L11 -24L12 -3",tr,9.5)+f'<path d="M-22 1h12l1-6h-9zM8 1h14q1-5-6-6h-8z" fill="#231a15"/>'+limb("M-6 -76L-14 -60L-9 -47",mix(shirt,"#000000",.22),6)+f'<path d="M-9 -82Q0 -87 9 -82L11 -43Q0 -39 -10 -43Z" fill="{shirt}"/><path d="M2 -85Q9 -84 9 -82L11 -43Q6 -41 3 -41Z" fill="#fff" opacity=".14"/>'+limb("M-8 -82L9 -52",bag,2.4)+f'<path d="M4 -56h13l2 17h-16z" fill="{bag}"/><path d="M4 -56h13l1 5h-13z" fill="#000" opacity=".2"/>'+limb("M7 -77L17 -64L25 -72",shirt,6)+f'<circle cx="26" cy="-73" r="3" fill="{SK}"/><path d="M-3 -88h6v8h-6z" fill="{SK}"/><ellipse cx="1" cy="-93" rx="6.4" ry="7.4" fill="{SK}"/><path d="M-6 -92Q-7 -102 2 -101.500Q9 -100 7.500 -95Q1 -98 -2 -93Q-2 -88 -4 -88Z" fill="{hair}"/>'
def woman(sari="#b5381a",bl="#e0a030",pots=1,brass="#d6983a",hip=False,steel="#aeb8ba"):
    dk=mix(sari,"#000000",.3); o=f'<path d="M-10 -80Q-15 -45 -17 0L16 0Q14 -30 9 -52L9 -80Q0 -88 -10 -80Z" fill="{sari}"/><path d="M-10 -80Q-15 -45 -17 0L-7 0Q-6 -45 -2 -82Z" fill="{dk}"/>'+limb("M5 -2Q4 -30 -3 -52M12 -2Q10 -28 3 -50",dk,1.2)+f'<path d="M-17 -5L16 -5L16 0L-17 0Z" fill="{bl}"/><ellipse cx="9" cy="1" rx="6" ry="2.300" fill="{SK}"/><ellipse cx="2" cy="-92" rx="6" ry="7" fill="{SK}"/><path d="M-9 -78Q-9 -103 2 -101Q8 -100 7 -96Q-1 -97 -1 -88Q0 -80 9 -78L-2 -66Z" fill="{sari}"/><path d="M7.500 -96.500Q-1 -98 -1.500 -88" stroke="{bl}" stroke-width="1.600" fill="none"/>'
    if pots:
        o+=limb("M7 -76L17 -88L9 -106",SK,4)+limb("M6 -76L12 -82",bl,5.5); y=-101
        for k in range(pots):
            c=brass if k==0 else steel; q=10-k*1.8; o+=f'<path d="M{-q} {y-q*.9}Q{-q} {y} 1 {y}Q{q+2} {y} {q+2} {y-q*.9}Q{q+1} {y-q*1.55} 4 {y-q*1.7}L6 {y-q*2.05}H-4L-2 {y-q*1.7}Q{-q+1} {y-q*1.55} {-q} {y-q*.9}Z" fill="{c}"/><path d="M4 {y-q*1.5}Q{q} {y-q*1.2} {q} {y-q*.7}" stroke="#fff" stroke-width="1.500" fill="none" opacity=".6"/>'; y-=q*1.95
    if hip: o+=f'<circle cx="15" cy="-49" r="8" fill="{steel}"/><path d="M11 -58h8l1 -3h-10z" fill="{steel}"/>'+limb("M7 -74L19 -62L18 -50",SK,4)
    return o
def villager(k="#ece4d2",d="#f4efe2",turban="#c2452a",stick=True):
    sh=mix(k,"#000000",.2); return limb("M-3 -40L-7 -3",SK,5)+limb("M4 -40L7 -3",SK,5)+f'<path d="M-11 -50Q-13 -24 -9 -16L10 -16Q13 -28 11 -50Z" fill="{d}"/><path d="M-10 -80Q0 -86 10 -80L12 -40Q0 -36 -12 -40Z" fill="{k}"/><path d="M-10 -80Q-4 -84 -2 -84L-4 -38Q-9 -38 -12 -40Z" fill="{sh}"/>'+limb("M8 -76L16 -60L18 -50",k,6)+(limb("M19 -62L21 0","#5b3a22",2.4) if stick else "")+f'<circle cx="18" cy="-49" r="3" fill="{SK}"/><ellipse cx="1" cy="-91" rx="6" ry="7" fill="{SK}"/><path d="M-8 -93Q-9 -105 2 -105Q11 -104 9 -95Q0 -99 -8 -93Z" fill="{turban}"/><path d="M-7 -96Q1 -103 9 -98" stroke="#000" opacity=".2" stroke-width="1.500" fill="none"/>'
def sitter(k="#ece4d2",turban="#c2452a",hair=None,point=False,bot="#f4efe2",board=False):
    return f'<path d="M-15 -2Q-18 -13 -4 -17L12 -17Q24 -12 23 -3Q10 3 -15 -2Z" fill="{bot}"/><path d="M-14 -3Q4 -9 22 -4" stroke="#000" opacity=".18" stroke-width="1.500" fill="none"/><path d="M-9 -49Q0 -55 9 -49L11 -14Q0 -10 -11 -14Z" fill="{k}"/><path d="M-9 -49Q-4 -52 -2 -52L-3 -12Q-8 -12 -11 -14Z" fill="#000" opacity=".16"/>'+(limb("M7 -45L20 -39L32 -43",k,5.5)+f'<circle cx="33" cy="-43" r="2.700" fill="{SK}"/>' if point else limb("M7 -45L15 -29L20 -19",k,5.5)+f'<circle cx="21" cy="-18" r="2.700" fill="{SK}"/>')+(f'<path d="M12 -20L30 -24L33 -14L14 -10Z" fill="#fff8e6"/><path d="M16 -18q5 -5 12 -2M17 -14q6 -3 12 -2" stroke="#7a5a30" fill="none"/>' if board else "")+f'<ellipse cx="1" cy="-60" rx="6" ry="7" fill="{SK}"/>'+(f'<path d="M-6 -59Q-7 -69 2 -68.500Q9 -67 7.500 -62Q1 -65 -2 -60Q-2 -55 -4 -55Z" fill="{hair}"/>' if hair else f'<path d="M-8 -62Q-9 -74 2 -74Q11 -73 9 -64Q0 -68 -8 -62Z" fill="{turban}"/>')
def child(c="#e0a030",s="#3b4663",up=True):
    return limb("M-3 -36L-8 -3",SK,6)+limb("M4 -36L10 -14L6 -2",SK,6)+f'<path d="M-9 -44h19l2 14h-22z" fill="{s}"/><path d="M-9 -70Q0 -76 9 -70L10 -40H-10Z" fill="{c}"/>'+(limb("M-7 -67L-19 -84",SK,5)+limb("M8 -67L20 -86",SK,5) if up else limb("M8 -66L20 -56",SK,5)+limb("M-7 -66L-12 -48",SK,5))+f'<circle cx="1" cy="-84" r="9.500" fill="{SK}"/><path d="M-9 -83Q-10 -96 2 -95.500Q12 -94 10 -86Q0 -90 -9 -83Z" fill="#17100d"/>'
def cow(c="#e9dfcd",drink=False):
    d=mix(c,"#3a2a20",.3); h=('<g transform="translate(58 -52) rotate(62)">' if drink else '<g transform="translate(58 -62)">')
    return "".join(limb(f"M{x} -32L{x+q} -2",d if n%2 else c,7) for n,(x,q) in enumerate([(-44,-2),(-34,3),(34,2),(44,-1)]))+limb("M-54 -58Q-64 -44 -59 -22",d,3)+f'<path d="M-54 -62Q-44 -70 -12 -66Q14 -66 22 -78Q32 -86 40 -72Q56 -70 58 -56Q58 -38 46 -30Q0 -20 -46 -30Q-58 -42 -54 -62Z" fill="{c}"/><path d="M-50 -34Q0 -22 48 -32Q52 -34 54 -40Q0 -30 -54 -46Q-54 -38 -50 -34Z" fill="{d}"/>{h}<path d="M-12 -8Q4 -20 14 -14L34 4Q36 12 26 13L8 10Q-6 12 -12 8Z" fill="{c}"/><path d="M26 13Q36 12 34 4L28 1Q24 8 26 13Z" fill="{d}"/><path d="M8 -15Q6 -30 18 -34M12 -14Q18 -24 26 -26" stroke="#4a3a2c" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-12" rx="9" ry="4" fill="{d}" transform="rotate(-20)"/><circle cx="17" cy="-5" r="1.800" fill="#17100d"/></g>'
