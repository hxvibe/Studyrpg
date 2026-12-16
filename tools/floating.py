import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import rig, build_a as A, build_bc as BC, build_dh as DH
items=[(n,rig.from_a(f)) for n,f,_ in A.ITEMS]+[(n,f) for n,f,_ in BC.ITEMS+DH.ITEMS]+[(k,v[0]) for k,v in rig.R.items() if k.startswith("R0")]; tot=0
for n,f in items:
    if n in rig.FLOAT_OK: continue
    b,own,_=rig.prep(n,f,*( (rig.R[n][1],rig.R[n][2]) if n in rig.R else ([("all",None,(0,0,0),None)],None) )); out,G,size=rig.clusters(b,own)
    for p,c in out.items():
        for cc in c[1:]: tot+=1; k=max(cc); print(n,p,len(cc),((G[k][0]+G[k][1])/2).round(3).tolist(),sorted({b.names[m] for m,q in zip(b.m,b.chunk) if q in cc})[:3])
print("뜬 조각",tot)
