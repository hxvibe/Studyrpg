from kit import *

# ───────── B. 좌표 사막 ─────────
def sqrt_shield(b):
    b.box((.40,.016,.40),"glass_amber"); frame(b,.45,.45,.045,.035,"brass",bev=.006)
    for x in (-1,1):
        for z in (-1,1): b.gear(.045,8,.016,"brass_dark",T(x=x*.195,y=-.026,z=z*.195,rx=90),"glow_orange")
    b.tube([(-.07,.012,0),(-.07,.055,0),(.07,.055,0),(.07,.012,0)],[.011]*4,6,"leather",up=V((0,0,1)))
def factor_sword(b):
    cyl(b,.016,.15,8,"leather",T(z=-.075)); b.ball(.024,"brass",T(z=-.088),1)
    b.box((.22,.035,.034),"brass",T(z=.092),.006)
    for i in range(-4,5): b.box((.004,.004,.016 if i%2 else .024),"brass_dark",T(x=i*.022,y=-.019,z=.092))
    z=.115
    for w,h,n in ((.10,.10,"amber"),(.10,.045,"glow_gold"),(.10,.10,"amber"),(.10,.045,"glow_orange"),(.10,.10,"amber"),(.10,.045,"glow_gold")):
        b.box((w-.006,.030,h-.006),n,T(z=z+h/2),.006); z+=h
    b.plate([(-.047,0),(.047,0),(0,.075)],.028,"glow_orange",T(z=z,rx=90))
    b.box((.018,.034,.43),"brass",T(z=.33))
def formula_golem(b):
    s=["sand","sand_light","sand","sand_dark"]
    b.box((.30,.17,.27),"glow_orange",T(z=.35))
    for i,x in enumerate((-.105,.105)):
        for j,z in enumerate((.265,.42)): b.box((.185,.21,.145 if j else .135),s[(i+j)%4],T(x=x*.98,z=z+.005),.012,.004)
    b.box((.25,.03,.17),"sand_light",T(y=-.112,z=.36),.008)
    b.box((.22,.18,.15),"sand",T(z=.60),.016,.005); b.box((.07,.16,.04),"sand_dark",T(x=.04,z=.685),.008)
    for x in (-.05,.05): b.ball((.019,.012,.019),"glow_gold",T(x=x,y=-.092,z=.605),1)
    for x in (-1,1):
        b.box((.10,.12,.13),s[1],T(x=x*.235,z=.44,ry=x*-8),.012,.004); b.box((.115,.13,.17),s[0],T(x=x*.265,z=.275,ry=x*-5),.014,.005); b.box((.05,.06,.05),"glow_orange",T(x=x*.25,z=.365))
        b.box((.12,.14,.12),s[3],T(x=x*.085,z=.15),.012,.003); b.box((.135,.18,.085),s[0],T(x=x*.088,y=-.015,z=.044),.012)
def boss_clock(b):
    R=.75
    b.lathe([(0,0),(.70,0),(.75,.06),(.75,.17),(.70,.24),(.60,.24),(.58,.17),(.16,.17),(.15,.22),(.12,.22),(.115,.09),(0,.09)],24,
            ["sand_dark","sand_dark","sand","sand","brass","brass_dark","dial","brass_dark","brass","brass_dark","black"],T(y=.12,rx=90))
    for i in range(12):
        a=radians(30*i); b.box((.05,.04,.14 if i%3==0 else .08),"brass_dark",T(x=.49*sin(a),y=-.065,z=.49*cos(a),ry=30*i),.01)
        if i%2: b.box((.17,.27,.11),"sand_light" if i%4==1 else "sand",T(x=.73*sin(a),z=.73*cos(a),ry=30*i),.02,.006)
    for s in (-1,1):
        b.box((.28,.34,.34),"sand",T(x=s*.80,z=.22,ry=s*12),.05,.012); b.box((.22,.30,.10),"brass",T(x=s*.83,z=.41,ry=s*12),.02)
        b.box((.16,.04,.10),"glow_orange",T(x=s*.80,y=-.165,z=.22,ry=s*12),.01)
        b.gear(.12,9,.05,"brass",T(x=s*.52,y=-.14,z=-.50,rx=90),"brass_dark")
    b.box((.50,.30,.12),"sand_dark",T(z=-.74),.03,.008)
def boss_hand(b): hand(b,.54,.055,.028,"brass","glow_orange",M())
def boss_armor(b):
    R=.62; N=6; y0=.55
    def arc(r,a,z): return (r*sin(a),y0-r*cos(a),z)
    def slab(r0,r1,w,z0,z1,n,N=6):
        vs=[]
        for i in range(N+1):
            a=radians(-w+2*w*i/N); vs+=[arc(r1,a,z0),arc(r1,a,z1),arc(r0,a,z1),arc(r0,a,z0)]
        b.add(vs,[[4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j] for i in range(N) for j in range(4)]+[[0,1,2,3],[4*N+3,4*N+2,4*N+1,4*N]],n)
    slab(.585,R,21,-.17,.17,"bronze_dark"); slab(.58,.635,23.5,.155,.19,"brass"); slab(.58,.635,23.5,-.19,-.155,"brass")
    for s in (-1,1):
        a=radians(22.3*s); b.box((.035,.055,.32),"brass",T(x=.607*sin(a),y=y0-.607*cos(a),rz=22.3*s),.006)
        b.torus(.026,.008,8,5,"silver_dark",T(x=s*.13,y=-.06,z=.215,rx=90)); b.torus(.022,.007,8,5,"silver_dark",T(x=s*.13,y=-.06,z=.25,ry=90))
def boss_heart(b):
    b.ball(.095,"glass_amber",None,2); b.gear(.055,8,.016,"glow_orange",T(rx=90,y=-.01),"brass"); b.gear(.034,7,.014,"brass",T(x=.035,z=.035,y=.02,rx=90),"brass_dark")
    for i in range(4): b.tube([(.03,0,-.112),(.085,0,-.085),(.112,0,-.02),(.092,0,.055)],[.014,.013,.011,.004],5,"brass",up=V((0,1,0))) if i==0 else None
    o=list(b.v); f=list(b.f); m=list(b.m)
    k=[i for i,fa in enumerate(f) if b.names[m[i]]=="brass"][-22:]
    ids=sorted({v for i in k for v in f[i]}); mp={v:j for j,v in enumerate(ids)}
    for r in (90,180,270): b.add([o[v] for v in ids],[[mp[v] for v in f[i]] for i in k],"brass",T(rz=r))
    cyl(b,.045,.022,8,"brass_dark",T(z=-.125))
def square_gear(b):
    o=[]; h=.135; t=.175
    for k in range(4):
        a=k*pi/2; c,s=cos(a),sin(a)
        for x,y in ((-h,-h),(-.095,-h),(-.085,-t),(-.035,-t),(-.025,-h),(.025,-h),(.035,-t),(.085,-t),(.095,-h)): o.append((x*c-y*s,x*s+y*c))
    b.plate(o,.07,"sand_dark",T(rx=90)); b.plate(rect(.22,.22,.02),.085,"sand_light",T(rx=90)); frame(b,.25,.25,.014,.08,"glow_red")
def cactus_hog(b):
    b.ball((.075,.080,.070),"green",T(y=.012,z=.075)); b.ball((.050,.034,.044),"cream",T(y=-.052,z=.066),1)
    for p in [(x,y,z) for x in (-1,-.5,0,.5,1) for y in (-.3,.35,1) for z in (.25,.8)]:
        n=V((p[0],p[1],p[2])).normalized(); q=n.to_track_quat('Z','Y').to_matrix().to_4x4(); cone(b,.010,.030,4,"cream" if p[2]>.5 else "lime",M.Translation(V((n.x*.072,n.y*.077+.012,n.z*.067+.075)))@q)
    cone(b,.012,.020,5,"black",T(y=-.082,z=.068,rx=90)); eyes(b,M(),.024,-.078,.084,.0075)
    for i in range(5): leaf(b,.026,.011,"pink",T(x=.012,y=-.01,z=.146,rz=72*i,rx=35),.3)
    b.ball(.008,"glow_gold",T(x=.012,y=-.01,z=.152),1)
    for x in (-.035,.035): b.ball((.019,.028,.013),"cream",T(x=x,y=-.034,z=.013),1)
def spring_lizard(b):
    b.ball((.032,.062,.018),"fur",T(z=.016),2); b.ball((.026,.030,.018),"fur",T(y=-.078,z=.019),1)
    for i in range(4): b.ball((.014,.012,.008),"mint",T(y=-.035+.028*i,z=.032),1)
    for s in (-1,1):
        b.ball(.0085,"glow_gold",T(x=s*.018,y=-.090,z=.032),1); b.ball(.0042,"black",T(x=s*.0215,y=-.0955,z=.034),1)
        for y,d in ((-.036,-1),(.036,1)):
            b.tube([(s*.022,y,.014),(s*.052,y+d*.012,.018),(s*.062,y+d*.028,.006)],[.010,.008,.006],5,"fur_dark",up=V((0,0,1)))
            for k in (-30,0,30): b.ball((.006,.010,.004),"mint",T(x=s*.066,y=y+d*.032,z=.004,rz=k)@T(y=d*.008),1)
    P=[(0,.050,.012)]; R=[.016]
    for i in range(13):
        a=radians(-90+i*38); r=.046-.0032*i; P.append((r*cos(a),.118+r*sin(a),.010)); R.append(.014-.0009*i)
    b.tube(P,R,5,"fur",up=V((0,0,1)),tipmat="mint",tip=3)
def floating_rocks(b):
    for x,z,s,r in ((-.14,.14,.20,15),(.10,.24,.16,-20),(.17,.07,.12,35)):
        t=T(x=x,z=z,rz=r,ry=r*.6); b.box((s,s*.8,s),"sand",t,s*.14,s*.05); b.box((s*.6,s*.5,s*.5),"sand_dark",t@T(z=-s*.55),s*.12,s*.04)
        for k in (-1,0,1): b.box((s*.64,.004,.005),"glow_orange",t@T(y=-s*.425,z=k*s*.2)); b.box((.005,.004,s*.64),"glow_orange",t@T(x=k*s*.2,y=-s*.427))
def village_house(b):
    b.lathe([(0,0),(.135,0),(.140,.02),(.125,.17),(.135,.18),(.135,.20),(.115,.20),(.115,.185),(0,.185)],8,["sand_dark","sand_dark","sand_light","sand","sand","sand","sand_dark","sand_dark"])
    b.box((.07,.07,.12),"sand",T(x=.04,y=.03,z=.24),.008); b.add([(0,0,.32+.05),(.01,-.015,.30),(.07,-.015,.30),(.07,.075,.30),(.01,.075,.30),(.04,.03,.36)],[[1,2,5],[2,3,5],[3,4,5],[4,1,5]],"clay")
    cyl(b,.024,.006,10,"dial",T(x=.04,y=-.004,z=.255,rx=90)); ring(b,.028,.006,.008,10,"brass",T(x=.04,y=-.007,z=.255,rx=90))
    b.plate([(-.026,0),(.026,0),(.026,.06),(.014,.08),(-.014,.08),(-.026,.06)],.02,"blue",T(y=-.127,z=.02,rx=90)); b.ball(.005,"brass",T(x=.014,y=-.139,z=.055),1)
    for x,a in ((-.078,-38),(.078,38)): b.box((.034,.016,.036),"glow_gold",T(x=x*1.02,y=-.100,z=.105,rz=a)); b.box((.044,.018,.006),"wood",T(x=x*1.02,y=-.102,z=.085,rz=a))
def trophy_clock(b):
    dial(b,.135,.05,20,"brass","dial","brass_dark",M())
    for s in (-1,1): b.box((.05,.05,.07),"sand",T(x=s*.138,y=-.026,z=.04,ry=s*12),.01,.002)
    b.box((.10,.045,.025),"sand_dark",T(y=-.024,z=-.138),.006); ring(b,.018,.006,.012,10,"brass",T(y=-.02,z=.147,rx=90))

# ───────── C. 내 방 기지 ─────────
def lantern(b,t,k=1,glow="glow_gold"):
    cyl(b,.030*k,.008*k,6,"brass_dark",t); cyl(b,.020*k,.045*k,6,glow,t@T(z=.008*k)); cone(b,.034*k,.026*k,6,"brass",t@T(z=.053*k));
    for i in range(3): b.box((.004*k,.004*k,.05*k),"brass_dark",t@T(rz=120*i)@T(x=.025*k,z=.03*k))
def quest_board(b):
    b.box((.80,.02,.48),"cork",T(y=-.014)); frame(b,.86,.54,.05,.045,"wood",T(y=-.025),.008)
    for x in (-1,1):
        for z in (-1,1): b.box((.075,.053,.075),"brass",T(x=x*.40,y=-.028,z=z*.24),.008)
    for s,(w,z,y) in enumerate(((.94,.285,-.065),(.86,.312,-.045),(.78,.339,-.025))):
        for i in range(7): b.box((w/7-.006,.09,.022),"clay" if (i+s)%2 else "clay_dark",T(x=(i-3)*w/7,y=y,z=z,rx=18),.005)
    b.box((.12,.02,.012),"wood_light",T(y=-.03,z=.385)); cyl(b,.008,.04,5,"wood",T(y=-.03,z=.350))
    for s in (-1,1): b.box((.012,.09,.012),"brass_dark",T(x=s*.455,y=-.045,z=.17)); lantern(b,T(x=s*.455,y=-.085,z=.085),1.15)
def quest_paper(b):
    w,h=.14,.18; vs=[];
    for j in range(5):
        for i in range(4):
            x=-w/2+w*i/3; z=-h/2+h*j/4; c=(.016 if j==0 else .003 if j==1 else 0)+(.010 if j==4 and i in(0,3) else 0)+(.005 if i in (0,3) else 0); vs.append((x,-.002-c,z+(.006 if j==0 else 0)))
    b.add(vs,[[j*4+i,j*4+i+1,j*4+i+5,j*4+i+4] for j in range(4) for i in range(3)],"paper"); b.box((w-.008,.0015,h-.022),"paper_dark",T(y=-.0008,z=.004))
    cyl(b,.016,.006,9,"red",T(y=-.010,z=-.055,rx=90)); cyl(b,.009,.003,6,"clay_dark",T(y=-.016,z=-.055,rx=90)); b.ball(.0065,"brass",T(y=-.006,z=.078),1)
def stamp(b):
    b.lathe([(0,0),(.030,0),(.032,.006),(.030,.018),(.016,.022),(.012,.040),(.014,.052),(0,.054)],10,["red","brass","brass","brass","wood_light","wood_light","wood_light"]); b.ball((.022,.020,.021),"wood_light",T(z=.070),1)
    for s in (-1,1): cone(b,.008,.018,4,"wood",T(x=s*.013,z=.083,ry=s*15)); cyl(b,.0075,.004,8,"dial",T(x=s*.009,y=-.016,z=.073,rx=90)); b.ball(.003,"black",T(x=s*.009,y=-.021,z=.073),1)
    cone(b,.004,.008,4,"brass",T(y=-.018,z=.066,rx=100))
def workbench(b):
    b.box((.45,.22,.025),"wood_light",T(z=.20),.006); b.box((.40,.17,.018),"wood",T(z=.06),.004)
    for x in (-.19,.19):
        for y in (-.08,.08): b.box((.035,.035,.19),"wood",T(x=x,y=y,z=.095),.005)
    b.plate([(-.030,0),(.030,0),(.018,.018),(.018,.032),(.058,.040),(.040,.058),(-.042,.058),(-.048,.044),(-.018,.032),(-.018,.018)],.046,"silver_dark",T(y=-.02,z=.212,rx=90))
    b.lathe([(0,0),(.052,0),(.055,.05),(.045,.085),(.026,.095),(.024,.14),(.030,.14),(.030,.15),(0,.15)],8,["stone_dark","stone_dark","stone","stone_dark","stone","stone_light","stone_light","stone_light"],T(x=-.155,y=.03,z=.212)); b.box((.046,.014,.040),"glow_orange",T(x=-.155,y=-.025,z=.243),.004); b.box((.06,.016,.010),"stone_light",T(x=-.155,y=-.026,z=.270))
    for s in (0,.10): b.box((.012,.012,.15),"wood",T(x=.11+s,y=.085,z=.287))
    b.box((.13,.014,.014),"wood_light",T(x=.16,y=.085,z=.345))
    for i,n in enumerate(("brass","silver_dark","copper")): b.box((.008,.008,.07),"wood",T(x=.13+i*.03,y=.072,z=.305)); b.box((.022,.014,.014),n,T(x=.13+i*.03,y=.07,z=.272),.003)
    for x,R in ((-.07,.045),(.01,.034),(.09,.04)): b.gear(R,9,.014,"brass" if x else "brass_dark",T(x=x,y=-.093,z=.12,rx=90),"brass_dark")
def forge_hammer(b):
    cyl(b,.014,.20,8,"wood_light",T(z=-.07)); cyl(b,.0165,.10,8,"leather",T(z=-.06)); b.ball(.017,"brass",T(z=-.072),1)
    b.box((.060,.052,.056),"brass",T(z=.155),.008)
    for s in (-1,1): b.box((.028,.062,.066),"brass_dark",T(x=s*.044,z=.155),.010)
    for s in (-1,1): b.lathe([(.017,.020),(.004,0),(.017,-.020),(0,-.021)],6,"glow_orange",T(y=s*.024,z=.155));
def time_shard(b):
    o=[(0,-.022),(.016,.010),(.010,.024),(-.010,.024),(-.016,.010)]; n=len(o); vs=[(x,0,y) for x,y in o]+[(0,-.008,.004),(0,.008,.004)]
    b.add(vs,[[i,(i+1)%n,n] for i in range(n)]+[[(i+1)%n,i,n+1] for i in range(n)],["glow_gold","glow_pale","glow_gold","glow_pale","glow_gold"]*2)
def shard_jar(b):
    cyl(b,.078,.022,10,"wood",None,.070); b.lathe([(.050,.024),(.074,.045),(.078,.10),(.070,.145),(.042,.168),(.042,.178)],12,"glass"); ring(b,.0805,.005,.014,12,"brass",T(z=.10))
    b.lathe([(0,.176),(.048,.176),(.050,.192),(.040,.200),(0,.200)],12,["brass","brass","brass","brass"]); b.gear(.020,8,.014,"brass_dark",T(z=.207)); ring(b,.014,.004,.008,8,"brass",T(z=.222,rx=90))
def chest_body(b):
    w,d,h,t=.35,.23,.15,.018
    b.box((w-.01,d-.01,t),"wood",T(z=.014))
    for s in (-1,1):
        b.box((t,d-.01,h),"wood",T(x=s*(w/2-t/2-.004),z=h/2+.004))
        for i in range(3): b.box((w-.02,t,h/3-.004),"wood_light" if i%2 else "wood",T(y=s*(d/2-t/2-.004),z=.006+h/6+i*h/3))
        for y in (-1,1): b.box((.034,.034,h+.006),"brass",T(x=s*(w/2-.014),y=y*(d/2-.014),z=h/2+.004),.004)
    b.gear(.034,8,.014,"brass",T(y=-.119,z=.10,rx=90),"brass_dark"); b.box((.008,.02,.016),"black",T(y=-.124,z=.098))
def chest_lid(b):
    w,d=.35,.23; N=6; y0=-d/2
    def sec(r,x): return [(x,y0+r*1.0*cos(pi*i/N),r*.72*sin(pi*i/N)) for i in range(N+1)]
    R=d/2; vs=sec(R,-w/2+.006)+sec(R,w/2-.006)+sec(R-.016,-w/2+.006)+sec(R-.016,w/2-.006); k=N+1
    fs=[];ns=[]
    for i in range(N): fs.append([i,i+1,k+i+1,k+i]); ns.append("wood_light" if i%2 else "wood"); fs.append([2*k+i,3*k+i,3*k+i+1,2*k+i+1]); ns.append("wood")
    for e in (0,k): fs+= [[e+i for i in range(k)]]; ns.append("wood")
    b.add(vs,fs,ns)
    for x in (-w/2+.014,0,w/2-.014):
        a=sec(R+.005,x-.014)+sec(R+.005,x+.014)+sec(R-.004,x-.014)+sec(R-.004,x+.014)
        b.add(a,[[i,i+1,k+i+1,k+i] for i in range(N)]+[[i,2*k+i,2*k+i+1,i+1] for i in range(N)]+[[k+i,k+i+1,3*k+i+1,3*k+i] for i in range(N)],"brass")
    b.gear(.030,8,.012,"brass_dark",T(y=y0,z=R*.72+.010),"glow_gold"); b.box((.040,.014,.036),"brass",T(y=-d-.004,z=.006),.004)
    for s in (-1,1): b.box((.034,.010,.024),"brass_dark",T(x=s*.10,y=.004,z=.012),.003)
def shelf(b):
    b.box((.80,.18,.028),"wood_light",T(y=-.09,z=-.014),.005); b.box((.78,.006,.008),"glow_gold",T(y=-.181,z=-.014))
    for s in (-1,1):
        b.box((.026,.016,.13),"brass_dark",T(x=s*.28,y=-.009,z=-.092),.003); b.add([(s*.28-.010,-.014,-.030),(s*.28-.010,-.145,-.030),(s*.28-.010,-.014,-.145),(s*.28+.010,-.014,-.030),(s*.28+.010,-.145,-.030),(s*.28+.010,-.014,-.145)],[[0,1,2],[5,4,3],[0,3,4,1],[1,4,5,2],[2,5,3,0]],"brass")
        b.gear(.042,9,.030,"brass_dark",T(x=s*.28,y=-.055,z=-.072,ry=90)); b.gear(.042,9,.004,"brass",T(x=s*.28+.017,y=-.055,z=-.072,ry=90),"glow_gold")
def skill_pedestal(b):
    b.lathe([(0,0),(.200,0),(.200,.028),(.175,.028),(.175,.058),(.150,.062),(.140,.150),(.165,.165),(.165,.195),(0,.195)],10,["stone_dark","stone_dark","stone","stone","stone","stone_light","brass","brass","stone_light"])
    for i in range(5):
        a=radians(90+72*i); t=T(x=.105*cos(a),y=-.105*sin(a),z=.195); ring(b,.036,.008,.014,8,"brass",t@T(z=.004)); cyl(b,.027,.003,8,"glow_white",t); b.box((.05,.012,.05),"glow_white",T(rz=72*i)@T(y=-.142,z=.105),.004)
    b.gear(.042,9,.012,"brass_dark",T(z=.200),"glow_gold")
def record_book(b):
    b.box((.40,.27,.010),"leather",T(z=.005),.003)
    for s in (-1,1):
        vs=[]; N=4
        for i in range(N+1):
            x=s*(.004+.184*i/N); z=.012+.026*sin(pi*min(1,(i/N)*.9+.12)); vs+=[(x,-.125,z),(x,.125,z),(x,-.125,.010),(x,.125,.010)]
        b.add(vs,[[4*i,4*i+4,4*i+5,4*i+1] for i in range(N)]+[[4*i,4*i+2,4*i+6,4*i+4] for i in range(N)]+[[4*i+1,4*i+5,4*i+7,4*i+3] for i in range(N)]+[[4*N,4*N+2,4*N+3,4*N+1]],["paper"]*N+["paper_dark"]*(2*N+1))
        for y in (-1,1): b.box((.040,.040,.014),"brass",T(x=s*.184,y=y*.119,z=.006),.004)
    b.box((.020,.272,.016),"leather",T(z=.006))
    for i,n in enumerate(("amber","mint","violet","bronze","navy")): b.box((.012,.050,.003),n,T(x=-.05+i*.025,y=-.150,z=.013,rx=14))
def wheel(b,t,R=.085):
    ring(b,R*.82,R*.16,.018,12,"wood_light",t); b.gear(R,12,.010,"brass",t@T(z=.001)); cyl(b,R*.22,.030,8,"brass_dark",t@T(z=-.012))
def shop_cart(b):
    b.box((.50,.28,.025),"wood",T(z=.14),.005)
    for s in (-1,1):
        wheel(b,T(x=s*.272,y=.02,z=.092,ry=90*s))
        for y in (-.125,.125): b.box((.022,.022,.36),"wood_light",T(x=s*.235,y=y,z=.33))
    b.box((.48,.02,.16),"wood_light",T(y=.125,z=.22),.004)
    for i,z in enumerate((.185,.265,.345)): b.box((.46,.10 if i else .14,.012),"wood_light",T(y=-.075+i*.05,z=z,rx=10),.003)
    for i in range(8):
        n="teal" if i%2 else "cream"; x0=-.28+i*.07; x1=x0+.07
        b.add([(x0,-.20,.49),(x1,-.20,.49),(x1,-.02,.585),(x0,-.02,.585),(x1,.17,.50),(x0,.17,.50),(x0,-.20,.455),((x0+x1)/2,-.20,.435),(x1,-.20,.455)],[[0,1,2,3],[3,2,4,5],[6,7,8,1,0]],n)
    b.box((.56,.36,.008),"wood",T(y=-.015,z=.497)); lantern(b,T(x=-.235,y=-.175,z=.35),1.0)
    for s in (-1,1): b.tube([(s*.10,-.14,.14),(s*.10,-.24,.13),(s*.09,-.31,.17)],[.011,.010,.010],5,"wood_light")
    b.box((.21,.018,.018),"leather",T(y=-.31,z=.17),.004)
def tortoise(b):
    b.ball((.085,.070,.105),"lime",T(z=.155),1); b.ball((.060,.030,.080),"cream",T(y=-.052,z=.15),1)
    b.ball((.125,.095,.130),"leather",T(y=.085,z=.205));
    for x,z,n in ((-.05,.27,"teal"),(.05,.16,"red"),(.02,.28,"brass"),(-.06,.15,"cream")): b.box((.052,.014,.048),n,T(x=x,y=.172-abs(x)*.25,z=z,rz=-x*300,ry=x*200),.004)
    b.box((.10,.05,.05),"wood_light",T(y=.09,z=.335),.012); cyl(b,.030,.15,8,"cream",T(x=-.075,y=.09,z=.345,ry=90))
    for i in range(5): b.ball((.016,.014,.010),"leaf",T(x=-.05+i*.027,y=.06+(i%2)*.03,z=.325+(i%2)*.04),1)
    cone(b,.010,.012,5,"pink",T(x=.055,y=.08,z=.352))
    h=T(y=-.030,z=.320); cyl(b,.030,.08,7,"lime",T(y=-.012,z=.23)); b.ball((.062,.058,.056),"lime",h); b.ball((.040,.024,.024),"cream",h@T(y=-.045,z=-.020),1)
    for s in (-1,1):
        ring(b,.022,.004,.006,10,"brass",h@T(x=s*.025,y=-.056,z=.010,rx=90)); b.ball((.008,.005,.010),"black",h@T(x=s*.025,y=-.052,z=.010),1)
        b.tube([(s*.07,-.01,.215),(s*.105,-.045,.175),(s*.10,-.085,.17)],[.022,.020,.020],6,"lime"); cyl(b,.030,.075,7,"lime",T(x=s*.042,y=-.005,z=0),.032); b.box((.056,.075,.020),"leaf_dark",T(x=s*.042,y=-.020,z=.010),.006)
    b.box((.010,.008,.006),"brass",h@T(y=-.058,z=.012)); b.torus(.045,.014,9,5,"green",T(y=-.015,z=.262)); b.box((.030,.012,.08),"green",T(x=.030,y=-.065,z=.22,ry=-8),.004)
    cyl(b,.008,.27,6,"wood",T(x=-.10,y=-.095,z=0)); b.ball(.015,"wood_light",T(x=-.10,y=-.095,z=.275),1)
def owl_nest(b):
    for i,(R,z,n) in enumerate(((.085,.018,"copper"),(.100,.036,"teal_dark"),(.108,.056,"copper"),(.100,.074,"brass"))): b.torus(R,.016,11,5,n,T(z=z,rx=(-4,5,-5,4)[i],ry=(5,-4,3,-5)[i]))
    cyl(b,.090,.012,10,"teal",T(z=.030))
    for i in range(9): leaf(b,.060,.015,"teal" if i%2 else "mint",T(rz=40*i)@T(y=-.070,z=.040,rx=200,ry=0),.2)
    b.tube([(.10,0,.070),(.125,0,.072),(.128,0,.055)],[.004]*3,4,"brass_dark",up=V((0,1,0))); b.lathe([(.016,.022),(.010,.044),(0,.050)],7,"brass",T(x=.128)); b.ball(.005,"brass_dark",T(x=.128,z=.020),1)
def region_key(b):
    b.gear(.034,9,.014,"brass",T(z=.100,rx=90)); ring(b,.022,.006,.020,10,"brass_dark",T(z=.100,rx=90)); b.lathe([(0,-.013),(.013,0),(0,.013)],6,"glow_white",T(z=.100,rx=90))
    cyl(b,.0065,.085,6,"brass",T(z=-.015));
    for z in (.058,.010): ring(b,.011,.006,.008,8,"brass_dark",T(z=z))
    for z,L in ((-.008,.030),(.012,.022)): b.plate([(0,-.005),(L*.7,-.004),(L*.7,-.008),(L,0),(L*.7,.008),(L*.7,.004),(0,.005)],.009,"brass",T(x=.004,z=z,rx=90))
def star_badge(b):
    o=star(.050,.024,5); n=10; vs=[(x,.004,y) for x,y in o]+[(x*.97,-.004,y*.97) for x,y in o]+[(0,-.016,0)]
    b.add(vs,[list(range(n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[[n+i,n+(i+1)%n,2*n] for i in range(n)],["brass_dark"]*(n+1)+["glow_gold","brass"]*5)
def rage_horns(b):
    N=8; vs=[]
    for i in range(N+1):
        a=radians(200+140*i/N);
        for z in (-.009,.009): vs+=[(.092*cos(a),.060+.085*sin(a),z),(.086*cos(a),.060+.079*sin(a),z)]
    b.add(vs,[q for i in range(N) for q in ([4*i,4*i+4,4*i+6,4*i+2],[4*i+1,4*i+3,4*i+7,4*i+5],[4*i+2,4*i+6,4*i+7,4*i+3],[4*i,4*i+1,4*i+5,4*i+4])],"black")
    for s in (-1,1): b.tube([(s*.055,-.008,.004),(s*.072,-.012,.032),(s*.074,-.010,.058),(s*.062,-.006,.086)],[.018,.014,.009,.001],5,"red",up=V((0,1,0)),tipmat="glow_red",tip=1); cone(b,.008,.020,4,"glow_red",T(x=s*.073,y=-.018,z=.034,rx=70,ry=s*30))
def shard_lamp(b):
    b.lathe([(0,0),(.055,0),(.058,.014),(.040,.026),(0,.026)],8,["brass_dark","brass","brass","brass_dark"]); b.lathe([(.046,.168),(.050,.176),(.026,.198),(.010,.204),(0,.204)],8,"brass")
    for i in range(4): b.box((.007,.007,.15),"brass_dark",T(rz=45+90*i)@T(x=.044,z=.097))
    b.lathe([(0,.055),(.018,.085),(.014,.118),(0,.148)],5,["glow_orange","glow_gold","glow_pale"]); b.torus(.020,.004,10,4,"brass",T(z=.222,rx=90))
def spring_plant(b):
    b.lathe([(0,0),(.045,0),(.060,.075),(.066,.075),(.066,.092),(.054,.092),(.052,.080),(0,.080)],9,["clay_dark","clay","clay","clay","clay","clay_dark","wood"]); cyl(b,.024,.004,10,"dial",T(y=-.055,z=.045,rx=98)); ring(b,.027,.005,.006,10,"brass",T(y=-.0565,z=.045,rx=98))
    for k,(dx,dy,h) in enumerate(((0,0,.17),(-.03,.01,.12),(.032,.012,.135))):
        P=[(dx*(i/10)+.008*cos(i*1.6),dy+.008*sin(i*1.6),.08+h*i/10) for i in range(11)]; b.tube(P,[.0035]*11,4,"copper")
        for i in range(5 if k==0 else 4): leaf(b,.058,.020,"leaf" if i%2 else "mint",T(x=dx,y=dy,z=.08+h*(.55+.1*i),rz=85*i+k*40,rx=28),.35)
        b.ball(.009,"glow_lime",T(x=dx,y=dy,z=.085+h),1)
def orrery(b):
    b.lathe([(0,0),(.075,0),(.078,.016),(.055,.028),(.014,.034),(.010,.185),(0,.185)],10,["wood","wood","wood_light","wood_light","brass","brass"]); b.ball(.036,"glow_gold",T(z=.215)); b.gear(.034,9,.010,"brass_dark",T(z=.075),"brass")
    for i,(R,a,r,n,tx) in enumerate(((.065,40,.011,"clay",6),(.095,160,.016,"teal",-7),(.125,270,.014,"violet",5),(.150,20,.019,"blue",-4))):
        b.tag=f"orbit{i+1}"; t=T(z=.215,rx=tx,ry=-tx); b.torus(R,.0022,20,3,"brass",t); b.ball(r,n,t@T(x=R*cos(radians(a)),y=R*sin(radians(a))),1)
    b.tag="orbit4"
    b.torus(.027,.003,10,3,"cream",T(z=.215,rx=-4,ry=4)@T(x=.150*cos(radians(20)),y=.150*sin(radians(20)),rx=20))

ITEMS=[("B01_sqrt_shield",sqrt_shield,800),("B02_factor_sword",factor_sword,800),("B03_formula_golem",formula_golem,2000),("B04_boss_clock_body",boss_clock,3000),("B05_boss_clock_hand",boss_hand,300),("B06_boss_armor",boss_armor,700),("B07_boss_heart",boss_heart,900),("B08_square_gear",square_gear,400),("B09_cactus_hedgehog",cactus_hog,1500),("B10_spring_lizard",spring_lizard,1500),("B11_floating_rocks",floating_rocks,600),("B12_village_house",village_house,900),("B13_trophy_clock",trophy_clock,800),
 ("C01_quest_board",quest_board,2400),("C02_quest_paper",quest_paper,200),("C03_quest_stamp",stamp,500),("C04_workbench",workbench,1800),("C05_forge_hammer",forge_hammer,500),("C06_time_shard",time_shard,100),("C07_shard_jar",shard_jar,700),("C08_chest_body",chest_body,600),("C09_chest_lid",chest_lid,500),("C10_shelf",shelf,700),("C11_skill_pedestal",skill_pedestal,1000),("C12_record_book",record_book,600),("C13_shop_cart",shop_cart,2000),("C14_merchant_tortoise",tortoise,2800),("C15_owl_nest",owl_nest,700),("C16_region_key",region_key,500),("C17_star_badge",star_badge,150),("C18_rage_horns",rage_horns,300),("C19_shard_lamp",shard_lamp,500),("C20_spring_plant",spring_plant,700),("C21_orrery",orrery,1200)]
