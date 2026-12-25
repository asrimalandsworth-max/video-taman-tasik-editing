import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];W=S+"/w/";B=S+"/b7/";O=B+"o/"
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
    for i,(l,rr) in enumerate([("Sofa kayu jati","Meja makan"),("Katil Queen + tilam","Katil Single + tilam"),("Peti ais","Mesin basuh"),("Water heater","")]):
        for x,s in((160,l),(560,rr)):
            if s:
                y=755+i*80;d.ellipse([x,y-8,x+16,y+8],fill=YEL);d.text((x+32,y),s,font=F("SemiBold",36),fill="white",anchor="lm")
    c(1165,"WhatsApp untuk harga & viewing","Bold",50)
    d.rounded_rectangle([150,1220,930,1360],70,fill=(24,160,84));c(1290,"019-419 9004","Black",88)
    c(1430,"Ir Asrima Hartanah","ExtraBold",56);return im

Q="Peti ais & mesin basuh termasuk"
# clip,start,end,slow,labels[(a,b,big,small)],captions[(a,b,text)]  (all times = source clip time)
X=[
(1,0,7.62,1,[(0,99,"END LOT  •  FULLY FURNISHED","Taman Tasik Utama, Ayer Keroh")],[(0,1.02,"Kejap, kejap guys!"),(1.02,2.88,"Ada satu listing|menarik tau"),(2.88,4.95,"Kat Taman Tasik Utama,|end lot"),(4.95,6.4,"Harga murah"),(6.4,7.62,"Lepas tu facing open")]),
(2,0,28.82,1,[(0,9.4,"LOKASI STRATEGIK","Depan pusat servis Honda"),(9.4,14.4,"LOKASI STRATEGIK","Depan jalan utama"),(14.4,99,"END LOT","Parking luas untuk tetamu")],[(0,1.3,"Saya nak jual"),(1.4,3.6,"Ni pusat servis Honda"),(3.9,5.5,"Ni rumah saya nak jual"),(5.6,7.2,"Ini pusat servis Honda"),(7.2,9.3,"Apa lagi?|Menarik sangat kan"),(9.4,11.75,"Rumah ni lokasi|sangat strategik"),(11.75,14.3,"Tengok tu,|depan jalan utama"),(14.45,16.85,"Yang menariknya,|rumah ni end lot"),(16.85,18.6,"Korang tahu kan|rumah end lot ni"),(18.6,22.9,"Sangat sesuai lah|kalau kata duduk"),(22.9,25.8,"Sebab parking, korang|ada sedara mara"),(25.8,28.8,"Depan boleh parking,|depan rumah boleh parking")]),
(2,33.4,42.46,1,[(0,99,"RUMAH TERJAGA","Siap awning di depan")],[(33.4,36.8,"Rumah memang|terjaga sangat"),(36.9,39.45,"Macam rumah baru"),(39.5,41.1,"Dah siap"),(41.2,42.46,"Awning depan lagi")]),
(3,0,19.87,1,[(0,9,"KAWASAN TENANG","Suasana belakang rumah"),(9,99,"KEJIRANAN TENANG","Jiran-jiran pun bagus")],[(0,2.8,"Tengok suasana|kat belakang"),(2.8,3.84,"Memang tenang kan?"),(3.84,6.4,"Jangan risau, siapa|yang beli rumah ni"),(6.4,9,"area ni sangat tenang"),(9,12.1,"Jiran-jiran dia pun|dalam keadaan tenang"),(12.3,17.4,"Tak ada macam masalah|parking ke apa ke"),(17.4,19.87,"Mentaliti sangat|bagus lah")]),
(4,10.75,25.05,1,[(0,20.7,"PARKING 2 KERETA","Porch berbumbung"),(20.7,99,"3 BILIK  •  2 BILIK AIR","Single Storey Terrace")],[(10.85,12.2,"You all tengok ni"),(12.3,15.5,"Area sini, parking dia|boleh masuk"),(15.5,18.2,"dua biji kereta lah"),(18.6,20.6,"Parking berbumbung"),(20.85,23.2,"3 bilik, 2 bilik air"),(23.65,25.05,"Jom saya bawa|masuk rumah")]),
(5,0,16.7,1,[(0,5.25,"22 x 70","Leasehold  •  Bumi Lot"),(5.25,12.6,"PARKING 2 KERETA","Porch berbumbung"),(12.6,99,"DEPAN JALAN RAYA","Lokasi strategik")],[(0.1,1.1,"Masuk rumah ni"),(1.3,5.2,"Rumah ni berkeluasan|22x70 tau, leasehold"),(5.6,9.4,"Boleh parking kat depan ni|dua biji kereta"),(9.5,10.55,"Berbumbung lagi"),(10.55,11.9,"Tak kena panas hujan"),(13.2,14.3,"Tengok tu"),(14.3,16.6,"Depan menghadap|jalan raya")]),
(6,0,13.4,1,[(0,1.7,"JOM MASUK","Tengok dalam rumah"),(1.7,9.7,"RUANG TAMU","Sofa kayu jati termasuk"),(9.7,99,"MACAM BARU","Rumah terjaga")],[(0.1,2.1,"Jom saya bawa masuk,|you all tengok"),(2.8,3.75,"Kediaman ni"),(4.5,7.4,"Okay, living area dia"),(7.6,9.6,"Eh, tengok ni!|Cantik sangat-sangat"),(9.75,13.4,"Memang nampak macam|baru beli kan")]),
(7,0,10.9,1,[(0,4.85,"RUANG MAKAN","Meja makan termasuk"),(4.85,99,"DAPUR",Q)],[(0.2,3.1,"Rumah ni korang masuk|tak payah buat apa lagi"),(3.3,5.55,"Ni dining area"),(5.7,7.0,"Yang ni dapur"),(7.35,10.8,"Dah ada table top|lagi ni")]),
(8,.1,8.3,1,[(0,99,"RUANG TAMU","Sofa kayu jati termasuk")],[]),
(9,0,1.75,1.4,[(0,99,"BILIK TIDUR 1","Katil Queen + tilam termasuk")],[]),
(9,3.05,4.5,1.4,[(0,99,"BILIK AIR 1","Water heater termasuk")],[]),
(10,5.2,6.8,1.4,[(0,99,"BILIK AIR 2","2 bilik air semuanya")],[]),
(11,.05,2.03,1.3,[(0,99,"BILIK TIDUR 2","Katil Single + tilam termasuk")],[]),
(12,0,2.7,1,[(0,99,"RUANG MAKAN","Meja makan termasuk")],[]),
(12,3.4,9.6,1,[(0,99,"DAPUR",Q)],[]),
(13,0,1.9,1.4,[(0,99,"BILIK TIDUR 3","3 bilik semuanya")],[]),
(2,36,38.9,2.2,None,[]),
]
cuts=[0];t=0
for c,a,b,sl,_,_ in X: t+=(b-a)*sl;cuts.append(round(t*30))
def seg(k):
    c,a,b,sl,L,C=X[k];n=cuts[k+1]-cuts[k];end=L is None
    vf=f"setpts={sl}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,unsharp=5:5:0.5:3:3:0,eq=contrast=1.03:saturation=1.08"+(",gblur=sigma=14,eq=brightness=-0.16" if end else "")
    ov=[(endcard(),0,9999)] if end else [(label(x,y),max(0,(p-a)*sl*30),min(9999,(q-a)*sl*30)) for p,q,x,y in L]+[(cap(z),max(0,(p-a)*sl*30),(q-a)*sl*30) for p,q,z in C]
    inp=["-ss",str(a),"-i",(S+f"/w5/{c}.mp4" if c in(1,2) else f"{W}{c}.mp4")];fc=f"[0:v]{vf}[y0]"
    for i,(im,p,q) in enumerate(ov):
        f=f"{O}{k:02d}_{i:02d}.png";im.save(f);inp+=["-i",f]
        fc+=f";[y{i}][{i+1}:v]overlay=enable='gte(n,{round(p)})*lt(n,{round(q)})'[y{i+1}]"
    run(["ffmpeg","-v","error","-y","-threads","2",*inp,"-filter_complex",fc,"-map",f"[y{len(ov)}]","-an","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-video_track_timescale","30000",f"{B}s{k:02d}.mp4"])
def aud(k):
    c,a,b,sl,L,C=X[k];ns=(cuts[k+1]-cuts[k])*1600
    if L is None: c,a,b=3,19.95,23.68
    elif not C:
        run(["ffmpeg","-v","error","-y","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-af",f"atrim=end_sample={ns}",f"{B}a{k:02d}.wav"]);return
    d=b-a
    run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",f"{W}{c}.mp4","-vn","-af",f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=90,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st={d-.06}:d=0.05,alimiter=limit=0.84:level=0,apad=whole_len={ns},atrim=end_sample={ns}",f"{B}a{k:02d}.wav"])
R=range(len(X))
with ThreadPoolExecutor(4) as e: list(e.map(seg,R));list(e.map(aud,R))
for m,x in(("s","mp4"),("a","wav")): open(f"{B}{m}.txt","w").write("".join(f"file '{m}{k:02d}.{x}'\n" for k in R))
run(["ffmpeg","-v","error","-y","-f","concat","-i",B+"s.txt","-f","concat","-i",B+"a.txt","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[2]])
print([(X[k][0],round(cuts[k]/30,2)) for k in R],cuts[-1]/30)
