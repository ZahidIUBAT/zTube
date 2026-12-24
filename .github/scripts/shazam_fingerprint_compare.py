"""Offline Java/NumPy golden comparison using synthetic chirps + deterministic noise."""
import base64, json, math, os, pathlib, struct, subprocess, zipfile
root=pathlib.Path(os.environ['RUNNER_TEMP']);pcm=[];state=123456789
for i in range(128000):
    t=i/16000;state=(state*1664525+1013904223)&0xffffffff
    pcm.append(int(((state>>16)-32768)/32+10000*math.sin(2*math.pi*(300*t+80*t*t))+7000*math.sin(2*math.pi*(1100*t+43*t*t))+5000*math.sin(2*math.pi*(3600*t+60*t*t))))
path=root/'synthetic-fingerprint.pcm';path.write_bytes(struct.pack('<%dh'%len(pcm),*pcm))
uri=subprocess.check_output(['java','-cp',str(root/'shazam-classes'),'ShazamFingerprintCli',str(path)],text=True).strip()
data=base64.b64decode(uri.split(',')[1]);actual=[];at=56
while at<len(data):
    marker,length=struct.unpack_from('<II',data,at);at+=8;end=at+length;frame=0
    while at<end:
        delta=data[at];at+=1
        if delta==255:frame=struct.unpack_from('<I',data,at)[0];at+=4;delta=data[at];at+=1
        frame+=delta;mag,freq=struct.unpack_from('<HH',data,at);at+=4
        actual.append([marker-0x60030040,frame,mag,freq])
    at=end+(-length%4)
archives=list(pathlib.Path('.').glob('zTube*.zip'))
def version(path):
    with zipfile.ZipFile(path) as archive:return int(archive.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
with zipfile.ZipFile(max(archives,key=version)) as archive:
    expected=json.loads(archive.read('zTube/smarttubetv/src/test/resources/recognition/chirps-peaks.json'))
agrees=sum(any(a[0]==p[0] and a[1]==p[1] and abs(a[2]-p[2])<=2 and abs(a[3]-p[3])<=1 for a in actual) for p in expected)
print(f'Independent NumPy golden / Java agreement: {agrees}/{len(expected)}; Java peaks: {len(actual)}')
if agrees<len(expected)*.99 or abs(len(actual)-len(expected))>len(expected)*.01:
    missing=[p for p in expected if not any(a[0]==p[0] and a[1]==p[1] and abs(a[2]-p[2])<=2 and abs(a[3]-p[3])<=1 for a in actual)]
    print('First unmatched reference peaks:',missing[:8])
    print('Nearest Java peaks:',[min(actual,key=lambda a:abs(a[0]-p[0])*100000+abs(a[1]-p[1])*1000+abs(a[3]-p[3])) for p in missing[:8]])
    raise RuntimeError('Fingerprint golden mismatch')
path.unlink()
