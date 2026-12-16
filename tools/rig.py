"""부품 나누기(리깅)와 동작. 각 도형 조각의 중심 위치로 부품을 정하고, 동작은 GLB에 직접 써 넣는다."""
import sys, json, struct, bpy, random
from math import pi, sin, cos, radians, floor, sqrt
from mathutils import Matrix as M, Vector as V, Euler
import kit, build_a as A, build_bc as BC, build_dh as DH
from kit import T, cyl, hand

# ── 조각 기록 ─────────────────────────────
class RB(A.B):
    def __init__(s): super().__init__(); s.chunk=[]; s.n=0; s.tag=""; s.ctag={}; s.pre=M()
    def add(s,vs,fs,name,T=None):
        k=len(s.f); super().add(vs,fs,name,s.pre@(T or M())); s.chunk+= [s.n]*(len(s.f)-k); s.ctag[s.n]=s.tag; s.n+=1
    def sub(s,fn,tag,t):  # 다른 모델을 부품으로 끼워 넣기
        o=s.pre,s.tag; s.pre,s.tag=o[0]@t,tag; st=random.getstate(); random.seed(tag)
        if fn.__code__.co_argcount==0:
            g=fn(); s.add(g.v,g.f,[g.names[i] for i in g.m])
        else: fn(s)
        random.setstate(st); s.pre,s.tag=o

def from_a(fn):  # build_a 방식(인자 없는 함수)을 조각 기록 방식으로 실행
    def run(b):
        keep=A.B; A.B=lambda:b
        try: fn()
        finally: A.B=keep
    return run

RMAX={("B10_spring_lizard","leg"):.0085,("B10_spring_lizard","tail"):.013,("B10_spring_lizard","head"):.012,("B03_formula_golem","arm"):.048,("B03_formula_golem","leg"):.058}
JOINT={}   # (모델, 부품): (관절 위치, 관절 공 반지름)
def owner(b,parts):
    cen={}
    for f,c in zip(b.f,b.chunk): cen.setdefault(c,set()).update(f)
    cen={c:sum((b.v[i] for i in ids),V())/len(ids) for c,ids in cen.items()}
    return {c:next(q[0] for q in parts if q[3] is None or q[3](p,b.ctag[c])) for c,p in cen.items()}

LIMB=("leg","arm","fore","tail","wing","head"); NOJOINT={"G05_flying_book","G06_liar_book","R02_boss_clock","R03_silent_tree","R05_cannon"}
def _hulls(b,own,pn):
    import numpy as np
    from scipy.spatial import ConvexHull
    cs={}; H=[]
    for f,c in zip(b.f,b.chunk):
        if own[c]==pn: cs.setdefault(c,set()).update(f)
    for ids in cs.values():
        p=np.array([tuple(b.v[i]) for i in ids])
        try: H.append((ConvexHull(p).equations,V(p.mean(0))))
        except Exception: pass
    return H
def _depth(H,p): return max((float(-(e[:,:3]@list(p)+e[:,3]).max()) for e,_ in H),default=-9)
def _mat(ch,p,t,piv):
    g=lambda k,z=0:ch[f"{p}.{k}"](t) if f"{p}.{k}" in ch else z; s=g('s',1)
    return M.Translation(V(piv)+V((g('x'),g('y'),g('z'))))@Euler([radians(g(k)) for k in('rx','ry','rz')]).to_matrix().to_4x4()@M.Diagonal((s*g('sx',1),s*g('sy',1),s*g('sz',1),1))@M.Translation(-V(piv))
def worst(H,at,pn,host,par,piv,hpiv,C):
    w=(_depth(H,at),"")
    for cn,d,l,ch in C:
        for i in range(0,int(d*30)+1):
            q=_mat(ch,pn,i/30,piv)@V(at)
            if par is None: q=_mat(ch,host,i/30,hpiv).inverted()@q
            k=_depth(H,q); w=min(w,(k,f"{cn}@{i/30:.2f}"))
    return w
FLOAT_OK={"A06_stone_shell","B11_floating_rocks","F07_ruin_tower","C19_shard_lamp","G05_flying_book","F05_mixed_king","A05_wall_block","R02_boss_clock","R05_cannon"}
def clusters(b,own):
    """부품별로 서로 닿는 조각끼리 묶는다."""
    import numpy as np
    from scipy.spatial import ConvexHull
    from scipy.optimize import linprog
    cs={}; G={}
    for f,c in zip(b.f,b.chunk): cs.setdefault(c,set()).update(f)
    for c,ids in cs.items():
        p=np.array([tuple(b.v[i]) for i in ids])
        try: e=ConvexHull(p).equations
        except Exception: e=ConvexHull(np.vstack([p+np.array(d)*1e-4 for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))])).equations
        G[c]=(p.min(0),p.max(0),e,ids)
    size=float(max(np.max([g[1] for g in G.values()],0)-np.min([g[0] for g in G.values()],0))); eps=max(.0004,size*.002)
    def touch(a,c):
        a,c=G[a],G[c]
        if (a[0]-eps>c[1]).any() or (c[0]-eps>a[1]).any(): return False
        E=np.vstack([a[2],c[2]]); return linprog([0,0,0],A_ub=E[:,:3],b_ub=-E[:,3]+eps/2,bounds=[(None,None)]*3,method="highs").status==0
    out={}
    for part in sorted(set(own.values())):
        left={c for c in G if own[c]==part}; comp=[]
        while left:
            st=[left.pop()]; cc=set(st)
            while st:
                a=st.pop(); h={c for c in left if touch(a,c)}; left-=h; cc|=h; st+=h
            comp.append(cc)
        comp.sort(key=lambda cc:(max(float(np.prod(G[c][1]-G[c][0]+1e-4)) for c in cc)),reverse=True); out[part]=comp
    return out,G,size
def settle(b,own):
    """떠 있는 조각을 가장 가까운 조각 쪽으로 옮겨 살짝 파묻는다."""
    import numpy as np
    from scipy.optimize import minimize
    for _ in range(4):
        out,G,size=clusters(b,own); moved=0
        for part,comp in out.items():
            for cc in comp[1:]:
                others=[c for o in comp if o is not cc for c in o]; best=None
                pairs=[(float(np.linalg.norm(np.maximum(0,np.maximum(G[a][0]-G[c][1],G[c][0]-G[a][1])))),a,c) for a in cc for c in others]
                for g0,a,c in sorted(pairs)[:10]:
                    if best and g0>best[0]: break
                    Ea,Ec=G[a][2],G[c][2]; x0=np.r_[(G[a][0]+G[a][1])/2,(G[c][0]+G[c][1])/2]
                    s=minimize(lambda x:((x[:3]-x[3:])**2).sum()*1e4,x0,jac=lambda x:2e4*np.r_[x[:3]-x[3:],x[3:]-x[:3]],method="SLSQP",constraints=[{"type":"ineq","fun":lambda x:-(Ea[:,:3]@x[:3]+Ea[:,3]),"jac":lambda x:np.hstack([-Ea[:,:3],np.zeros((len(Ea),3))])},{"type":"ineq","fun":lambda x:-(Ec[:,:3]@x[3:]+Ec[:,3]),"jac":lambda x:np.hstack([np.zeros((len(Ec),3)),-Ec[:,:3]])}],options={"maxiter":80})
                    d=s.x[3:]-s.x[:3]; n=float(np.linalg.norm(d))
                    if best is None or n<best[0]: best=(n,d,a,c)
                if best is None or best[0]>.16*size: continue
                n,d,a,c=best; u=d/n if n>1e-6 else ((G[c][0]+G[c][1])/2-(G[a][0]+G[a][1])/2); u=u/(np.linalg.norm(u)+1e-9)
                th=float(min(*(G[a][1]-G[a][0]),*(G[c][1]-G[c][0]))); mv=V(u*(n+max(size*.004,min(th*.25,size*.012))))
                for i in {i for k in cc for i in G[k][3]}: b.v[i]=b.v[i]+mv
                moved+=1
        if not moved: return
def prep(name,fn,parts,clips=None):
    """도형을 만들고, 팔다리마다 몸속에서 시작하는 둥근 관절을 달아 어떤 동작에서도 떨어지지 않게 한다."""
    random.seed(name); b=RB(); fn(b); own=owner(b,parts)
    if name not in FLOAT_OK: settle(b,own)
    parts=[list(p) for p in parts]; P={p[0]:p for p in parts}; C=clips([tuple(p) for p in parts])[0] if clips else []
    if name in NOJOINT: return b,own,parts
    for q in parts:
        pn,par,pv,_=q
        if not pn.startswith(LIMB) or pn=="legs": continue
        host=par or ("body" if "body" in P else None); H=_hulls(b,own,host) if host else []
        ids=sorted({i for f,c in zip(b.f,b.chunk) if own[c]==pn for i in f})
        if not H or not ids: continue
        pts=[b.v[i] for i in ids]; cen=sum(pts,V())/len(pts); ax=(cen-V(pv)).normalized(); L=max((p-V(pv)).dot(ax) for p in pts)
        near=sorted(((p-V(pv))-ax*(p-V(pv)).dot(ax)).length for p in pts if (p-V(pv)).dot(ax)<L*.30); r=near[int(len(near)*.8)] if near else L*.2
        head=pn.startswith("head"); r=min(r,L*.42) if not head else min(r,L*.40)
        if pn.startswith("wing"): r=min(r,L*.10)
        for k,v in RMAX.items():
            if name==k[0] and pn.startswith(k[1]): r=min(r,v)
        w=worst(H,pv,pn,host,par,pv,P[host][2],C)
        if w[0]>=(.12 if head else .45)*r: JOINT[name,pn]=(tuple(pv),r); continue
        want=.40*r; best=None
        for _ in range(12):     # 몸통 안쪽으로 조금씩 옮기며 모든 동작에서 충분히 깊은 자리를 찾는다
            best=None
            for e,c in H:
                for k in range(0,21):
                    a=V(pv).lerp(c,k/20)
                    if _depth([(e,c)],a)>=want: best=min(best or (9,None),((a-V(pv)).length,tuple(a))); break
            if best is None: break
            w=worst(H,best[1],pn,host,par,best[1],P[host][2],C)
            if w[0]>=.15*r: break
            want+=.22*r
        if best is None:        # 몸이 얇으면 가장 깊은 자리
            a=min((c for _,c in H),key=lambda c:(c-V(pv)).length); best=((a-V(pv)).length,tuple(a)); w=worst(H,best[1],pn,host,par,best[1],P[host][2],C)
        a=V(best[1]); near_f=min((i for i,c in enumerate(b.chunk) if own[c]==pn),key=lambda i:(sum((b.v[j] for j in b.f[i]),V())/len(b.f[i])-V(pv)).length); m=b.names[b.m[near_f]]
        if m.startswith("glow"): m=b.names[b.m[next(i for i,c in enumerate(b.chunk) if own[c]==pn)]]
        n0=b.n; up=ax.orthogonal().normalized(); e=V(pv)+ax*L*.12
        if (a-V(pv)).length>r*.15: b.tube([a,V(pv),e],[r*.88,r*1.04,r*.98],7,m,up=up)
        b.ball(r*.96,m,M.Translation(a),1)
        if (a-V(pv)).length>r*.5: b.ball(r*1.08,m,M.Translation(V(pv)),1)
        for k in range(n0,b.n): own[k]=pn
        q[2]=tuple(a); JOINT[name,pn]=(tuple(a),r,w,tuple(pv))
    return b,own,parts

def assemble(name, fn, parts, clips=None):
    """parts: [(이름, 부모, 회전축, 조건)] 첫 번째로 맞는 부품에 넣는다. 조건 None은 나머지 전부."""
    b,own,parts=prep(name,fn,parts,clips)
    root=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(root); ob={}; piv={p[0]:V(p[2]) for p in parts}; tri=0
    for pn,par,pv,_ in parts:
        fi=[i for i,c in enumerate(b.chunk) if own[c]==pn]
        if fi:
            ids=sorted({v for i in fi for v in b.f[i]}); mp={v:k for k,v in enumerate(ids)}; g=A.B(); g.v=[b.v[i]-V(pv) for i in ids]; g.f=[[mp[v] for v in b.f[i]] for i in fi]
            for i in fi:
                n=b.names[b.m[i]]
                if n not in g.names: g.names.append(n)
                g.m.append(g.names.index(n))
            o=g.make(pn,bpy.context.scene.collection,(0,0,0)); tri+=len(o.data.polygons)
        else: o=bpy.data.objects.new(pn,None); bpy.context.scene.collection.objects.link(o)
        ob[pn]=o
    rest={}
    for pn,par,pv,_ in parts:
        o=ob[pn]; o.parent=ob[par] if par else root; rest[pn]=V(pv)-(piv[par] if par else V()); o.location=rest[pn]
    return root,ob,rest,tri,parts

# ── 곡선 ─────────────────────────────────
def K(*p):
    """키프레임을 부드럽게 잇는다 (PCHIP: 키 값을 넘어 출렁이지 않음)."""
    t=[a for a,_ in p]; v=[b for _,b in p]; n=len(p); h=[t[i+1]-t[i] for i in range(n-1)]; d=[(v[i+1]-v[i])/h[i] for i in range(n-1)]; m=[0]*n
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    def f(x):
        if x<=t[0]: return v[0]
        if x>=t[-1]: return v[-1]
        i=next(k for k in range(n-1) if x<=t[k+1]); s=(x-t[i])/h[i]; return (1+2*s)*(1-s)**2*v[i]+s*(1-s)**2*h[i]*m[i]+s*s*(3-2*s)*v[i+1]+s*s*(s-1)*h[i]*m[i+1]
    return f
def O(a,per,ph=0,off=0): return lambda t:off+a*sin(2*pi*(t/per-ph))
def add(*f): return lambda t:sum(g(t) for g in f)
def env(f,g): return lambda t:f(t)*g(t)
def lag(f,d,dur=None): return (lambda t:f((t-d)%dur)) if dur else (lambda t:f(max(0,t-d)))

# ── GLB에 동작 쓰기 ───────────────────────
FPS=30
def inject(path, rest, clips, extras):
    d=open(path,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); bn=bytearray(d[28+n:28+n+struct.unpack('<I',d[20+n:24+n])[0]])
    node={q['name']:i for i,q in enumerate(j['nodes'])}; j['animations']=[]
    def acc(vals,k,mm=False):
        while len(bn)%4: bn.append(0)
        o=len(bn); flat=[x for v in vals for x in (v if k>1 else (v,))]; bn.extend(struct.pack('<%df'%len(flat),*flat)); j['bufferViews'].append({"buffer":0,"byteOffset":o,"byteLength":4*len(flat)})
        a={"bufferView":len(j['bufferViews'])-1,"componentType":5126,"count":len(vals),"type":{1:"SCALAR",3:"VEC3",4:"VEC4"}[k]}
        if mm: a["min"]=[min(vals)]; a["max"]=[max(vals)]
        j['accessors'].append(a); return len(j['accessors'])-1
    for cn,dur,loop,ch in clips:
        N=max(2,round(dur*FPS)); ts=[dur*i/N for i in range(N+1)]; ti=acc(ts,1,True); an={"name":cn,"channels":[],"samplers":[],"extras":{"loop":loop}}
        parts={}
        for key,f in ch.items(): p,c=key.split('.'); parts.setdefault(p,{})[c]=f
        for p,c in parts.items():
            g=lambda k,t,z=0:c[k](t) if k in c else z
            def put(vals,k,path_):
                if all(max(abs(a-b) for a,b in zip(v,vals[0]))<1e-6 for v in vals): vals=[vals[0]]*len(vals)
                an["samplers"].append({"input":ti,"output":acc(vals,k),"interpolation":"LINEAR"}); an["channels"].append({"sampler":len(an["samplers"])-1,"target":{"node":node[p],"path":path_}})
            if any(k in c for k in 'xyz'): put([(rest[p].x+g('x',t),rest[p].z+g('z',t),-(rest[p].y+g('y',t))) for t in ts],3,"translation")
            if any(k in c for k in('rx','ry','rz')):
                q0=None; qs=[]
                for t in ts:
                    q=Euler([radians(g(k,t)) for k in('rx','ry','rz')]).to_quaternion()
                    if q0 and q0.dot(q)<0: q.negate()
                    q0=q; qs.append((q.x,q.z,-q.y,q.w))
                put(qs,4,"rotation")
            if any(k in c for k in('s','sx','sy','sz')): put([(g('s',t,1)*g('sx',t,1),g('s',t,1)*g('sz',t,1),g('s',t,1)*g('sy',t,1)) for t in ts],3,"scale")
        j['animations'].append(an)
    j['nodes'][j['scenes'][0]['nodes'][0]].setdefault('extras',{}).update(extras)
    while len(bn)%4: bn.append(0)
    j['buffers'][0]['byteLength']=len(bn); js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode(); js+=b' '*(-len(js)%4)
    open(path,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(bn))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bn),b'BIN\0')+bytes(bn))

# ── 생물 공통 동작 ────────────────────────
LEGS=("leg_FL","leg_FR","leg_BL","leg_BR")
def critter(parts, H, L=.06, cyc=.62, amp=24, gait="trot", breathe=.03, look=14, tail=12, jump=.9, extra=None):
    """H 키(m), L 다리 길이(m), cyc 한 걸음 주기(s). 다리는 몸이 아니라 바닥 기준이라 숨 쉬어도 발이 고정된다."""
    P={p[0] for p in parts}; has=lambda n:n in P; D=3.2; C=[]
    def base(ch): return {k:v for k,v in ch.items() if has(k.split('.')[0])}
    look_c=K((0,0),(.5,0),(.85,look),(1.5,look*.9),(1.95,-look*.7),(2.6,-look*.75),(3.0,0),(3.2,0))
    C.append(("idle",D,True,base({"body.sz":O(breathe,1.6,0,1),"body.sx":O(-breathe*.5,1.6,0,1),"body.rz":env(look_c,lambda t:.12),"head.z":O(H*.012,1.6,.05),"head.rz":look_c,"head.ry":env(look_c,lambda t:.35),"head.rx":O(1.6,1.6,.1),
        "tail.rz":O(tail,1.6,.12),"tail.rx":O(3,1.6,.2),"ear_L.ry":K((0,0),(1.9,0),(1.97,-16),(2.05,4),(2.12,-9),(2.24,0),(3.2,0)),"ear_R.ry":K((0,0),(.8,0),(.87,14),(.97,0),(3.2,0))})))
    duty=.58 if gait!="slow" else .70; off={"trot":(0,.5,.5,0),"slow":(0,.5,.75,.25),"hop":(0,0,.12,.12)}[gait]
    if has("leg_FL"):
        ch={}
        def leg(o):
            def rx(t):
                p=(t/cyc-o)%1
                if p<duty: return -amp+2*amp*p/duty
                s=(p-duty)/(1-duty); return amp-2*amp*(s*s*(3-2*s))
            def z(t): p=(t/cyc-o)%1; return 0 if p<duty else L*.22*sin(pi*(p-duty)/(1-duty))**1.3
            return rx,z
        for n,o in zip(LEGS,off): ch[n+".rx"],ch[n+".z"]=leg(o)
        b=L*.11; ch.update({"body.z":lambda t:b*sin(4*pi*(t/cyc-.16)),"body.ry":O(2.6,cyc,.05),"body.rz":O(3,cyc,.0),"body.rx":lambda t:1.2*sin(4*pi*(t/cyc)),"head.rx":lambda t:2.2*sin(4*pi*(t/cyc-.22)),"head.rz":O(-2.4,cyc,.04),"tail.rz":O(tail*1.1,cyc,.14),"tail.rx":lambda t:5*sin(4*pi*(t/cyc-.28)),"ear_L.rx":lambda t:4*sin(4*pi*(t/cyc-.3)),"ear_R.rx":lambda t:4*sin(4*pi*(t/cyc-.3))})
        C.append(("walk",cyc,True,base(ch)))
    h=H*jump*.45; g=2*sqrt(2*h/9.8); g=max(g,.26); t0=1.12; t1=t0+g   # 체공 시간은 높이에서 계산
    air=lambda t:0 if t<t0 or t>t1 else h*(1-((t-(t0+t1)/2)/(g/2))**2)
    sq=K((0,.84),(.70,.84),(.86,.90),(t0-.06,.74),(t0+.03,1.14),(t0+g*.5,1.03),(t1,1.04),(t1+.09,.80),(t1+.24,1.05),(t1+.42,.985),(t1+.62,1))
    shiver=lambda t:(5*sin(2*pi*11*t) if .18<t<.72 else 0)*min(1,max(0,(t-.18)/.12))*min(1,max(0,(.72-t)/.12))
    E=t1+.75
    C.append(("wake",E,False,base({"body.z":air,"body.sz":sq,"body.sx":lambda t:1+(1-sq(t))*.45,"body.sy":lambda t:1+(1-sq(t))*.45,"body.rz":shiver,"head.rx":K((0,24),(.74,24),(.95,-10),(t0-.04,16),(t0+.12,-16),(t1+.02,-4),(t1+.13,15),(t1+.34,-5),(E,0)),"head.rz":lag(shiver,.04),
        "tail.rx":K((0,30),(.75,28),(t0,16),(t0+.15,-24),(t1+.16,22),(t1+.40,-8),(E,0)),"ear_L.rx":K((0,-26),(.80,-24),(t0+.02,-30),(t1,22),(t1+.16,-14),(t1+.4,5),(E,0)),"ear_R.rx":K((0,-26),(.84,-24),(t0+.04,-30),(t1,22),(t1+.18,-14),(t1+.42,5),(E,0)),
        **{n+".z":air for n in LEGS},**{n+".rx":K((0,0),(t0,0),(t0+g*.4,(26 if "F" in n[4:] and n[4]=="F" else -26)),(t1,0)) for n in LEGS}})))
    hp=H*.16; g2=.30
    def hop(t):
        for s in (.16,.62):
            if s<t<s+g2: return hp*(1-((t-s-g2/2)/(g2/2))**2)
        return 0
    sq2=K((0,1),(.12,.86),(.20,1.08),(.46,1.02),(.55,.86),(.66,1.08),(.92,1.02),(1.02,.87),(1.18,1.03),(1.4,1))
    C.append(("happy",1.4,False,base({"body.z":hop,"body.sz":sq2,"body.sx":lambda t:1+(1-sq2(t))*.4,"head.ry":K((0,0),(.28,12),(.50,9),(.76,-12),(1.0,-9),(1.4,0)),"head.rx":K((0,0),(.12,8),(.3,-10),(.55,6),(.76,-10),(1.05,6),(1.4,0)),"tail.rz":env(O(26,.28),K((0,0),(.15,1),(1.1,1),(1.4,0))),
        "ear_L.ry":K((0,0),(.2,10),(.4,-10),(.66,10),(.86,-8),(1.4,0)),"ear_R.ry":K((0,0),(.2,-10),(.4,10),(.66,-10),(.86,8),(1.4,0)),**{n+".z":hop for n in LEGS}})))
    sp=2*L*sin(radians(amp))/(duty*cyc) if has("leg_FL") else 0
    if extra: C=extra(C,base)
    return C,{"walkSpeed":round(sp,3)}

def rename(C,a,b): return [(b if c[0]==a else c[0],*c[1:]) for c in C]
def upd(C,name,ch): return [(n,d,l,{**c,**ch}) if n==name else (n,d,l,c) for n,d,l,c in C]

R={}
def rig(name,fn,parts,clips): R[name]=(fn,parts,clips)
def quad(body,head,hp,legs,h,extra=(),root="body"):
    """네발 생물 부품표. legs: (x, 앞 y, 뒤 y, 조건)"""
    x,yf,yb,q=legs
    return [*extra,*[(n,None,(sx*x,y,h),(lambda p,t,sx=sx,y=y:q(p) and p.x*sx>0 and abs(p.y-y)<=abs(p.y-(yf+yb-y)))) for n,sx,y in (("leg_FL",1,yf),("leg_FR",-1,yf),("leg_BL",1,yb),("leg_BR",-1,yb))],("head","body",hp,head),("body",None,body,None)]

ORDER=lambda ps:sorted(ps,key=lambda q:(q[1] is not None, q[1] not in(None,"body"), q[0]))

rig("A07_sand_fox",from_a(A.sand_fox),quad((0,.03,.066),lambda p,t:p.y<-.02 and p.z>.105,(0,-.018,.112),(.022,-.010,.057,lambda p:p.z<.06 and abs(p.x)>.015),.062,
    [("tail","body",(0,.086,.082),lambda p,t:p.y>.08),("ear_L","head",(.036,-.036,.172),lambda p,t:p.z>.176 and p.x>.02),("ear_R","head",(-.036,-.036,.172),lambda p,t:p.z>.176 and p.x<-.02)]),lambda P:critter(P,.25,.062))
rig("B09_cactus_hedgehog",BC.cactus_hog,[("leg_FL",None,(.035,-.034,.018),lambda p,t:p.z<.02 and p.x>0),("leg_FR",None,(-.035,-.034,.018),lambda p,t:p.z<.02),("head","body",(0,-.05,.066),lambda p,t:p.y<-.050 and p.z<.10 and abs(p.x)<.03),("body",None,(0,.01,.01),None)],
    lambda P:critter(P,.17,.02,look=5,breathe=.035,jump=.7,extra=lambda C,b:[c for c in C if c[0]!="walk"]+[("roll",.9,True,{"body.rx":lambda t:360*t/.9,"body.z":lambda t:.066-.066*cos(radians(360*t/.9)),"body.y":lambda t:.066*sin(radians(360*t/.9)),"leg_FL.s":lambda t:.01,"leg_FR.s":lambda t:.01})]))
rig("B10_spring_lizard",BC.spring_lizard,quad((0,0,.014),lambda p,t:p.y<-.066 and abs(p.x)<.03,(0,-.058,.016),(.024,-.036,.036,lambda p:abs(p.x)>.03),.014,[("tail","body",(0,.052,.012),lambda p,t:p.y>.055 and abs(p.x)<.04)]),
    lambda P:critter(P,.06,.05,cyc=.50,amp=0,look=16,tail=14,jump=.7,extra=lambda C,b:upd(C,"walk",{"body.rz":O(9,.50),"head.rz":O(-13,.50,.06),"tail.rz":O(22,.50,.18),"body.z":lambda t:0,**{n+".rz":O(a*22,.50,f) for n,a,f in(("leg_FL",1,0),("leg_FR",1,0),("leg_BL",1,.5),("leg_BR",1,.5))}})))
rig("D01_leaf_deer",DH.leaf_deer,quad((0,.025,.09),lambda p,t:p.y<-.018 and p.z>.115,(0,-.018,.120),(.024,-.012,.064,lambda p:p.z<.06 and abs(p.x)>.015),.086,[("tail","body",(0,.086,.120),lambda p,t:p.y>.085 and p.z>.1)]),lambda P:critter(P,.29,.086,cyc=.70,amp=22,tail=16))
rig("D02_echo_frog",DH.echo_frog,[("throat","body",(0,-.018,.050),lambda p,t:p.y<-.035 and abs(p.x)<.01 and p.z<.06),("hat","head",(.004,.004,.120),lambda p,t:p.z>.114 and abs(p.x)<.024),("head","body",(0,-.005,.066),lambda p,t:p.z>.070),("body",None,(0,.01,.004),None)],
    lambda P:critter(P,.14,breathe=.02,look=10,jump=1.1,extra=lambda C,b:upd(C,"idle",{"throat.s":O(.10,.8,0,1.06),"hat.rz":O(3,3.2)})+[("sing",1.6,True,{"throat.s":K((0,1),(.28,1.65),(.46,1.55),(.62,1),(.80,1),(1.08,1.65),(1.26,1.55),(1.42,1),(1.6,1)),"head.rx":K((0,0),(.28,-10),(.62,2),(.80,0),(1.08,-10),(1.42,2),(1.6,0)),"body.sz":K((0,1),(.2,.95),(.5,1.04),(.8,1),(1.0,.95),(1.3,1.04),(1.6,1))})]))
rig("E01_volt_squirrel",DH.volt_squirrel,[("tail","body",(0,.030,.022),lambda p,t:p.y>.030),("arm_L","body",(.029,-.010,.078),lambda p,t:p.z>.05 and p.x>.018 and p.z<.085),("arm_R","body",(-.029,-.010,.078),lambda p,t:p.z>.05 and p.x<-.018 and p.z<.085),("head","body",(0,-.004,.094),lambda p,t:p.z>.095),("feet",None,(0,0,0),lambda p,t:p.z<.015),("body",None,(0,0,.012),None)],
    lambda P:critter(P,.18,look=22,tail=8,jump=1.2,extra=lambda C,b:[(n,d,l,{**c,**({"feet.z":c["body.z"]} if n in("wake","happy") else {})}) for n,d,l,c in C]+[("nibble",1.2,True,{"arm_L.rx":lambda t:-14+6*sin(2*pi*t*5),"arm_R.rx":lambda t:-14+6*sin(2*pi*t*5+.5),"head.rx":lambda t:9+2.5*sin(2*pi*t*5),"tail.rx":O(5,1.2)})]))
rig("E02_cloud_sheep",DH.cloud_sheep,quad((0,.03,.085),lambda p,t:p.y<-.055 and p.z>.12,(0,-.045,.140),(.034,-.004,.066,lambda p:p.z<.065),.086),lambda P:critter(P,.24,.086,cyc=.78,amp=18,breathe=.045,look=10))
rig("F01_clay_pony",DH.clay_pony,quad((0,.025,.095),lambda p,t:p.y<-.016 and p.z>.135,(0,-.030,.128),(.025,-.020,.068,lambda p:p.z<.065 and abs(p.x)>.015),.092,[("tail","body",(0,.090,.128),lambda p,t:p.y>.09)]),lambda P:critter(P,.25,.092,cyc=.66,amp=25,tail=14))
rig("F02_bronze_turtle",DH.bronze_turtle,quad((0,.01,.028),lambda p,t:p.y<-.09,(0,-.085,.042),(.070,-.062,.078,lambda p:abs(p.x)>.06 and p.z<.03),.030,[("tail","body",(0,.112,.030),lambda p,t:p.y>.108)]),
    lambda P:critter(P,.11,.05,cyc=1.5,amp=0,gait="slow",breathe=.012,look=18,jump=0,extra=lambda C,b:upd([c for c in C if c[0] not in("wake","happy")],"walk",{"body.z":lambda t:.002*sin(4*pi*t/1.5),**{n+".rz":O(s*16,1.5,f) for n,s,f in(("leg_FL",1,0),("leg_FR",-1,.5),("leg_BL",1,.75),("leg_BR",-1,.25))}})+[
      ("wake",2.4,False,{"head.y":K((0,.052),(.7,.052),(1.15,.020),(1.35,.026),(1.75,0)),"head.rz":K((0,0),(1.3,0),(1.6,18),(1.95,-14),(2.3,0)),"tail.y":K((0,-.03),(1.2,-.03),(1.5,0)),"body.z":K((0,-.018),(1.2,-.018),(1.7,.003),(1.95,0)),**{n+".s":K((0,.35),(1.0,.35),(1.4,1.06),(1.55,1)) for n in LEGS}}),
      ("happy",1.6,False,{"head.rx":K((0,0),(.25,14),(.5,-12),(.75,12),(1.0,-8),(1.6,0)),"body.ry":env(O(5,.5),K((0,0),(.2,1),(1.1,1),(1.5,0)))})]))
def fly(C,b):
    fl=lambda per,a,o:(lambda t:o+a*sin(2*pi*t/per)); W=lambda per,a,o:{"wing_L.rz":fl(per,-a,-o),"wing_R.rz":fl(per,a,o)}
    return [("idle",1.6,True,{**W(.2,34,-6),"body.z":lambda t:.012*sin(2*pi*t/1.6)-.004*sin(2*pi*t/.2-1),"body.rx":O(4,1.6,.2),"head.rz":O(8,1.6,.1)}),("walk",.8,True,{**W(.16,42,-4),"body.rx":lambda t:16+2*sin(2*pi*t/.8),"body.z":lambda t:.008*sin(4*pi*t/.8),"body.ry":O(5,.8)}),
      ("wake",1.7,False,{"wing_L.rz":lambda t:(62 if t<.5 else 62-62*min(1,(t-.5)/.3)) if t<.8 else 40*sin(2*pi*(t-.8)/.18)*-1,"wing_R.rz":lambda t:-((62 if t<.5 else 62-62*min(1,(t-.5)/.3)) if t<.8 else 40*sin(2*pi*(t-.8)/.18)*-1),"body.z":K((0,0),(.78,0),(.86,-.008),(1.25,.10),(1.7,.08)),"body.rz":K((0,0),(.9,0),(1.5,360),(1.7,360))}),
      ("happy",1.2,False,{**W(.15,46,0),"body.rz":K((0,0),(.2,-20),(.8,380),(1.0,355),(1.2,360)),"body.z":K((0,0),(.2,-.015),(.6,.06),(1.2,0))})]
rig("G01_book_moth",DH.book_moth,[("wing_L","body",(.018,.010,.060),lambda p,t:p.x>.03 and p.y>-.015),("wing_R","body",(-.018,.010,.060),lambda p,t:p.x<-.03 and p.y>-.015),("head","body",(0,-.008,.074),lambda p,t:p.z>.075),("body",None,(0,0,.05),None)],lambda P:critter(P,.17,extra=fly))
rig("G02_ink_cat",DH.ink_cat,[("tail","body",(.010,.060,.018),lambda p,t:p.x>.045 and p.y>0),("ear_L","head",(.027,-.010,.156),lambda p,t:p.z>.150 and p.x>.01),("ear_R","head",(-.027,-.010,.156),lambda p,t:p.z>.150 and p.x<-.01),("head","body",(0,-.004,.102),lambda p,t:p.z>.108 and p.y<.0),("leg_FL",None,(.016,-.026,.060),lambda p,t:p.y<-.02 and p.x>0),("leg_FR",None,(-.016,-.026,.060),lambda p,t:p.y<-.02 and p.x<0),("body",None,(0,.012,.004),None)],
    lambda P:critter(P,.19,look=18,tail=14,breathe=.02,extra=lambda C,b:[c for c in C if c[0]!="walk"]+[("wave",1.8,False,{"leg_FL.rx":K((0,0),(.30,-108),(.46,-84),(.62,-112),(.78,-84),(.94,-112),(1.10,-86),(1.5,0)),"leg_FL.z":K((0,0),(.3,.012),(1.1,.012),(1.5,0)),"head.ry":K((0,0),(.35,-9),(1.1,-8),(1.6,0)),"body.ry":K((0,0),(.3,-3),(1.1,-3),(1.5,0)),"tail.rz":O(12,.9)})]))

# ── 사람형, 보스 ──────────────────────────
def act(dur,wind,strike,**k): return None
S=(-1,1)
rig("C14_merchant_tortoise",BC.tortoise,[("cane","arm_R",(-.10,-.085,.17),lambda p,t:p.x<-.085 and p.y<-.08),("arm_L","body",(.07,-.01,.215),lambda p,t:p.x>.08 and p.y<0),("arm_R","body",(-.07,-.01,.215),lambda p,t:p.x<-.08 and p.y<0),("leg_L",None,(.042,-.005,.075),lambda p,t:p.z<.06 and p.x>0),("leg_R",None,(-.042,-.005,.075),lambda p,t:p.z<.06 and p.x<0),("pack","body",(0,.04,.20),lambda p,t:p.y>.04),("head","body",(0,-.015,.262),lambda p,t:p.z>.285),("body",None,(0,0,.08),None)],
    lambda P:([("idle",3.6,True,{"body.sz":O(.012,3.6/2,0,1),"body.ry":O(1.4,3.6),"head.rz":K((0,0),(.8,10),(1.6,9),(2.4,-8),(3.1,-7),(3.6,0)),"head.rx":O(2,1.8,.1),"pack.ry":O(2,3.6,.08),"arm_L.rx":O(4,3.6,.1),"cane.rx":O(-4,3.6,.1)}),
      ("greet",2.2,False,{"arm_L.ry":K((0,0),(.25,10),(.55,-118),(.75,-96),(.95,-122),(1.15,-96),(1.35,-120),(1.9,0),(2.2,0)),"body.rx":K((0,0),(.25,-3),(.6,4),(1.4,3),(2.0,0)),"head.ry":K((0,0),(.5,-10),(1.4,-8),(2.0,0)),"pack.rx":K((0,0),(.3,-4),(.65,5),(1.0,-2),(1.5,0),(2.2,0))}),
      ("talk",1.8,True,{"head.rx":lambda t:4*sin(2*pi*t/.45)*(.6+.4*sin(2*pi*t/1.8)),"head.ry":O(5,1.8),"arm_L.rx":lambda t:-26+14*sin(2*pi*t/.9),"body.ry":O(1.5,1.8)})],{}))
def punch(side,body_yaw): pass
rig("B03_formula_golem",BC.formula_golem,[("arm_L","body",(.20,0,.47),lambda p,t:p.x>.20),("arm_R","body",(-.20,0,.47),lambda p,t:p.x<-.20),("leg_L",None,(.085,0,.20),lambda p,t:p.z<.18 and p.x>0),("leg_R",None,(-.085,0,.20),lambda p,t:p.z<.18 and p.x<0),("head","body",(0,0,.53),lambda p,t:p.z>.55),("body",None,(0,0,.20),None)],
    lambda P:([("idle",3.4,True,{"body.z":O(.006,3.4/2),"body.rx":O(1.5,1.7),"head.rz":K((0,0),(1,12),(1.7,10),(2.6,-9),(3.4,0)),"arm_L.ry":O(-3,1.7,.1,-2),"arm_R.ry":O(3,1.7,.1,2)}),
      ("walk",1.1,True,{"leg_L.rx":O(24,1.1),"leg_R.rx":O(-24,1.1),"leg_L.z":lambda t:.022*max(0,-cos(2*pi*t/1.1)),"leg_R.z":lambda t:.022*max(0,cos(2*pi*t/1.1)),"arm_L.rx":O(-28,1.1,.04),"arm_R.rx":O(28,1.1,.04),"body.z":lambda t:.012*cos(4*pi*t/1.1),"body.rz":O(-8,1.1),"body.ry":O(5,1.1,.25),"head.rz":O(5,1.1,.04)}),
      ("smash",2.3,False,{"body.rx":K((0,0),(.25,5),(.75,-18),(.98,-20),(1.10,27),(1.28,29),(1.5,22),(2.3,0)),"body.z":K((0,0),(.25,-.015),(.9,.02),(1.12,-.04),(1.5,-.02),(2.2,0)),"arm_L.rx":K((0,0),(.25,18),(.78,-172),(1.0,-178),(1.12,-34),(1.3,-38),(2.3,0)),"arm_R.rx":K((0,0),(.25,18),(.82,-172),(1.0,-178),(1.13,-34),(1.3,-38),(2.3,0)),"head.rx":K((0,0),(.8,16),(1.0,17),(1.15,-20),(1.6,-8),(2.3,0))}),
      ("hit",1.1,False,{"body.rx":K((0,0),(.07,-20),(.24,-21),(.6,6),(1.1,0)),"body.y":K((0,0),(.08,.05),(.3,.05),(1.0,0)),"head.rx":K((0,0),(.06,-34),(.22,-26),(.5,12),(1.1,0)),"arm_L.rx":K((0,0),(.12,-46),(.35,-32),(.75,8),(1.1,0)),"arm_R.rx":K((0,0),(.14,-40),(.35,-30),(.75,8),(1.1,0))}),
      ("awaken",2.2,False,{"body.rx":K((0,22),(.6,22),(1.1,-8),(1.5,0)),"head.rx":K((0,34),(.7,34),(1.2,-14),(1.7,0)),"arm_L.ry":K((0,0),(1.0,0),(1.35,-70),(1.6,-55),(2.1,0)),"arm_R.ry":K((0,0),(1.0,0),(1.4,70),(1.65,55),(2.1,0)),"body.z":K((0,-.03),(.7,-.03),(1.15,.012),(1.5,0))})],{}))

def boss_clock(b):
    b.sub(BC.boss_clock,"body",M())
    b.sub(BC.boss_heart,"heart",T(y=-.02));
    for i in range(6):
        a=60*i+30; b.sub(BC.boss_armor,f"armor{i+1}",T(ry=a)@T(y=-.20,z=.43)@M.Scale(.92,4))
    b.sub(BC.boss_hand,"hand_min",T(y=-.135,ry=-18)@M.Scale(1.02,4)); b.sub(BC.boss_hand,"hand_hour",T(y=-.10,ry=62)@M.Diagonal((1.25,1,.66,1)))
def clock_clips(P):
    ar=lambda f:{f"armor{i+1}.{c}":f(i,c) for i in range(6) for c in("x","y","z")}
    dr=[(sin(radians(60*i+30)),cos(radians(60*i+30))) for i in range(6)]
    br={}
    for i,(dx,dz) in enumerate(dr):
        s=.28+.05*i; br.update({f"armor{i+1}.x":K((0,0),(s,0),(s+.5,dx*.75),(s+1.1,dx*1.0)),f"armor{i+1}.y":K((0,0),(s,0),(s+.18,-.16),(s+1.1,-.35)),f"armor{i+1}.z":(lambda t,s=s,dz=dz:0 if t<s else dz*.55*(t-s)+.5*(t-s)-2.6*(t-s)**2),f"armor{i+1}.rx":K((0,0),(s,0),(s+1.1,260)),f"armor{i+1}.s":K((0,1),(s+.75,1),(s+1.1,.01))})
    return [("idle",4.0,True,{"body.z":O(.035,4.0),"body.ry":O(1.4,4.0,.2),"hand_min.ry":lambda t:(3.5*sin(2*pi*t*7) if (t%2)>1.55 else 0)*sin(pi*max(0,(t%2)-1.55)/.45),"heart.s":K((0,1),(.12,1.08),(.28,1),(.4,1.05),(.6,1),(2,1),(2.12,1.08),(2.28,1),(2.4,1.05),(2.6,1),(4,1))}),
      ("throw",2.5,False,{"body.ry":K((0,0),(.25,4),(.85,-24),(1.10,-26),(1.22,18),(1.40,20),(2.4,0)),"body.y":K((0,0),(.9,.18),(1.10,.19),(1.22,-.20),(1.4,-.20),(2.4,0)),"body.rx":K((0,0),(.9,-11),(1.1,-12),(1.22,17),(1.5,15),(2.4,0)),"hand_min.ry":K((0,0),(1.0,60),(1.1,62),(1.28,-95),(2.4,0)),"hand_hour.ry":K((0,0),(1.05,30),(1.3,-45),(2.4,0))}),
      ("hit",1.2,False,{"body.y":K((0,0),(.07,.17),(.25,.18),(1.2,0)),"body.rx":K((0,0),(.07,-17),(.24,-17),(.6,5),(1.2,0)),"body.ry":K((0,0),(.07,10),(.24,9),(.5,-7),(.85,3),(1.2,0)),"hand_min.ry":K((0,0),(.10,40),(.35,-22),(.65,9),(1.2,0)),"heart.s":K((0,1),(.07,.78),(.24,.82),(.5,1.1),(1.2,1))}),
      ("armor_break",1.75,False,{**br,"body.rx":K((0,0),(.22,-10),(.5,6),(1.0,0)),"body.z":K((0,0),(.25,.03),(.55,-.06),(1.2,0)),"heart.s":K((0,1),(.5,1),(.75,1.25),(1.1,1.1),(1.75,1.12))}),
      ("awaken",3.2,False,{"hand_min.ry":K((0,0),(.35,-12),(.6,30),(1.0,180),(2.2,1080),(2.8,1430),(3.0,1443),(3.2,1440)),"hand_hour.ry":K((0,0),(.6,0),(1.2,30),(2.4,150),(3.0,181),(3.2,180)),"body.z":K((0,-.08),(.6,-.08),(1.6,.07),(2.4,.02),(3.2,0)),"body.ry":K((0,-9),(.6,-9),(1.3,4),(2.0,0)),"heart.s":K((0,1),(.6,.9),(1.2,1.35),(2,1.2),(3.2,1.15)),**{f"armor{i+1}.s":(lambda t:.01) for i in range(6)}})],{}
rig("R02_boss_clock",boss_clock,[*[(f"armor{i+1}","body",(sin(radians(60*i+30))*.43,-.2,cos(radians(60*i+30))*.43),(lambda p,t,i=i:t==f"armor{i+1}")) for i in range(6)],("heart","body",(0,-.02,0),lambda p,t:t=="heart"),("hand_min","body",(0,-.135,0),lambda p,t:t=="hand_min"),("hand_hour","body",(0,-.10,0),lambda p,t:t=="hand_hour"),("body",None,(0,0,0),None)],clock_clips)

def tree(b):
    b.sub(DH.silent_tree,"tree",M())
    for s in S: b.sub(DH.tree_arm,"arm_L" if s>0 else "arm_R",T(x=s*.23,y=-.02,z=1.12)@M.Diagonal((s*1.0,1,1,1))@T(ry=38))
def brute(shL,shR,hp,bp=None,lift=0,crown=None):
    """큰 보스 공통: 대기, 내려치기, 피격, 깨어남"""
    a=lambda v:{f"arm_L.{c}":f for c,f in v.items()}|{f"arm_R.{c}":(f if c=="rx" else (lambda t,f=f:-f(t))) for c,f in v.items()}
    idle={"body.rx":O(1.8,4.6),"body.sz":O(.010,4.6,0,1),"head.rz":K((0,0),(1.3,10),(2.3,9),(3.4,-9),(4.6,0)),"head.rx":O(2.4,4.6,.1),**a({"rx":O(5,4.6,.12),"ry":O(-3,4.6,.08,-1)})}
    slam={"body.rx":K((0,0),(.30,4),(.95,-17),(1.22,-19),(1.34,25),(1.50,27),(1.72,21),(2.8,0)),"head.rx":K((0,0),(.9,14),(1.22,16),(1.40,-18),(1.8,-10),(2.8,0)),"body.sz":K((0,1),(.30,.97),(1.1,1.04),(1.36,.90),(1.6,.95),(2.1,1.01),(2.8,1)),**a({"rx":K((0,0),(.30,14),(.95,-172),(1.24,-178),(1.36,-26),(1.52,-30),(1.80,-40),(2.8,0))})}
    hit={"body.rx":K((0,0),(.08,-13),(.26,-14),(.62,5),(1.3,0)),"body.rz":K((0,0),(.08,12),(.28,12),(.7,-4),(1.3,0)),"head.rx":K((0,0),(.07,-26),(.24,-20),(.55,10),(1.3,0)),"head.rz":K((0,0),(.07,24),(.3,16),(.65,-6),(1.3,0)),**a({"rx":K((0,0),(.12,-40),(.34,-30),(.8,6),(1.3,0)),"ry":K((0,0),(.12,-20),(.4,-14),(1.3,0))})}
    wake={"body.rx":K((0,15),(.9,15),(1.15,18),(1.75,-8),(2.4,0)),"head.rx":K((0,32),(1.1,32),(1.9,-16),(2.7,0)),"body.sz":K((0,.95),(.9,.95),(1.15,.92),(1.7,1.05),(2.4,1)),**a({"rx":K((0,-18),(1.1,-18),(1.8,-46),(3.0,0)),"ry":K((0,0),(1.2,0),(1.85,-82),(2.35,-74),(3.2,0))})}
    return [("idle",4.6,True,idle),("slam",2.8,False,slam),("hit",1.3,False,hit),("awaken",3.3,False,wake)]
rig("R03_silent_tree",tree,[("arm_L","body",(.22,-.02,1.12),lambda p,t:t=="arm_L"),("arm_R","body",(-.22,-.02,1.12),lambda p,t:t=="arm_R"),("head","body",(0,0,1.38),lambda p,t:p.z>1.42),("roots",None,(0,0,0),lambda p,t:p.z<.18),("body",None,(0,0,.10),None)],
    lambda P:([(n,d,l,{**c,"head.ry":O(2.2,4.6,.12)} if n=="idle" else c) for n,d,l,c in brute(0,0,0)],{}))
def giant(b):
    b.sub(DH.circuit_giant,"g",M()); b.sub(DH.giant_heart,"heart",T(y=-.215,z=1.22)@M.Scale(.95,4))
    for s in S: b.sub(DH.giant_arm,"arm_L" if s>0 else "arm_R",T(x=s*.40,z=1.36)@M.Diagonal((s*.92,.92,.92,1)))
rig("R04_circuit_giant",giant,[("fore_L","arm_L",(.49,0,1.03),lambda p,t:t=="arm_L" and p.z<1.05),("fore_R","arm_R",(-.49,0,1.03),lambda p,t:t=="arm_R" and p.z<1.05),("arm_L","body",(.40,0,1.36),lambda p,t:t=="arm_L"),("arm_R","body",(-.40,0,1.36),lambda p,t:t=="arm_R"),("heart","body",(0,-.215,1.22),lambda p,t:t=="heart"),("legs",None,(0,0,0),lambda p,t:p.z<.66),("head","body",(0,0,1.50),lambda p,t:p.z>1.53),("body",None,(0,0,.66),None)],
    lambda P:([(n,d,l,{**c,**{"idle":{"heart.s":K((0,1),(.14,1.08),(.35,1),(2.3,1),(2.44,1.08),(2.65,1),(4.6,1)),"fore_L.rx":O(-4,4.6,.16,-9),"fore_R.rx":O(-4,4.6,.16,-9)},"slam":{"fore_L.rx":K((0,-9),(.95,-58),(1.24,-64),(1.38,-3),(1.8,-6),(2.8,-9)),"fore_R.rx":K((0,-9),(.95,-58),(1.24,-64),(1.38,-3),(1.8,-6),(2.8,-9))},"hit":{"fore_L.rx":K((0,-9),(.24,-40),(1.15,-9)),"fore_R.rx":K((0,-9),(.24,-40),(1.15,-9))},"awaken":{"heart.s":K((0,.8),(.5,.8),(.7,1.2),(.9,.95),(1.2,1.25),(1.6,1.05),(3,1.1)),"heart.ry":K((0,0),(.5,0),(3,360)),"fore_L.rx":K((0,0),(1,0),(1.8,-70),(2.9,-9)),"fore_R.rx":K((0,0),(1,0),(1.8,-70),(2.9,-9))}}[n]}) for n,d,l,c in brute(0,0,0)],{}))
rig("F05_mixed_king",DH.mixed_king,[("staff","body",(0,-.33,.86),lambda p,t:abs(p.x)<.09 and p.y<-.28),("head","body",(0,0,1.26),lambda p,t:p.z>1.27),("body","robe",(0,0,1.02),lambda p,t:p.z>1.0 or (p.y<-.10 and p.z>.80)),("robe",None,(0,0,0),None)],
    lambda P:([("idle",4.2,True,{"body.rx":O(1.2,4.2),"body.sz":O(.01,4.2,0,1),"head.rz":K((0,0),(1.2,9),(2.1,8),(3.2,-8),(4.2,0)),"head.rx":O(1.5,4.2,.08),"staff.rx":O(1,4.2,.1)}),
      ("cast",2.7,False,{"staff.z":K((0,0),(.2,-.01),(.85,.26),(1.15,.28),(1.25,-.02),(1.4,0)),"staff.rz":K((0,0),(1.1,-40),(1.26,30),(2.5,0)),"body.rx":K((0,0),(.2,3),(.9,-13),(1.15,-14),(1.26,14),(1.5,12),(2.6,0)),"head.rx":K((0,0),(.95,-17),(1.15,-18),(1.28,14),(2.6,0)),"robe.sz":K((0,1),(.2,.985),(1.0,1.03),(1.27,.95),(1.6,1.01),(2.0,1))}),
      ("hit",1.25,False,{"body.rx":K((0,0),(.07,-18),(.25,-18),(.65,5),(1.25,0)),"head.rx":K((0,0),(.06,-30),(.22,-24),(.55,10),(1.25,0)),"head.rz":K((0,0),(.07,26),(.3,18),(.7,-6),(1.25,0)),"staff.ry":K((0,0),(.1,18),(.3,16),(1.2,0)),"robe.y":K((0,0),(.08,.06),(.3,.06),(1.2,0))}),
      ("awaken",3.0,False,{"body.rx":K((0,18),(.8,18),(1.6,-5),(2.2,0)),"head.rx":K((0,32),(1.0,32),(1.8,-10),(2.5,0)),"staff.rz":K((0,0),(1.2,0),(2.2,360),(3.0,360)),"staff.z":K((0,0),(1.2,0),(1.7,.14),(2.4,0))})],{}))
def flap(per,a,o): return {"half_L.rz":lambda t:-(o+a*sin(2*pi*t/per)),"half_R.rz":lambda t:o+a*sin(2*pi*t/per)}
rig("G05_flying_book",DH.flying_book,[("half_L","body",(0,.012,0),lambda p,t:p.x>.01 and p.z>-.1),("half_R","body",(0,.012,0),lambda p,t:p.x<-.01 and p.z>-.1),("mouth","body",(0,-.046,-.018),lambda p,t:abs(p.x)<.01 and p.y<-.04 and p.z>-.06),("body",None,(0,0,0),None)],
    lambda P:([("idle",1.2,True,{**flap(.4,20,-6),"body.z":lambda t:.020*sin(2*pi*t/1.2)-.008*sin(2*pi*t/.4-1),"body.ry":O(4,1.2,.1)}),("chatter",.8,True,{**flap(.4,9,0),"mouth.sz":lambda t:1.6+1.4*sin(2*pi*t/.2),"body.rx":lambda t:4*sin(2*pi*t/.4),"body.z":O(.01,.8)}),
      ("hit",.8,False,{"body.rx":K((0,0),(.13,-32),(.8,0)),"body.y":K((0,0),(.14,.08),(.8,0)),"half_L.rz":K((0,0),(.12,-38),(.4,12),(.8,0)),"half_R.rz":K((0,0),(.12,38),(.4,-12),(.8,0))}),("awaken",1.5,False,{"body.rz":K((0,0),(.2,-25),(.9,385),(1.1,355),(1.3,360)),"body.z":K((0,0),(.2,-.03),(.7,.08),(1.5,0)),"mouth.sz":K((0,1),(1.5,1))})],{}))
rig("G06_liar_book",DH.liar_book,[("arm_L","half_L",(.72,0,.16),lambda p,t:p.x>.78 and p.y<-.10),("arm_R","half_R",(-.72,0,.16),lambda p,t:p.x<-.78 and p.y<-.10),("mask","body",(0,-.10,.10),lambda p,t:abs(p.x)<.10 and p.y<-.11 and p.z>-.1),("half_L","body",(0,.07,0),lambda p,t:p.x>.05),("half_R","body",(0,.07,0),lambda p,t:p.x<-.05),("body",None,(0,0,0),None)],
    lambda P:([("idle",3.6,True,{**flap(3.6,5,-2),"body.z":O(.04,3.6,.2),"mask.ry":O(5,3.6,.1),"mask.y":O(-.012,1.8),"arm_L.rx":O(8,3.6,.15),"arm_R.rx":O(-8,3.6,.15)}),
      ("talk",1.2,True,{**flap(.6,4,0),"mask.rx":lambda t:6*sin(2*pi*t/.3),"mask.ry":O(7,1.2),"arm_L.ry":O(14,1.2,0,-8),"arm_R.ry":O(14,1.2,.5,8)}),
      ("attack",2.5,False,{"half_L.rz":K((0,0),(.2,-4),(.85,18),(1.08,20),(1.20,-42),(1.4,-44),(2.4,0)),"half_R.rz":K((0,0),(.2,4),(.85,-18),(1.08,-20),(1.20,42),(1.4,44),(2.4,0)),"body.y":K((0,0),(.9,.17),(1.08,.18),(1.19,-.26),(1.4,-.26),(2.4,0)),"mask.y":K((0,0),(1.0,.04),(1.2,-.17),(1.45,-.16),(2.3,0)),"arm_L.rz":K((0,0),(1.0,36),(1.22,-52),(1.45,-50),(2.4,0)),"arm_R.rz":K((0,0),(1.0,-36),(1.22,52),(1.45,50),(2.4,0))}),
      ("hit",1.25,False,{"body.rx":K((0,0),(.07,-20),(.26,-20),(.7,5),(1.25,0)),"body.y":K((0,0),(.08,.17),(.3,.17),(1.2,0)),"mask.ry":K((0,0),(.07,44),(.28,34),(.6,-14),(1.25,0)),"half_L.rz":K((0,0),(.1,24),(.3,18),(.65,-8),(1.25,0)),"half_R.rz":K((0,0),(.1,-24),(.3,-18),(.65,8),(1.25,0))}),
      ("awaken",3.0,False,{"half_L.rz":K((0,-58),(.7,-58),(1.5,10),(2.0,0)),"half_R.rz":K((0,58),(.7,58),(1.5,-10),(2.0,0)),"mask.ry":K((0,0),(.9,0),(1.8,360),(3.0,360)),"body.z":K((0,-.12),(.7,-.12),(1.6,.08),(2.6,0)),"arm_L.ry":K((0,0),(1.2,0),(1.8,-50),(2.8,0)),"arm_R.ry":K((0,0),(1.2,0),(1.8,50),(2.8,0))})],{}))
DN=33  # A자 자세의 팔을 내리는 각도
rig("H01_chrono",DH.chrono,[("arm_L","body",(.180,0,1.27),lambda p,t:p.x>.16 and p.z>.65),("arm_R","body",(-.180,0,1.27),lambda p,t:p.x<-.16 and p.z>.65),("head","body",(0,-.005,1.38),lambda p,t:p.z>1.36),("feet",None,(0,0,0),lambda p,t:p.z<.36 and p.z<.1 or (abs(p.x)>.05 and p.z<.40)),("body",None,(0,0,.25),None)],
    lambda P:([("idle",4.0,True,{"body.rx":O(.8,4.0),"body.sz":O(.004,4.0,0,1),"body.ry":O(.7,4.0,.25),"head.rx":O(1.4,4.0,.04,4),"head.rz":K((0,0),(1.2,7),(2.1,6),(3.1,-5),(4,0)),"arm_L.ry":O(.9,4.0,.06,DN),"arm_R.ry":O(-.9,4.0,.06,-DN),"arm_L.rx":O(1.5,4.0,.1,-3),"arm_R.rx":O(1.5,4.0,.12,-3)}),
      ("talk",2.4,True,{"body.rx":O(.8,2.4),"head.rx":lambda t:2+2.5*sin(2*pi*t/.8),"head.ry":O(3,2.4,.1),"arm_L.ry":lambda t:DN,"arm_R.ry":lambda t:-DN,"arm_R.rx":lambda t:-30+9*sin(2*pi*t/1.2),"arm_L.rx":lambda t:-3}),
      ("stop_time",3.2,False,{"arm_R.ry":K((0,-DN),(.6,-DN-8),(1.3,-6),(2.2,-6),(3.1,-DN)),"arm_R.rx":K((0,-3),(.6,26),(.92,29),(1.06,-98),(1.2,-106),(1.4,-100),(2.2,-99),(3.1,-3)),"arm_L.ry":lambda t:DN,"arm_L.rx":K((0,-3),(.8,-12),(1.1,14),(3.0,-3)),"body.rz":K((0,0),(.7,-14),(.92,-15),(1.06,11),(2.1,9),(3.0,0)),"body.rx":K((0,0),(.7,-4),(1.08,6),(3.0,0)),"head.rx":K((0,4),(.8,0),(1.15,-6),(2.2,-4),(3.2,4)),"head.rz":K((0,0),(.7,10),(1.1,-8),(3.0,0))}),
      ("sad",3.2,True,{"head.rx":O(1.5,3.2,.05,24),"head.rz":O(2,3.2,.1),"body.rx":O(.8,3.2,0,5),"arm_L.ry":lambda t:DN+3,"arm_R.ry":lambda t:-DN-3,"arm_L.rx":O(1,3.2,.1,-10),"arm_R.rx":O(1,3.2,.1,-10)}),
      ("smile",2.6,False,{"head.rx":K((0,24),(.6,24),(1.3,-4),(1.8,2),(2.6,4)),"head.ry":K((0,0),(1.2,0),(1.7,7),(2.6,0)),"body.rx":K((0,5),(.6,5),(1.3,-1),(2.6,0)),"arm_L.ry":K((0,DN+3),(1.0,DN+3),(1.7,DN-16),(2.6,DN)),"arm_R.ry":K((0,-DN-3),(1.0,-DN-3),(1.7,-DN+16),(2.6,-DN)),"arm_L.rx":K((0,-10),(1,-10),(1.7,-30),(2.6,-3)),"arm_R.rx":K((0,-10),(1,-10),(1.7,-30),(2.6,-3))})],{}))

# ── 틱 ────────────────────────────────────
def tic(b):
    b.sub(from_a(A.owl_body),"owl",M())
    for s in S:
        b.sub(from_a(A.owl_wing),"wing_L" if s>0 else "wing_R",T(x=s*.062,z=.092)@M.Diagonal((s,1,1,1)))
        e=T(x=s*.029,y=-.052,z=.113,rz=s*14); b.tag="needle_L" if s>0 else "needle_R"; b.box((.0036,.0024,.017),"black",e@T(y=-.0062,z=.0075)); b.box((.0060,.0024,.0060),"black",e@T(y=-.0062)); b.tag=""
def ne(f,g): return {"needle_L.ry":f,"needle_R.ry":g}
def wg(y,z=None): z=z or (lambda t:0); return {"wing_L.ry":y,"wing_R.ry":lambda t:-y(t),"wing_L.rz":z,"wing_R.rz":lambda t:-z(t)}
FOLD=58; W0=lambda t:FOLD
rig("R01_tic_owl",tic,[("wing_L","body",(.062,0,.092),lambda p,t:t=="wing_L"),("wing_R","body",(-.062,0,.092),lambda p,t:t=="wing_R"),("needle_L","body",(.029,-.0582,.113),lambda p,t:t=="needle_L"),("needle_R","body",(-.029,-.0582,.113),lambda p,t:t=="needle_R"),("feet",None,(0,-.012,0),lambda p,t:p.z<.018),("body",None,(0,0,.018),None)],
    lambda P:([("idle",3.2,True,{**wg(O(2.5,1.6,.1,FOLD)),"body.sz":O(.018,1.6,0,1),"body.rz":K((0,0),(.6,0),(.85,16),(1.5,15),(1.8,-14),(2.5,-13),(2.8,0),(3.2,0)),"body.ry":K((0,0),(.9,3),(1.5,3),(1.9,-3),(2.5,-3),(3.2,0)),**ne(lambda t:30*floor(t/3.2*12+1e-6),lambda t:30*floor(t/3.2*12+1e-6))}),
      ("fly",1.2,True,{**wg(lambda t:-2+46*sin(2*pi*t/.3),lambda t:10*cos(2*pi*t/.3)),"body.z":lambda t:.012*sin(2*pi*t/1.2)-.010*sin(2*pi*t/.3-.9),"body.rx":O(3,1.2,.1,7),"feet.z":lambda t:.012*sin(2*pi*t/1.2)-.010*sin(2*pi*t/.3-1.3),**ne(lambda t:300*t,lambda t:300*t)}),
      ("surprise",1.6,False,{**wg(K((0,FOLD),(.08,-25),(.28,-35),(.5,-20),(.9,30),(1.5,FOLD))),"body.z":lambda t:max(0,.07*(1-((t-.22)/.16)**2)) if .06<t<.38 else 0,"feet.z":lambda t:max(0,.07*(1-((t-.22)/.16)**2)) if .06<t<.38 else 0,"body.sz":K((0,1),(.06,1.10),(.2,1.14),(.38,1.05),(.46,.84),(.62,1.05),(.85,1)),**ne(K((0,0),(1.2,1440),(1.6,1440)),K((0,0),(1.2,-1440),(1.6,-1440)))}),
      ("point",1.8,False,{"wing_L.ry":K((0,FOLD),(.28,FOLD+10),(.36,FOLD+10),(.55,-8),(.66,-4),(1.3,-5),(1.75,FOLD)),"wing_R.ry":lambda t:-FOLD,"body.rz":K((0,0),(.28,-8),(.5,12),(1.3,12),(1.75,0)),"body.ry":K((0,0),(.28,-3),(.5,6),(1.3,6),(1.75,0)),**ne(K((0,0),(.5,90),(1.3,90),(1.8,0)),K((0,0),(.5,90),(1.3,90),(1.8,0)))}),
      ("cheer",1.4,False,{**wg(K((0,FOLD),(.16,FOLD+8),(.32,-45),(.46,-20),(.60,-48),(.74,-20),(.88,-48),(1.3,FOLD))),"body.z":lambda t:sum(max(0,.035*(1-((t-c)/.13)**2)) for c in(.33,.63,.93)),"feet.z":lambda t:sum(max(0,.035*(1-((t-c)/.13)**2)) for c in(.33,.63,.93)),"body.sz":K((0,1),(.16,.88),(.3,1.08),(.48,.93),(.62,1.06),(.78,.93),(.92,1.06),(1.1,.95),(1.4,1)),**ne(K((0,0),(1.2,720),(1.4,720)),K((0,0),(1.2,720),(1.4,720)))}),
      ("hide",1.2,False,{**wg(K((0,FOLD),(.12,FOLD+6),(.3,28),(1.2,28)),K((0,0),(.12,0),(.32,62),(1.2,62))),"body.sz":K((0,1),(.12,1.06),(.35,.80),(1.2,.82)),"body.rx":K((0,0),(.35,10),(1.2,10)),"body.rz":lambda t:1.6*sin(2*pi*9*t) if t>.4 else 0})],{}))

# ── 장치 ──────────────────────────────────
def damp(a,per,dec):
    import math; return lambda t:a*math.exp(-t/dec)*sin(2*pi*t/per)
def cannon(b): b.sub(from_a(A.cannon_base),"base",M()); b.sub(from_a(A.cannon_barrel),"barrel",T(z=.272))
rig("R05_cannon",cannon,[("barrel","pitch",(0,0,.272),lambda p,t:t=="barrel"),("pitch","base",(0,0,.272),lambda p,t:False),("base",None,(0,0,0),None)],
    lambda P:([("fire",.75,False,{"barrel.y":K((0,0),(.06,.075),(.12,.070),(.5,-.006),(.75,0)),"barrel.sy":K((0,1),(.04,.86),(.12,1.10),(.3,1)),"base.sz":K((0,1),(.07,.93),(.22,1.03),(.45,1)),"base.y":K((0,0),(.08,.018),(.55,0))})],{"pitchNode":"pitch"}))
rig("C09_chest_lid",BC.chest_lid,[("lid",None,(0,0,0),None)],lambda P:([("open",1.1,False,{"lid.rx":K((0,0),(.14,3),(.24,3),(.58,-112),(.72,-104),(.9,-108),(1.1,-107))}),("close",.7,False,{"lid.rx":K((0,-107),(.12,-110),(.42,0),(.50,-5),(.62,0))})],{}))
rig("E07_switch",DH.knife_switch,[("lever",None,(-.048,0,.044),lambda p,t:p.z>.07),("base",None,(0,0,0),None)],lambda P:([("close",.4,False,{"lever.ry":K((0,0),(.07,-5),(.24,90),(.30,86),(.4,90))}),("open",.4,False,{"lever.ry":K((0,90),(.07,93),(.28,0),(.34,4),(.4,0))})],{}))
rig("F08_age_bell",DH.age_bell,[("bell","frame",(0,0,.302),lambda p,t:abs(p.x)<.1 and p.z<.31),("frame",None,(0,0,0),None)],lambda P:([("ring",3.2,False,{"bell.rx":env(damp(-30,.95,1.05),K((0,1),(2.7,1),(3.2,0)))})],{}))
rig("H04_giant_gear",DH.giant_gear,[("gear",None,(0,0,0),None)],lambda P:([("tick",1.2,False,{"gear.ry":K((0,0),(.22,-2.5),(.34,-2.5),(.60,33),(.74,28.6),(.90,30.6),(1.05,30))}),("spin",6.0,True,{"gear.ry":lambda t:60*t})],{}))
rig("C21_orrery",BC.orrery,[*[(f"orbit{i+1}","base",(0,0,.215),(lambda p,t,i=i:t==f"orbit{i+1}")) for i in range(4)],("base",None,(0,0,0),None)],lambda P:([("spin",24.0,True,{"orbit1.rz":lambda t:60*t,"orbit2.rz":lambda t:45*t,"orbit3.rz":lambda t:30*t,"orbit4.rz":lambda t:15*t})],{}))
rig("B07_boss_heart",BC.boss_heart,[("heart",None,(0,0,0),None)],lambda P:([("beat",1.1,True,{"heart.s":K((0,1),(.10,1.11),(.24,.99),(.34,1.06),(.52,1),(1.1,1)),"heart.rz":O(3,1.1)})],{}))
rig("D08_echo_flower",DH.echo_flower,[("bloom","stem",(0,-.010,.215),lambda p,t:p.z>.19 and p.y<0),("stem",None,(0,0,0),None)],lambda P:([("idle",3.0,True,{"stem.ry":O(2.5,3),"bloom.rx":O(4,3,.1)}),("sing",1.2,True,{"bloom.s":lambda t:1.06+.08*sin(2*pi*t/.3),"bloom.rx":O(6,1.2,0,-8),"stem.ry":O(5,1.2)})],{}))
rig("E13_life_pump",DH.life_pump,[("pump",None,(0,0,.03),lambda p,t:p.z>.03),("stand",None,(0,0,0),None)],lambda P:([("beat",1.0,True,{"pump.sx":K((0,1),(.10,1.09),(.24,.97),(.36,1.04),(.55,1),(1,1)),"pump.sy":K((0,1),(.10,1.09),(.24,.97),(.36,1.04),(.55,1),(1,1)),"pump.sz":K((0,1),(.10,.95),(.24,1.03),(.55,1),(1,1))})],{}))
rig("A10_portal_frame",from_a(A.portal_frame),[*[(f"gear{i+1}","frame",(x,-.178,z),(lambda p,t,x=x,z=z:p.y<-.16 and abs(p.x-x)<.03 and abs(p.z-z)<.03)) for i,(x,z) in enumerate(((-.43,1.43),(.44,1.16),(-.47,.56),(.45,.24),(.33,1.80),(-.30,1.83)))],("frame",None,(0,0,0),None)],
    lambda P:([("turn",8.0,True,{f"gear{i+1}.ry":(lambda t,s=s:s*45*t) for i,s in enumerate((1,-1,-1,1,1,-1))})],{}))
