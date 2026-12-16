"""91개 모델과 조립 모델 5개를 GLB로 내보낸다. 사용법: python3 export_all.py 출력폴더"""
import sys, os, json, bpy
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import kit, build_a as A, build_bc as BC, build_dh as DH, rig
out=sys.argv[1]; os.makedirs(out,exist_ok=True); only=sys.argv[2:]
KO={}
txt=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"make_prompts.py"),encoding="utf-8").read().split("OUT =")[0]; ns={}; exec(txt,ns)
for c,t,s,n,it in ns["G"]:
    for i,q in enumerate(it,1): KO[f"{c}{i:02d}"]=(q[0],t)
EX={"R01":("틱 (움직이는 완성체)","첫 완성판"),"R02":("멈춘 시계 (보스 완성체)","좌표 사막 - 무기와 보스"),"R03":("침묵의 나무 (보스 완성체)","메아리 숲 (영어)"),"R04":("끊어진 회로 거인 (보스 완성체)","번개 협곡 (과학)"),"R05":("대포 (완성체)","첫 완성판")}
def a_item(n,f): return (n,rig.from_a(f))
items=[a_item(n,f) for n,f,_ in A.ITEMS]+[(n,f) for n,f,_ in BC.ITEMS+DH.ITEMS]+[(k,v[0]) for k,v in rig.R.items() if k.startswith("R0")]
man=[]
for n,f in sorted(items):
    if only and n[:3] not in only: continue
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
    if n in rig.R: _,parts,clips=rig.R[n]
    else: parts,clips=[(n+"_mesh",None,(0,0,0),None)],None
    root,ob,rest,tri,parts=rig.assemble(n,f,parts,clips)
    bpy.context.view_layer.update()
    pts=[o.matrix_world@v.co for o in ob.values() if o.type=="MESH" for v in o.data.vertices]
    lo=[min(p[i] for p in pts) for i in range(3)]; hi=[max(p[i] for p in pts) for i in range(3)]
    bpy.ops.object.select_all(action='SELECT'); p=f"{out}/{n}.glb"
    bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',use_selection=True,use_active_scene=True,export_animations=False,export_lights=False,export_cameras=False,export_extras=False)
    e={"id":n,"ko":(EX.get(n[:3]) or KO[n[:3]])[0],"group":(EX.get(n[:3]) or KO[n[:3]])[1],"tris":tri,"size":[round(hi[0]-lo[0],3),round(hi[2]-lo[2],3),round(hi[1]-lo[1],3)],"min":[round(lo[0],3),round(lo[2],3),round(-hi[1],3)],"clips":{}}
    if clips:
        C,ex=clips(parts); old={p[0]:p[2] for p in rig.R[n][1]}; new={p[0]:p[2] for p in parts}
        if 'walkSpeed' in ex and 'leg_FL' in new: ex['walkSpeed']=round(ex['walkSpeed']*new['leg_FL'][2]/old['leg_FL'][2],3)
        rig.inject(p,rest,C,ex); e["clips"]={c[0]:{"dur":round(c[1],3),"loop":c[2]} for c in C}; e.update(ex)
        for c in C:   # 반복 동작의 이음매 검사
            if c[2]:
                for k,fn in c[3].items():
                    a,b=fn(0),fn(c[1]); per=360 if ".r" in k else 0; d=abs(a-b); d=min(d%360,360-d%360) if per else d
                    if d>(1 if per else .002): print("이음매",n,c[0],k,round(a,3),round(b,3))
        print(n,tri,"부품",{k:(len(o.data.polygons) if o.type=="MESH" else 0) for k,o in ob.items()},"동작",list(e["clips"]))
    man.append(e)
if not only: json.dump({"models":man},open(f"{out}/manifest.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("총",len(man),"개, 삼각형",sum(m["tris"] for m in man),"동작",sum(len(m["clips"]) for m in man))
