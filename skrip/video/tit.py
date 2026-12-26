# sisip video "TIT" (jalur warna + bunyi) selepas hook. guna: tit.py <S> <tit.mp4> <keluar.mp4>
import sys,subprocess
S,T,O=sys.argv[1:];B=S+"/tr/b2/";r=lambda a:subprocess.run(a,check=True)
r(["ffmpeg","-v","error","-y","-i",T,"-vf","scale=1080:1920:flags=lanczos,setsar=1,fps=30","-frames:v","36","-an","-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-video_track_timescale","30000",B+"tit.mp4"])
r(["ffmpeg","-v","error","-y","-i",T,"-vn","-af","aresample=48000,aformat=channel_layouts=stereo,volume=-7dB,apad=whole_len=57600,atrim=end_sample=57600",B+"tit.wav"])
for m,x in(("s","mp4"),("a","wav")):
    f=[f"{m}{k:02d}.{x}" for k in range(16)];f.insert(1,"tit."+x);open(B+m+"3.txt","w").write("".join(f"file '{i}'\n" for i in f))
r(["ffmpeg","-v","error","-y","-f","concat","-i",B+"s3.txt","-f","concat","-i",B+"a3.txt","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",O])
