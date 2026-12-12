"""Explicit live smoke test: public upstream example clip, never a user's audio.
Downloads/decodes happen only on the ephemeral runner. No fixture/audio artifacts.
"""
import json, os, pathlib, subprocess, time, urllib.request, uuid
root = pathlib.Path(os.environ['RUNNER_TEMP'])
clip=root/'shazam-public-example.ogg'
# Public example fixture pinned by blob. Not redistributed in our APK/source archive.
blob=json.loads(subprocess.check_output(['gh','api','repos/shazamio/shazamio/git/blobs/70815e869b3c0b5a37ffc6c82f7988c01556f06d']))
import base64
clip.write_bytes(base64.b64decode(blob['content']))
pcm=root/'shazam-sample.pcm'
subprocess.run(['ffmpeg','-v','error','-ss','30','-i',str(clip),'-t','12','-ac','1','-ar','16000','-f','s16le',str(pcm)],check=True)
data=pcm.read_bytes()
# Sample-rate conversion may round the end by a handful of samples.
if abs(len(data)-384000)>32:raise RuntimeError(f'Fixture must yield 12 seconds, got {len(data)} bytes')
pcm.write_bytes((data+bytes(32))[:384000])
uri=subprocess.check_output(['java','-cp',str(root/'shazam-classes'),'ShazamFingerprintCli',str(pcm)],text=True).strip()
now=int(time.time()*1000)
body=json.dumps({'signature':{'samplems':12000,'timestamp':now,'uri':uri},'timestamp':now,'timezone':'Etc/UTC'}).encode()
url=f'https://amp.shazam.com/discovery/v5/en/US/android/-/tag/{uuid.uuid4()}/{uuid.uuid4()}?sync=true&webv3=true&sampling=true&connected=&shazamapiversion=v3&sharehub=true&video=v3'
request=urllib.request.Request(url,body,headers={'Content-Type':'application/json; charset=utf-8','User-Agent':'Dalvik/2.1.0 (Linux; U; Android 14)','Content-Language':'en_US'})
with urllib.request.urlopen(request,timeout=22) as response:
    if response.status!=200:raise RuntimeError(f'Unexpected HTTP {response.status}')
    data=response.read(262145)
if len(data)>262144:raise RuntimeError('Response too large')
result=json.loads(data);track=result.get('track',{})
if not result.get('matches') or not track.get('title'):raise RuntimeError('Shazam did not identify the public clip')
# Known upstream example is Gloria; require identity, not just an arbitrary nonempty response.
if 'gloria' not in track['title'].lower():raise RuntimeError('Unexpected track for Gloria fixture')
summary='Live Shazam match: '+track['title']+' — '+track.get('subtitle','')+'\n\nExact APK Java fingerprint code, 12-second public upstream clip. No device microphone test.\n'
print(summary)
with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:out.write(summary)
clip.unlink();pcm.unlink()
