import cv2,numpy as np,sys,subprocess
S,clip=sys.argv[1:3]
# tracks: list of keyframe groups {t:(x0,y0,x1,y1)} y relative to 180 (clip2) / 100 (clip1); t0/t1 = extent
K={}
if clip=='1':
    OY=100;K={}
else:
    OY=180
    K['banner']=[(0,1.0,{0:(281,216,333,252),.5:(375,220,423,255)}),(4.2,5.3,{4.5:(318,205,360,235)}),
     (14.2,25.2,{14.5:(322,190,364,220),15:(221,195,273,226),16:(119,191,168,221),17:(54,185,103,218),17.5:(25,185,80,221),18:(0,183,58,219),18.5:(-20,174,29,214),19.5:(-14,168,35,212),20:(19,165,66,204),21:(78,166,128,205),22:(112,166,156,205),23:(100,164,144,204),24:(263,149,306,184),24.5:(389,141,433,182)}),
     (28.2,28.9,{28.5:(207,120,252,157)}),
     (33.3,42.5,{33.4:(428,174,490,212),34.4:(422,176,484,214),34.9:(428,178,490,217),35.4:(414,178,476,218),35.9:(415,178,477,218),36.4:(420,178,482,218),36.9:(424,176,486,214),37.4:(403,174,464,212),37.9:(366,174,426,213),38.4:(328,180,388,220),38.9:(304,184,364,224),39.4:(291,186,350,225),39.9:(290,186,350,224),40.4:(299,184,361,224),41.4:(331,182,394,225),41.9:(350,178,418,222)})]
    K['biru']=[(.9,2.0,{1:(72,322,128,342),1.5:(422,314,480,334)}),(3.4,4.25,{3.5:(424,308,476,330)}),(5.2,6.0,{5.5:(391,284,444,302)}),(12.8,14.15,{13:(354,285,402,303),13.5:(140,268,194,287)}),(25.2,27.2,{25.5:(109,184,133,194),26:(290,183,322,195),26.5:(172,193,197,203)}),(27.3,28.5,{27.5:(39,189,62,200),28:(46,177,72,188)})]
    K['merah']=[(0,1.3,{0:(27,249,96,268),.5:(125,256,186,274),1:(422,260,480,282)}),(3.8,5.6,{4:(255,240,311,261),4.5:(72,223,136,242),5:(221,239,278,258)}),(13.8,15.5,{14:(260,229,319,248),14.5:(69,221,129,240),15:(-38,228,22,247)}),
     (33.3,42.5,{33.4:(236,208,266,224),34.4:(229,206,258,224),35.4:(182,208,219,228),35.9:(172,212,212,230),36.4:(170,212,208,230),36.9:(156,208,210,228),37.4:(133,208,182,228),37.9:(92,208,142,228),38.4:(44,212,104,234),38.9:(8,215,68,240),39.4:(-8,217,52,240),39.9:(-7,217,53,240),40.4:(-6,217,54,240),40.9:(2,212,70,238),41.4:(3,212,83,238),41.9:(8,212,82,240)})]
cap=cv2.VideoCapture(f"{S}/w/{clip}.mp4");F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F];N=len(F);H,W=G[0].shape
cache={}
def step(i,j,c):
    # local similarity motion around box centre
    p=cv2.goodFeaturesToTrack(G[i],500,.01,7)
    if p is None: return np.eye(3)
    q,st,_=cv2.calcOpticalFlowPyrLK(G[i],G[j],p,None,winSize=(31,31),maxLevel=5)
    b,s2,_=cv2.calcOpticalFlowPyrLK(G[j],G[i],q,None,winSize=(31,31),maxLevel=5)
    good=(st.ravel()==1)&(s2.ravel()==1)&(np.linalg.norm((p-b).reshape(-1,2),axis=1)<1)
    p,q=p.reshape(-1,2)[good],q.reshape(-1,2)[good]
    d=np.linalg.norm(p-c,axis=1);n=d<200
    if n.sum()>=12: p,q=p[n],q[n]
    if len(p)<8: return None
    M,_=cv2.estimateAffinePartial2D(p,q,ransacReprojThreshold=2)
    return None if M is None else np.vstack([M,[0,0,1]])
def track(k,box,end):
    b=np.array(box,float).reshape(2,2);o={k:b.copy()};d=1 if end>k else -1;v=np.zeros(2)
    for i in range(k,end,d):
        M=step(i,i+d,np.clip(b.mean(0),0,[W,H]))
        if M is None: b=b+v
        else:
            c=b.mean(0);nb=(M[:2,:2]@b.T).T+M[:2,2];
            sc=np.clip(np.hypot(M[0,0],M[1,0]),.95,1.05);c2=M[:2,:2]@c+M[:2,2];v=c2-c;b=c2+(b-c)*sc
        o[i+d]=b.copy()
    return o
R={}
for name,gs in K.items():
    for t0,t1,ks in gs:
        a=max(0,int(t0*30));z=min(N-1,int(t1*30));fk=sorted((min(N-1,round(t*30)+7),(x0,y0+OY,x1,y1+OY)) for t,(x0,y0,x1,y1) in ks.items())
        pos={}
        pos.update(track(fk[0][0],fk[0][1],a));pos.update(track(fk[-1][0],fk[-1][1],z))
        for (k,b),(k2,b2) in zip(fk,fk[1:]):
            f=track(k,b,k2);r=track(k2,b2,k)
            for i in range(k,k2+1): w=(i-k)/(k2-k);pos[i]=f[i]*(1-w)+r[i]*w
            e=np.abs(f[k2].mean(0)-r[k2].mean(0)).max()
            if e>12: print(name,round(k/30,2),round(k2/30,2),"drift",round(e))
        for i,b in pos.items(): R.setdefault(i,[]).append((name,b))
if clip=='1':
    ks=[(0,282),(3,280),(6,287),(9,303),(12,318),(15,330)]
    for i in range(15): R[i]=[('banner',np.array([[np.interp(i,*zip(*ks))+6,338],[342,374]],float))]
if clip=='1':
    def man(name,ks,y0,y1):
        t=[k[0] for k in ks]
        for i in range(t[0],t[-1]+1): R.setdefault(i,[]).append((name,np.array([[np.interp(i,t,[k[1] for k in ks]),y0],[np.interp(i,t,[k[2] for k in ks]),y1]],float)))
    man('merah',[(205,458,470),(207,412,470),(209,367,470),(211,337,446),(213,312,408),(215,312,370),(218,312,322)],426,450)
    man('banner',[(205,-8,16),(207,-8,24),(209,-8,26),(211,-8,24),(212,-8,22)],368,412)
    man('merah',[(223,452,470),(225,436,470),(227,384,440),(229,329,392),(231,275,340)],428,454)
    man('merah',[(225,-6,10),(229,-6,24),(231,-6,24)],422,444)
dbg=len(sys.argv)>3
out=f"{S}/w5/{clip}{'d' if dbg else ''}.mp4"
P=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"{S}/w/{clip}.mp4","-map","0:v","-map","1:a","-c:a","copy","-c:v","libx264","-preset","veryfast","-crf","10","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    f=f.copy()
    if dbg: cv2.putText(f,str(i),(5,205),0,.7,(0,255,255),2)
    for name,b in R.get(i,[]):
        px,py=(7,6) if name=='banner' else (6,5)
        x0,y0=np.floor(b[0]-[px,py]).astype(int);x1,y1=np.ceil(b[1]+[px,py]).astype(int)
        x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if x1-x0<3 or y1-y0<3: continue
        if dbg: cv2.rectangle(f,(x0,y0),(x1,y1),{'banner':(0,255,0),'biru':(0,255,255),'merah':(255,0,255)}[name],1);continue
        r=f[y0:y1,x0:x1];h,w=r.shape[:2]
        s=cv2.resize(r,(max(2,w//14),max(2,h//14)),interpolation=cv2.INTER_AREA);bl=cv2.GaussianBlur(cv2.resize(s,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),3)
        m=np.zeros((h,w),np.float32);m[2:-2,2:-2]=1;m=cv2.GaussianBlur(m,(0,0),1.2)
        if name!='merah' and clip=='2':
            v=cv2.cvtColor(r,cv2.COLOR_BGR2HSV);k=((v[...,0]>=4)&(v[...,0]<=20)&(v[...,1]>65)&(v[...,2]>90)).astype(np.uint8)
            k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
            if k.mean()>.12: m*=1-cv2.GaussianBlur(k.astype(np.float32),(0,0),1)
        m=m[...,None]
        f[y0:y1,x0:x1]=(r*(1-m)+bl*m).astype(np.uint8)
    P.stdin.write(f.tobytes())
P.stdin.close();P.wait()
