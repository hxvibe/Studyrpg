import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import rig
bad=0; n=0; add=0
for k,(fn,parts,clips) in rig.R.items():
    if k in rig.NOJOINT: continue
    b,own,np_=rig.prep(k,fn,parts,clips); P={p[0]:p for p in np_}; C=clips([tuple(p) for p in np_])[0]
    for pn,par,pv,_ in np_:
        if (k,pn) not in rig.JOINT: continue
        host=par or "body"; H=rig._hulls(b,own,host); w=rig.worst(H,pv,pn,host,par,pv,P[host][2],C); r=rig.JOINT[k,pn][1]; n+=1; add+=len(rig.JOINT[k,pn])>2
        if w[0]<.10*r: bad+=1; print("얕음",k,pn,"깊이(mm)",round(w[0]*1000,1),"굵기",round(r*1000,1),w[1])
print("검사한 관절",n,"둥근 관절로 바꾼 곳",add,"아직 얕은 곳",bad)
