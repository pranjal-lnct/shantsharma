import sys; sys.path.insert(0,"/tmp/art")
from art import *
def s1a():
    s=Art(11); s.sky((0,"#1c2a35"),(.35,"#3f5a66"),(.6,"#8fa7a3"),(1,"#c9c7a8"))
    s.glow(1500,470,760,"#f4e3ae",.55)
    for x,y,w,h in((300,60,1300,240),(1100,20,1500,220),(1800,110,1000,230),(700,190,1000,150)): s.cloud(x,y,w,h,("#18232c","#4a636d"),80,16)
    p=s.land(s.ridge(520,46),"#7d9896"); p=s.land(s.ridge(575,52),"#5f7f7a"); s.haze(500,190,"#d5dcc8",.45)
    p=s.land(s.ridge(650,44,rough=1.4),"#40635a"); s.forest(p,"#365a50","#557a63",220,(7,17)); s.haze(620,130,"#b9c9b6",.35)
    p=s.land(s.ridge(735,34),"#8a4a2c"); s.furrows(p,"#5f2f1c",9,16,.4); s.forest(p,"#22463a","#3f6b4a",60,(12,26))
    q=s.land([(x,900-150*math.exp(-((x-1330)/520)**2)+18*math.sin(x*.009)) for x in range(-40,W+61,20)],s.grad([(0,"#a4532c"),(1,"#4a2114")])); s.furrows(q,"#6d3119",10,24,.5,1.16)
    for pts,w in(([(1090,800),(1050,850),(1060,905),(950,955),(860,1010),(800,1070),(690,1130)],26),([(1585,800),(1625,845),(1630,890),(1720,940),(1800,985),(1850,1040),(1970,1130)],22),([(575,898),(545,935),(490,965),(450,1010),(420,1060),(370,1130)],17)):
        P=[]
        for (a,b),(c,d) in zip(pts,pts[1:]): P+=[(a+(c-a)*k/8,b+(d-b)*k/8) for k in range(8)]
        for _ in range(6): P=[P[0]]+[((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3) for a,b,c in zip(P,P[1:],P[2:])]+[P[-1]]
        n=len(P)
        for col,f,op in(("#5b2c19",2.1,1),("#a98362",1.35,1),("#e2d2b0",.3,.8)):
            L=[(x-w*f*(k/n)**.8,y) for k,(x,y) in enumerate(P)]; Rr=[(x+w*f*(k/n)**.8,y) for k,(x,y) in enumerate(P)]
            s.a('<path d="M'+" L".join(f"{x:.0f} {y:.0f}" for x,y in L+Rr[::-1])+f'Z" fill="{col}" opacity="{op}"/>')
    s.grass(q,["#3f6b3c","#5d8a48","#2c4f30"],420,(12,34),dy=(0,170))
    s.tree(230,905,470,"#2a1d17","#122a22","#466f45",1,1.05); s.tree(1880,860,300,"#2a1d17","#17332a","#4f7a4c",-1)
    x=1330; y=s.y(q,x)+6; s.a(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="8" fill="#2a120a" opacity=".5"/>'); s.fig(x,y,205,officer())
    s.rain(620,"#e8f1ec"); s.rain(90,"#ffffff",(80,170),.22,(.2,.5),(2,4)); s.out("walking-rain")
def village(s,x,y,k,dusk=False,night=False):
    c=("#c98f63","#8f5a3c","#a8452a","#6f2a1c") if not dusk else ("#8a5a48","#5a3a38","#7a3426","#4c2220")
    if night: c=("#38384f","#262840","#2c2a42","#1d1e33")
    for dx,dy,w in((0,0,170),(150,-14,130),(-130,-8,120),(270,6,150)): s.hut(x+dx*k,y+dy*k,w*k,*c,lamp="#ffb648" if night and dx in(0,270) else None)
def s1b():
    s=Art(5); s.sky((0,"#6fa3b4"),(.4,"#bcd3c4"),(.62,"#f6e3b0"),(1,"#f3d79a")); s.glow(560,470,800,"#fff2c4",.8)
    for x,y,w in((1300,120,800),(420,170,520),(1800,210,520)): s.cloud(x,y,w,110,("#b7c6c4","#fffaf0"),46,12)
    s.land(s.ridge(505,40),"#9bb7a8"); p=s.land(s.ridge(550,42),"#7ba08a"); s.haze(480,160,"#fff0c9",.5)
    p=s.land(s.ridge(610,26,rough=1.5),"#517f58"); s.forest(p,"#3f6c49","#7ea25d",260,(9,21))
    p=s.land(s.ridge(668,16),s.grad([(0,"#9aae5a"),(.3,"#7d9a48"),(1,"#4f6d34")])); s.furrows(p,"#6d8a3e",7,14,.45)
    village(s,1370,700,1.15); s.tree(1290,712,220,"#4a3222","#2c5534","#86ab55",-1); s.tree(1840,715,260,"#4a3222","#2c5534","#8fb259",-1)
    s.pond(900,880,640,140,"#d9e2c6","#4d8794","#b06a3f","#7a4326","#fffbe6",.75,60)
    for x,y,h,c,d,f in((330,960,150,"#efe6d4",True,1),(1520,950,165,"#7a5a44",True,-1),(1700,930,130,"#e4d6bf",False,-1),(170,905,110,"#54423a",False,1)):
        s.a(f'<ellipse cx="{x}" cy="{y}" rx="{h*.6}" ry="{h*.07}" fill="#24351c" opacity=".4"/>'); s.fig(x,y,h*.98,cow(c,d),f)
    s.grass(None,["#5f8238","#83a34a","#3f6230"],900,(16,58),dy=(1030,1150)); s.tree(60,1010,620,"#3a271c","#1d4029","#7da04e",1,1.0,130); s.out("pond-after-rain",.14,.3)
def s2a():
    s=Art(21); s.sky((0,"#0c1430"),(.3,"#27315e"),(.5,"#74507a"),(.63,"#d97a5a"),(.72,"#ffc477"),(1,"#ffd89a")); s.glow(1420,745,760,"#ffb35c",.75)
    s.a('<g fill="#fff">'+"".join(f'<circle cx="{s.r.uniform(0,W):.0f}" cy="{s.r.uniform(0,430)*s.r.random():.0f}" r="{s.r.uniform(.8,2.6):.1f}" opacity="{s.r.uniform(.3,.95):.2f}"/>' for _ in range(190))+'</g><path d="M392 150a62 62 0 1 0 52 98a52 52 0 1 1 -52 -98z" fill="#fdf0cf"/>')
    s.land(s.ridge(650,42),"#7d4f72"); s.haze(600,170,"#ffb47a",.4); p=s.land(s.ridge(705,36,rough=1.3),"#4f3a62"); s.forest(p,"#443257","#6a4a6c",150,(7,16))
    p=s.land(s.ridge(765,20),"#2f294c"); village(s,300,800,1.05,night=True); s.tree(720,792,230,"#17152b","#1a1a33","#3f3a5e",1)
    q=s.land([(x,880-34*math.sin((x-200)*.0021)+7*math.sin(x*.013)) for x in range(-40,W+61,20)],s.grad([(0,"#3a2433"),(1,"#120d1c")]))
    C=[("#c23b2a","#f0b545",2,False,215),("#2f8f8a","#f2d37a",1,True,205),("#d98a2b","#8a2f4d",2,False,212),("#7d3f8c","#f0b545",1,False,170),("#c2416b","#f2d37a",1,True,208)]
    for k,(a,b,n,h,z) in enumerate(C):
        x=1660-k*205-(20 if k==3 else 0); y=s.y(q,x)+14; s.a(f'<path d="M{x-10} {y}L{x-230} {y+42}L{x-200} {y+48}L{x+22} {y+3}Z" fill="#0b0714" opacity=".5"/>'); s.fig(x,y,z,woman(mix(a,"#1b1230",.28),mix(b,"#1b1230",.15),n,hip=h))
    s.grass(q,["#1c1428","#3c2838","#6a4038"],420,(10,38),dy=(0,60)); s.grass(None,["#0c0814","#1c1428"],420,(30,100),dy=(1080,1160)); s.out("before-sunrise",.17,.42)
def pump(s,x,y,k,splash=True):
    s.a(f'<g transform="translate({x} {y}) scale({k})"><path d="M-150 8H190L230 44H-190Z" fill="#cfc3ab"/><path d="M-190 44H230V58H-190Z" fill="#94866c"/><rect x="-16" y="-190" width="32" height="200" fill="#2f6e64"/><rect x="-16" y="-190" width="11" height="200" fill="#1f4e47"/><path d="M-34 -4h68v16h-68z" fill="#1f4e47"/><rect x="-32" y="-242" width="64" height="58" rx="6" fill="#367c70"/><rect x="-32" y="-242" width="20" height="58" rx="6" fill="#1f4e47"/><path d="M30 -176h48q14 0 14 14v14h-20v-9h-42z" fill="#2f6e64"/><path d="M0 -222L-150 -150" stroke="#1f4e47" stroke-width="14" stroke-linecap="round"/><circle cy="-222" r="9" fill="#d8e2d6"/>'+('<path d="M74 -148Q82 -60 92 10H122Q112 -70 92 -148Z" fill="#bfe6ee"/><path d="M80 -140Q88 -60 104 8" stroke="#fff" stroke-width="5" fill="none"/><ellipse cx="108" cy="18" rx="92" ry="14" fill="#9fd3de"/><g stroke="#e9fbff" stroke-width="5" fill="none" stroke-linecap="round"><path d="M106 10q-34-46-62-22M106 10q-14-60-34-70M108 10q34-52 62-26M108 10q16-58 40-62"/></g><g fill="#fff"><circle cx="40" cy="-40" r="4"/><circle cx="172" cy="-46" r="5"/><circle cx="150" cy="-76" r="3.500"/><circle cx="66" cy="-72" r="3"/></g>' if splash else "")+"</g>")
def s2b():
    s=Art(8); s.sky((0,"#e2a24a"),(.45,"#f8d58c"),(.7,"#fdeabd"),(1,"#fdeabd")); s.glow(430,250,900,"#fffbe0",.95); s.a('<circle cx="430" cy="250" r="66" fill="#fffdf0"/>')
    s.land(s.ridge(560,38),"#d9a86a"); p=s.land(s.ridge(610,30,rough=1.3),"#b98a4e"); s.forest(p,"#a47c45","#c79d58",130,(7,16)); s.haze(560,150,"#fff0c4",.5)
    p=s.land(s.ridge(690,12),s.grad([(0,"#d49a5a"),(1,"#8f4f2a")])); village(s,180,735,1.5); s.tree(1700,760,520,"#4b3020","#4a5a2a","#b3a64c",-1,1.1,120); village(s,1240,722,.9)
    s.a('<path d="M-40 850Q700 790 1300 850T2040 840V1125H-40Z" fill="#b36a3a"/><ellipse cx="1660" cy="905" rx="430" ry="60" fill="#5d3018" opacity=".35"/>')
    for x,y,h,f,i in((520,905,250,1,woman("#a8324a","#f0c050",0)),(640,890,245,1,villager()),(745,900,238,1,woman("#2f7f86","#f2d37a",0)),(1500,905,250,-1,villager("#d9cfb8","#f4efe2","#e0892a")),(1610,915,245,-1,woman("#c9702a","#7d2f4d",0)),(1720,900,240,-1,villager("#c8d4d0","#f4efe2","#8a2f2a",False))):
        s.a(f'<ellipse cx="{x+30}" cy="{y+2}" rx="80" ry="11" fill="#4a2413" opacity=".4"/>'); s.fig(x,y,h,i,f)
    pump(s,1040,960,1.35)
    for x,y,h,f,a in((1330,985,165,-1,("#d9482a","#2c4a6e",True)),(1420,1015,150,-1,("#3a8a6a","#7a3a2a",True)),(850,1010,158,1,("#f0b545","#3b4663",True)),(735,1035,140,1,("#e8e2d2","#8a2f4d",True))):
        s.a(f'<ellipse cx="{x}" cy="{y+2}" rx="50" ry="9" fill="#4a2413" opacity=".45"/>'); s.fig(x,y,h,child(*a),f)
    for x,y,k,c in((560,1040,1.5,"#d6983a"),(640,1058,1.2,"#b9c2c4"),(1560,1050,1.4,"#d6983a")): s.a(f'<g transform="translate({x} {y}) scale({k})"><path d="M-22 -18Q-22 0 0 0Q22 0 22 -18Q20 -32 9 -36L13 -44H-13L-9 -36Q-20 -32 -22 -18Z" fill="{c}"/><path d="M9 -30Q17 -26 16 -14" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/></g>')
    s.out("first-water",.15,.3)
def s3a():
    s=Art(31); s.sky((0,"#8fb7ad"),(.45,"#e6dfb0"),(.65,"#f9e2a0"),(1,"#f3cf83")); s.glow(1650,420,820,"#fff6cf",.85)
    s.land(s.ridge(520,38),"#a7b893"); p=s.land(s.ridge(570,38),"#87a273"); s.haze(500,150,"#fdf0c0",.5); p=s.land(s.ridge(640,18,rough=1.5),"#5e8650"); s.forest(p,"#4c7546","#8dad5c",200,(9,20))
    p=s.land(s.ridge(690,10),s.grad([(0,"#dcae52"),(.5,"#c0873c"),(1,"#8d5426")])); s.furrows(p,"#a06a2c",12,13,.55,1.2); village(s,1420,735,1.2)
    s.a('<path d="M-40 905Q600 850 1300 880T2040 860V1125H-40Z" fill="#a4622f"/><ellipse cx="700" cy="990" rx="820" ry="110" fill="#3b2415" opacity=".5"/>')
    s.tree(560,985,1000,"#4a3021","#1b3a20","#8fae46",1,1.25,190)
    # charpoy
    s.a('<g transform="translate(560 968)"><g fill="#5a3219"><rect x="0" y="-70" width="16" height="98" rx="5"/><rect x="500" y="-66" width="16" height="98" rx="5"/><rect x="70" y="-112" width="13" height="70" rx="5"/><rect x="556" y="-108" width="13" height="70" rx="5"/></g><path d="M4 -52L74 -92H564L512 -48Z" fill="#e0c48c"/>'+"".join(f'<path d="M{4+k*30} -52L{74+k*28.9:.0f} -92" stroke="#a87f45" stroke-width="2"/>' for k in range(18))+"".join(f'<path d="M{4+k*14} {-52-k*8}H{512+k*10}" stroke="#a87f45" stroke-width="2"/>' for k in range(6))+'<path d="M0 -54H514v12H0z" fill="#7a4524"/></g>')
    s.fig(700,915,330,sitter("#d9cfb8",hair="#1c1512",bot="#4a4238",board=True)); s.fig(960,905,325,sitter("#f1ead9","#c2452a",point=True),-1)
    for x,y,h,f,i in((1230,1010,330,-1,sitter("#cfd9cf","#e0892a")),(430,1055,345,1,sitter("#e9dcc0","#8a2f4d")),(1370,960,345,-1,villager("#f1ead9","#f4efe2","#b5381a")),(300,975,335,1,villager("#d5c7a8","#f4efe2","#d99a2b"))):
        s.a(f'<ellipse cx="{x}" cy="{y+3}" rx="105" ry="15" fill="#24140a" opacity=".5"/>'); s.fig(x,y,h,i,f)
    s.a('<g fill="#fff3bd" opacity=".55">'+"".join(f'<ellipse cx="{s.r.uniform(150,1350):.0f}" cy="{s.r.uniform(930,1080):.0f}" rx="{s.r.uniform(8,30):.0f}" ry="{s.r.uniform(3,8):.0f}"/>' for _ in range(20))+'</g>'); s.grass(None,["#7a7a32","#a89a45","#5a5a28"],260,(16,54),dy=(1070,1150)); s.out("under-the-neem",.15,.32)
def s3b():
    s=Art(41); s.sky((0,"#12191f"),(.4,"#35454c"),(.65,"#7d8a80"),(1,"#9a9a80"))
    for x,y,w,h in((200,70,1300,260),(1000,40,1500,240),(1750,120,1100,240),(900,230,1300,130)): s.cloud(x,y,w,h,("#0f161b","#46575c"),80,16)
    s.a('<path d="M1540 90L1500 210L1534 214L1470 350L1512 352L1452 480" stroke="#fdf6d8" stroke-width="7" fill="none" stroke-linejoin="bevel"/>'); s.glow(1490,300,420,"#eef3dc",.55)
    s.land(s.ridge(500,40),"#54665f"); p=s.land(s.ridge(560,36,rough=1.4),"#344a42"); s.forest(p,"#2b3f38","#48604f",200,(8,19)); s.haze(520,150,"#b8c2b0",.3)
    s.a(f'<path d="M-40 640Q900 600 2040 650V1125H-40Z" fill="{s.grad([(0,"#9a7a58"),(1,"#5f3f29")])}"/>'); 
    for k in range(46): x,y=s.r.uniform(0,W),s.r.uniform(650,760); s.a(f'<path d="M{x:.0f} {y:.0f}q40 -8 {s.r.uniform(60,150):.0f} 0" stroke="#d6bd95" stroke-width="3" fill="none" opacity=".5"/>')
    s.a('<path d="M-40 745Q200 700 560 716Q720 726 790 800Q820 870 770 960L-40 1010Z" fill="#6a321c"/><path d="M-40 745Q200 700 560 716Q700 724 770 780Q500 750 -40 800Z" fill="#96502c"/><path d="M2040 735Q1700 700 1420 722Q1260 738 1210 806Q1180 880 1240 965L2040 1000Z" fill="#6a321c"/><path d="M2040 735Q1700 700 1420 722Q1280 736 1222 790Q1500 752 2040 792Z" fill="#96502c"/>')
    s.a(f'<path d="M700 742Q1000 700 1310 742Q1190 850 1260 960Q1500 1050 1800 1125H200Q560 1050 780 960Q810 850 700 742Z" fill="{s.grad([(0,"#b08c64"),(.4,"#9a7048"),(1,"#6d472b")])}"/>')
    for k in range(80):
        t=s.r.random(); y=745+t*380; half=250-120*math.sin(min(1,t*1.6)*3.14)*.9+max(0,t-.45)*900; x=1000+s.r.uniform(-1,1)*half*.85; L=s.r.uniform(40,130)*(1+t); s.a(f'<path d="M{x:.0f} {y:.0f}q{(x-1000)*.12:.0f} {L*.5:.0f} {(x-1000)*.3:.0f} {L:.0f}" stroke="{s.r.choice(["#ecd9b4","#d3b487","#7a5232"])}" stroke-width="{s.r.uniform(3,10):.0f}" fill="none" stroke-linecap="round" opacity="{s.r.uniform(.35,.85):.2f}"/>')
    for k in range(60): a=s.r.choice([-1,1]); s.a(f'<circle cx="{1000+a*s.r.uniform(150,290):.0f}" cy="{s.r.uniform(770,960):.0f}" r="{s.r.uniform(5,24):.0f}" fill="{s.r.choice(["#f1e2c4","#dcc39a","#fff4dc"])}" opacity="{s.r.uniform(.25,.7):.2f}"/>')
    for x,y,w,h in((840,900,46,30),(1165,930,54,34),(700,1040,60,36),(1330,1060,70,40)): s.a(f'<path d="M{x-w} {y}Q{x-w*.6} {y-h} {x} {y-h*1.1}T{x+w} {y}Q{x} {y+h*.5} {x-w} {y}Z" fill="#4a2414"/>')
    s.tree(1800,742,380,"#17110d","#13231c","#2f4a38",-1); s.rain(700,"#dfe9e6",(40,120),.35,(.15,.55)); s.out("broken-bank",.18,.45)
def pondland(s,m):
    P=dict(jul=(("#3c5361","#8ea7a3","#c3c8ac"),"#6f8f80","#4d7a50","#5f8a45","#7ba3a0","#33616b"),oct=(("#5ba0c0","#b9dbdc","#f3ecc6"),"#7ea896","#4f8250","#8fae4c","#cfe6df","#3f8ba3"),jan=(("#a7b8c4","#e2dcd2","#f6e4c4"),"#a3b0ac","#6d8a6a","#b7a95a","#e9e4d6","#6d98a4"),may=(("#e09a3e","#f8cd7a","#fdeab4"),"#d29a5c","#a37c42","#c78a48","#f9dc9c","#7fa7a0"))[m]
    s.sky((0,P[0][0]),(.42,P[0][1]),(.62,P[0][2]),(1,P[0][2]))
    return P
def s4a():
    s=Art(51); s.sky((0,"#c9602a"),(.3,"#eb9440"),(.55,"#fbd07a"),(1,"#fde6ae")); s.glow(1330,430,950,"#fff3c0",.95); s.a('<circle cx="1330" cy="430" r="118" fill="#fffbe6"/>')
    s.land(s.ridge(575,40),"#dc9a58"); s.haze(500,190,"#ffe6a6",.6); p=s.land(s.ridge(625,34,rough=1.3),"#bf7a42"); s.forest(p,"#ab6c3a","#cf8f4e",90,(6,14))
    p=s.land(s.ridge(690,12),s.grad([(0,"#cf8747"),(1,"#7f3e20")])); village(s,150,722,1.25,dusk=True)
    g=[]
    for _ in range(260):
        x,y=s.r.uniform(-20,W),s.r.uniform(730,1120); k=(y-680)/420; q="".join(f"l{s.r.uniform(-60,60)*k:.0f} {s.r.uniform(4,26)*k:.0f}" for _ in range(3)); g.append(f'<path d="M{x:.0f} {y:.0f}{q}" stroke-width="{1.5+3*k:.1f}"/>')
    s.a(f'<g fill="none" stroke="#5f2a14" opacity=".5">{"".join(g)}</g>')
    c=s.pond(1120,865,600,112,"#fbd98f","#4f8f95","#a9582c","#74371c","#fff8dc",.85,60)
    s.a(f'<g clip-path="url(#{c})"><ellipse cx="1330" cy="830" rx="100" ry="70" fill="#fffbe0" opacity=".8"/>'+"".join(f'<path d="M{1330-s.r.uniform(40,170):.0f} {800+k*9}h{s.r.uniform(80,300):.0f}" stroke="#fff6cf" stroke-width="5" opacity=".6"/>' for k in range(18))+'</g>')
    s.tree(250,985,640,"#3a2015","#7a4a1e","#d3a044",1,1.05,46)
    for x,y,h,c,d,f in((560,940,160,"#4a352b",True,1),(1660,925,175,"#e9d9bd",True,-1),(1800,900,140,"#5a4236",False,-1),(690,985,120,"#d9c4a0",True,1)):
        s.a(f'<ellipse cx="{x-40}" cy="{y+2}" rx="{h*.75}" ry="{h*.08}" fill="#4a1d0c" opacity=".5"/>'); s.fig(x,y,h,cow(c,d),f)
    x=1500; s.a('<ellipse cx="1470" cy="992" rx="100" ry="12" fill="#4a1d0c" opacity=".5"/>'); s.fig(1500,990,215,woman("#a8324a","#f0c050",1),-1); s.grass(None,["#8f5a26","#c08a3c","#6a3a1a"],420,(16,60),dy=(1060,1150)); s.out("water-in-may",.17,.34)
def s4b():
    out=[]; D=[]
    for n,m in enumerate(("jul","oct","jan","may")):
        s=Art(61); s.n=1000*n; P=pondland(s,m)
        if m=="jul":
            for x,y,w in((700,80,1300),(1300,150,1000)): s.cloud(x,y,w,220,("#22323b","#5d747a"),60,16)
        elif m!="jan": s.glow(1000,300,600,"#fff6d0",.8); s.a(f'<circle cx="1000" cy="300" r="{70 if m=="may" else 44}" fill="#fffbe6"/>')
        s.land(s.ridge(520,36),P[1]); p=s.land(s.ridge(590,28,rough=1.4),P[2]); s.forest(p,P[2],mix(P[2],"#e8dc8a",.35),200,(9,20)); s.haze(490,150,P[0][2],.55)
        p=s.land(s.ridge(660,12),s.grad([(0,mix(P[3],"#ffffff",.12)),(1,mix(P[3],"#2a160c",.45))])); s.furrows(p,mix(P[3],"#2a160c",.4),8,18,.35,1.2); s.hut(790,700,190,"#c98f63","#8f5a3c","#a8452a","#6f2a1c")
        k={"jul":.86,"oct":1,"jan":.9,"may":.7}[m]; s.a('<ellipse cx="1000" cy="890" rx="300" ry="112" fill="#7a4326"/><ellipse cx="1000" cy="884" rx="282" ry="101" fill="#a9623a"/>'); s.pond(1000,884+30*(1-k),255*k,88*k,P[4],P[5],"#b06a3f" if k==1 else "#8f5230","#8a4c2a","#ffffff",.6,26)
        s.tree(1190,800,330,"#4a3222",*{"jul":("#1f4a30","#6f9a4c"),"oct":("#24522f","#8bb050"),"jan":("#5a6a34","#b3a850"),"may":("#7a5a28","#c79a48")}[m],-1,.9,70 if m!="may" else 26); s.grass(None,[P[3],mix(P[3],"#2a160c",.4),mix(P[3],"#ffffff",.2)],420,(16,56),dy=(1040,1150))
        if m=="jul": s.rain(420,"#eaf3ee")
        if m in("jan","may"): s.fig(790,970,110,cow("#efe6d4" if m=="jan" else "#5a4236",True),1)
        D+=s.d; D.append(f'<clipPath id="pc{n}"><rect x="{n*503}" y="0" width="491" height="{H}"/></clipPath>'); out.append(f'<g clip-path="url(#pc{n})"><g transform="translate({n*503-755} 0)">{"".join(s.o)}</g></g>')
    s=Art(1); s.d=D; s.o=[f'<rect width="{W}" height="{H}" fill="#edf2ea"/>']+out; s.out("pond-through-the-year",.13,0)
for f in(s1a,s1b,s2a,s2b,s3a,s3b,s4a,s4b): f()
