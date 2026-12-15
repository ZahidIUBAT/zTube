"""Regenerate the DIRECT-PCM golden with numpy==2.4.6, in extracted source.
Independent NumPy FFT/reference implementation of shazamio-core's MIT algorithm:
Copyright (c) 2024 dotX12; see assets/licenses/shazamio-core-MIT.txt.
No decoder/resampler is involved: the Rust wheel resamples even 16 kHz WAVs,
which makes its low-level peak output unsuitable for an identical-PCM golden.
The live test separately verifies service identity with the Rust implementation.
"""
import math, json
from pathlib import Path
import numpy as np
pcm=[];state=123456789
for i in range(128000):
    t=i/16000;state=(state*1664525+1013904223)&0xffffffff
    pcm.append(int(((state>>16)-32768)/32+10000*math.sin(2*math.pi*(300*t+80*t*t))+7000*math.sin(2*math.pi*(1100*t+43*t*t))+5000*math.sin(2*math.pi*(3600*t+60*t*t))))
window=np.array([math.sin(math.pi*(i+1)/2049)**2 for i in range(2048)],dtype=np.float32)
samples=np.zeros(2048,dtype=np.int16)
power=np.zeros((256,1025),dtype=np.float32);spread=power.copy();peaks=[]
for start in range(0,len(pcm)-127,128):
    count=start//128+1;slot=(count-1)%256
    samples[:-128]=samples[128:];samples[-128:]=pcm[start:start+128]
    spectrum=np.fft.rfft((samples.astype(np.float32)*window).astype(np.float64))
    re=spectrum.real.astype(np.float32);im=spectrum.imag.astype(np.float32)
    power[slot]=np.maximum((re*re+im*im)/np.float32(131072),np.float32(1e-10))
    spread[slot]=power[slot]
    spread[slot,:-2]=np.maximum(np.maximum(power[slot,:-2],power[slot,1:-1]),power[slot,2:])
    for lag in [1,3,6]:np.maximum(spread[(slot-lag)%256],spread[slot],out=spread[(slot-lag)%256])
    if count<=45:continue
    candidate=power[(slot-45)%256];reference=spread[(slot-48)%256]
    for b in range(10,1015):
        value=candidate[b];below=b-1
        if value<1/64 or value<reference[below]:continue
        if any(value<=reference[below+d] or value<=reference[below-d] for d in [2,3,6,9]):continue
        if any(value<=spread[(slot-48+d)%256,below] or value<=spread[(slot-48-d)%256,below] for d in [4,7,14,21,28,35,42]):continue
        def magnitude(p):return np.float32(np.maximum(np.float32(math.log(float(p))),np.float32(1/64))*np.float32(1477.3)+np.float32(6144))
        mag=magnitude(value);lo=magnitude(candidate[b-1]);hi=magnitude(candidate[b+1]);curvature=np.float32(np.float32(mag*2)-lo-hi)
        offset=np.float32(np.float32(hi-lo)*np.float32(32)/curvature) if curvature else 0
        refined=b*64+int(offset);hz=refined*125//1024
        band=-1 if hz<250 else 0 if hz<520 else 1 if hz<1450 else 2 if hz<3500 else 3 if hz<=5500 else -1
        if band>=0:peaks.append([band,count-46,int(mag),refined])
peaks.sort(key=lambda p:(p[0],p[1],p[3]))
Path('smarttubetv/src/test/resources/recognition/chirps-peaks.json').write_text(json.dumps(peaks,separators=(',',':'))+'\n')
print('NumPy direct-PCM reference:',len(peaks),'peaks')
