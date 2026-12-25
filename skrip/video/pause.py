import sys,subprocess,numpy as np
for i in sys.argv[2:]:
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{sys.argv[1]}/{i}.mp4","-ac","1","-ar","16000","-af","highpass=f=150","-f","f32le","-"],capture_output=True).stdout,dtype=np.float32)
    n=len(a)//320; e=20*np.log10(np.sqrt((a[:n*320].reshape(n,320)**2).mean(1))+1e-6)
    t=np.percentile(e,75)-14; q=e<t; out=[];k=0
    while k<n:
        if q[k]:
            j=k
            while j<n and q[j]: j+=1
            if j-k>=6: out.append(f"{k*.02:.2f}-{j*.02:.2f}")
            k=j
        else: k+=1
    print(i,*out)
