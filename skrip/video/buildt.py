import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];W=S+"/tr/w/";B=S+"/tr/b2/";O=B+"o/"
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
    c(330,"RM300K NEGO","Black",116,YEL);c(445,"Taman Tun Rahah, Bukit Katil","Bold",58)
    c(525,"Teres 2 Tingkat  •  End Lot","SemiBold",40)
    d.rounded_rectangle([110,610,970,1080],34,fill=NAVY+(225,))
    c(672,"INFO RUMAH","Black",44,YEL)
    for i,(l,rr) in enumerate([("4 bilik tidur","3 bilik air"),("Tanah 1,540 kps","Ada tanah tepi"),("Porch berbumbung","Facing open"),("Leasehold hingga 2078","Dekat masjid")]):
        for x,s in((150,l),(585,rr)):
            y=765+i*80;d.ellipse([x,y-8,x+16,y+8],fill=YEL);d.text((x+30,y),s,font=F("SemiBold",35),fill="white",anchor="lm")
    c(1165,"WhatsApp untuk viewing","Bold",50)
    d.rounded_rectangle([150,1220,930,1360],70,fill=(24,160,84));c(1290,"019-419 9004","Black",88)
    c(1430,"Ir Asrima Hartanah","ExtraBold",56);return im

BL=(4015,4016,4019,4021,4034)
X=[
(4030, 9.15, 13.95, 1, [(0, 99, '2 TINGKAT, END LOT', 'Harga macam single storey!')], [(9.2, 11.95, '2 tingkat, end lot,|dengan harga'), (11.95, 13.9, 'macam single storey!')]),
(3998,4.4,5.7,1.7,[(0,99,"RM300K NEGO","Taman Tun Rahah, Bukit Katil")],[]),
(4015,0,25,1,[(0,3.55,"TERES 2 TINGKAT","Bukit Katil, Melaka"),(3.55,8.4,"RM150K BAWAH MARKET","Harga RM300K nego"),(8.4,10.8,"FACING OPEN","Tak menghadap rumah lain"),(10.8,17.6,"DEKAT KEMUDAHAN","Shoplot & masjid"),(17.6,99,"JOM TENGOK","Taman Tun Rahah, Bukit Katil")],[(0.1,1.8,"Okay guys,|ada tak kat sini"),(1.8,3.5,"yang mencari rumah|di Bukit Katil"),(3.6,8.1,"dengan harga RM150K|bawah market value?"),(8.65,10.5,"Rumah facing open"),(10.9,13,"Dekat dengan|kemudahan lah"),(13.2,15.6,"Banyak shoplot kat sini"),(15.6,17.4,"dan dekat dengan masjid"),(17.85,21.7,"Kalau korang nak|tengok rumah ni"),(21.95,24.8,"jangan lupa tonton|sampai habis, okay?")]),
(4016,0,9.95,1,[(0,3.4,"TAMAN TUN RAHAH","Bukit Katil, Melaka"),(3.4,6.65,"DEKAT KEDAI MAKAN","Jalan kaki je"),(6.65,99,"END LOT","Teres 2 tingkat")],[(0.05,3.2,"Yang menarik ni di Bukit|Katil, Taman Tun Rahah"),(3.4,5,"Dekat dengan|kedai makan"),(5.25,6.7,"Yang itu kedai makan"),(6.7,8.25,"Ni rumah yang|saya nak jual"),(8.3,9.7,"End lot, okay")]),
(4019,0,29.75,1,[(0,9.7,"DEKAT JALAN UTAMA","Jalan kaki je ke shoplot"),(9.7,16.3,"END LOT","Parking tepi & depan"),(16.3,21.9,"FACING OPEN","Tak menghadap rumah lain"),(21.9,24.75,"BAWAH MARKET VALUE","RM300K nego"),(24.75,27.7,"4 BILIK  •  3 BILIK AIR","Teres 2 tingkat"),(27.7,99,"JOM MASUK","Tengok dalam rumah")],[(0.1,1.7,"Shoplot, kedai makan"),(1.7,2.9,"Ini rumah saya nak jual"),(3.2,6.3,"Ni shoplot, ini rumah|saya nak jual"),(6.6,9.4,"Dekat dengan jalan utama,|jalan kaki je korang"),(9.7,12.6,"Rumah ni adalah|end lot lah"),(12.9,16.25,"Boleh parking kat|tepi ni dan kat depan"),(16.3,18.6,"Sebab rumah ni|facing open"),(18.6,20.4,"Tak menghadap|rumah lain"),(22.1,24.2,"Rumah ni|below market value"),(24.2,25.1,"Guys, memang murah"),(25.1,27.4,"2 tingkat, 4 bilik,|3 bilik air"),(27.8,29.7,"So, jom saya bawa|masuk rumah")]),
(4021,0,35.6,1,[(0,5,"PORCH BERBUMBUNG","Muat kereta & motor"),(5,16,"DIJUAL AS IS","Boleh ubah suai ikut citarasa"),(16,20.85,"MARKET VALUE RM450K","Owner jual jauh lebih murah"),(20.85,23.4,"RM300K NEGO","Bawah market value"),(23.4,99,"RUANG TAMU","Luas & selesa")],[(0.1,1.3,"Rumah dia, okay"),(1.6,4.6,"Jom saya bawa|masuk rumah"),(5.1,7.9,"Rumah ni dalam|keadaan macam ni lah"),(7.9,10.9,"Owner akan jual|as is basis lah"),(11.2,13.1,"So, buyer boleh|mark up lah"),(13.2,15.7,"untuk renovate|yang mana patut lah"),(16.05,18.4,"Rumah ni memang owner|jual below market value"),(18.4,20.7,"sebab market value|dekat sini RM450,000"),(20.95,23.3,"Owner nak jual dengan|harga RM300,000 sahaja"),(23.4,24.6,"Ni ruang tamu"),(25.3,27.4,"Ruang tamu besar"),(29.4,31.9,"Saya akan bawa you all"),(32.9,35.5,"tengok keadaan|ruang tamu")]),
(4022,0,12.95,1,[(0,7.1,"RUANG TAMU","Muat sofa besar & TV"),(7.1,99,"BILIK TIDUR 1","Bilik di tingkat bawah")],[(0.05,1.4,"Ruang tamu|rumah ni besar"),(1.4,4.9,"Boleh letak sofa besar|dan TV kat sini"),(5.2,7,"Ada sliding door|dan pintu"),(7.35,9.7,"Okay, bawah ada|satu bilik"),(9.95,11.3,"Ini satu bilik"),(11.7,12.9,"Dia kat bawah")]),
(4022,16.2,26.85,1,[(0,24.5,"DAPUR","Table top sedia ada"),(24.5,99,"BILIK AIR 1","Di tingkat bawah")],[(16.25,18.9,"Dan dapur"),(19.8,21.45,"Ada table top lah"),(21.6,23,"Table top yang basic"),(24.9,26.8,"Sebelah dapur|ada toilet")]),
(4023,0,5.15,1,[(0,99,"BOLEH EXTEND LAGI","Ada dalam 20 kaki")],[(0.1,2.2,"Ada dalam|20 kaki lagi lah"),(2.2,5.1,"Boleh extend|satu bilik lagi")]),
(4031,0,11.8,1,[(0,99,"TINGKAT ATAS","Rumah full tiles")],[(0.05,1.4,"Saya bawa naik atas"),(1.5,5.3,"Semua rumah ni|full tiles"),(6.95,8.3,"Kalau cat balik,"),(8.3,11.6,"touch up balik sikit,|dah cantik dah")]),
(4027,0,37.75,1,[(0,3,"TINGKAT ATAS","3 bilik, 2 bilik air"),(3,10.2,"FAMILY AREA","Boleh letak TV"),(10.2,26.75,"MASTER BEDROOM","Aircond owner tinggalkan"),(26.75,33.4,"BILIK AIR MASTER","Toilet dalam bilik"),(33.4,99,"MASTER BEDROOM","Owner akan kemaskan")],[(0.2,2.1,"Atas ada 3 bilik,|2 bilik air"),(3.2,5.4,"Saya review|tingkat atas pula"),(5.4,8.2,"Yang ini family area|kat tingkat atas"),(8.2,9.8,"Boleh letak TV lah"),(10.3,13.4,"Jom masuk tengok|master bed"),(13.5,14.9,"Master bed dia besar"),(15.2,17.3,"Owner akan|tinggalkan aircon"),(17.6,19.9,"Ini memanglah"),(21,23.95,"dalam keadaan|messy sikit"),(23.95,26.3,"sebab tengah dalam|proses nak pindah"),(26.85,29.6,"Dalam master bed ni|ada toilet lah"),(30.6,31.9,"Ini toilet"),(33.9,35.8,"Barang-barang ni nanti|owner akan kemaskan"),(35.8,37.7,"sebab dia|tengah nak pindah")]),
(4029,0,21.55,1,[(0,6.6,"BILIK TIDUR 3","Muat katil Queen"),(6.6,13.3,"BILIK AIR 3","Di tengah-tengah"),(13.3,99,"BILIK TIDUR 4","Muat katil Queen & almari")],[(0.05,1.1,"Bilik nombor 3"),(1.65,5.3,"Bilik nombor 3 boleh|letak katil Queen, besar"),(7.2,9.8,"Dan ada toilet kat|tengah-tengah ni"),(10.05,11.2,"Okay, toilet"),(13.4,16,"Kemudian,|bilik keempat"),(16.8,19,"Bilik keempat boleh|letak queen size"),(19.25,20.4,"Letak almari lah")]),
(4030, 0, 9.2, 1, [(0, 7, 'BERMINAT?', 'WhatsApp 019-419 9004'), (7, 99, 'RM300K NEGO', 'Taman Tun Rahah, Bukit Katil')], [(0.1, 2.7, 'Kepada sesiapa yang|berminat dengan rumah ni'), (3, 5.3, 'boleh contact saya|untuk bincang harga'), (5.3, 6.8, 'Kita boleh buat|full loan'), (7.05, 9.1, 'Memang tak dapat|harga ni')]),
(4030, 14.1, 24.7, 1, [(14.1, 22.1, 'DEKAT SEMUA', 'JPJ, sekolah teknik, sekolah rendah'), (22.1, 99, 'BERMINAT?', 'WhatsApp 019-419 9004')], [(14.3, 16, 'Dekat dengan|semua kemudahan'), (16.1, 18.2, 'Dekat JPJ,|dekat dengan sekolah'), (18.2, 20.1, 'Sekolah Teknik|Bukit Katil'), (20.1, 22.1, 'dengan sekolah rendah|semua'), (22.2, 24.65, 'Siapa yang berminat,|boleh contact saya')]),
(4034,0,26.05,1,[(0,8.1,"DEKAT MASJID","Depan masjid je"),(8.1,13.1,"FACING OPEN","Tak menghadap rumah lain"),(13.1,16.7,"SANGAT PRIVACY","Kejiranan tenang"),(16.7,99,"CONTACT SEGERA","WhatsApp 019-419 9004")],[(0.05,2.6,"Rumah ni dekat masjid,|tengok tu"),(2.8,5.7,"Kalau solat Subuh tu|memang dengar lah"),(5.9,7.7,"Depan masjid je"),(8.3,10.4,"So, rumah ni betul-betul|facing open"),(10.4,12.6,"Tak menghadap|rumah lain"),(12.9,16.4,"Very privacy, kejiranan|dia sangat tenang"),(16.85,18.9,"So better,|siapa yang berminat"),(18.9,21.9,"rumah ni kena|contact segera lah"),(21.9,24.4,"sebab harga dia memang|tak masuk akal"),(24.7,25.6,"Memang tak masuk akal")]),
(3998,4.4,5.7,3.9,None,[]),
]
cuts=[0];t=0
for c,a,b,sl,_,_ in X: t+=(b-a)*sl;cuts.append(round(t*30))
def seg(k):
    c,a,b,sl,L,C=X[k];n=cuts[k+1]-cuts[k];end=L is None
    vf=f"setpts={sl}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,unsharp=5:5:0.5:3:3:0,eq=contrast=1.03:saturation=1.08"+(",gblur=sigma=14,eq=brightness=-0.16" if end else "")
    ov=[(endcard(),0,9999)] if end else [(label(x,y),max(0,(p-a)*sl*30),min(9999,(q-a)*sl*30)) for p,q,x,y in L]+[(cap(z),max(0,(p-a)*sl*30),(q-a)*sl*30) for p,q,z in C]
    inp=["-ss",str(a),"-i",(S+f"/tr/c/{c}.mp4" if c in BL else f"{W}{c}.mp4")];fc=f"[0:v]{vf}[y0]"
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
N=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else R  # bina klip tertentu sahaja
with ThreadPoolExecutor(3) as e: list(e.map(seg,N));list(e.map(aud,N))
for m,x in(("s","mp4"),("a","wav")): open(f"{B}{m}.txt","w").write("".join(f"file '{m}{k:02d}.{x}'\n" for k in R))
run(["ffmpeg","-v","error","-y","-f","concat","-i",B+"s.txt","-f","concat","-i",B+"a.txt","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",sys.argv[2]])
print([(X[k][0],round(cuts[k]/30,2)) for k in R],cuts[-1]/30)
