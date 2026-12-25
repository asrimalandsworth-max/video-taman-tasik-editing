import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];W=S+"/kr/w/";B=S+"/kr/b/";O=B+"o/"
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
    c(330,"BAWAH RM200K","Black",116,YEL);c(445,"Taman Seri Krubong, Melaka","Bold",58)
    c(525,"Teres Setingkat  •  Freehold","SemiBold",40)
    d.rounded_rectangle([110,610,970,1080],34,fill=NAVY+(225,))
    c(672,"INFO RUMAH","Black",44,YEL)
    for i,(l,rr) in enumerate([("Keluasan 20 x 60","Freehold"),("3 bilik tidur","1 bilik air"),("Dapur dah extend","Table top siap"),("Dekat sekolah","Dekat highway baru")]):
        for x,s in((160,l),(560,rr)):
            y=765+i*80;d.ellipse([x,y-8,x+16,y+8],fill=YEL);d.text((x+32,y),s,font=F("SemiBold",36),fill="white",anchor="lm")
    c(1165,"WhatsApp untuk harga & viewing","Bold",50)
    d.rounded_rectangle([150,1220,930,1360],70,fill=(24,160,84));c(1290,"019-419 9004","Black",88)
    c(1430,"Ir Asrima Hartanah","ExtraBold",56);return im

X=[
(1,0,1.88,1,[(0,99,"BAWAH RM200K","Taman Seri Krubong, Melaka")],[]),
(2,0,3.3,1,[(0,99,"BAWAH RM200K","Taman Seri Krubong, Melaka")],[]),
(3,0,23.2,1,[(0,5.65,"HOT LOCATION","Taman Seri Krubong, Melaka"),(5.65,99,"BAWAH RM200K","Rumah teres di Melaka")],[(0.1,3,"Okay guys, hari ni saya|nak bawa you all"),(3,5.6,"satu tempat|hot location"),(5.7,7.8,"Rumah bawah RM200,000"),(7.8,10.4,"Mana nak dapat lagi kat|Melaka harga macam ni?"),(10.7,13.3,"Jangan lupa stay tune|sehingga habis"),(13.35,15.5,"Dan jangan lupa komen,|like and share"),(15.75,18.5,"Mana tahu ada kawan-kawan,|saudara-mara"),(18.5,20.9,"yang betul-betul|nak cari rumah"),(20.9,23.1,"You all boleh bantu|dengan share ni, okay?")]),
(4,0,21.5,1,[(0,5.7,"TAMAN SERI KRUBONG","Melaka Tengah"),(5.7,9.5,"BAWAH RM200K","Taman Seri Krubong"),(9.5,12.7,"FREEHOLD","Good location"),(12.7,99,"DEKAT SEMUA","Dekat pasar malam")],[(0.1,1.35,"Kat mana kita ni?"),(1.35,4.0,"Kita kat Taman|Seri Krubong"),(4.0,5.2,"Melaka Tengah, okay"),(5.7,9.3,"Siapa yang betul-betul cari|rumah bawah RM200,000"),(9.6,10.9,"Freehold, okay"),(10.9,12.65,"Rumah good location"),(12.7,18.3,"Rumah ni dekat dengan|semua kemudahan tau"),(18.35,21.3,"Kat sini dekat dengan|pasar malam")]),
(5,0,37.1,1,[(0,7,"TAMAN SERI KRUBONG","Melaka"),(7,12.7,"DEKAT SEKOLAH","Dekat tadika & kemudahan"),(12.7,21.1,"HIGHWAY BARU","Tembus ke Ayer Keroh"),(21.1,23.6,"DEKAT KILANG","Senang ulang-alik kerja"),(23.6,34.9,"RUMAH PERTAMA","Sesuai untuk pasangan baru"),(34.9,99,"JOM MASUK","Tengok dalam rumah")],[(0.2,1.15,"Okay korang"),(1.35,3.6,"Kat mana kita?"),(3.6,6.9,"Kita berada di Taman|Seri Krubong, Melaka"),(7.1,9.9,"Rumah ni dekat dengan|semua kemudahan lah"),(9.9,12.5,"Dekat dengan sekolah,|tadika semua"),(12.75,18,"Lepas tu dekat dengan|highway yang baru tu"),(18,21,"yang nak tembus pergi|ke Ayer Keroh tu"),(21.3,23.4,"Dekat dengan|kilang-kilang"),(23.65,27,"Rumah ni sesuai lah|kepada mana-mana"),(27,30.8,"yang baru|berumah tangga kan"),(30.8,33.2,"Baru anak seorang|ke apa ke"),(33.4,34.7,"Sesuai lah"),(34.95,36.8,"Okay, jom saya bawa|masuk rumah")]),
(6,0,27.75,1,[(0,5,"20 x 60","Freehold"),(5,9.6,"3 BILIK  •  1 BILIK AIR","Rumah low cost"),(9.6,99,"RUANG TAMU","Boleh letak sofa")],[(0.35,4.9,"Rumah ni berkeluasan|20x60"),(5.1,7.6,"3 bilik, 1 bilik air"),(7.9,9.6,"Rumah low cost lah"),(9.7,12.2,"So, inilah keadaan|rumah ni"),(12.2,16.1,"Dia punya ruang tamu"),(16.3,18.6,"Boleh letak sofa"),(20.5,24.3,"Sebelum ni owner ni|dia sewakan rumah ni"),(24.9,27.6,"Jom saya bawa|masuk bilik pula")]),
(7,0,39.6,1,[(0,17.6,"BILIK TIDUR 1","Bilik besar, lampu & kipas ada"),(17.6,28.3,"RUANG KELUARGA","Boleh letak meja makan"),(28.3,36.6,"BILIK TIDUR 2","3 bilik semuanya"),(36.6,99,"JOM KE DAPUR","Dapur dah extend")],[(0,3.4,"Ini adalah ruang|bilik pertama lah"),(3.45,6.2,"Bilik pertama ni besar"),(6.5,9.6,"Boleh letak satu katil,|almari semua"),(10.8,13.4,"Dah ada lampu,|kipas semua dah ada"),(14.4,18.2,"Saya bawa you all masuk|ruang seterusnya"),(18.2,22,"Yang ini adalah|living area lah"),(22.4,26.7,"Kalau nak letak dining,|meja makan ke apa ke"),(26.7,27.6,"Okay lah"),(28.4,30.2,"Ni bilik nombor 2"),(30.8,32.3,"Okay, bilik nombor 2"),(33.9,36.3,"So, seterusnya"),(36.8,38.35,"Kita tengok,|jom dapur pula")]),
(8,0,11.7,1,[(0,99,"BILIK TIDUR 3","Muat katil Queen")],[(0.4,2.3,"Bilik nombor 3,|jom saya bawa"),(2.7,3.85,"Bilik nombor 3"),(4.4,5.8,"Ni bilik nombor 3"),(6.9,9.15,"Boleh letak katil lah"),(9.15,11.35,"Katil Queen")]),
(9,0,26.7,1,[(0,9.5,"DAH EXTEND","Sampai ke belakang"),(9.5,19.2,"DAPUR","Table top dah siap"),(19.2,99,"BILIK AIR","1 bilik air")],[(0.1,2.1,"You all, sepatutnya|rumah ni"),(2.1,3.5,"sampai sini je tau"),(3.7,6.9,"Tapi owner dah extend|sampai ke belakang"),(6.9,9.7,"Dia buat satu dapur|dan bilik lah"),(9.9,13.1,"Yang ini dah ada|table top, set siap"),(13.1,15.3,"Table top dah extend|sampai ke belakang"),(15.6,19.6,"So, tak perlu buat|table top lagi"),(19.7,21,"Dan ini toilet"),(22.7,24.7,"Toilet cangkung"),(24.7,26.5,"Okay?")]),
(10,0,11.3,1,[(0,4,"BERMINAT?","WhatsApp 019-419 9004"),(4,99,"URUSAN A TO Z","Loan sampai lawyer dibantu")],[(0.05,3.85,"Kepada sesiapa berminat,|boleh contact saya"),(4,6.2,"Kita boleh bincang"),(6.3,7.9,"Proses loan"),(7.9,11,"sehingga lawyer, semua|kita sediakan A to Z")]),
(2,0.5,3.2,1.9,None,[]),
]
cuts=[0];t=0
for c,a,b,sl,_,_ in X: t+=(b-a)*sl;cuts.append(round(t*30))
def seg(k):
    c,a,b,sl,L,C=X[k];n=cuts[k+1]-cuts[k];end=L is None
    vf=f"setpts={sl}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,unsharp=5:5:0.5:3:3:0,eq=contrast=1.03:saturation=1.08"+(",gblur=sigma=14,eq=brightness=-0.16" if end else "")
    ov=[(endcard(),0,9999)] if end else [(label(x,y),max(0,(p-a)*sl*30),min(9999,(q-a)*sl*30)) for p,q,x,y in L]+[(cap(z),max(0,(p-a)*sl*30),(q-a)*sl*30) for p,q,z in C]
    inp=["-ss",str(a),"-i",(S+f"/w5/{c}.mp4" if False else (S+"/kr/b/c1.mp4" if c==1 else f"{W}{c}.mp4"))];fc=f"[0:v]{vf}[y0]"
    for i,(im,p,q) in enumerate(ov):
        f=f"{O}{k:02d}_{i:02d}.png";im.save(f);inp+=["-i",f]
        fc+=f";[y{i}][{i+1}:v]overlay=enable='gte(n,{round(p)})*lt(n,{round(q)})'[y{i+1}]"
    run(["ffmpeg","-v","error","-y","-threads","2",*inp,"-filter_complex",fc,"-map",f"[y{len(ov)}]","-an","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","21","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-video_track_timescale","30000",f"{B}s{k:02d}.mp4"])
def aud(k):
    c,a,b,sl,L,C=X[k];ns=(cuts[k+1]-cuts[k])*1600
    if not C:
        run(["ffmpeg","-v","error","-y","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-af",f"atrim=end_sample={ns}",f"{B}a{k:02d}.wav"]);return
    d=b-a
    run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",f"{W}{c}.mp4","-vn","-af",f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=90,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st={d-.06}:d=0.05,alimiter=limit=0.84:level=0,apad=whole_len={ns},atrim=end_sample={ns}",f"{B}a{k:02d}.wav"])
R=range(len(X))
with ThreadPoolExecutor(4) as e: list(e.map(seg,R));list(e.map(aud,R))
for m,x in(("s","mp4"),("a","wav")): open(f"{B}{m}.txt","w").write("".join(f"file '{m}{k:02d}.{x}'\n" for k in R))
run(["ffmpeg","-v","error","-y","-f","concat","-i",B+"s.txt","-f","concat","-i",B+"a.txt","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[2]])
print([(X[k][0],round(cuts[k]/30,2)) for k in R],cuts[-1]/30)
