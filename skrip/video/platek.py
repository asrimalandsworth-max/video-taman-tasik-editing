import cv2,numpy as np,subprocess,sys
S=sys.argv[1]
c=cv2.VideoCapture(S+'/kr/w/1.mp4');i=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',S+'/kr/b/c1.mp4'],stdin=subprocess.PIPE)
K=1080/900
P=[([0,.1,.2,.3,.4],[578,646,735,812,905],[165,172,178,181,186]),([0,.1,.2,.3,.4,.5,.6],[430,508,580,662,750,850,940],[148,150,156,159,170,168,170])]
while True:
    ok,f=c.read()
    if not ok: break
    if f.shape[0]<f.shape[1]: f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE)
    t=i/60
    for T,X,Y in P:
        if t>T[-1]+.02: continue
        x=np.interp(t,T,X)*K;y=780+np.interp(t,T,Y)*K
        x0,x1,y0,y1=[int(v) for v in(max(0,x-56),min(1080,x+56),y-28,y+28)]
        if x1-x0<4: continue
        r=f[y0:y1,x0:x1];f[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(cv2.resize(r,(5,3),interpolation=cv2.INTER_AREA),(r.shape[1],r.shape[0])),(0,0),5)
    p.stdin.write(f.tobytes());i+=1
p.stdin.close();p.wait();print(i,f.shape if f is not None else '')
