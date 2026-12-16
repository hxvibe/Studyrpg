"""게임 소리를 만든다. 악기는 FluidR3 GM 녹음 샘플, 효과음은 여러 층의 물리적 소리를 겹쳐 합성한다."""
import os, re, sys, base64, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR=44100; rng=np.random.default_rng(7); SF=os.environ.get("SF","soundfont")   # FluidR3_GM의 악기별 -mp3.js 파일을 넣은 폴더; OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
NAMES=["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"]; lib={}
def sample(inst,midi):
    k=(inst,midi)
    if k not in lib:
        if inst not in lib: lib[inst]=dict(re.findall(r'"([A-G]b?\d)":\s*"data:audio/mp3;base64,([^"]+)"',open(f"{SF}/{inst}.js").read()))
        d=base64.b64decode(lib[inst][f"{NAMES[midi%12]}{midi//12-1}"]); p=subprocess.run(["ffmpeg","-v","error","-i","pipe:0","-f","f32le","-ac","2","-ar",str(SR),"pipe:1"],input=d,capture_output=True).stdout
        x=np.frombuffer(p,np.float32).reshape(-1,2).astype(np.float64); s=np.argmax(np.abs(x).max(1)>.004); lib[k]=x[max(0,s-40):]
    return lib[k]
def n2m(s): m=re.match(r"([A-G])([#b]?)(\d)",s); return {"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}[m[1]]+{"#":1,"b":-1,"":0}[m[2]]+12*(int(m[3])+1)
def secs(t): return int(t*SR)
def fade(x,a=.003,r=.03):
    n=len(x); e=np.ones(n); i=min(n,secs(a)); e[:i]=np.linspace(0,1,i); j=min(n,secs(r)); e[-j:]*=np.linspace(1,0,j)**1.5; return x*(e[:,None] if x.ndim>1 else e)
def put(buf,x,t,g=1,pan=0):
    if x.ndim==1: x=np.stack([x,x],1)
    i=secs(t); n=min(len(x),len(buf)-i)
    if n>0: buf[i:i+n]+=x[:n]*g*np.array([min(1,1-pan),min(1,1+pan)])
def note(buf,inst,m,t,dur,g=1,pan=0,a=.004,r=.18):
    if isinstance(m,str): m=n2m(m)
    x=sample(inst,m); n=secs(dur+r)
    if inst in("string_ensemble_1","cello","contrabass","choir_aahs","french_horn","pan_flute","flute","oboe","shanai") and n>len(x)*.8:   # 긴 음은 겹쳐 이어 붙인다
        L=len(x); body=x[int(L*.18):int(L*.62)]; h=len(body)//2; w=np.sin(np.linspace(0,np.pi,len(body)))[:,None]**2; y=np.zeros((n+len(body),2)); hd=x[:int(L*.40)].copy(); q=int(L*.12); hd[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]**2; y[:len(hd)]+=hd; p=len(hd)-q-int(h*.5)
        while p<n:
            k=w if p>len(hd) else np.minimum(1,w*1.15); y[p:p+len(body)]+=body*k; p+=h
        x=y
    put(buf,fade(x[:n].copy(),a,r),t,g,pan)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[max(20,lo),min(hi,SR*.48)],"band",fs=SR,output="sos"),x,axis=0)
def lp(x,f,o=2): return sosfilt(butter(o,f,"low",fs=SR,output="sos"),x,axis=0)
def hp(x,f,o=2): return sosfilt(butter(o,f,"high",fs=SR,output="sos"),x,axis=0)
def N(d): return rng.standard_normal(secs(d))
def T_(d): return np.arange(secs(d))/SR
def dec(d,tau): return np.exp(-T_(d)/tau)
def modal(d,fs,taus,amps): t=T_(d); return sum(a*np.sin(2*np.pi*f*t+rng.uniform(0,6.28))*np.exp(-t/u) for f,u,a in zip(fs,taus,amps))
def ir(d,bright=6000,pre=.012,er=7):
    x=np.stack([N(d),N(d)],1)*np.exp(-T_(d)/(d*.19))[:,None]; x=lp(x,bright); x/=np.sqrt((x**2).sum(0)); p=np.zeros((secs(pre),2)); e=np.zeros((secs(.08),2));
    for _ in range(er): i=rng.integers(secs(.004),secs(.075)); e[i]+=rng.uniform(.1,.35,2)*rng.choice([-1,1],2)
    y=np.vstack([p,x]); y[:len(e)]+=e*.5; return y
HALL=ir(2.6,5200,.022); ROOM=ir(.55,7000,.005); OPEN=ir(1.7,2600,.045,4)
def verb(x,h,w):
    if x.ndim==1: x=np.stack([x,x],1)
    y=np.stack([fftconvolve(x[:,c],h[:,c]) for c in(0,1)],1)*w; y[:len(x)]+=x; return y
def warp(x,k=1.4): return np.tanh(x*k)/np.tanh(k)
def save(name,x,peak=.89,rate="112k",tail=True):
    if x.ndim==1: x=np.stack([x,x],1)
    if tail:
        e=np.abs(x).max(1); k=np.nonzero(e>e.max()*.0016)[0]; x=fade(x[:min(len(x),k[-1]+secs(.05))],.0005,.06)
    x=x/np.abs(x).max()*peak; subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","pipe:0","-b:a",rate,f"{OUT}/{name}.mp3"],input=x.astype(np.float32).tobytes(),check=True)
    sp=np.abs(np.fft.rfft(x[:,0]))**2; f=np.fft.rfftfreq(len(x),1/SR); print(f"{name:10} {len(x)/SR:5.2f}s  중심 {int((sp*f).sum()/sp.sum()):5}Hz  rms {20*np.log10(np.sqrt((x**2).mean())):.1f}dB")
def grains(d,n,f0,f1,tau,shape=1.0,amp=1):   # 잔돌, 모래알
    y=np.zeros(secs(d)+secs(.3))
    for _ in range(n):
        t=rng.random()**shape*d; f=np.exp(rng.uniform(np.log(f0),np.log(f1))); g=modal(.12,[f,f*1.63,f*2.41],[tau*rng.uniform(.5,1.4)]*3,[1,.5,.3])+bp(N(.12),f*.6,f*1.9)*dec(.12,tau*.5)*1.4; i=secs(t); y[i:i+len(g)]+=g*rng.uniform(.15,1)*amp*(1-t/d*.65)
    return y

# ── 효과음 ────────────────────────────────
def sfx():
    # 대포: 화약 터짐 + 저음 압력파 + 청동 포신 울림 + 들판 메아리
    d=1.7; t=T_(d); crack=hp(N(d),1400)*dec(d,.012)*1.5+bp(N(d),300,2600)*dec(d,.055)*1.6; boom=np.sin(2*np.pi*np.cumsum(34+88*np.exp(-t/.06))/SR)*np.exp(-t/.28)*2.3; body=lp(N(d),240)*dec(d,.24)*5.2; tube=modal(d,[212,341,587,906,1310],[.5,.36,.22,.14,.08],[.20,.16,.12,.08,.05]); roll=bp(N(d),60,420)*np.minimum(1,t/.12)*np.exp(-t/.5)*.8
    x=warp((crack+boom+body+roll)*.55,1.8)+tube*.35; y=verb(x,OPEN,.55); note(y,"taiko_drum",41,0,1.2,.9); save("fire",y,.95,"128k")
    # 날아가는 소리
    d=.9; t=T_(d); w=np.zeros(secs(d)); n=N(d)
    for f,a in((420,1),(760,.7),(1300,.35)): w+=bp(n,f*.7,f*1.35)*a
    save("whoosh",w*np.sin(np.pi*np.clip(t/d,0,1))**1.6*(1+.25*np.sin(2*np.pi*17*t)),.5)
    # 모래에 박힘
    d=.8; x=lp(N(d),520)*dec(d,.055)*3.4+np.sin(2*np.pi*np.cumsum(48+50*dec(d,.03))/SR)*dec(d,.09)*1.8; h=bp(N(d),1800,7500)*np.minimum(1,T_(d)/.03)*dec(d,.17)*.42; y=np.zeros(secs(1.2)); y[:len(x)]+=x+h; g=grains(.7,90,2600,8000,.006,.7,.16); y[:len(g)]+=g[:len(y)]; save("sand",verb(y,ROOM,.22),.8)
    # 돌에 부딪힘
    def rock(d,f,a=1): return (modal(d,[f,f*1.47,f*2.09,f*2.93,f*4.1],[.07,.05,.034,.022,.015],[1,.8,.6,.5,.35])+bp(N(d),f*.8,f*7)*dec(d,.018)*1.7+lp(N(d),200)*dec(d,.05)*2.4)*a
    y=np.zeros(secs(1.6)); put2=lambda y,x,t:y.__setitem__(slice(secs(t),secs(t)+len(x)),y[secs(t):secs(t)+len(x)]+x); put2(y,rock(.5,190,1.5),0); g=grains(1.0,46,700,3400,.014,1.5,.42); put2(y,g[:secs(1.2)],.03); save("stone",verb(warp(y*.7),ROOM,.35),.9)
    # 가시에 닿음: 쇠 부딪힘
    y=np.zeros(secs(1.3)); put2(y,modal(1.2,[1180,1873,2710,3390,4625,6100],[.34,.27,.2,.16,.1,.07],[1,.75,.6,.5,.35,.25])+hp(N(1.2),3000)*dec(1.2,.006)*2,0); put2(y,rock(.4,300,.9),0); save("spike",verb(y,ROOM,.35),.7)
    # 돌 껍질 깨짐: 금 가는 소리 → 파열 → 조각 떨어짐
    y=np.zeros(secs(2.6))
    for tt,f,a in((0,900,.35),(.05,1300,.3),(.10,760,.5),(.19,240,1.6),(.22,410,1.1),(.27,330,.8),(.36,520,.6),(.47,610,.5)): put2(y,rock(.4,f,a),tt)
    g=grains(1.5,130,900,5200,.012,1.6,.5); put2(y,g[:secs(1.7)],.2); put2(y,hp(N(.5),1500)*dec(.5,.05)*.9,.19); shell=verb(warp(y*.6),ROOM,.4); save("shell",shell,.9)
    # 깨어남: 하프 글리산도 + 첼레스타 + 합창
    y=np.zeros((secs(5),2)); sc=["D4","E4","F#4","A4","B4","D5","E5","F#5","A5","B5","D6","E6","F#6","A6"]
    for i,s in enumerate(sc): note(y,"orchestral_harp",s,.04*i+.0022*i*i,1.8,.50+.02*i,-.3+.05*i)
    for i,s in enumerate(("D6","A6","F#6","D7")): note(y,"celesta",s,.72+.13*i,1.6,.6,.2)
    for s,p in(("D4",-.3),("A4",0),("F#5",.3)): note(y,"choir_aahs",s,.30,1.7,.30,p,a=.35,r=1.0)
    note(y,"tinkle_bell","A6",.74,1.6,.25,.3); save("wake",verb(y,HALL,.5),.85)
    # 스테이지 성공: 짧은 팡파르
    y=np.zeros((secs(5.2),2)); q=.17
    for tt,ch,du in((0,("D4","A4"),q*.9),(q,("D4","A4"),q*.9),(q*2,("D4","A4"),q*.9),(q*3,("F4","Bb4","D5"),q*2.7),(q*6,("G4","C5","E5"),q*2.7),(q*9,("A4","D5","F#5"),1.5)):
        for i,s in enumerate(ch): note(y,"french_horn",s,tt,du,.55,-.25+.2*i,r=.3 if du<1 else .9); note(y,"string_ensemble_1",s,tt,du,.22,.25-.2*i,a=.02,r=.5)
    for tt,m in((0,"D3"),(q*3,"Bb2"),(q*6,"C3"),(q*9,"D3")): note(y,"timpani",m,tt,1.5,.8)
    for i,s in enumerate(("D5","F#5","A5","D6","F#6","A6","D7")): note(y,"orchestral_harp",s,q*9+.05*i,2,.35,.2);
    note(y,"tubular_bells","D5",q*9,2.4,.3); save("clear",verb(y,HALL,.42),.85)
    # 별 세 개
    for i,s in enumerate((("D6","A6"),("F#6","D7"),("A6","F#7"))):
        y=np.zeros((secs(2.4),2)); [note(y,"celesta",k,.05*j,1.4,.8) for j,k in enumerate(s)]; note(y,"tinkle_bell",s[0],.02,1.4,.35); save(f"star{i+1}",verb(y,HALL,.35),.6)
    # 고리 통과
    y=np.zeros((secs(2.6),2)); note(y,"tubular_bells","A5",0,1.8,.8); note(y,"celesta","E7",.04,1.2,.4); save("ring",verb(y,HALL,.35),.65)
    # 빗나감: 낮은 하프 두 음. 혼내는 소리가 아니라 '다시'라는 느낌
    y=np.zeros((secs(2.4),2)); note(y,"orchestral_harp","A3",0,1.2,.8); note(y,"orchestral_harp","G3",.20,1.6,.7); note(y,"cello","D3",.2,.6,.22,a=.08,r=.6); save("miss",verb(y,HALL,.35),.55)
    # 퀘스트 시작
    y=np.zeros((secs(3.2),2)); [note(y,"dulcimer",s,.085*i,1.4,.6,-.2+.1*i) for i,s in enumerate(("D4","A4","D5","Eb5","D5"))]; note(y,"taiko_drum",38,0,1.2,.7); note(y,"taiko_drum",38,.42,1.2,.9); save("quest",verb(y,HALL,.4),.75)
    # 톱니 한 칸 (조준점을 끌 때)
    for i,f in enumerate((1.0,1.06,.95)):
        d=.12; x=modal(d,[2150*f,3480*f,5230*f,7100*f],[.016,.011,.008,.005],[1,.7,.5,.3])+hp(N(d),2500)*dec(d,.002)*2.4; y=np.zeros(secs(.16)); put2(y,x*.5,0); put2(y,(x+modal(d,[640*f],[.02],[.8]))[:secs(.12)],.016); save(f"tick{i+1}",verb(y,ROOM,.12),.42)
    # 잡기: 놋쇠 걸쇠,  누르기: 나무 단추와 놋쇠,  책장
    y=np.zeros(secs(.5)); put2(y,modal(.4,[980,1560,2440,3700],[.07,.05,.035,.02],[1,.7,.5,.3])+hp(N(.4),2000)*dec(.4,.003)*2,0); put2(y,modal(.3,[1320,2100],[.05,.03],[.6,.4]),.05); save("grab",verb(y,ROOM,.2),.5)
    y=np.zeros(secs(.5)); put2(y,modal(.3,[310,520,870],[.03,.022,.015],[1,.7,.4])+lp(N(.3),900)*dec(.3,.008)*3,0); put2(y,modal(.3,[1900,2960],[.03,.02],[.25,.2]),.012); save("click",verb(y,ROOM,.2),.6)
    d=.62; t=T_(d); e=np.interp(t,[0,.05,.16,.22,.34,.40,.50,d],[0,.35,.9,.5,.8,1,.25,0]); x=(bp(N(d),900,5200)*.8+hp(N(d),5000)*.35)*e*(1+.5*np.abs(np.sin(2*np.pi*23*t))); y=np.r_[x,np.zeros(secs(.2))]; put2(y,lp(N(.12),700)*dec(.12,.02)*1.6,.42); save("page",verb(y,ROOM,.15),.5)
    # 돌문이 열림: 돌 갈리는 소리 + 낮은 울림 + 합창
    d=3.2; t=T_(d); rough=np.interp(np.arange(secs(d)),np.linspace(0,secs(d),160),rng.random(160)); gr=(bp(N(d),90,520)*1.6+bp(N(d),700,2300)*.35)*(.35+.9*rough)*np.interp(t,[0,.3,2.3,2.6,d],[0,1,.9,.2,0]); rum=lp(N(d),90)*4.5*np.interp(t,[0,.5,2.4,d],[0,1,.8,0]); y=np.zeros((secs(5.2),2)); put(y,warp((gr+rum)*.5),0,.9)
    for k in(.0,2.45): put(y,rock(.5,120,1.5),k,.5)
    for s,p in(("D3",-.3),("A3",.2),("D4",0),("Eb4",.35)): note(y,"choir_aahs",s,.7,2.0,.28,p,a=.8,r=1.3)
    note(y,"timpani","D2",2.45,1.8,.8); save("door",verb(y,HALL,.45),.85,"128k")
    # 부엉이: 숨소리가 섞인 낮은 울음
    for k,seq in enumerate((((0,.16,410,385),(.23,.34,400,340)),((0,.12,430,420),(.17,.12,425,410),(.34,.36,415,335)),((0,.30,370,450),(.36,.14,440,400)))):
        y=np.zeros(secs(1.0))
        for tt,du,f0,f1 in seq:
            t=T_(du); f=f0+(f1-f0)*(t/du)**1.4+5*np.sin(2*np.pi*6*t); ph=2*np.pi*np.cumsum(f)/SR; e=np.sin(np.pi*np.clip(t/du,0,1))**.55; put2(y,(np.sin(ph)+.16*np.sin(2*ph)+.05*np.sin(3*ph)+bp(N(du),300,1100)*.10)*e,tt)
        save(f"hoot{k+1}",verb(y,ROOM,.45),.42)
    # 날갯짓
    y=np.zeros(secs(1.2))
    for i in range(4): d=.2; put2(y,bp(N(d),180,1500)*np.sin(np.pi*T_(d)/d)**2*(1-.15*i),.02+.24*i)
    save("flap",verb(y,ROOM,.2),.45)

# ── 배경 음악: 좌표 사막 (라단조 + 히자즈 음계) ──
def music():
    bpm=80; b=60/bpm; bars=16; L=bars*4*b; tail=5
    ch=[("D","F","A"),("D","F","A"),("G","Bb","D"),("A","C#","E"),("D","F","A"),("Bb","D","F"),("Eb","G","Bb"),("A","C#","E"),("D","F","A"),("F","A","C"),("C","E","G"),("G","Bb","D"),("Bb","D","F"),("G","Bb","D"),("A","C#","E"),("D","F#","A")]
    pc=lambda n:n2m(n+"0")%12
    def near(p,lo): m=lo+((p-lo)%12); return m
    S={k:np.zeros((secs(L+tail),2)) for k in("base","mid","lead")}
    hum=lambda s=.008:float(rng.normal(0,s))
    for i,c in enumerate(ch):
        t0=i*4*b; p=[pc(x) for x in c]; r,th,fi=near(p[0],38),near(p[1],50),near(p[2],50)
        note(S["base"],"contrabass",near(p[0],31),t0,3.7*b,.50,0,a=.06,r=.5); note(S["base"],"cello",near(p[2],45),t0,3.9*b,.26,-.3,a=.25,r=.7)
        for k,(m,pn) in enumerate(((near(p[0],57),-.45),(near(p[1],57),.1),(near(p[2],57),.45))): note(S["base"],"string_ensemble_1",m,t0,3.95*b,.17,pn,a=.6,r=1.0)
        A=[r+12,fi if fi>r+12 else fi+12,near(p[0],62),near(p[1],62),near(p[2],62),near(p[1],62),near(p[0],62),fi if fi>r+12 else fi+12]
        for k,m in enumerate(A): note(S["base"],"orchestral_harp",m,max(0,t0+k*b/2+hum()),1.6,(.42 if k%4==0 else .30)+hum(.03),.25 if k%2 else -.1)
        # 기타(우드 느낌)와 타악
        g=[(0,near(p[0],50),.6),(1.5,near(p[1],50),.4),(2,near(p[2],50),.5),(2.5,near(p[2],50)+1,.22),(2.75,near(p[2],50),.3),(3.5,near(p[0],62),.4)]
        for k,m,v in g: note(S["mid"],"acoustic_guitar_nylon",m,max(0,t0+k*b+hum()),1.1,v*.8,-.35)
        for k,v in((0,.75),(1.75,.35),(2.5,.6)): note(S["mid"],"taiko_drum",40,max(0,t0+k*b+hum(.005)),1.1,v*.75,.05)
        for k,v in((.5,.35),(1,.6),(1.5,.25),(2,.3),(3,.6),(3.25,.22),(3.5,.4),(3.75,.28)): note(S["mid"],"melodic_tom",74 if k in(1,3) else 69,max(0,t0+k*b+hum(.006)),.35,v*.42,.4)
        if i%4==3: [note(S["mid"],"taiko_drum",45+k,t0+(3+k*.25)*b,.8,.25+.12*k,.2) for k in range(4)]
    mel=[(0,1.5,"D5"),(1.5,.5,"E5"),(2,2,"F5"),(4,1,"E5"),(5,1,"D5"),(6,2,"A4"),(8,1.5,"Bb4"),(9.5,.5,"A4"),(10,1,"G4"),(11,1,"Bb4"),(12,3,"A4"),(16,1,"D5"),(17,1,"F5"),(18,1.5,"A5"),(19.5,.5,"G5"),(20,1.5,"F5"),(21.5,.5,"G5"),(22,2,"D5"),(24,1,"Eb5"),(25,1,"G5"),(26,1,"F5"),(27,.5,"Eb5"),(27.5,.5,"D5"),(28,1,"C#5"),(29,2.6,"A4")]
    for t,d,m in mel: note(S["lead"],"pan_flute",m,t*b+.01,d*b*.96,.62,.15,a=.04,r=.22)
    mel2=[(32,2,"A5"),(34,1,"G5"),(35,1,"F5"),(36,2,"C6"),(38,1,"A5"),(39,1,"F5"),(40,1.5,"G5"),(41.5,.5,"F5"),(42,2,"E5"),(44,1,"D5"),(45,1,"G5"),(46,2,"Bb5"),(48,1.5,"A5"),(49.5,.5,"G5"),(50,1,"F5"),(51,1,"D5"),(52,1.5,"G5"),(53.5,.5,"F5"),(54,1,"Eb5"),(55,1,"D5"),(56,1,"E5"),(57,1,"C#5"),(58,1,"E5"),(59,1,"G5"),(60,3.2,"F#5")]
    for t,d,m in mel2: note(S["lead"],"oboe",m,t*b+.01,d*b*.96,.42,-.12,a=.05,r=.25); note(S["lead"],"pan_flute",n2m(m)-12,t*b+.02,d*b*.96,.30,.25,a=.05,r=.25)
    for i in range(8,16):
        p=[pc(x) for x in ch[i]]; note(S["lead"],"french_horn",near(p[0],50),i*4*b,3.8*b,.26,.3,a=.2,r=.6); note(S["lead"],"choir_aahs",near(p[2],60),i*4*b,3.9*b,.15,-.2,a=.6,r=.9)
    G={"base":.36,"mid":.22,"lead":.40}; W={k:verb(v,HALL,G[k])[:secs(L+tail)] for k,v in S.items()}; n=secs(L); R={}
    for k,x in W.items(): y=x[:n].copy(); e=x[n:]; y[:len(e)]+=e; R[k]=y        # 꼬리를 앞에 겹쳐 이음매를 없앤다
    pk=np.abs(sum(R.values())).max(); pad=secs(.12)
    for k,y in R.items(): z=np.vstack([y[-pad:],y,y[:pad]])/pk*.9; m=np.abs(z).max(); save("bgm_"+k,z,m,"112k",tail=False)
    print("반복 길이",n/SR,"앞 여백",.12)
    # 바람: 사막의 낮은 바람
    d=16; t=T_(d+2); w=np.zeros((secs(d+2),2))
    for c in(0,1):
        for f,a in((170,1),(340,.6),(720,.28)): w[:,c]+=bp(N(d+2),f*.65,f*1.5)*a*(.55+.45*np.sin(2*np.pi*t/d*rng.integers(1,4)+rng.uniform(0,6)))
    x=secs(2); y=w[:secs(d)].copy(); k=np.linspace(0,1,x)[:,None]; y[:x]=y[:x]*np.sqrt(k)+w[secs(d):secs(d)+x]*np.sqrt(1-k); save("wind",np.vstack([y[-pad:],y,y[:pad]]),.35,"80k",tail=False)
sfx(); music()
