"""공용 도구: build_a의 부품 함수에 색과 자주 쓰는 모양을 더한다."""
import random, bpy
from math import pi, sin, cos, sqrt, radians
from mathutils import Matrix as M, Vector as V
import build_a as A
from build_a import B, T

A.PAL.update({
 "leaf":("6FBF4B",.9,0),"leaf_dark":("3F8F4A",.9,0),"lime":("B7E35A",.85,0),"mint":("5ED3B8",.8,0),"bark":("2F6B66",.95,0),"bark_dark":("1F4A4C",.95,0),
 "glow_teal":("35E0C8",.5,1),"glow_lime":("A8F040",.5,1),"green":("4E9A5B",.9,0),
 "purple":("6A4B9C",.85,0),"purple_dark":("3F2E66",.9,0),"violet":("9B7BD0",.9,0),"glow_yellow":("FFDD33",.5,1),"glow_red":("FF4438",.5,1),"red":("D9483B",.8,0),"blue":("3F78D6",.8,0),
 "bronze":("9C7040",.55,0),"bronze_dark":("6A4A2C",.6,0),"patina":("5FA08A",.8,0),"clay":("C46A45",.95,0),"clay_dark":("96492E",.95,0),"brown":("8A6748",.9,0),
 "navy":("33448A",.8,0),"navy_dark":("1C2654",.85,0),"silver":("C9D1DC",.4,0),"silver_dark":("8D98A8",.5,0),"mirror":("DCEBF7",.15,.12),"glow_sky":("6FBCFF",.5,1),
 "paper":("F6EBD2",.95,0),"paper_dark":("DCC9A0",.95,0),"skin":("F0CDB0",.9,0),"hair":("D5D8DE",.9,0),"coat":("6B7080",.95,0),"coat_dark":("474B59",.95,0),
 "wood_light":("A9713F",.9,0),"cork":("C99A63",1,0),"leather":("7B4A2E",.85,0),"glow_violet":("B070FF",.5,1),
 "glass":("CFEFF5",.1,0,.28),"glass_amber":("FFB04A",.15,.2,.5),"glass_blue":("3C5FB8",.2,.1,.6)})

def cyl(b,r,h,seg,n,t=None,r2=None): b.lathe([(0,0),(r,0),(r if r2 is None else r2,h),(0,h)],seg,n,t)
def cone(b,r,h,seg,n,t=None): b.lathe([(0,0),(r,0),(0,h)],seg,n,t)
def ring(b,R,w,h,seg,n,t=None): b.lathe([(R-w,-h/2),(R,-h/2),(R,h/2),(R-w,h/2),(R-w,-h/2)],seg,n,t)
def leaf(b,L,w,n,t=None,fold=.25): b.add([(0,0,0),(w,L*.42,w*fold),(0,L,0),(-w,L*.42,w*fold)],[[0,1,2],[0,2,3]],n,t)
def eyes(b,h,dx,y,z,r,c="black",yaw=22,flat=.5):
    for s in (-1,1):
        e=h@T(x=s*dx,y=y,z=z,rz=s*yaw); b.ball((r,r*flat,r*1.25),c,e,1); b.ball((r*.34,r*.25,r*.36),"white",e@T(x=-r*.28,y=-r*flat*.92,z=r*.45),1)
def legs(b,pts,r,h,n,foot,seg=6):
    for x,y in pts: b.lathe([(0,0),(r*1.1,0),(r*1.1,h*.25),(r*.9,h*.3),(r*1.1,h),(0,h*1.08)],seg,[foot,foot,foot,n,n],T(x=x,y=y))
def star(R,r,n,a0=90): return [((R if i%2==0 else r)*cos(radians(a0+180/n*i)),(R if i%2==0 else r)*sin(radians(a0+180/n*i))) for i in range(2*n)]
def rect(w,h,c=0):
    x,y=w/2,h/2
    return [(-x+c,-y),(x-c,-y),(x,-y+c),(x,y-c),(x-c,y),(-x+c,y),(-x,y-c),(-x,-y+c)] if c else [(-x,-y),(x,-y),(x,y),(-x,y)]
def frame(b,w,h,t,d,n,tr=None,bev=0):
    tr=tr or M()
    for s in (-1,1):
        b.box((t,d,h),n,tr@T(x=s*(w-t)/2),bev); b.box((w-2*t,d,t),n,tr@T(z=s*(h-t)/2),bev)
def dial(b,R,d,seg,rim,face,mark,t,marks=12,back="brass_dark"):
    """정면(-Y)을 보는 빈 시계판. t의 원점이 판 가운데, 뒷면은 y=0."""
    b.lathe([(0,0),(R*.94,0),(R,d*.25),(R,d*.75),(R*.94,d),(R*.82,d),(R*.80,d*.8),(0,d*.8)],seg,[back,back,rim,rim,rim,mark,face],t@T(rx=90))
    for i in range(marks):
        a=radians(360/marks*i); k=i%3==0; b.box((R*.05,d*.12,R*(.15 if k else .08)),mark,t@T(x=R*.66*sin(a),y=-d*.84,z=R*.66*cos(a),ry=360/marks*i))
def hand(b,L,w,d,n,n2,t):
    b.plate([(-w*.5,-L*.12),(w*.5,-L*.12),(w*.42,L*.70),(w*1.2,L*.72),(0,L),(-w*1.2,L*.72),(-w*.42,L*.70)],d,n,t@T(rx=90))
    b.box((w*.22,d*.3,L*.62),n2,t@T(y=-d*.58,z=L*.36)); cyl(b,w*1.0,d*1.5,10,n,t@T(y=d*.5,rx=90))

def build(items, scene, coll, cols=6, gap=.35):
    sc=bpy.data.scenes.get(scene) or bpy.data.scenes.new(scene)
    col=bpy.data.collections.get(coll)
    if not col: col=bpy.data.collections.new(coll); sc.collection.children.link(col)
    for o in list(col.objects): bpy.data.objects.remove(o,do_unlink=True)
    info={}; x=0
    for n,f,lim in items:
        random.seed(n); b=B(); f(b); o=b.make(n,col,(0,0,0)); w=o.dimensions.x; o.location.x=x+w/2; x+=w+gap
        info[n]=(len(o.data.polygons),lim,[round(v*100,1) for v in o.dimensions],len(o.data.materials))
    return sc,col,info
