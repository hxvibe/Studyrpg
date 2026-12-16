import bpy, bmesh, random
from math import pi, sin, cos, sqrt, atan2, radians
from mathutils import Matrix as M, Vector as V, Euler

PAL = {  # 이름: (색, 거칠기, 발광 세기)
 "sand":("D9B47C",.9,0),"sand_dark":("A9794A",.9,0),"sand_light":("EBD0A0",.9,0),
 "brass":("D09A3A",.45,0),"brass_dark":("8C5E22",.5,0),"wood":("6B432A",.9,0),
 "glow_orange":("FF8A1F",.5,1),"glow_gold":("FFB01F",.5,.9),"glow_pale":("FFE58A",.5,.85),
 "glow_blue":("4DA8FF",.5,1),"glow_white":("F4F8FF",.5,1),"amber":("F08A24",.25,.25),
 "stone":("8B8F98",.95,0),"stone_dark":("5F636D",.95,0),"stone_light":("A9ADB5",.95,0),
 "fur":("F0934A",.95,0),"fur_dark":("C9652B",.95,0),"cream":("FFEBCB",.95,0),"pink":("F4A58E",.95,0),
 "black":("231C1C",.35,0),"white":("FFFFFF",.4,.3),
 "teal":("1F9C9A",.6,0),"teal_dark":("14686E",.6,0),"copper":("C8693A",.45,0),"dial":("FFF6DF",.6,.15)}

def mat(n):
    m = bpy.data.materials.get("5D_"+n)
    if m: return m
    h, r, e, *al = PAL[n]
    c = [int(h[i:i+2],16)/255 for i in (0,2,4)]
    c = [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
    m = bpy.data.materials.new("5D_"+n)
    if not m.node_tree: m.use_nodes = True
    b = next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs["Base Color"].default_value = [x*(.25 if e>=.8 else 1) for x in c[:3]]+[1]; b.inputs["Roughness"].default_value = r
    if e: b.inputs["Emission Color"].default_value = c; b.inputs["Emission Strength"].default_value = e
    if al: b.inputs["Alpha"].default_value = al[0]; m.surface_render_method = "BLENDED"; c = c[:3]+[al[0]]
    m.diffuse_color = c; return m

class B:
    """부품을 모아 하나의 모델로 만든다."""
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.names=[]
    def add(s, vs, fs, name, T=None):
        T = T or M(); o=len(s.v); s.v += [T@V(p) for p in vs]
        if isinstance(name,str): name=[name]*len(fs)
        for f,n in zip(fs,name):
            if n not in s.names: s.names.append(n)
            s.f.append([i+o for i in f]); s.m.append(s.names.index(n))
    def bm(s, bm, name, T=None):
        bm.verts.index_update(); s.add([v.co.copy() for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],name,T); bm.free()
    def box(s, sz, name, T=None, bev=0, jit=0):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=sz,verts=b.verts[:])
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=1,affect='EDGES',profile=.5)
        for v in b.verts if jit else (): v.co += V([random.uniform(-jit,jit) for _ in range(3)])
        s.bm(b,name,T)
    def ball(s, r, name, T=None, sub=2):
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1); bmesh.ops.scale(b,vec=r if hasattr(r,'__len__') else (r,)*3,verts=b.verts[:]); s.bm(b,name,T)
    def lathe(s, prof, seg, name, T=None):
        """prof: (반지름, 높이) 목록. name은 하나 또는 구간별 목록."""
        vs=[];ring=[]
        for r,z in prof:
            if r<1e-6: ring.append([len(vs)]); vs.append((0,0,z))
            else: ring.append(list(range(len(vs),len(vs)+seg))); vs+=[(r*cos(2*pi*(i+.5)/seg),r*sin(2*pi*(i+.5)/seg),z) for i in range(seg)]
        fs=[];ns=[]
        for k,(a,b) in enumerate(zip(ring,ring[1:])):
            n=name if isinstance(name,str) else name[k]
            for i in range(seg):
                j=(i+1)%seg
                f=[a[i%len(a)],a[j%len(a)],b[j%len(b)],b[i%len(b)]]
                f=list(dict.fromkeys(f))
                if len(f)>2: fs.append(f); ns.append(n)
        s.add(vs,fs,ns,T)
    def torus(s,R,r,seg,side,name,T=None):
        vs=[((R+r*cos(2*pi*j/side))*cos(2*pi*i/seg),(R+r*cos(2*pi*j/side))*sin(2*pi*i/seg),r*sin(2*pi*j/side)) for i in range(seg) for j in range(side)]
        fs=[[i*side+j,((i+1)%seg)*side+j,((i+1)%seg)*side+(j+1)%side,i*side+(j+1)%side] for i in range(seg) for j in range(side)]
        s.add(vs,fs,name,T)
    def plate(s, out, d, name, T=None, back=True):
        """2D 외곽선(XY)을 두께 d로 세운다."""
        n=len(out); vs=[(x,y,-d/2) for x,y in out]+[(x,y,d/2) for x,y in out]
        s.add(vs,([list(range(n))[::-1]] if back else [])+[list(range(n,2*n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],name,T)
    def gear(s,R,teeth,d,name,T=None,hub=None):
        o=[]
        for i in range(teeth):
            a=2*pi*i/teeth; w=2*pi/teeth
            o+=[((R*k)*cos(a+w*t),(R*k)*sin(a+w*t)) for k,t in ((.78,-.30),(1,-.18),(1,.18),(.78,.30))]
        s.plate(o,d,name,T,back=False)  # 뒷면은 항상 다른 부품에 붙는다
        if hub: s.lathe([(R*.38,d*.4),(R*.38,d*.9),(0,d*.9)],8,hub,T)
    def tube(s, pts, rs, side, name, up=V((1,0,0)), tipmat=None, tip=0):
        pts=[V(p) for p in pts]; vs=[]; n=len(pts)
        for i,p in enumerate(pts):
            t=(pts[min(i+1,n-1)]-pts[max(i-1,0)]).normalized(); a=up.cross(t).normalized(); b=t.cross(a)
            vs+=[p+(a*cos(2*pi*j/side)+b*sin(2*pi*j/side))*rs[i] for j in range(side)]
        fs=[list(range(side))[::-1]]; ns=[name]
        for i in range(n-1):
            for j in range(side):
                fs.append([i*side+j,i*side+(j+1)%side,(i+1)*side+(j+1)%side,(i+1)*side+j]); ns.append(tipmat if tipmat and i>=n-1-tip else name)
        fs.append(list(range((n-1)*side,n*side))); ns.append(tipmat or name)
        s.add(vs,fs,ns)
    def make(s, name, col, loc):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f)
        for n in s.names: me.materials.append(mat(n))
        for p,i in zip(me.polygons,s.m): p.material_index=i
        b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces[:]); bmesh.ops.triangulate(b,faces=b.faces[:]); b.to_mesh(me); b.free()
        o=bpy.data.objects.new(name,me); col.objects.link(o); o.location=loc; return o

def T(x=0,y=0,z=0,rx=0,ry=0,rz=0): return M.Translation((x,y,z))@Euler([radians(a) for a in (rx,ry,rz)]).to_matrix().to_4x4()
FRONT=90  # rx=90: 원판의 앞면이 -Y(정면)를 본다

def cannon_base():
    b=B()
    b.lathe([(0,.018),(.155,.018),(.168,.03),(.168,.054),(.148,.057),(.148,.070),(.140,.074),(.132,.104),(.118,.112),(0,.112)],16,
            ["sand_dark","sand_dark","sand","sand","glow_orange","sand","sand_light","sand","sand_light"])
    for a in (45,135,225,315): b.box((.06,.05,.034),"brass_dark",T(rz=a)@T(x=.142,z=.017),.008)
    br=[(-.052,0),(.052,0),(.040,.095),(.034,.168),(.018,.180),(.018,.148),(.009,.136),(-.009,.136),(-.018,.148),(-.018,.180),(-.034,.168),(-.040,.095)]
    for sx in (-1,1):
        b.plate(br,.026,"sand",T(x=sx*.092,z=.108,rx=90,rz=90))
        b.box((.034,.12,.022),"brass",T(x=sx*.092,z=.119),.005)
        b.gear(.036,10,.014,"brass",T(x=sx*.111,z=.172,ry=90*sx),"brass_dark")
    b.gear(.040,12,.016,"brass",T(y=-.162,z=.060,rx=90),"glow_orange")
    b.gear(.026,9,.014,"brass_dark",T(x=.058,y=-.150,z=.066,rx=90,rz=22),"brass")
    b.gear(.026,9,.014,"brass_dark",T(x=-.058,y=-.150,z=.066,rx=90,rz=-22),"brass")
    return b

def cannon_barrel():
    b=B(); R=T(rx=90)  # 회전축이 원점, 포구는 -Y
    b.lathe([(0,-.120),(.018,-.117),(.026,-.106),(.018,-.094),(.040,-.088),(.060,-.070),(.067,-.040),(.067,-.018),(.062,-.014),(.062,.020),(.067,.024),(.067,.046),(.058,.052),(.052,.150),(.060,.156),(.060,.178),(.050,.184),(.050,.205),(.070,.250),(.076,.262),(.076,.280),(.046,.280),(.042,.180),(0,.180)],16,
            ["brass_dark"]*3+["brass"]*3+["sand"]+["brass_dark"]*3+["sand"]+["brass"]*2+["sand"]*3+["brass"]*4+["sand_light","brass_dark","black","black"],R)
    b.torus(.0565,.0085,16,6,"glow_orange",T(y=-.212,rx=90))
    for sx in (-1,1):
        b.lathe([(0,.05),(.016,.05),(.016,.100),(.012,.106),(0,.106)],10,"brass_dark",T(ry=90*sx))
    return b

def handle_star():
    b=B(); b.ball(.0165,"glow_gold",sub=1)
    d=1/sqrt(3)
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                q=V((sx*d,sy*d,sz*d)).to_track_quat('Z','Y').to_matrix().to_4x4()
                b.lathe([(.0125,.008),(.0085,.022),(0,.040)],4,["glow_gold","glow_pale"],q)
    return b

def cannonball():
    b=B(); r=.048
    b.lathe([(0,-r)]+[(r*cos(radians(a)),r*sin(radians(a))) for a in (-55,-18,18,55)]+[(0,r)],10,["glow_orange","amber","brass_dark","amber","glow_orange"])
    b.lathe([(.044,-.010),(.050,-.008),(.050,.008),(.044,.010)],10,"brass")
    return b

def wall_block():
    b=B(); random.seed(4)
    b.box((.46,.074,.47),"sand_dark",T(z=.25))
    for x in (-.23,.23): b.box((.04,.1,.5),"sand",T(x=x,z=.25))
    for z in (.02,.48): b.box((.42,.1,.04),"sand",T(z=z))
    rows=[(.045,.165,(-.205,-.03,.205)),(.175,.315,(-.205,.07,.205)),(.325,.455,(-.205,-.08,.205))]
    for s in (-1,1):
        for z0,z1,xs in rows:
            for x0,x1 in zip(xs,xs[1:]):
                a,c=x0+.006,x1-.006; e=.010; y0,y1=s*.037,s*(.046-random.random()*.004)
                vs=[(a,y0,z0),(c,y0,z0),(c,y0,z1),(a,y0,z1),(a+e,y1,z0+e),(c-e,y1,z0+e),(c-e,y1,z1-e),(a+e,y1,z1-e)]
                b.add(vs,[[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],random.choice(["sand","sand_light","sand"]))
        P=[(-.15,.44),(-.10,.37),(-.12,.30),(-.03,.23),(-.05,.16),(.02,.09)]; w=[.002,.007,.005,.008,.005,.001]
        vs=[(s*(x+k*q),s*.0475,z) for (x,z),q in zip(P,w) for k in (-1,1)]
        b.add(vs,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(5)],"glow_orange")
        P=[(-.035,.232),(.04,.26),(.10,.245),(.15,.29)]; w=[.004,.006,.004,.001]
        vs=[(s*x,s*.0475,z+k*q) for (x,z),q in zip(P,w) for k in (-1,1)]
        b.add(vs,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(3)],"glow_orange")
    return b

def egg(p):  # 단위 구 위의 점을 달걀 모양으로
    k=1-.16*max(p.z,0)**1.5; return V((p.x*.150*k,p.y*.150*k,.19+p.z*.19))

def stone_shell():
    b=B(); random.seed(11)
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.verts.ensure_lookup_table()
    for v in bm.verts:
        c=[f.calc_center_median().normalized() for f in v.link_faces]
        n=v.co.normalized(); x=n.orthogonal().normalized(); y=n.cross(x)
        c.sort(key=lambda p:atan2(p.dot(y),p.dot(x))); k=len(c)
        g=random.uniform(.80,.90); o=random.uniform(.97,1.035)
        out=[egg((n+(p-n)*g).normalized()) for p in c]; ce=V((0,0,.19))
        out=[ce+(p-ce)*o for p in out]; inn=[ce+(p-ce)*.87 for p in out]
        tone=random.choice(["stone","stone","stone_dark","stone_light"])
        b.add(out+inn,[list(range(k))]+[[i,(i+1)%k,k+(i+1)%k,k+i] for i in range(k)],[tone]+["glow_blue"]*k)
    bm.free()
    def on(x,z):  # 정면 표면 위 위치
        h=(z-.19)/.19; k=1-.16*max(h,0)**1.5; r=.150*k*sqrt(max(0,1-h*h)); return -sqrt(max(0,r*r-x*x))*1.03
    for i in range(12):
        a=radians(30*i); R=.075; x,z=R*sin(a),.20+R*cos(a); w=.009 if i%3==0 else .006
        b.lathe([(w*1.15,-.004),(0,.014)],4,"glow_white",T(x=x,y=on(x,z),z=z,rx=90))
    for a,L in ((0,.055),(120,.040)):
        x,z=sin(radians(a))*L/2,.20+cos(radians(a))*L/2
        b.box((.011,.018,L),"glow_white",T(x=x,y=on(x,z)-.003,z=z,ry=a))
    return b

def sand_fox():
    b=B()
    b.ball((.046,.068,.044),"fur",T(y=.030,z=.078,rx=-6))
    b.ball((.034,.030,.040),"cream",T(y=-.018,z=.080,rx=-12),1)
    for x in (-.024,.024):
        for y in (-.012,.066):
            b.lathe([(0,0),(.015,0),(.0165,.008),(.013,.018),(.013,.020),(.0155,.064),(0,.070)],7,["black","fur_dark","fur_dark","fur_dark","fur","fur"],T(x=x*.92,y=y*.86))
    b.tube([(0,.088,.080),(0,.118,.084),(0,.146,.106),(0,.156,.140),(0,.142,.172),(0,.114,.184),(0,.094,.170),(0,.092,.154)],[.012,.024,.032,.034,.029,.021,.012,.003],8,"fur",tipmat="cream",tip=3)
    h=T(y=-.040,z=.142)
    b.ball((.064,.052,.050),"fur",h)
    for s in (-1,1):
        b.ball((.030,.026,.022),"cream",h@T(x=s*.030,y=-.026,z=-.018),1)
    b.ball((.021,.026,.016),"cream",h@T(y=-.050,z=-.015),1)
    b.ball((.0075,.006,.006),"black",h@T(y=-.076,z=-.007),1)
    for s in (-1,1):
        e=h@T(x=s*.030,y=-.0475,z=.006,rz=s*24)
        b.ball((.0110,.006,.0140),"black",e,1)
        b.ball((.0038,.003,.0042),"white",e@T(x=-.003,y=-.0055,z=.005),1)
        E=h@T(x=s*.036,y=.004,z=.030,ry=s*20)
        b.add([(-.030,-.004,0),(.030,-.004,0),(.026,.018,0),(-.026,.018,0),(s*.004,.004,.082),(-.020,-.0075,.030),(.022,-.0075,.030)],
              [[0,1,6,5],[5,6,4],[1,2,4,6],[2,3,4],[3,0,5,4],[0,3,2,1]],"fur",E)
        b.add([(-.019,-.0085,.010),(.020,-.0085,.010),(s*.004,-.0015,.066),(-.013,-.0115,.030),(.015,-.0115,.030)],[[0,1,4,3],[3,4,2]],"pink",E)
    b.gear(.0125,8,.005,"glow_gold",h@T(y=-.046,z=.030,rx=62),"brass")
    return b

def owl_body():
    b=B()
    b.lathe([(0,.016),(.034,.018),(.054,.036),(.062,.062),(.060,.090),(.057,.112),(.052,.134),(.036,.152),(0,.160)],14,["teal_dark","teal_dark","teal","teal","teal","teal","teal","teal_dark"])
    b.ball((.044,.024,.036),"dial",T(y=-.044,z=.056),1)
    for r,(z,n) in enumerate(((.072,3),(.056,4),(.040,3))):   # 배 깃털판
        for i in range(n):
            x=(i-(n-1)/2)*.021; y=-.0665+abs(x)*.28+(.004 if r==2 else 0)
            b.plate([(-.0095,.008),(.0095,.008),(.0085,-.004),(0,-.012),(-.0085,-.004)],.004,"copper" if r%2 else "brass",T(x=x,y=y,z=z,rx=82,rz=x*900))
    for s in (-1,1):
        e=T(x=s*.029,y=-.052,z=.113,rz=s*14)
        b.lathe([(0,-.010),(.0305,-.010),(.0305,.004),(.026,.007),(.0245,.003),(0,.003)],16,["brass_dark","brass_dark","brass","brass","dial"],e@T(rx=90))
        for k in range(4):
            a=k*pi/2; b.box((.003 if k%2==0 else .006,.002,.006 if k%2==0 else .003),"brass_dark",e@T(x=.0205*sin(a),y=-.0035,z=.0205*cos(a)))
        b.box((.052,.020,.012),"teal_dark",e@T(x=s*.002,y=-.001,z=.0255,ry=-s*10),.003)        # 으스대는 눈썹
        b.lathe([(.015,0),(.011,.016),(0,.040)],5,["teal","copper"],T(x=s*.036,y=-.006,z=.138,ry=s*26))
        for k in (-1,0,1): b.box((.0085,.026,.009),"brass",T(x=s*.024,y=-.014,z=.0045,rz=k*24)@T(x=0,y=-.016),.002)
        b.lathe([(.009,.004),(.012,.022),(.010,.040),(0,.044)],6,"brass_dark",T(x=s*.024,y=-.012))
        b.lathe([(0,0),(.013,0),(.013,.006),(0,.006)],8,"brass",T(x=s*.059,z=.092,ry=s*90))   # 날개 자리
    b.lathe([(.0115,0),(.008,.012),(0,.024)],4,["brass","brass_dark"],T(y=-.062,z=.101,rx=112))
    for k in (-1,0,1): b.plate([(-.010,0),(.010,0),(.012,-.030),(0,-.042),(-.012,-.030)],.005,"copper" if k==0 else "teal_dark",T(x=k*.015,y=.050+(.005 if k==0 else 0),z=.048,rx=125,rz=k*14))
    b.lathe([(.007,0),(.007,.030)],6,"brass_dark",T(y=.050,z=.078,rx=-90))
    for s in (-1,1): b.torus(.013,.0045,10,5,"brass",T(x=s*.015,y=.082,z=.078,rx=90))
    return b

def owl_wing():
    b=B()  # 왼쪽 날개. 어깨 관절이 원점, 바깥쪽이 +X
    F=lambda L,w:[(0,-w*.5),(L*.25,-w),(L*.78,-w*.9),(L,0),(L*.78,w*.9),(L*.25,w),(0,w*.5)]
    for i,(a,L) in enumerate(((-64,.066),(-47,.084),(-30,.098),(-13,.108),(4,.106))):
        b.plate(F(L,.0125),.004,"teal" if i%2 else "copper",T(x=.004,y=.004-i*.0022,rx=90)@T(rz=a))
    for i,(a,L) in enumerate(((-50,.046),(-27,.056),(-4,.060))):
        b.plate(F(L,.0125),.004,"teal_dark" if i%2 else "brass",T(x=.002,y=-.0085-i*.0015,rx=90)@T(rz=a))
    b.lathe([(0,-.010),(.013,-.010),(.013,.012),(.008,.016),(0,.016)],10,["brass_dark","brass","brass","glow_gold"],T(rx=90))
    return b

def portal_frame():
    b=B(); random.seed(7); ri,ro,cz=.375,.545,1.42; d=.16; tones=["stone","stone_light","stone_dark","stone"]
    for s in (-1,1):   # 빛나는 틈
        b.box((.10,.085,1.38),"glow_white",T(x=s*.46,y=-.070,z=.71))
        zs=[0,.22,.56,.84,1.16,1.42]
        for i,(z0,z1) in enumerate(zip(zs,zs[1:])):
            w=.18 if i else .19; hh=z1-z0-.022
            b.box((w,d+(.02 if i==0 else random.uniform(-.02,.01)),hh),tones[(i+(s>0))%4],T(x=s*(.455 if i else .455)+random.uniform(-.004,.004),y=-.085,z=(z0+z1)/2,ry=random.uniform(-1.2,1.2) if i else 0),.014)
    n=9; arc=lambda r,a,y:(r*cos(a),y,cz+r*sin(a))
    vs=[];N=14
    for i in range(N+1):
        a=pi*i/N; vs+=[arc(.41,a,-.112),arc(.51,a,-.112),arc(.51,a,-.027),arc(.41,a,-.027)]
    b.add(vs,[[4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j] for i in range(N) for j in range(4)],"glow_white")
    for i in range(n):
        if i==n//2: continue   # 꼭대기는 시계판 자리
        a0,a1=pi*i/n+.022,pi*(i+1)/n-.022; k=random.uniform(-.008,.004); y0,y1=-.005,-.165+random.uniform(-.008,.012); e=.014
        am=(a0+a1)/2; A=[(ri+k,a0),(ro+k,a0),((ro+k),am),(ro+k,a1),(ri+k,a1),(ri+k,am)]
        A2=[(ri+k+e,a0+e*2),(ro+k-e,a0+e*2),(ro+k-e,am),(ro+k-e,a1-e*2),(ri+k+e,a1-e*2),(ri+k+e,am)]
        V0=[arc(r,a,y0) for r,a in A]+[arc(r,a,y1+e) for r,a in A]+[arc(r,a,y1) for r,a in A2]
        b.add(V0,[[0,1,2,3,4,5][::-1]]+[[q,(q+1)%6,6+(q+1)%6,6+q] for q in range(6)]+[[6+q,6+(q+1)%6,12+(q+1)%6,12+q] for q in range(6)]+[[12,13,14,17],[17,14,15,16]],tones[i%4])
    c=T(y=-.10,z=1.80)
    b.lathe([(0,-.095),(.165,-.095),(.185,-.07),(.185,.07),(.165,.095),(.145,.095),(.140,.078),(0,.078)],20,["brass_dark","brass_dark","brass","brass","brass","brass_dark","dial"],c@T(rx=90))
    for i in range(12):
        a=radians(30*i); L=.030 if i%3==0 else .016; R=.118
        b.box((.010,.010,L),"brass_dark",c@T(x=R*sin(a),y=-.080,z=R*cos(a),ry=30*i))
    for x,z,R,t,n1,n2 in ((-.43,1.43,.085,12,"brass","brass_dark"),(.44,1.16,.070,10,"brass","brass_dark"),(-.47,.56,.065,10,"brass_dark","brass"),(.45,.24,.080,12,"brass","brass_dark"),(.33,1.80,.060,9,"brass_dark","brass"),(-.30,1.83,.050,9,"brass","brass_dark")):
        b.gear(R,t,.04,n1,T(x=x,y=-.178,z=z,rx=90,rz=x*50),n2)
    return b

ITEMS=[("A01_cannon_base",cannon_base,1500),("A02_cannon_barrel",cannon_barrel,1500),("A03_vertex_handle",handle_star,300),("A04_cannonball",cannonball,200),("A05_wall_block",wall_block,300),
 ("A06_stone_shell",stone_shell,800),("A07_sand_fox",sand_fox,2000),("A08_owl_body",owl_body,1800),("A09_owl_wing_left",owl_wing,300),("A10_portal_frame",portal_frame,2100)]
POS=[(0,0,0),(.55,0,.12),(.95,0,.12),(1.25,0,.05),(1.75,0,0),(2.3,0,0),(2.8,0,0),(3.2,0,0),(3.5,0,.1),(4.4,0,0)]

def build_all(scene_name="다섯문_A"):
    sc=bpy.data.scenes.get(scene_name) or bpy.data.scenes.new(scene_name)
    col=bpy.data.collections.get("A_첫완성판")
    if not col: col=bpy.data.collections.new("A_첫완성판"); sc.collection.children.link(col)
    for o in list(col.objects): bpy.data.objects.remove(o,do_unlink=True)
    out={}
    for (n,f,lim),p in zip(ITEMS,POS):
        o=f().make(n,col,p); out[n]=(len(o.data.polygons),lim,[round(x*100,1) for x in o.dimensions])
    return sc,col,out
