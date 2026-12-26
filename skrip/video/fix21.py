import subprocess,cv2,numpy as np
p=subprocess.Popen(["ffmpeg","-v","error","-i","tr/c/4021.mp4","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","tr/a/4021f.mp4"],stdin=subprocess.PIPE)
B={0:(665,1286),1:(643,1284),2:(618,1280)};i=0
while True:
    r=p.stdout.read(1080*1920*3)
    if len(r)<1080*1920*3: break
    if i in B:
        f=np.frombuffer(r,np.uint8).reshape(1920,1080,3).copy();x,y=B[i];a=f[y:y+72,x:x+104]
        f[y:y+72,x:x+104]=cv2.GaussianBlur(cv2.resize(cv2.resize(a,(4,2),interpolation=cv2.INTER_AREA),(104,72)),(0,0),4);r=f.tobytes()
    w.stdin.write(r);i+=1
w.stdin.close();w.wait();print(i)
