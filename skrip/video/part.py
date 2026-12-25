import sys,subprocess,numpy as np,sherpa_onnx as so
d="model/sherpa-onnx-whisper-turbo/turbo-"
r=so.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="ms",num_threads=4)
for q in sys.argv[1:]:
    c,a,b=q.split(":")
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",a,"-t",str(float(b)-float(a)),"-i",f"w/{c}.mp4","-ac","1","-af","loudnorm,apad=pad_dur=1.5","-ar","16000","-f","f32le","-"],capture_output=True).stdout,dtype=np.float32)
    s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s);print(q,s.result.text,flush=True)
