"""Illustrations for the Shahdol stories. Uses the drawing kit in art.py."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
def sal(s,x,y,h,trunk,dark,light,lx=-1,n=70):
    """Sal: a tall straight stem, bare for more than half its height, with a narrow crown of large leaves"""
    t=h*.021; g=[f'<path d="M{x-t*1.9} {y}Q{x-t} {y-h*.05} {x-t*.95} {y-h*.2}L{x-t*.5} {y-h*.86}H{x+t*.5}L{x+t*.95} {y-h*.2}Q{x+t} {y-h*.05} {x+t*2} {y}Z" fill="{trunk}"/>',
       f'<path d="M{x+lx*t*.45} {y-h*.03}L{x+lx*t*.25} {y-h*.8}" stroke="{mix(trunk,light,.4)}" stroke-width="{t*.45:.1f}" opacity=".7"/>']
    for k in range(6):
        q=-1 if k%2 else 1; yy=y-h*(.52+k*.05); g.append(f'<path d="M{x} {yy:.0f}q{q*h*.06:.0f} {-h*.01:.0f} {q*h*(.13-k*.008):.0f} {-h*.07:.0f}" stroke="{trunk}" stroke-width="{t*.55:.1f}" fill="none"/>')
    B=[]
    for _ in range(n):
        a=s.r.uniform(0,6.28); q=math.sqrt(s.r.random()); u=math.sin(a)*q; B.append((x+math.cos(a)*q*h*.155*(1-.25*max(0,-u)),y-h*.76+u*h*.235,h*s.r.uniform(.026,.052)))
    B.sort(key=lambda b:((b[0]-x)*lx)/h*1.1-(b[1]-(y-h*.76))/h)
    for i,(a,b,c) in enumerate(B): g.append(f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{c*1.2:.1f}" ry="{c*.85:.1f}" fill="{mix(dark,light,i/len(B))}"/>')
    for _ in range(n*2):
        a,b,c=B[s.r.randrange(len(B)//3,len(B))]; g.append(f'<ellipse cx="{a+s.r.uniform(-c,c):.0f}" cy="{b+s.r.uniform(-c,c):.0f}" rx="{h*.0085:.1f}" ry="{h*.0045:.1f}" transform="rotate({s.r.uniform(15,75):.0f} {a:.0f} {b:.0f})" fill="{mix(dark,light,s.r.uniform(.55,1.25)) if s.r.random()<.75 else dark}"/>')
    s.a("<g>"+"".join(g)+"</g>")
def deer(c="#9a5528",feed=False):
    """Barking deer: small, rounded back, short antlers, white under the tail"""
    d=mix(c,"#1c0f08",.38); hd='translate(37 -66) rotate(58)' if feed else 'translate(37 -88)'
    neck="M22 -62Q34 -66 40 -58L46 -50Q36 -42 22 -44Z" if feed else "M18 -60Q28 -72 32 -90L44 -86Q42 -62 30 -46Z"
    if feed: hd='translate(46 -50) rotate(62)'
    return "".join(limb(f"M{x} -44L{x+q} -24L{x+q*.4} -1",k,4.2) for x,q,k in((-26,-5,d),(16,2,d),(-32,-4,c),(22,3,c)))+f'<path d="M-38 -58Q-26 -72 0 -68Q20 -66 28 -56Q30 -44 20 -38Q-4 -32 -28 -38Q-42 -44 -38 -58Z" fill="{c}"/><path d="M-34 -42Q-6 -32 22 -39Q4 -28 -24 -34Z" fill="#ecd8b8"/><path d="M-38 -58Q-46 -52 -42 -42Q-36 -46 -35 -56Z" fill="#fff3df"/><path d="{neck}" fill="{c}"/><g transform="{hd}"><path d="M-6 -6Q0 -14 8 -11L21 -3Q22 3 14 3L2 6Q-8 4 -6 -6Z" fill="{c}"/><path d="M21 -3Q23 3 15 3L13 -4Z" fill="#26160d"/><path d="M-4 -9Q-15 -18 -13 -7Q-10 -3 -4 -5Z" fill="{d}"/><path d="M0 -11Q-3 -22 3 -27M3 -11Q3 -20 8 -23" stroke="#3b2618" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="7" cy="-6" r="1.600" fill="#120a06"/></g>'
def sapling(s,x,y,h,dark,light,stem="#5b3a22",ring=None):
    if ring: s.a(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{h*.42:.0f}" ry="{h*.1:.0f}" fill="{ring}"/><ellipse cx="{x:.0f}" cy="{y+h*.012:.0f}" rx="{h*.3:.0f}" ry="{h*.062:.0f}" fill="{mix(ring,"#000000",.35)}"/>')
    g=[f'<path d="M{x:.0f} {y:.0f}q{h*.03:.1f} {-h*.4:.1f} 0 {-h*.86:.1f}" stroke="{stem}" stroke-width="{max(1.5,h*.032):.1f}" fill="none"/>']
    for k in range(11):
        t=.25+k*.068; q=-1 if k%2 else 1; L=h*(.3-.16*t)*s.r.uniform(.85,1.15); yy=y-h*t
        g.append(f'<path d="M{x:.0f} {yy:.0f}q{q*L*.35:.1f} {-L*.62:.1f} {q*L:.1f} {-L*.2:.1f}q{-q*L*.45:.1f} {L*.42:.1f} {-q*L:.1f} {L*.2:.1f}Z" fill="{mix(dark,light,s.r.random())}"/>')
    s.a("<g>"+"".join(g)+"</g>")
def shade(s,x,y,w,c="#1a0e08",o=.45): s.a(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.13:.0f}" fill="{c}" opacity="{o}"/>')
def dusk():
    s=Art(71); s.sky((0,"#263a4e"),(.3,"#7d6f7c"),(.5,"#e39a5c"),(.62,"#ffd48a"),(1,"#ffd48a")); s.glow(1080,560,820,"#ffe2a0",.9)
    s.land(s.ridge(560,30),"#a8836a"); p=s.land(s.ridge(610,24,rough=1.4),"#6d6450"); s.forest(p,"#5e5a48","#8a7a58",230,(10,24)); s.haze(500,220,"#ffd592",.6)
    p=s.land([(x,745+10*math.sin(x*.006)) for x in range(-40,W+61,20)],s.grad([(0,"#a8562e"),(1,"#3f1c10")]))
    for x in(60,170,300,395,520,610,1490,1580,1700,1790,1900,1975): sal(s,x+s.r.uniform(-18,18),768+s.r.uniform(-12,14),s.r.uniform(500,600),"#3b2a24","#2a3a2a","#8a8a48",1 if x<1000 else -1,54)
    s.haze(640,170,"#ffc77e",.42)
    s.a('<path d="M1075 742Q1040 790 1060 830T1010 940Q940 1020 860 1130H1240Q1200 1010 1190 930T1130 830Q1100 790 1100 742Z" fill="#d08a50" opacity=".55"/>')
    for x,y,h,f,i in((1120,828,120,1,deer("#8a4a24")),(1010,846,100,1,deer("#7a4020",True)),(1262,816,78,1,deer("#6f3b20"))): shade(s,x,y,h*.5); s.fig(x,y,h,i,f)
    for x,y,h in((760,850,64),(850,905,86),(700,960,104),(1350,890,82),(1450,950,104),(1320,1010,118)): sapling(s,x,y,h,"#2f5030","#9aa552",ring="#7a3a20")
    for x,y,h in((235,940,950),(1840,960,980)): sal(s,x,y,h,"#241814","#14231c","#5d6b36",1 if x<1000 else -1,120)
    for x,y,h,i,f in((470,1035,300,officer(),1),(620,1050,288,villager("#e8dcc4","#f2ead6","#b5381a"),1)): shade(s,x-40,y+2,110); s.fig(x,y,h,i,f)
    s.grass(None,["#2b2414","#54491f","#7a6a2c"],560,(24,84),dy=(1070,1160)); s.out("sal-at-dusk",.16,.4)
def gap():
    s=Art(83); s.sky((0,"#7fb0b2"),(.45,"#dfe5bd"),(.62,"#f8e6ae"),(1,"#f8e6ae")); s.glow(1000,330,800,"#fff8d8",.75)
    s.land(s.ridge(520,34),"#9db79a"); p=s.land(s.ridge(575,26,rough=1.4),"#6b9063"); s.forest(p,"#557c50","#8fae62",300,(9,22)); s.haze(500,150,"#fbf0c8",.45)
    p=s.land([(x,720+8*math.sin(x*.005)) for x in range(-40,W+61,20)],s.grad([(0,"#c06a3c"),(1,"#7a3419")]))
    for x in range(20,700,62): sal(s,x+s.r.uniform(-14,14),748+s.r.uniform(-16,20),s.r.uniform(410,540),"#5b4334","#1f4a2c","#86a84e",1,50)
    for x in range(1340,2020,62): sal(s,x+s.r.uniform(-14,14),748+s.r.uniform(-16,20),s.r.uniform(410,540),"#5b4334","#1f4a2c","#86a84e",-1,50)
    for r in range(6):
        y=775+r*r*8+r*24; h=62+r*22; gap_=100+r*22
        for k in range(-7,8):
            x=1000+k*gap_+(gap_/2 if r%2 else 0)
            if 640-r*60<x<1370+r*60 and not(r in(3,4) and 760<x<1200): sapling(s,x+s.r.uniform(-9,9),y,h*s.r.uniform(.85,1.15),"#2c6238","#a3c257",ring="#8d4223")
    for x,y,h,i,f in((890,968,250,woman("#b5381a","#f0c050",0),1),(1075,972,242,villager("#f1ead9","#f4efe2","#e0892a",False),-1)): shade(s,x,y+2,90,"#3f1a0c"); s.fig(x,y,h,i,f)
    sapling(s,985,978,120,"#2c6238","#a3c257",ring="#6a2f17")
    for x,y,h,f in((1600,800,96,-1),(1690,812,84,-1)): shade(s,x,y,h*.5); s.fig(x,y,h,deer(),f)
    s.grass(None,["#5f7a34","#8fa648","#3f5a2a"],620,(18,64),dy=(1060,1150)); s.out("mending-the-canopy",.15,.3)
def rows(s,y0,rows_,hz,vx,cols,ring,gone=0,scale=1,x0=-200,x1=W+200):
    for r in range(rows_):
        t=(r+1)/rows_; y=hz+(y0-hz)*t**1.7; k=(y-hz)/(y0-hz); g=300*k+14; h=(180*k+10)*scale
        for n in range(-16,17):
            x=vx+n*g
            if x0<x<x1 and s.r.random()>gone: sapling(s,x+s.r.uniform(-4,4)*k,y,h*s.r.uniform(.85,1.12),*cols,ring=ring)
def may():
    s=Art(97); s.sky((0,"#d9762f"),(.3,"#f0a550"),(.58,"#fbdc94"),(1,"#fbe2a4")); s.glow(560,330,900,"#fff6cf",.95); s.a('<circle cx="560" cy="330" r="98" fill="#fffbe8"/>')
    s.land(s.ridge(560,30),"#d99b5c"); p=s.land(s.ridge(606,22,rough=1.3),"#b57a45"); s.forest(p,"#9a6a3c","#c79250",150,(7,17)); s.haze(500,170,"#ffeab4",.6)
    s.land([(x,650+4*math.sin(x*.004)) for x in range(-40,W+61,20)],s.grad([(0,"#d08a4a"),(1,"#86401f")])); g=[]
    for _ in range(330):
        x,y=s.r.uniform(-20,W),s.r.uniform(680,1120); k=(y-650)/440; q="".join(f"l{s.r.uniform(-50,50)*k:.0f} {s.r.uniform(4,20)*k:.0f}" for _ in range(3)); g.append(f'<path d="M{x:.0f} {y:.0f}{q}" stroke-width="{1.2+2.6*k:.1f}"/>')
    s.a(f'<g fill="none" stroke="#5f2a14" opacity=".45">{"".join(g)}</g>')
    rows(s,1085,9,650,1000,("#3b6a34","#a9bd52"),"#9a4f28",.06)
    for x in(1650,1760,1880,1985): sal(s,x,700,s.r.uniform(300,370),"#5b3a28","#5a5a2a","#b8a048",-1,40)
    x,y=1235,985; s.a(f'<path d="M{x} {y}L{x+330} {y+52}L{x+300} {y+64}L{x-30} {y+6}Z" fill="#3f1a0c" opacity=".45"/>'); s.fig(x,y,330,officer(),-1)
    s.grass(None,["#b98a3c","#d9b35c","#8a5a26"],520,(16,64),dy=(1070,1155)); s.out("rows-in-may",.17,.32)
def two():
    out=[]; D=[]
    for n,m in enumerate(("jul","may")):
        s=Art(101); s.n=1000*n; J=m=="jul"
        s.sky(*(((0,"#33454f"),(.4,"#7f9797"),(.6,"#bcc6ae"),(1,"#bcc6ae")) if J else ((0,"#dd8436"),(.4,"#f7c878"),(.6,"#fce3a8"),(1,"#fce3a8"))))
        if J:
            for x,y,w in((700,90,1300),(1250,160,1000)): s.cloud(x,y,w,230,("#202e36","#5b7078"),60,16)
        else: s.glow(1000,280,620,"#fff6d0",.9); s.a('<circle cx="1000" cy="280" r="74" fill="#fffbe6"/>')
        s.land(s.ridge(540,30),"#6f8f80" if J else "#d49b5c"); p=s.land(s.ridge(596,24,rough=1.4),"#426f49" if J else "#a97a42"); s.forest(p,"#38623f" if J else "#96693a","#77994f" if J else "#c79a55",200,(9,20))
        s.land([(x,655) for x in range(-40,W+61,40)],s.grad([(0,"#8c5a36"),(1,"#4c2616")] if J else [(0,"#cf8c4c"),(1,"#82401f")]))
        for k,y in enumerate((730,840,985)):
            h=16+k*13; s.a(f'<path d="M430 {y}Q1000 {y-14} 1570 {y}L1600 {y+h}Q1000 {y+h-10} 400 {y+h}Z" fill="{"#7fa6a6" if J else "#5a2813"}"/><path d="M430 {y}Q1000 {y-14} 1570 {y}" stroke="{"#c98a5a" if J else "#dca468"}" stroke-width="{6+k*3}" fill="none"/>')
        for k,(y,h,g) in enumerate(((715,54,115),(815,90,165),(950,140,240))):
            for q in range(-4,5):
                if abs(q*g)<560: sapling(s,1000+q*g,y,h*(.62 if J else 1.25),"#2b6236" if J else "#426a30","#9cc85c" if J else "#a8b94e",ring="#6a3218" if J else "#96492a")
        s.grass(None,["#4f7d3a","#7ca24a","#335a2c"] if J else ["#b98a3c","#d9b35c","#8a5a26"],460,(16,60),dy=(1050,1150))
        if J: s.rain(460,"#eaf3ee")
        D+=s.d; D.append(f'<clipPath id="tc{n}"><rect x="{n*1006}" y="0" width="994" height="{H}"/></clipPath>'); out.append(f'<g clip-path="url(#tc{n})"><g transform="translate({n*1006-503} 0)">{"".join(s.o)}</g></g>')
    s=Art(1); s.d=D; s.o=[f'<rect width="{W}" height="{H}" fill="#edf2ea"/>']+out; s.out("july-and-may",.13,0)
if __name__=="__main__":
    for f in(dusk,gap,may,two): f()
