# kabur no plate: kesan setiap bingkai (30fps), sambung jejak, tulis klip baru
import sys,subprocess,numpy as np,cv2,warnings,logging
warnings.filterwarnings("ignore");cv2.setNumThreads(1)
from open_image_models import LicensePlateDetector
logging.disable(50)
W,c,out=sys.argv[1:4];WIN=[tuple(map(float,x.split("-"))) for x in sys.argv[4:]]
d=LicensePlateDetector(detection_model="yolo-v9-s-608-license-plate-end2end",conf_thresh=0.15)
def rd(): return subprocess.Popen(["ffmpeg","-v","error","-threads","1","-i",f"{W}/{c}.mp4","-vf","fps=30,scale=1080:1920","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
N=1080*1920*3;D={};p=rd();i=0
while True:
    r=p.stdout.read(N)
    if len(r)<N: break
    if any(a<=i/30<=b for a,b in WIN):
        f=np.frombuffer(r,np.uint8).reshape(1920,1080,3)[620:1700].copy()
        for q in d.predict(f):
            z=q.bounding_box;b=(z.x1,z.y1+620,z.x2,z.y2+620)
            if b[2]-b[0]<260 and b[3]-b[1]<190: D.setdefault(i,[]).append(np.array(b,float))
    i+=1
n=i;T=[]
for i in sorted(D):
    for b in D[i]:
        best=None
        for t in T:
            g=i-t[-1][0]
            if g<1 or g>9: continue
            v=(t[-1][1]-t[-2][1])/(t[-1][0]-t[-2][0]) if len(t)>1 else 0
            e=np.abs((t[-1][1]+v*g)[:2]-b[:2]).max()
            if e<70+15*g and (best is None or e<best[0]): best=(e,t)
        if best: best[1].append((i,b))
        else: T.append([(i,b)])
B={}
for t in T:
    k=[x[0] for x in t];A=np.array([x[1] for x in t])
    v0=(A[1]-A[0])/(k[1]-k[0]) if len(t)>1 else np.zeros(4);v1=(A[-1]-A[-2])/(k[-1]-k[-2]) if len(t)>1 else np.zeros(4)
    for j in range(k[0]-4,k[-1]+5):
        if j<k[0]: b=A[0]+v0*(j-k[0])
        elif j>k[-1]: b=A[-1]+v1*(j-k[-1])
        else: b=np.array([np.interp(j,k,A[:,m]) for m in range(4)])
        B.setdefault(j,[]).append(b)
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-threads","1","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
p=rd()
for i in range(n):
    f=np.frombuffer(p.stdout.read(N),np.uint8).reshape(1920,1080,3).copy()
    for b in B.get(i,[]):
        pw,ph=6+.12*abs(b[2]-b[0]),6+.15*abs(b[3]-b[1])
        x0,y0,x1,y1=[int(v) for v in(max(0,min(b[0],b[2])-pw),max(0,min(b[1],b[3])-ph),min(1080,max(b[0],b[2])+pw),min(1920,max(b[1],b[3])+ph))]
        if x1-x0<4 or y1-y0<4: continue
        r=f[y0:y1,x0:x1];s=cv2.resize(cv2.resize(r,(4,2),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0))
        f[y0:y1,x0:x1]=cv2.GaussianBlur(s,(0,0),4)
    w.stdin.write(f.tobytes())
w.stdin.close();w.wait();print(c,n,"bingkai, jejak",len(T),"bingkai dikabur",len(B),flush=True)
