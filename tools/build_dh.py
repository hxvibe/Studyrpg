from kit import *

# ───────── D. 메아리 숲 ─────────
def leaf_deer(b):
    b.ball((.046,.066,.046),"bark",T(y=.025,z=.105)); b.ball((.030,.026,.034),"mint",T(y=-.028,z=.098),1)
    legs(b,[(x,y) for x in(-.024,.024) for y in(-.012,.064)],.0115,.085,"bark","bark_dark"); b.ball((.014,.018,.020),"cream",T(y=.092,z=.125),1)
    for x,y,z in ((.030,.02,.140),(-.028,.04,.142),(.006,.055,.150),(-.010,.01,.151)): b.ball((.007,.007,.004),"lime",T(x=x,y=y,z=z),1)
    b.tube([(0,-.020,.125),(0,-.040,.165)],[.026,.022],7,"bark"); h=T(y=-.052,z=.185); b.ball((.044,.040,.038),"bark",h); b.ball((.021,.024,.016),"cream",h@T(y=-.034,z=-.013),1); b.ball((.008,.006,.006),"black",h@T(y=-.058,z=-.008),1); eyes(b,h,.024,-.031,.006,.0088)
    for s in (-1,1):
        leaf(b,.050,.013,"mint",h@T(x=s*.034,y=.005,z=.016,rz=-s*80,rx=20),.5)
        b.tube([(s*.016,-.048,.214),(s*.026,-.044,.242),(s*.046,-.040,.262)],[.006,.005,.002],5,"bark_dark")
        for k,(x,z,a) in enumerate(((.026,.240,-15),(.046,.262,-50),(.030,.250,40),(.040,.255,10))): leaf(b,.040,.013,"glow_lime" if k%2 else "leaf",T(x=s*x,y=-.044,z=z,ry=-s*a,rx=90),.35)
    b.torus(.027,.004,9,4,"red",T(y=-.030,z=.143,rx=25)); b.ball(.010,"glow_gold",T(y=-.056,z=.127),1)
def echo_frog(b):
    b.ball((.052,.048,.040),"leaf",T(y=.010,z=.042)); b.ball((.046,.040,.030),"leaf",T(y=-.010,z=.080)); b.ball((.038,.030,.030),"glow_teal",T(y=-.040,z=.046),1); b.box((.052,.006,.004),"black",T(y=-.047,z=.076),.001)
    for s in (-1,1):
        b.ball((.017,.016,.018),"lime",T(x=s*.027,y=-.016,z=.108),1); b.ball((.009,.005,.011),"black",T(x=s*.029,y=-.031,z=.110),1); b.ball(.003,"white",T(x=s*.027,y=-.036,z=.114),1)
        b.ball((.022,.034,.022),"leaf_dark",T(x=s*.052,y=.022,z=.024),1); b.ball((.018,.026,.007),"lime",T(x=s*.056,y=-.018,z=.007),1); b.tube([(s*.030,-.030,.045),(s*.036,-.042,.008)],[.010,.009],5,"leaf_dark")
    for i in range(4): leaf(b,.060,.024,"mint" if i%2 else "leaf_dark",T(x=.004,y=.004,z=.122,rz=90*i+45,rx=-12),.3)
    b.tube([(.004,.004,.122),(.008,.004,.146)],[.004,.003],4,"bark",up=V((0,1,0)))
def spell_wand(b):
    P=[(.006*cos(i*1.1),.006*sin(i*1.1),-.10+i*.037) for i in range(10)]; b.tube(P,[.011,.014,.015,.014,.013,.012,.011,.011,.013,.010],6,"bark"); b.ball(.015,"bark_dark",T(z=-.105),1)
    for k in range(3): a=k*120; b.tube([(.008*cos(radians(a)),.008*sin(radians(a)),.215),(.030*cos(radians(a)),.030*sin(radians(a)),.255),(.026*cos(radians(a)),.026*sin(radians(a)),.295),(.012*cos(radians(a)),.012*sin(radians(a)),.315)],[.008,.007,.005,.002],4,"bark",up=V((-sin(radians(a)),cos(radians(a)),0)))
    b.lathe([(0,.225),(.016,.245),(.010,.260),(.020,.275),(.010,.290),(.014,.305),(0,.345)],6,["glow_teal","mint","glow_teal","mint","glow_teal","glow_teal"])
    for z,a in ((-.02,20),(.05,150),(.12,270),(.17,60)): leaf(b,.042,.012,"leaf" if a%20 else "lime",T(z=z,rz=a,rx=35),.35)
def word_orb(b):
    b.ball(.048,"glass",None,2); b.ball(.015,"glow_teal",None,1); b.torus(.054,.006,14,5,"wood_light",T(rx=24));
    for a in (0,180): b.ball(.009,"mint",T(rx=24,rz=0)@T(rz=a)@T(x=.054),1)
def silent_tree(b):
    b.lathe([(.30,0),(.24,.10),(.205,.35),(.215,.70),(.24,1.0),(.225,1.22),(.17,1.38),(0,1.44)],9,["bark_dark","bark","bark","bark","bark","bark","bark_dark"])
    for i in range(7): a=radians(360/7*i+10); b.tube([(.17*cos(a),.17*sin(a),.22),(.30*cos(a),.30*sin(a),.09),(.42*cos(a+.2),.42*sin(a+.2),.03)],[.085,.07,.018],5,"bark",up=V((-sin(a),cos(a),0)))
    for s in (-1,1):
        b.box((.105,.05,.020),"black",T(x=s*.085,y=-.222,z=1.00,ry=s*10,rz=s*16),.006); b.box((.15,.085,.050),"bark_dark",T(x=s*.088,y=-.225,z=1.085,ry=-s*12,rz=s*16),.015,.004)
    b.box((.055,.10,.15),"bark_dark",T(y=-.245,z=.95),.018,.005)
    for i,(z,t) in enumerate(((.83,6),(.79,-7),(.75,4))): b.torus(.232,.022,12,5,"stone" if i%2 else "stone_light",T(z=z,ry=t,rx=-4+i*4))
    for s in (-1,1): b.lathe([(.08,0),(.07,.06),(0,.07)],7,["bark_dark","bark_dark"],T(x=s*.19,z=1.10,ry=s*80))
    for i in range(9): a=radians(40*i); r=.26 if i%2 else .15; b.ball((.17,.17,.13),("leaf_dark","bark","leaf")[i%3],T(x=r*cos(a),y=r*sin(a),z=1.50+(.09 if i%2==0 else 0)),1)
    b.ball((.18,.18,.14),"leaf_dark",T(z=1.68),1)
def tree_arm(b):
    b.ball(.075,"bark_dark",None,1); P=[(0,0,0),(.20,-.02,-.06),(.40,-.04,-.05),(.58,-.08,.02)]; b.tube(P,[.065,.060,.050,.058],7,"bark",up=V((0,1,0)))
    for a,L in ((-35,.22),(0,.26),(38,.20)): c,s=cos(radians(a)),sin(radians(a)); b.tube([(.57,-.08,.02),(.57+L*.55*c,-.12,.02+L*.55*s),(.57+L*c,-.20,.02+L*s-.02)],[.030,.024,.006],5,"bark_dark",up=V((0,1,0)))
    for x,L in ((.15,.20),(.28,.27),(.42,.17)): b.tube([(x,-.03,-.09),(x+.01,-.035,-.09-L*.6),(x,-.03,-.09-L)],[.008,.006,.003],4,"stone"); leaf(b,.07,.022,"leaf_dark",T(x=x,y=-.04,z=-.09-L*.7,rx=-100),.3)
    for x,y,z in ((.22,-.03,.0),(.38,-.04,.0),(.50,-.06,.06)): leaf(b,.10,.035,"leaf",T(x=x,y=y,z=z,rx=40,rz=x*300),.3)
def sound_mushrooms(b):
    for x,y,h,r,t in ((0,0,.125,.060,0),(-.060,.010,.080,.040,-10),(.056,-.016,.066,.034,12)):
        t=T(x=x,y=y,ry=t); b.lathe([(0,0),(r*.36,0),(r*.22,h*.5),(r*.26,h)],7,["teal_dark","teal","teal"],t); b.lathe([(r*.24,h*.94),(r*.96,h*.90),(r,h),(r*.62,h+r*.52),(r*.40,h+r*.44),(0,h+r*.60)],9,["glow_lime","mint","teal","mint","glow_teal"],t)
def echo_flower(b):
    P=[(.0,.0,0),(.012,.010,.07),(.006,.026,.14),(0,.016,.19),(0,-.010,.215)]; b.tube(P,[.009,.008,.007,.008,.012],6,"leaf")
    t=T(y=-.010,z=.215,rx=80); N=10; vs=[]
    for r,z in ((.012,0),(.020,.030),(.038,.055)): vs+=[(r*cos(2*pi*i/N),r*sin(2*pi*i/N),z) for i in range(N)]
    for i in range(2*N): r=.086 if i%2 else .072; vs.append((r*cos(pi*i/N),r*sin(pi*i/N),.072-(.010 if i%2 else 0)))
    fs=[];ns=[]
    for k in (0,1):
        for i in range(N): j=(i+1)%N; fs.append([k*N+i,k*N+j,(k+1)*N+j,(k+1)*N+i]); ns.append("teal" if i%2 else "mint")
    o=3*N
    for i in range(N): j=(i+1)%N; n="teal" if i%2 else "cream"; fs+= [[2*N+i,o+(2*i+1),o+2*i],[2*N+i,2*N+j,o+(2*i+1)],[2*N+j,o+(2*i+2)%(2*N),o+(2*i+1)]]; ns+=[n]*3
    b.add(vs,fs,ns,t); b.ball(.014,"glow_gold",t@T(z=.036),1)
    for a,z in ((60,.05),(200,.08)): leaf(b,.10,.026,"leaf",T(x=.008,y=.012,z=z,rz=a,rx=35),.35)
    b.torus(.026,.006,9,4,"leaf_dark",T(x=.020,z=.055,rx=90))
def trophy_leaf(b):
    ring(b,.150,.026,.034,14,"wood_light",T(y=-.017,rx=90)); cyl(b,.128,.010,14,"cream",T(rx=90));
    b.add([(0,-.016,-.095),(.052,-.020,-.02),(.038,-.020,.045),(0,-.016,.100),(-.038,-.020,.045),(-.052,-.020,-.02),(0,-.026,0)],[[0,1,6],[1,2,6],[2,3,6],[3,4,6],[4,5,6],[5,0,6]],["glow_lime","leaf"]*3)
    b.lathe([(.125,.030),(0,.032)],14,"glass",T(rx=90))
    for i in range(8): a=radians(45*i+10); leaf(b,.055,.015,"leaf_dark" if i%2 else "mint",T(x=.140*cos(a),y=-.036,z=.140*sin(a),ry=-45*i+20,rx=80),.3)

# ───────── E. 번개 협곡 ─────────
def bolt(h,w): return [(-.10*w,.5*h),(.55*w,.5*h),(.15*w,.10*h),(.60*w,.10*h),(-.35*w,-.5*h),(-.05*w,-.06*h),(-.50*w,-.06*h)]
def volt_squirrel(b):
    b.ball((.034,.032,.044),"purple",T(z=.056)); b.ball((.022,.014,.032),"cream",T(y=-.023,z=.052),1); h=T(y=-.008,z=.118); b.ball((.036,.033,.031),"purple",h); b.ball((.018,.014,.012),"cream",h@T(y=-.027,z=-.010),1); b.ball(.005,"black",h@T(y=-.041,z=-.004),1); eyes(b,h,.019,-.027,.005,.0075)
    for s in (-1,1):
        cone(b,.012,.034,4,"purple",h@T(x=s*.022,z=.022,ry=s*14)); cone(b,.006,.016,4,"glow_yellow",h@T(x=s*.029,z=.046,ry=s*14)); b.ball((.015,.026,.010),"purple_dark",T(x=s*.021,y=-.014,z=.010),1); b.ball((.018,.022,.022),"purple",T(x=s*.027,y=.006,z=.026),1)
        b.tube([(s*.030,-.010,.078),(s*.034,-.034,.066),(s*.020,-.044,.070)],[.009,.008,.007],5,"purple")
    o=[(-.010,0),(.012,-.006),(.040,.030),(.026,.052),(.060,.078),(.040,.104),(.066,.150),(.016,.112),(.030,.090),(-.004,.066),(.010,.044)]
    b.plate([(x+.02,y) for x,y in o][:],.034,"violet",T(y=0,z=.020)@M.Rotation(radians(90),4,'Z')@M.Rotation(radians(90),4,'X'))
    b.lathe([(.027,0),(.020,.022),(0,.052)],5,["glow_yellow","glow_yellow"],T(y=.082,z=.148,rx=-22))
def cloud_sheep(b):
    for x,y,z,r in ((0,.03,.125,.072),(.045,.0,.12,.048),(-.045,.0,.12,.048),(.04,.07,.125,.048),(-.04,.07,.125,.048),(0,.095,.13,.046),(0,.03,.172,.048),(0,-.018,.14,.045)): b.ball((r,r,r*.88),"violet",T(x=x,y=y,z=z),1)
    legs(b,[(x,y) for x in(-.034,.034) for y in(-.004,.066)],.013,.088,"purple_dark","black"); h=T(y=-.066,z=.150); b.ball((.034,.032,.038),"purple_dark",h,2); b.ball((.036,.026,.018),"violet",h@T(y=.006,z=.034),1); eyes(b,h,.018,-.026,.004,.0068,"white");
    for s in (-1,1): b.box((.016,.006,.003),"purple_dark",h@T(x=s*.018,y=-.031,z=.009)); b.ball((.020,.008,.011),"purple_dark",h@T(x=s*.042,y=.006,z=.012,ry=s*20),1)
    for x,y,z,r in ((.066,-.020,.150,20),(-.070,.03,.165,-15),(.030,.06,.215,0)): b.plate(bolt(.046,.030),.008,"glow_yellow",T(x=x,y=y,z=z,rx=90,ry=r))
def circuit_glove(b):  # 오른손, 손등이 정면
    b.lathe([(.046,0),(.050,.055),(.038,.070),(.040,.085)],9,["purple_dark","copper","purple"]); b.lathe([(.040,.002),(.036,.070)],9,"black"); b.box((.090,.040,.085),"purple",T(z=.118),.012)
    for i,(x,L) in enumerate(((-.033,.052),(-.011,.066),(.011,.070),(.033,.060))):
        b.box((.019,.026,L*.55),"purple",T(x=x,z=.160+L*.26),.005); b.box((.018,.025,L*.5),"purple_dark",T(x=x,y=.003,z=.160+L*.74),.005); b.box((.005,.004,L*.95),"copper",T(x=x,y=-.0145,z=.160+L*.45)); b.ball(.006,"glow_yellow",T(x=x,y=-.012,z=.162+L),1)
    b.box((.024,.026,.055),"purple_dark",T(x=-.056,z=.125,ry=-32),.006); cyl(b,.025,.012,8,"copper",T(y=-.018,z=.118,rx=90)); b.lathe([(.019,0),(.012,.010),(0,.012)],8,"glow_yellow",T(y=-.030,z=.118,rx=90)); ring(b,.053,.010,.012,9,"copper",T(z=.012))
def battery(b):
    b.lathe([(0,-.080),(.034,-.080),(.036,-.074),(.036,.030),(.036,.072),(.033,.078),(.014,.078),(.014,.092),(0,.092)],12,["silver","silver","purple_dark","copper","copper","copper","silver","silver"],T(ry=90)); ring(b,.0375,.004,.008,12,"glow_yellow",T(x=.030,ry=90))
def bulb(b):
    b.lathe([(.016,.048),(.022,.062),(.042,.092),(.044,.112),(.034,.134),(0,.146)],10,"glass"); b.lathe([(0,0),(.012,0),(.020,.010),(.020,.016),(.017,.019),(.020,.024),(.017,.030),(.020,.036),(.019,.050),(0,.050)],10,["black","brass_dark","brass","brass_dark","brass","brass_dark","brass","brass","brass"])
    b.tube([(-.009,0,.048),(-.014,0,.090),(-.005,0,.102),(0,0,.094),(.005,0,.102),(.014,0,.090),(.009,0,.048)],[.0018]*7,4,"copper",up=V((0,1,0)))
    for s in (-1,1): b.torus(.010,.003,8,4,"copper",T(x=s*.030,z=.014,rx=90))
def resistor(b):
    b.lathe([(0,-.044),(.016,-.044),(.022,-.036),(.022,-.026),(.018,-.020),(.018,-.012),(.018,-.004),(.018,.004),(.018,.012),(.018,.020),(.022,.026),(.022,.036),(.016,.044),(0,.044)],9,["cream","cream","cream","red","cream","violet","cream","cream","amber","cream","cream","cream","cream"],T(ry=90))
    for s in (-1,1): cyl(b,.0045,.034,6,"copper",T(x=s*.042,ry=s*90))
def knife_switch(b):
    b.box((.15,.07,.022),"stone",T(z=.011),.005,.001);
    for x in (-.048,.048):
        for y in (-.012,.012): b.box((.022,.005,.036),"brass",T(x=x,y=y,z=.038),.002)
        b.lathe([(.010,0),(.008,.006),(0,.007)],6,"copper",T(x=x*1.35,z=.022))
    cyl(b,.006,.040,6,"brass_dark",T(x=-.048,y=.020,z=.044,rx=90)); b.box((.014,.009,.110),"copper",T(x=-.048,z=.092),.002); b.lathe([(.008,0),(.014,.012),(.012,.040),(0,.046)],8,"wood_light",T(x=-.048,z=.142))
def circuit_giant(b):
    n=["purple_dark","purple"]
    b.box((.62,.38,.46),"purple_dark",T(z=1.22),.07,.02); b.box((.44,.32,.28),"purple",T(z=.90),.05,.018); b.box((.50,.34,.16),"purple_dark",T(z=.72),.04,.012)
    for s in (-1,1):
        b.ball(.105,"purple_dark",T(x=s*.15,z=.645),1)
        b.box((.24,.34,.18),"purple",T(x=s*.31,z=1.46,ry=s*10),.05,.015); b.box((.19,.24,.30),"purple",T(x=s*.15,z=.50),.04,.012); b.box((.24,.34,.34),"purple_dark",T(x=s*.17,y=-.02,z=.18),.05,.014); cyl(b,.085,.05,8,"copper",T(x=s*.31,z=1.30,ry=s*90)); cyl(b,.055,.066,8,"black",T(x=s*.31,z=1.30,ry=s*90))
        b.ball((.030,.018,.022),"black",T(x=s*.060,y=-.137,z=1.645),1); b.lathe([(.04,0),(.02,.10),(0,.16)],4,"violet",T(x=s*.09,z=1.75,ry=s*24))
    b.box((.27,.26,.23),"purple",T(z=1.64),.045,.012); b.box((.25,.06,.05),"purple_dark",T(y=-.125,z=1.70),.015)
    b.lathe([(.150,0),(.150,.045),(.125,.050),(.118,.012),(0,.012)],10,["copper","copper","brass_dark","black"],T(y=-.185,z=1.22,rx=90))
    for pts in (((-.26,1.34),(-.26,1.22),(-.19,1.22)),((.26,1.10),(.26,1.22),(.19,1.22)),((0,1.02),(0,.94),(.10,.94),(.10,.82)),((-.08,.98),(-.08,.86)),((.20,1.38),(.10,1.38))):
        for (x0,z0),(x1,z1) in zip(pts,pts[1:]): b.box((abs(x1-x0)+.018,.016,abs(z1-z0)+.018),"copper",T(x=(x0+x1)/2,y=-.196 if min(z0,z1)>1.0 else -.168,z=(z0+z1)/2))
def giant_arm(b):
    cyl(b,.095,.10,8,"copper",T(x=-.05,ry=90)); b.box((.18,.22,.36),"purple",T(x=.10,z=-.16),.04,.012); b.box((.12,.16,.10),"copper",T(x=.10,z=-.37),.02); b.box((.23,.26,.38),"purple_dark",T(x=.10,y=-.01,z=-.60),.05,.015)
    b.box((.28,.28,.20),"purple",T(x=.10,y=-.02,z=-.89),.04,.010)
    for i in range(4): b.box((.060,.10,.11),"purple_dark",T(x=.004+i*.064,y=-.145,z=-.93),.015,.004)
    b.box((.08,.13,.09),"purple_dark",T(x=-.06,y=-.09,z=-.88),.016)
    for x,z,w,h in ((.10,-.10,.016,.12),(.14,-.16,.09,.016),(.10,-.55,.016,.18),(.06,-.64,.09,.016)): b.box((w,.014,h),"copper",T(x=x,y=-.112 if z>-.3 else -.146,z=z))
def giant_heart(b):
    b.ball(.075,"glow_yellow",None,1)
    for z in (-.034,0,.034): b.torus(sqrt(.092**2-z*z)+.004,.008,12,5,"copper",T(z=z))
    for i in range(4): t=T(ry=90*i+45); cyl(b,.020,.034,6,"brass_dark",t@T(z=.090));
    for i in range(4):
        for d in (-.008,.008): b.box((.005,.004,.018),"silver",T(ry=90*i+45)@T(x=d,z=.130))
def sun_seed(b):
    b.lathe([(0,0),(.024,.010),(.036,.032),(.030,.058),(.014,.076),(0,.080)],8,["brown","brown","wood_light","brown","brown"]);
    for i in range(4): a=45+90*i; b.box((.006,.005,.026),"glow_gold",T(rz=a)@T(x=.0318,z=.034))
    b.tube([(0,0,.076),(.003,0,.094),(0,0,.104)],[.005,.004,.003],5,"leaf",up=V((0,1,0))); leaf(b,.036,.012,"lime",T(z=.102,rz=-90,rx=20),.3); leaf(b,.034,.012,"leaf",T(z=.102,rz=90,rx=26),.3)
def sun_tree(b):
    b.tube([(0,0,0),(.035,0,.10),(.015,0,.22),(-.010,0,.32),(.005,0,.42)],[.045,.030,.024,.020,.012],7,"wood_light",up=V((0,1,0)))
    for i in range(5): a=radians(72*i+20); b.tube([(0,0,.05),(.06*cos(a),.06*sin(a),.012)],[.022,.006],4,"wood",up=V((-sin(a),cos(a),0)))
    for i in range(9):
        z=(.26,.36,.46)[i//3]; a=120*(i%3)+(i//3)*55; L=(.22,.19,.15)[i//3]; t=T(x=.003,z=z,rz=a,rx=(-4,16,36)[i//3])
        b.tube([tuple(t@V((0,0,0))),tuple(t@V((0,.07,0)))],[.009,.006],4,"wood_light",up=V((0,0,1))); p=t@T(y=.05+L/2); b.box((L*.62,L,.010),"leaf_dark" if i%2 else "leaf",p,.004)
        b.box((L*.04,L*.94,.003),"glow_lime",p@T(z=.006)); [b.box((L*.56,L*.035,.003),"glow_lime",p@T(y=k*L*.25,z=.006)) for k in (-1,0,1)]
    for x,y,z in ((.07,-.05,.27),(-.08,-.04,.35),(.03,-.07,.43)): b.ball(.020,"glow_gold",T(x=x,y=y,z=z),1)
    b.ball((.045,.045,.035),"leaf",T(x=.005,z=.50),1)
def life_pump(b):
    b.lathe([(0,0),(.085,0),(.090,.015),(.060,.030),(0,.030)],8,["brass_dark","brass","brass","brass_dark"]); b.lathe([(0,.025),(.055,.060),(.088,.130),(.070,.195),(.030,.215),(0,.215)],8,["red","red","red","clay","clay"]); ring(b,.093,.008,.016,10,"brass",T(z=.130))
    for s,n in ((-1,"blue"),(1,"red")):
        for k in (0,1):
            y=-.020+.050*k; P=[(s*.045,y,.185),(s*.060,y,.245),(s*.100,y,.275),(s*.130,y,.255 if k else .300)]; b.tube(P,[.017]*4,7,"glass",up=V((0,1,0))); b.tube(P,[.009]*4,5,n,up=V((0,1,0))); ring(b,.022,.006,.014,8,"brass",T(x=s*.052,y=y,z=.212,ry=s*14)); ring(b,.022,.006,.012,8,"brass",T(x=s*.130,y=y,z=.255 if k else .300,ry=s*(125 if k else 60)))
    b.gear(.030,8,.012,"brass",T(y=-.098,z=.130,rx=90),"glow_red")
def telescope(b):
    for i in range(3): a=radians(120*i-90); b.tube([(.02*cos(a),.02*sin(a),.42),(.20*cos(a),.20*sin(a),0)],[.013,.010],5,"wood_light",up=V((-sin(a),cos(a),0))); b.ball(.013,"brass_dark",T(x=.20*cos(a),y=.20*sin(a),z=.012),1)
    cyl(b,.032,.030,8,"brass_dark",T(z=.41)); cyl(b,.016,.07,6,"brass",T(z=.43)); cyl(b,.055,.006,9,"wood",T(z=.22))
    t=T(z=.535,rx=62); b.lathe([(0,-.25),(.020,-.25),(.020,-.22),(.016,-.215),(.016,-.16),(.026,-.155),(.026,-.02),(.034,-.015),(.036,.17),(.044,.175),(.046,.23),(.038,.23),(.036,.212),(0,.212)],10,["black","brass_dark","brass_dark","brass","brass_dark","brass","brass_dark","purple","brass_dark","brass","brass","brass_dark","glow_violet"],t)
    ring(b,.040,.008,.018,10,"brass",t@T(z=.03)); b.plate(star(.024,.011,5),.012,"glow_yellow",t@T(x=.040,z=-.08,ry=90))
def trophy_bolt(b):
    b.lathe([(0,0),(.052,0),(.054,.016),(0,.018)],8,"purple_dark"); b.lathe([(.040,.018),(.046,.030),(.046,.110),(.018,.145),(.018,.170)],10,"glass"); cyl(b,.016,.030,7,"wood_light",T(z=.162)); b.plate(bolt(.092,.056),.014,"glow_yellow",T(z=.076,rx=90))
    for z in (.148,.154,.160): b.torus(.020,.0032,9,4,"copper",T(z=z))

# ───────── F. 모래시계 유적 ─────────
def clay_pony(b):
    b.ball((.044,.072,.044),"clay",T(y=.025,z=.112)); legs(b,[(x,y) for x in(-.025,.025) for y in(-.020,.068)],.0165,.085,"clay","clay_dark"); b.tube([(0,-.028,.125),(0,-.062,.170),(0,-.070,.192)],[.034,.027,.024],7,"clay"); h=T(y=-.088,z=.200); b.ball((.030,.044,.030),"clay",h@T(rx=20)); b.ball((.022,.018,.018),"clay_dark",h@T(y=-.036,z=-.016),1); eyes(b,h,.021,-.018,.008,.0068,yaw=48)
    for s in (-1,1): cone(b,.010,.026,4,"clay",h@T(x=s*.017,y=.016,z=.022,ry=s*12))
    for i,(y,z) in enumerate(((-.084,.232),(-.064,.224),(-.048,.206),(-.036,.186),(-.024,.166))): b.box((.014,.022,.026),"clay_dark",T(y=y,z=z,rx=-35-i*6),.004)
    b.box((.072,.056,.010),"bronze",T(y=.026,z=.154),.004); b.box((.050,.044,.016),"red",T(y=.026,z=.162),.005); [b.box((.006,.050,.052),"bronze",T(x=s*.042,y=.026,z=.130,ry=-s*8)) for s in (-1,1)]
    b.tube([(0,.092,.126),(0,.116,.112),(0,.120,.070)],[.013,.015,.004],5,"clay_dark")
    for p in (((-.0445,.00,.120),(-.046,.012,.106),(-.044,.010,.092)),((.036,-.016,.136),(.043,-.006,.122),(.042,-.012,.106))): b.tube(p,[.002,.003,.001],3,"glow_gold")
def bronze_turtle(b):
    b.lathe([(.100,.030),(.104,.044),(.088,.074),(.052,.098),(0,.106)],9,["bronze_dark","bronze","patina","bronze"],T(y=.01)@M.Diagonal((1,1.12,1,1))); cyl(b,.088,.012,9,"cream",T(y=.01,z=.022))
    for i in range(6): a=radians(60*i+30); b.torus(.016,.004,7,4,"bronze_dark" if i%2 else "patina",T(x=.066*cos(a),y=.01+.074*sin(a),z=.084,rx=-38*sin(a),ry=38*cos(a)))
    b.torus(.020,.004,8,4,"patina",T(y=.01,z=.105)); h=T(y=-.128,z=.062); b.tube([(0,-.085,.040),(0,-.112,.052)],[.022,.020],6,"patina"); b.ball((.027,.032,.025),"patina",h,2); eyes(b,h,.016,-.020,.007,.0055,yaw=35)
    for s in (-1,1):
        for y,d in ((-.062,-1),(.078,1)): b.tube([(s*.066,y,.032),(s*.094,y+d*.018,.018),(s*.100,y+d*.026,.004)],[.020,.018,.018],6,"patina",up=V((0,0,1)))
    cone(b,.010,.030,5,"patina",T(y=.112,z=.030,rx=-80))
def time_hourglass(b):
    for z in (0,.180): b.lathe([(0,0),(.052,0),(.056,.008),(.052,.018),(0,.018)],9,["bronze_dark","bronze","bronze","bronze_dark"],T(z=z))
    b.lathe([(.040,.018),(.042,.050),(.008,.099),(.042,.148),(.040,.180)],9,"glass"); b.lathe([(0,.019),(.037,.019),(.036,.034),(0,.056)],8,"glow_gold"); b.lathe([(0,.112),(.024,.134),(0,.138)],8,"glow_gold"); cyl(b,.0025,.055,4,"glow_pale",T(z=.055))
    for i in range(3): t=T(rz=120*i+90); cyl(b,.0055,.162,5,"bronze",t@T(x=.049,z=.018)); b.ball(.009,"patina",t@T(x=.049,z=.099),1)
    b.tube([(.050,0,.150),(.092,0,.145),(.100,0,.099),(.092,0,.052),(.050,0,.048)],[.008,.009,.011,.009,.008],6,"leather",up=V((0,1,0)))
def event_tablet(b):
    n=[(-.125,-.09),(.125,-.09),(.125,-.026),(.108,-.026),(.108,.026),(.125,.026),(.125,.09),(-.125,.09),(-.125,.026),(-.142,.026),(-.142,-.026),(-.125,-.026)]
    b.plate(n,.026,"brown",T(rx=90)); b.box((.19,.006,.13),"cork",T(y=-.0145),.002); frame(b,.21,.15,.010,.010,"bronze",T(y=-.0150))
    for x in (-.098,.098):
        for z in (-.068,.068): b.lathe([(.011,0),(.007,.006),(0,.007)],6,"patina",T(x=x,y=-.018,z=z,rx=90))
def mixed_king(b):
    cs=["red","navy","patina","bronze","clay","violet","cream"]
    for k,(z,r0,r1,h) in enumerate(((0,.36,.33,.28),(.28,.32,.28,.28),(.56,.27,.24,.26),(.82,.24,.25,.24))):
        for i in range(8): a0,a1=2*pi*i/8+.02,2*pi*(i+1)/8-.02; vs=[(r*cos(a),r*.82*sin(a),zz) for r,zz in ((r0,z+.006),(r1,z+h-.006)) for a in (a0,a1)]+[(r*.86*cos(a),r*.86*.82*sin(a),zz) for r,zz in ((r0,z+.006),(r1,z+h-.006)) for a in (a0,a1)]; b.add(vs,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],cs[(i*3+k*2)%7])
    b.lathe([(.30,0),(.24,1.06),(0,1.07)],8,"stone_dark",M.Diagonal((.86,.70,1,1))); b.box((.62,.30,.13),"bronze_dark",T(z=1.12),.04,.008)
    for s in (-1,1): b.box((.18,.28,.16),cs[2 if s>0 else 0],T(x=s*.31,z=1.15,ry=s*14),.04,.008); b.tube([(s*.34,-.02,1.10),(s*.36,-.14,.90),(s*.12,-.30,.86)],[.085,.080,.062],6,cs[1 if s>0 else 4]); b.box((.09,.09,.09),"stone_light",T(x=s*.045,y=-.315,z=.86+s*.05),.02)
    cyl(b,.09,.12,7,"stone",T(z=1.17)); b.box((.23,.23,.30),"stone_light",T(z=1.42),.05,.006); b.box((.20,.04,.27),"cream",T(y=-.125,z=1.42),.025); b.box((.030,.030,.085),"cork",T(y=-.152,z=1.42),.008)
    for s in (-1,1): b.box((.060,.012,.014),"black",T(x=s*.052,y=-.147,z=1.455,ry=s*6)); b.box((.070,.014,.012),"bronze",T(x=s*.052,y=-.147,z=1.495,ry=-s*8))
    b.box((.055,.012,.010),"clay_dark",T(y=-.147,z=1.345)); b.box((.14,.05,.14),"bronze",T(y=-.115,z=1.235),.02)
    cyl(b,.028,.80,6,"stone_dark",T(y=-.33,z=0)); b.box((.07,.06,.10),"stone",T(y=-.33,z=.98,ry=14),.015,.006); cyl(b,.028,.16,6,"stone_dark",T(y=-.33,z=.80)); b.lathe([(0,-.05),(.045,0),(0,.07)],5,"glow_gold",T(y=-.33,z=1.08))
def crown_piece(b):
    N=3; w=radians(33); R=.11; vs=[]
    for i in range(N+1):
        a=-pi/2-w+2*w*i/N; h=(.030,.052,.052,.030)[i]
        for r in (R,R-.012): vs+=[(r*cos(a),R+r*sin(a),0),(r*cos(a),R+r*sin(a),h)]
    f=[q for i in range(N) for q in ([4*i,4*i+4,4*i+5,4*i+1],[4*i+2,4*i+3,4*i+7,4*i+6],[4*i+1,4*i+5,4*i+7,4*i+3],[4*i,4*i+2,4*i+6,4*i+4])]+[[0,1,3,2],[4*N,4*N+2,4*N+3,4*N+1]]; b.add(vs,f,"bronze")
    b.plate([(-.030,.046),(.030,.046),(0,.112)],.010,"bronze",T(y=.004,rx=90)); b.ball(.010,"brass",T(y=.004,z=.116),1); b.lathe([(.017,0),(.011,.010),(0,.011)],7,"amber",T(y=-.001,z=.040,rx=90)); ring(b,.021,.005,.008,7,"brass",T(y=-.002,z=.040,rx=90))
    vs=[];
    for i in range(N+1):
        a=-pi/2-w+2*w*i/N; vs+=[((R+.003)*cos(a),R+(R+.003)*sin(a),.002),((R+.003)*cos(a),R+(R+.003)*sin(a),.012)]
    b.add(vs,[[2*i,2*i+2,2*i+3,2*i+1] for i in range(N)],"brass")
def ruin_tower(b):
    b.lathe([(0,-.10),(.06,-.05),(.115,.0),(.115,.02),(0,.02)],7,["stone_dark","stone_dark","brown","brown"]);
    def drum(z,r,h,n,tr):
        for i in range(n): a=360/n*i; b.box((2*r*sin(pi/n)*.96,.036,h),("brown","cork","brown","stone_light")[i%4 if i%3 else 0],tr@T(rz=a)@T(y=-r*.94,z=z+h/2),.006,.003)
    drum(.02,.078,.060,8,M()); drum(.082,.076,.055,8,T(rz=20)); ring(b,.094,.012,.014,10,"bronze",T(z=.080))
    for i,h in enumerate((.04,.018,.05,.026)): b.box((.05,.034,h),"cork",T(rz=90*i+15)@T(y=-.070,z=.138+h/2),.006,.003)
    u=T(x=.018,z=.235,ry=9,rx=-4); drum(0,.074,.055,8,u); ring(b,.092,.012,.014,10,"bronze",u@T(z=.056)); drum(.062,.072,.050,8,u@T(rz=15)); b.lathe([(.098,.112),(.096,.124),(0,.205)],8,["bronze_dark","patina"],u); b.ball(.011,"glow_gold",u@T(z=.212),1)
    cyl(b,.030,.10,6,"glow_gold",T(z=.135),.020)
    for x,y,z,s in ((.10,-.03,.20,.026),(-.09,-.04,.23,.020),(-.07,.05,.18,.024)): b.box((s,s,s),"brown",T(x=x,y=y,z=z,rx=x*300,ry=z*200),.004,.003)
def age_bell(b):
    for s in (-1,1): b.box((.026,.034,.33),"wood",T(x=s*.125,z=.165),.005); b.box((.034,.13,.024),"wood",T(x=s*.125,z=.012),.005)
    b.box((.33,.036,.030),"wood_light",T(z=.335),.007); b.torus(.018,.006,9,5,"bronze_dark",T(z=.302,rx=90))
    b.lathe([(.070,.070),(.088,.070),(.090,.084),(.080,.100),(.076,.150),(.070,.200),(.058,.250),(.034,.278),(0,.285)],11,["bronze_dark","patina","patina","bronze","bronze","patina","patina","bronze"]); b.lathe([(.082,.072),(.060,.190),(0,.200)],11,"black")
    for i in range(6): a=radians(60*i-90); b.torus(.013,.0035,6,4,"bronze_dark",T(x=.0655*cos(a),y=.0655*sin(a),z=.226,rx=78,rz=60*i));
    ring(b,.0805,.008,.008,11,"brass",T(z=.110)); ring(b,.0765,.008,.008,11,"brass",T(z=.178)); b.ball(.016,"bronze_dark",T(z=.062),1)
def trophy_crown(b):
    b.box((.20,.20,.045),"red",T(z=.024),.018,.002); [b.ball(.011,"brass",T(x=x*.100,y=y*.100,z=.026),1) for x in(-1,1) for y in(-1,1)]
    b.lathe([(.062,.044),(.068,.044),(.068,.074),(.062,.074),(.062,.044)],15,"bronze"); ring(b,.0705,.006,.007,15,"brass",T(z=.048))
    for i in range(5): t=T(rz=72*i)@T(y=-.0635); b.plate([(-.026,.072),(.026,.072),(0,.116)],.007,"bronze",t@T(rx=90)); b.ball(.007,"brass",t@T(z=.118),1); b.lathe([(.011,0),(.007,.007),(0,.008)],6,"amber",t@T(y=-.004,z=.066,rx=90))

# ───────── G. 거울 도서관 ─────────
def book_moth(b):
    b.ball((.026,.030,.036),"silver",T(z=.036)); b.ball((.028,.018,.016),"cream",T(y=-.010,z=.066),1); h=T(y=-.012,z=.088); b.ball((.026,.024,.022),"navy",h); eyes(b,h,.013,-.018,.002,.0088)
    for i in range(2): b.torus(.026-.003*i,.004,9,4,"navy",T(z=.028-.014*i))
    for s in (-1,1):
        b.tube([(s*.010,-.016,.106),(s*.026,-.022,.130),(s*.048,-.022,.140)],[.0025,.002,.001],4,"silver_dark",up=V((0,1,0))); leaf(b,.040,.010,"silver",T(x=s*.024,y=-.022,z=.126,ry=s*50,rx=90),.1)
        for k,(a,L,w,z) in enumerate(((24,.105,.080,.070),(-28,.078,.060,.040))):
            t=T(x=s*.018,y=.012,z=z,ry=-s*a,rz=s*14); b.box((L,.008,w),"navy",t@T(x=s*L/2),.002); b.box((L*.90,.008,w*.86),"paper",t@T(x=s*L/2,y=-.005),.002)
            for j in range(3): b.box((L*.62,.002,.003),"silver_dark",t@T(x=s*L/2,y=-.0098,z=(j-1)*w*.22))
def ink_cat(b):
    b.lathe([(0,0),(.052,.004),(.056,.026),(.046,.066),(.032,.098),(0,.108)],9,["navy_dark","navy_dark","navy","navy","navy"],T(y=.012)); h=T(y=-.010,z=.130); b.ball((.046,.040,.038),"navy",h); [b.ball((.018,.012,.013),"navy_dark",h@T(x=s*.013,y=-.034,z=-.012),1) for s in(-1,1)]; cone(b,.005,.006,3,"silver",h@T(y=-.044,z=-.004,rx=90))
    for s in (-1,1):
        cone(b,.017,.036,4,"navy",h@T(x=s*.027,z=.024,ry=s*14)); b.ball((.011,.005,.013),"silver",h@T(x=s*.019,y=-.0345,z=.006,rz=s*22),1); b.ball((.004,.003,.010),"black",h@T(x=s*.0195,y=-.039,z=.006),1); cyl(b,.012,.060,6,"navy",T(x=s*.016,y=-.026,z=.004)); b.ball((.015,.018,.009),"navy_dark",T(x=s*.016,y=-.034,z=.008),1)
        for k in (-1,1): b.box((.030,.001,.0015),"silver",h@T(x=s*.046,y=-.030,z=-.010+k*.005,ry=k*s*8))
    b.tube([(.010,.060,.018),(.058,.064,.020),(.082,.040,.042),(.074,.030,.078),(.086,.028,.104)],[.013,.013,.012,.010,.006],6,"navy",up=V((0,0,1))); b.lathe([(0,-.014),(.007,-.003),(0,.012)],5,"glow_sky",T(x=.092,y=.026,z=.086)); cyl(b,.050,.003,9,"navy_dark",T(x=.02,y=.0))
def truth_sword(b):
    cyl(b,.0155,.14,8,"navy",T(z=-.070)); [ring(b,.0175,.004,.006,8,"silver",T(z=z)) for z in(-.045,-.01,.025)]; b.ball(.018,"silver",T(z=-.080),1); leaf(b,.075,.016,"silver",T(z=-.088,rx=-115),.2); leaf(b,.060,.012,"navy",T(z=-.088,rx=-100,rz=30),.2)
    for s in (-1,1): b.box((.085,.030,.030),"navy",T(x=s*.042,z=.088,ry=-s*16),.004); b.box((.078,.024,.012),"paper",T(x=s*.041,z=.106,ry=-s*16),.002)
    b.lathe([(0,-.014),(.013,0),(0,.014)],6,"glow_sky",T(y=-.018,z=.088,rx=90)); L=.52; w=.026; d=.009; z0=.108; vs=[]
    for z,k in ((z0,1),(z0+L*.86,.86)): vs+=[(-w*k,0,z),(0,-d,z),(w*k,0,z),(0,d,z)]
    vs.append((0,0,z0+L)); b.add(vs,[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,8],[5,6,8],[6,7,8],[7,4,8]],["mirror","silver","mirror","silver","mirror","silver","mirror","silver"])
def sentence_plate(b):
    b.box((.57,.012,.095),"navy",None,.002); frame(b,.60,.12,.013,.020,"silver",bev=.003)
    for s in (-1,1): b.plate([(0,-.018),(.034,-.018),(.046,0),(.034,.018),(0,.018)] if s>0 else [(0,-.018),(0,.018),(-.034,.018),(-.046,0),(-.034,-.018)],.004,"paper",T(x=s*.297,z=-.010,rx=90)); b.ball(.005,"silver_dark",T(x=s*.322,y=-.003,z=-.010),1)
def flying_book(b):
    for s in (-1,1):
        t=T(rz=-s*24); b.box((.145,.012,.200),"navy",t@T(x=s*.078,y=.012),.003); b.box((.130,.022,.182),"paper",t@T(x=s*.070,y=-.006),.003)
        for k in range(2): b.add([(s*.006,-.016,-.086),(s*(.115-.02*k),-.050-.030*k,-.080),(s*(.115-.02*k),-.050-.030*k,.086),(s*.006,-.016,.086)],[[0,1,2,3]],"paper_dark" if k else "paper",t)
        b.ball((.020,.010,.024),"white",T(x=s*.030,y=-.056,z=.030),1); b.ball((.009,.006,.012),"black",T(x=s*.027,y=-.065,z=.027),1); b.box((.046,.012,.010),"navy_dark",T(x=s*.031,y=-.062,z=.058,ry=s*20),.002)
        cone(b,.009,.028,4,"silver",T(x=s*.026,y=-.054,z=-.020,rx=180));
    b.box((.018,.020,.204),"navy_dark",T(y=.014),.003); b.box((.085,.020,.010),"black",T(y=-.046,z=-.018),.002); b.box((.012,.004,.080),"red",T(x=.012,y=-.030,z=-.125,ry=6))
def liar_book(b):
    for s in (-1,1):
        t=T(rz=-s*14); b.box((.74,.050,1.00),"navy",t@T(x=s*.385,y=.06),.015); b.box((.68,.090,.92),"paper",t@T(x=s*.350,y=.0),.012); b.box((.70,.070,.94),"paper_dark",t@T(x=s*.352,y=.02))
        for z in (-.46,.46): b.box((.15,.070,.15),"silver",t@T(x=s*.70,y=.055,z=z),.02)
        b.plate([(0,0),(.17*s,.05),(.20*s,.24),(.06*s,.30),(-.04*s,.16)],.012,"mirror",t@T(x=s*.30,y=.092,z=-.10,rx=90)); b.plate([(0,0),(.10*s,.02),(.06*s,.16)],.012,"glow_sky",t@T(x=s*.20,y=.094,z=.20,rx=90))
        P=[(s*.72,.02,.16),(s*.94,-.10,.22),(s*1.02,-.24,.02),(s*.88,-.36,-.10),(s*.94,-.46,-.24)]; o=V((0,0,.055)); vs=[tuple(V(p)+o*k) for p in P for k in (-1,1)]; b.add(vs,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(4)],["paper","paper_dark","paper","paper_dark"]); cone(b,.030,.10,4,"paper",T(x=s*.94,y=-.46,z=-.30,rx=160))
        for k in range(5): b.torus(.038,.010,8,4,"silver_dark",t@T(x=s*(.12+.135*k),y=-.062,z=-.43+.016*(k-2)**2,rx=90 if k%2 else 55))
    b.box((.09,.10,1.02),"navy_dark",T(y=.07),.02)
    m=T(y=-.12,z=.10); b.lathe([(0,0),(.17,0),(.16,.05),(.10,.085),(0,.10)],9,["silver_dark","silver","silver","silver"],m@M.Diagonal((1,1,1.28,1))@T(rx=90))
    for s in (-1,1): b.plate([(-.055,-.012*s),(.055,.012*s),(.045,.030+.010*s),(-.030,.036-.010*s)],.02,"black",m@T(x=s*.072,y=-.075,z=.045,rx=90,rz=s*18)); b.ball(.011,"glow_sky",m@T(x=s*.070,y=-.092,z=.058),1)
    b.plate([(-.085,0),(-.04,-.030),(.03,-.034),(.10,.030),(.03,-.012),(-.04,-.010)],.02,"black",m@T(y=-.085,z=-.085,rx=90)); b.lathe([(0,-.03),(.025,0),(0,.04)],5,"glow_sky",m@T(y=-.095,z=.155))
def mirror_shelf(b):
    b.box((.54,.012,.84),"mirror",T(y=-.010,z=.44))
    for s in (-1,1): b.box((.035,.20,.86),"navy",T(x=s*.28,y=-.10,z=.43),.006); b.box((.012,.008,.84),"silver",T(x=s*.28,y=-.203,z=.43))
    for i in range(5): b.box((.54,.18,.022),"navy_dark" if i in(0,4) else "navy",T(y=-.10,z=.020+i*.205),.004)
    b.box((.62,.215,.030),"silver",T(y=-.1075,z=.870),.008); b.box((.62,.215,.028),"navy_dark",T(y=-.1075,z=.014),.006)
    N=9; vs=[]
    for i in range(N+1): a=radians(-150+300*i/N); w=.018*sin(pi*i/N)+.001; vs+=[((.050+w)*cos(a+pi/2),(.050+w)*sin(a+pi/2)),((.050-w)*cos(a+pi/2),(.050-w)*sin(a+pi/2))]
    o=[vs[2*i] for i in range(N+1)]+[vs[2*i+1] for i in range(N,-1,-1)]; b.plate(o,.016,"silver",T(y=-.11,z=.945,ry=180,rx=90)); b.ball(.013,"glow_sky",T(y=-.11,z=.950),1)
def quill(b):
    b.tube([(0,0,-.075),(0,0,-.02),(0,.004,.06),(0,.016,.14),(0,.034,.185)],[.0045,.0085,.0065,.004,.0015],6,"silver"); b.lathe([(0,-.100),(.004,-.084),(.0065,-.074),(0,-.073)],5,["glow_sky","silver_dark","silver_dark"])
    ring(b,.0105,.004,.008,7,"navy",T(z=-.022))
    for s in (-1,1):
        P=[(0,.002,.030),(s*.030,.006,.055),(s*.040,.012,.100),(s*.030,.022,.145),(0,.034,.190),(0,.010,.100)]; b.add(P,[[0,1,5],[1,2,5],[2,3,5],[3,4,5]],["navy","silver","navy","silver"] if s>0 else ["silver","navy","silver","navy"])
def trophy_bookmark(b):
    b.plate([(-.045,-.12),(0,-.095),(.045,-.12),(.045,.10),(.030,.13),(-.030,.13),(-.045,.10)],.010,"silver",T(y=-.006,rx=90)); b.plate([(-.034,-.085),(.034,-.085),(.034,.015),(-.034,.015)],.004,"navy",T(y=-.013,rx=90)); t=T(y=-.011,z=.070)@M.Diagonal((1,1,1.3,1)); ring(b,.036,.007,.012,12,"silver_dark",t@T(rx=90)); cyl(b,.030,.004,12,"mirror",t@T(rx=90))
    b.plate(star(.020,.009,4),.004,"glow_sky",T(y=-.016,z=-.036,rx=90)); ring(b,.010,.003,.005,7,"silver_dark",T(y=-.006,z=.138,rx=90)); b.lathe([(0,-.170),(.013,-.168),(.009,-.128),(0,-.122)],6,"navy",T(y=-.008)); ring(b,.011,.004,.006,6,"silver",T(y=-.008,z=-.130)); cyl(b,.002,.030,4,"navy",T(y=-.008,z=-.125))

# ───────── H. 시계탑 ─────────
def chrono(b):
    for s in (-1,1): cyl(b,.052,.62,7,"coat_dark",T(x=s*.075,z=.05),.062); b.box((.095,.20,.065),"black",T(x=s*.075,y=-.030,z=.033),.018)
    b.lathe([(.225,.22),(.185,.60),(.135,.90),(.150,1.10),(.175,1.27),(.10,1.335),(0,1.34)],9,["coat","coat","coat","coat","coat","coat_dark"]); b.add([(-.030,-.212,.22),(.030,-.212,.22),(.024,-.136,.90),(-.024,-.136,.90)],[[0,1,2,3]],"coat_dark"); b.torus(.140,.014,10,5,"leather",T(z=.90)); b.box((.05,.02,.045),"brass",T(y=-.145,z=.90),.006)
    b.add([(-.085,-.150,1.29),(-.020,-.168,1.02),(0,-.165,1.06),(.020,-.168,1.02),(.085,-.150,1.29),(0,-.155,1.30)],[[0,1,2,5],[5,2,3,4]],"cream"); [b.add([(s*.10,-.145,1.31),(s*.135,-.145,1.22),(s*.035,-.172,1.02),(s*.030,-.165,1.12)],[[0,1,2,3]],"coat_dark") for s in(-1,1)]; b.add([(-.018,-.172,1.25),(.018,-.172,1.25),(.022,-.180,1.10),(0,-.180,1.06),(-.022,-.180,1.10)],[[0,1,2,3,4]],"navy")
    for s in (-1,1):
        b.ball((.065,.070,.060),"coat",T(x=s*.175,z=1.265),1); P=[(s*.180,0,1.27),(s*.315,-.005,1.06),(s*.430,-.020,.86)]; b.tube(P,[.056,.050,.044],7,"coat",up=V((0,1,0))); t=T(x=s*.440,y=-.022,z=.845,ry=-s*-149 if s<0 else 149); b.lathe([(0,-.02),(.050,-.02),(.050,.02),(0,.02)],7,"coat_dark",t)
        b.box((.065,.045,.075),"white" if 0 else "cream",T(x=s*.468,y=-.026,z=.795,ry=-s*30),.014); [b.box((.013,.018,.060),"cream",T(x=s*(.478+.0155*(k-1.5)),y=-.030,z=.735+abs(k-1.2)*.006,ry=-s*22),.004) for k in range(4)]; b.box((.016,.020,.045),"cream",T(x=s*.436,y=-.050,z=.775,ry=s*18),.004)
    for x,z,r in ((-.115,.80,.034),(.120,.74,.038),(-.060,.62,.030),(.070,.52,.034),(-.150,.50,.032)):
        y=-(.135+(.90-z)*.13)*sqrt(max(.1,1-(x/.24)**2))-.015; cyl(b,r,.014,9,"silver_dark",T(x=x,y=y,z=z,rx=90)); cyl(b,r*.78,.003,9,"dial",T(x=x,y=y-.0145,z=z,rx=90)); b.box((.004,.004,r*.6),"black",T(x=x,y=y-.019,z=z+r*.2)); b.box((.006,.004,.08),"silver",T(x=x,y=y+.002,z=z+r+.035))
    cyl(b,.048,.08,7,"skin",T(z=1.32)); b.torus(.070,.022,9,5,"coat_dark",T(z=1.345)); h=T(y=-.010,z=1.50); b.ball((.092,.095,.125),"skin",h,2); b.box((.026,.045,.055),"skin",h@T(y=-.100,z=-.008,rx=-12),.008)
    b.ball((.104,.092,.095),"hair",h@T(y=.030,z=.055),2); [b.ball((.034,.055,.065),"hair",h@T(x=s*.088,y=.018,z=-.005),1) for s in(-1,1)]; b.box((.15,.05,.035),"hair",h@T(y=-.062,z=.100,rx=25),.014); b.lathe([(0,-.085),(.030,-.030),(.040,.01),(0,.02)],5,"hair",h@T(y=-.072,z=-.095)); b.box((.085,.025,.020),"hair",h@T(y=-.095,z=-.048),.008)
    for s in (-1,1): b.ball((.013,.007,.010),"black",h@T(x=s*.036,y=-.088,z=.016),1); b.box((.044,.014,.010),"hair",h@T(x=s*.037,y=-.094,z=.046,ry=s*14),.003); b.box((.032,.006,.004),"clay",h@T(x=s*.037,y=-.090,z=.000))
    t=h@T(x=.037,y=-.108,z=.016,rx=90); ring(b,.028,.005,.007,11,"brass",t); b.lathe([(.024,0),(0,.001)],11,"glass",t); b.tube([tuple(h@V((.062,-.102,.005))),tuple(h@V((.080,-.06,-.07))),tuple(h@V((.070,-.04,-.14)))],[.002]*3,3,"brass")
def chrono_staff(b):
    b.lathe([(0,-.60),(.012,-.598),(.016,-.56),(.0135,-.54),(.0125,.30),(.018,.32),(.014,.36),(0,.37)],8,["silver_dark","silver_dark","silver_dark","coat_dark","silver_dark","silver_dark","silver_dark"]); [ring(b,.018,.006,.010,8,"silver",T(z=z)) for z in(-.10,.10)]
    t=T(z=.475,rx=90); ring(b,.120,.018,.022,18,"silver_dark",t); ring(b,.104,.005,.026,18,"silver",t)
    for i in range(12): a=radians(30*i); b.box((.007,.028,.022 if i%3==0 else .012),"silver",T(x=.111*sin(a),z=.475+.111*cos(a),ry=30*i))
    b.lathe([(0,-.050),(.026,0),(0,.062)],6,"stone_light",T(z=.475)); [b.box((.065,.007,.007),"silver_dark",T(x=s*.062,z=.475)) for s in(-1,1)]; cone(b,.014,.045,5,"silver",T(z=.594))
def clock_tower(b):
    b.lathe([(0,0),(.200,0),(.195,.030),(.170,.040),(0,.040)],8,["stone_dark","stone_dark","stone","stone"]); z=.04
    for k,(n,n2,g,r,h) in enumerate((("clay","sand","glow_orange",.150,.175),("teal","mint","glow_teal",.136,.165),("purple","violet","glow_yellow",.122,.155),("bronze","patina","glow_gold",.110,.145),("navy","silver","glow_sky",.122,.215))):
        b.lathe([(0,z),(r,z),(r*.93,z+h-.020),(r*1.10,z+h-.016),(r*1.10,z+h),(0,z+h)],8,[n,n,n2,n2,n2])
        if k<4:
            for i in range(4):
                t=T(rz=90*i)@T(y=-r*.895,z=z+h*.44); w=r*.30; b.plate([(-w,-h*.28),(w,-h*.28),(w,h*.12),(w*.6,h*.27),(-w*.6,h*.27),(-w,h*.12)],.012,"black",t@T(rx=88)); b.gear(w*.86,8,.016,"brass",t@T(y=-.006,rx=88),g)
                b.box((r*.16,.02,h*.80),n2,T(rz=90*i+45)@T(y=-r*.91,z=z+h*.44),.004)
        else:
            for i in range(4): t=T(rz=90*i)@T(y=-r*.86,z=z+h*.46); dial(b,.092,.022,14,"brass","dial","brass_dark",t,marks=12 if i==0 else 4)
        z+=h
    b.lathe([(.150,z),(.140,z+.02),(.060,z+.15),(.012,z+.235),(0,z+.24)],8,["silver","navy","navy_dark","brass"]); b.ball(.016,"glow_gold",T(z=z+.25),1)
    for i in range(4): a=radians(90*i+45); b.lathe([(.022,0),(.022,.05),(.028,.05),(0,.11)],6,["silver","silver","navy"],T(x=.125*cos(a),y=.125*sin(a),z=z-.005))
def giant_gear(b):
    o=[]; R=.40
    for i in range(12):
        a=2*pi*i/12; w=2*pi/12; o+=[(R*k*cos(a+w*t),R*k*sin(a+w*t)) for k,t in ((.82,-.30),(1,-.20),(1,.20),(.82,.30))]
    n=len(o); ri=.085; inn=[]
    for x,y in o: L=sqrt(x*x+y*y); inn.append((x/L*ri,y/L*ri))
    d=.045; vs=[(x,y,-d) for x,y in o]+[(x,y,d) for x,y in o]+[(x,y,-d) for x,y in inn]+[(x,y,d) for x,y in inn]; f=[];m=[]
    for i in range(n): j=(i+1)%n; f+=[[i,j,n+j,n+i],[n+i,n+j,3*n+j,3*n+i],[j,i,2*n+i,2*n+j],[2*n+i,3*n+i,3*n+j,2*n+j]]; m+=["brass_dark","brass","brass","brass_dark"]
    t=T(rx=90); b.add(vs,f,m,t); ring(b,.300,.030,.104,24,"brass_dark",t); ring(b,.120,.036,.120,12,"brass_dark",t)
    for i,c in enumerate(("amber","teal","violet","bronze","navy")): a=radians(90+72*i); q=T(x=.205*cos(a),z=.205*sin(a),rx=90); ring(b,.042,.012,.112,8,"brass_dark",q); ring(b,.0445,.004,.104,8,c,q)
def tower_second_hand(b):
    b.plate([(-.010,-.10),(.010,-.10),(.0075,.30),(0,.40),(-.0075,.30)],.010,"teal",T(rx=90)); b.box((.004,.004,.36),"glow_gold",T(y=-.0065,z=.12)); b.lathe([(.011,-.014),(.028,-.014),(.028,.014),(.011,.014),(.011,-.014)],12,"copper",T(rx=90)); b.plate([(-.024,-.10),(.024,-.10),(.016,-.060),(-.016,-.060)],.012,"copper",T(rx=90))
    for s in (-1,1):
        for k in range(3): leaf(b,.036-.006*k,.009,"copper" if k%2 else "mint",T(y=-.006,z=.235+.030*k,ry=s*38,rx=90),.1)

ITEMS=[("D01_leaf_deer",leaf_deer,2000),("D02_echo_frog",echo_frog,1200),("D03_spell_wand",spell_wand,600),("D04_word_orb",word_orb,700),("D05_silent_tree",silent_tree,4000),("D06_tree_arm",tree_arm,900),("D07_sound_mushrooms",sound_mushrooms,600),("D08_echo_flower",echo_flower,600),("D09_trophy_leaf",trophy_leaf,500),
 ("E01_volt_squirrel",volt_squirrel,1500),("E02_cloud_sheep",cloud_sheep,1800),("E03_circuit_glove",circuit_glove,1000),("E04_battery",battery,400),("E05_bulb",bulb,600),("E06_resistor",resistor,350),("E07_switch",knife_switch,500),("E08_circuit_giant",circuit_giant,4000),("E09_giant_arm",giant_arm,1200),("E10_giant_heart",giant_heart,700),("E11_sun_seed",sun_seed,300),("E12_sun_tree",sun_tree,1500),("E13_life_pump",life_pump,1400),("E14_telescope",telescope,1200),("E15_trophy_bolt",trophy_bolt,700),
 ("F01_clay_pony",clay_pony,1500),("F02_bronze_turtle",bronze_turtle,1500),("F03_time_hourglass",time_hourglass,900),("F04_event_tablet",event_tablet,300),("F05_mixed_king",mixed_king,4000),("F06_crown_piece",crown_piece,300),("F07_ruin_tower",ruin_tower,2400),("F08_age_bell",age_bell,1000),("F09_trophy_crown",trophy_crown,800),
 ("G01_book_moth",book_moth,1200),("G02_ink_cat",ink_cat,1500),("G03_truth_sword",truth_sword,700),("G04_sentence_plate",sentence_plate,300),("G05_flying_book",flying_book,700),("G06_liar_book",liar_book,4500),("G07_mirror_shelf",mirror_shelf,1200),("G08_quill",quill,300),("G09_trophy_bookmark",trophy_bookmark,400),
 ("H01_chrono",chrono,5000),("H02_chrono_staff",chrono_staff,900),("H03_clock_tower",clock_tower,5000),("H04_giant_gear",giant_gear,1400),("H05_tower_second_hand",tower_second_hand,300)]
