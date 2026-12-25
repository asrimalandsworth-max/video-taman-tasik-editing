import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];W=S+"/w/";B=S+"/v8/";O=B+"o/"
def F(w,s): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf",s)
YEL=(255,208,40);NAVY=(14,28,72)
def run(c):
    p=subprocess.run(c,capture_output=True,text=True)
    if p.returncode: raise SystemExit(p.stderr[-1500:])
def label(big,small):
    im=Image.new("RGBA",(1080,1920));d=ImageDraw.Draw(im);f=F("Black",66 if len(big)<24 else 54);g=F("SemiBold",40)
    w=max(d.textlength(big,f),d.textlength(small,g))+92;x=(1080-w)/2;y=210
    d.rounded_rectangle([x,y,x+w,y+184],26,fill=NAVY+(225,));d.rounded_rectangle([x,y+30,x+10,y+154],5,fill=YEL)
    d.text((540,y+62),big,font=f,fill=YEL,anchor="mm");d.text((540,y+134),small,font=g,fill="white",anchor="mm");return im
def cap(t):
    im=Image.new("RGBA",(1080,1920));d=ImageDraw.Draw(im);f=F("ExtraBold",60)
    ls=t.split("|")
    for i,l in enumerate(ls):
        assert d.textlength(l,f)<860,l
        d.text((540,1400+i*78-(len(ls)-1)*39),l,font=f,fill="white",stroke_width=7,stroke_fill="black",anchor="mm")
    return im
def endcard():
    im=Image.new("RGBA",(1080,1920));d=ImageDraw.Draw(im)
    def c(y,t,w,s,col="white"):
        assert d.textlength(t,F(w,s))<960,t
        d.text((540,y),t,font=F(w,s),fill=col,anchor="mm")
    c(330,"END LOT",  "Black",140,YEL);c(445,"Taman Tasik Utama, Ayer Keroh","Bold",58)
    c(525,"Single Storey Terrace  •  Leasehold  •  Bumi Lot","SemiBold",38)
    d.rounded_rectangle([110,610,970,1080],34,fill=NAVY+(225,))
    c(672,"FULLY FURNISHED","Black",44,YEL)
    for i,(l,rr) in enumerate([("Sofa kayu jati","Meja + 6 kerusi"),("2 Katil Queen + tilam","Katil Single + tilam"),("Peti ais","Mesin basuh"),("Water heater","")]):
        for x,s in((160,l),(560,rr)):
            if s:
                y=755+i*80;d.ellipse([x,y-8,x+16,y+8],fill=YEL);d.text((x+32,y),s,font=F("SemiBold",36),fill="white",anchor="lm")
    c(1165,"WhatsApp untuk harga & viewing","Bold",50)
    d.rounded_rectangle([150,1220,930,1360],70,fill=(24,160,84));c(1290,"019-419 9004","Black",88)
    c(1430,"Ir Asrima Hartanah","ExtraBold",56);return im


Q="Peti ais & mesin basuh termasuk"
# clip, source start, source length, wall start; wall 0 = start of the voice over
X=[(8,.1,3.62,0,"RUANG TAMU","Sofa kayu jati termasuk"),(12,0,2.9,3.62,"RUANG MAKAN","Meja kayu jati + 6 kerusi"),(9,0,1.7,8.22,"BILIK TIDUR 1","Katil Queen + tilam termasuk"),(13,.2,1.7,9.92,"BILIK TIDUR 2","Katil Queen + tilam termasuk"),(11,.03,2.0,11.62,"BILIK TIDUR 3","Katil Single + tilam termasuk"),(12,3.4,3.7,13.92,"DAPUR",Q),(9,3.05,1.45,17.62,"BILIK AIR 1","Water heater termasuk"),(10,5.2,1.6,19.4,"BILIK AIR 2","2 bilik air semuanya"),(8,5.9,2.1,21.04,"MASUK CUCI KAKI JE","Bawa baju je"),(2,36,2.9,23.14,None,None)]
END=28.2
P=[(0,3.42,0),(3.6,7.95,3.62),(9.3,14.75,8.22),(16.3,18.72,13.92),(18.85,25.3,16.49),(25.75,27.3,23.3)]
C=[(.05,3.1,"Owner akan tinggalkan|sofa kayu jati"),(3.75,7.8,"Meja makan kayu jati|dengan 6 kerusi"),(9.35,12.6,"Katil 2 Queen|berserta tilam"),(12.6,14.7,"dan single bed|berserta tilam"),(16.35,18.65,"Peti ais dan|mesin basuh"),(18.87,20.35,"Okay, kepada siapa|yang berminat"),(20.35,23.3,"Memang bayar ni, akan|masuk cuci kaki je"),(23.3,25.25,"Bawa baju je")]
def wall(t):
    for a,b,w in P:
        if a<=t<=b: return w+t-a
    raise SystemExit(t)
C=[(wall(a),wall(b),t) for a,b,t in C]
cuts=[round(x[3]*30) for x in X]+[round(END*30)]
def seg(k):
    c,a,l,w,x,y=X[k];n=cuts[k+1]-cuts[k];end=x is None;sl=max(1,(n+1)/30/l)
    vf=f"setpts={sl}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,unsharp=5:5:0.5:3:3:0,eq=contrast=1.03:saturation=1.08"+(",gblur=sigma=14,eq=brightness=-0.16" if end else "")
    ov=[(endcard(),0,9999)] if end else [(label(x,y),0,9999)]+[(cap(t),p*30-cuts[k],q*30-cuts[k]) for p,q,t in C if q*30>cuts[k] and p*30<cuts[k+1]]
    inp=["-ss",str(a),"-i",(S+"/w5/2.mp4" if c==2 else f"{W}{c}.mp4")];fc=f"[0:v]{vf}[y0]"
    for i,(im,p,q) in enumerate(ov):
        f=f"{O}{k:02d}_{i:02d}.png";im.save(f);inp+=["-i",f]
        fc+=f";[y{i}][{i+1}:v]overlay=enable='gte(n,{round(p)})*lt(n,{round(q)})'[y{i+1}]"
    run(["ffmpeg","-v","error","-y","-threads","2",*inp,"-filter_complex",fc,"-map",f"[y{len(ov)}]","-an","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-video_track_timescale","30000",f"{B}s{k:02d}.mp4"])
R=range(len(X))
def voice():
    ns=(cuts[-1])*1600
    run(["ffmpeg","-v","error","-y","-i",B+"vo.wav","-af","aformat=channel_layouts=stereo,highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000",B+"n.wav"])
    fc="".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.04}:d=0.04,adelay={round(w*1000)}:all=1[p{i}];" for i,(a,b,w) in enumerate(P))
    fc+="".join(f"[p{i}]" for i in range(len(P)))+f"amix=inputs={len(P)}:normalize=0:duration=longest,alimiter=limit=0.84:level=0,apad=whole_len={ns},atrim=end_sample={ns}[o]"
    run(["ffmpeg","-v","error","-y","-i",B+"n.wav","-filter_complex",fc,"-map","[o]",B+"a.wav"])
with ThreadPoolExecutor(4) as e: list(e.map(seg,R))
voice()
b7=S+"/b7/"
open(B+"s.txt","w").write("".join(f"file '{b7}s{k:02d}.mp4'\n" for k in range(8))+"".join(f"file '{B}s{k:02d}.mp4'\n" for k in R))
open(B+"a.txt","w").write("".join(f"file '{b7}a{k:02d}.wav'\n" for k in range(8))+f"file '{B}a.wav'\n")
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",B+"s.txt","-f","concat","-safe","0","-i",B+"a.txt","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[2]])
