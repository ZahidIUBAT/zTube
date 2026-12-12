"""Run in extracted source with shazamio_core==2.0.0 to regenerate the synthetic vector.
Deterministic broadband noise avoids testing FFT-dependent quantisation-floor peaks.
No copyrighted music or microphone audio is used in this fixture.
"""
import asyncio, io, wave, math, struct, base64, json
from pathlib import Path
from shazamio_core import Recognizer
pcm=[]
state=123456789
for i in range(128000):
 t=i/16000
 v=10000*math.sin(2*math.pi*(300*t+80*t*t))+7000*math.sin(2*math.pi*(1100*t+43*t*t))+5000*math.sin(2*math.pi*(3600*t+60*t*t))
 state=(state*1664525+1013904223)&0xffffffff
 v+=((state>>16)-32768)/32.0
 pcm.append(int(v))
w=io.BytesIO()
with wave.open(w,'wb') as out:out.setparams((1,2,16000,0,'NONE',''));out.writeframes(struct.pack('<%dh'%len(pcm),*pcm))
async def run():
 s=await Recognizer(12).recognize_bytes(w.getvalue())
 data=base64.b64decode(s.signature.uri.split(',')[1]);at=56;peaks=[]
 while at<len(data):
  marker,length=struct.unpack_from('<II',data,at);at+=8;end=at+length;frame=0
  while at<end:
   delta=data[at];at+=1
   if delta==255:frame=struct.unpack_from('<I',data,at)[0];at+=4;delta=data[at];at+=1
   frame+=delta
   mag,freq=struct.unpack_from('<HH',data,at);at+=4
   peaks.append([marker-0x60030040,frame,mag,freq])
  at=end+(-length%4)
 Path('smarttubetv/src/test/resources/recognition/chirps-peaks.json').write_text(json.dumps(peaks,separators=(',',':'))+'\n')
 print('Reference shazamio-core fingerprint:',len(peaks),'peaks',len(data),'bytes')
asyncio.run(run())
