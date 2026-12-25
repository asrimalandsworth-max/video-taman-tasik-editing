import sys,subprocess,numpy as np,sherpa_onnx as so
M=sys.argv[1];W=sys.argv[2]
d=M+"/sherpa-onnx-whisper-turbo/turbo-"
r=so.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="ms",num_threads=2)
for i in sys.argv[3:]:
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{W}/{i}.mp4","-ac","1","-ar","16000","-af","loudnorm","-ar","16000","-f","f32le","-"],capture_output=True).stdout,dtype=np.float32)
    c=so.VadModelConfig();c.silero_vad.model=M+"/silero_vad.onnx";c.silero_vad.min_silence_duration=0.25;c.silero_vad.threshold=0.4;c.sample_rate=16000
    v=so.VoiceActivityDetector(c,buffer_size_in_seconds=60)
    for k in range(0,len(a)-512,512): v.accept_waveform(a[k:k+512])
    v.flush()
    segs=[]
    while not v.empty(): segs.append((v.front.start,np.array(v.front.samples)));v.pop()
    for n,(st,x) in enumerate([(0,a[:28*16000])]+segs):
        s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s)
        print(i,"FULL" if n==0 else f"{st/16000:.2f}-{(st+len(x))/16000:.2f}",s.result.text,flush=True)
