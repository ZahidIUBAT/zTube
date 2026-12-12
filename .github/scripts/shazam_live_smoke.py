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
# Decoder/resampler priming can shorten a seeked window by a few milliseconds.
# Fingerprint and report the actual samples, without inventing or padding audio.
if not 380160 <= len(data) <= 384000 or len(data)%2:raise RuntimeError(f'Invalid approximately 12-second fixture: {len(data)} bytes')
duration_ms=int((len(data)//2)/16000*1000)
uri=subprocess.check_output(['java','-cp',str(root/'shazam-classes'),'ShazamFingerprintCli',str(pcm)],text=True).strip()
now=int(time.time()*1000)
body=json.dumps({'signature':{'samplems':duration_ms,'timestamp':now,'uri':uri},'timestamp':now,'timezone':'Etc/UTC'}).encode()
url=f'https://amp.shazam.com/discovery/v5/en/US/android/-/tag/{uuid.uuid4()}/{uuid.uuid4()}?sync=true&webv3=true&sampling=true&connected=&shazamapiversion=v3&sharehub=true&video=v3'
request=urllib.request.Request(url,body,headers={'Content-Type':'application/json; charset=utf-8','User-Agent':'Dalvik/2.1.0 (Linux; U; Android 14)','Content-Language':'en_US'})
with urllib.request.urlopen(request,timeout=22) as response:
    if response.status!=200:raise RuntimeError(f'Unexpected HTTP {response.status}')
    data=response.read(262145)
if len(data)>262144:raise RuntimeError('Response too large')
result=json.loads(data);track=result.get('track',{})
if not result.get('matches') or not track.get('title'):raise RuntimeError('Shazam did not identify the public clip')
# Independently fingerprint the SAME PCM using the MIT Rust implementation and
# require both implementations to resolve to the same service track, not a guessed filename.
import asyncio, io, wave
from shazamio_core import Recognizer
wav=io.BytesIO()
with wave.open(wav,'wb') as output:
    output.setparams((1,2,16000,0,'NONE',''));output.writeframes(pcm.read_bytes())
async def reference():return await Recognizer(12).recognize_bytes(wav.getvalue())
reference_signature=asyncio.run(reference())
reference_body=json.loads(body)
reference_body['signature']['uri']=reference_signature.signature.uri
reference_body['signature']['samplems']=reference_signature.signature.samples
time.sleep(2)
reference_url=url.split('/tag/')[0]+'/tag/'+str(uuid.uuid4())+'/'+str(uuid.uuid4())+'?'+url.split('?',1)[1]
reference_request=urllib.request.Request(reference_url,json.dumps(reference_body).encode(),headers=dict(request.headers))
with urllib.request.urlopen(reference_request,timeout=22) as response:
    reference_data=response.read(262145)
if len(reference_data)>262144:raise RuntimeError('Reference response too large')
reference_result=json.loads(reference_data);reference_track=reference_result.get('track',{})
if not reference_result.get('matches') or not track.get('key') or track['key']!=reference_track.get('key'):
    raise RuntimeError('Java and independent Rust reference did not identify the same track')
if track['key']!='482734446' or track['title']!='I Will Survive' or track.get('subtitle')!='Gloria Gaynor':
    raise RuntimeError('Public fixture identity changed from the independently verified song')
print('Java/Rust independently identified track key:',track['key'])
summary='Live Shazam match: '+track['title']+' — '+track.get('subtitle','')+'\n\nExact APK Java fingerprint code and independent Rust reference agree; approximately 12-second public upstream clip. No device microphone test.\n'
print(summary)
with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:out.write(summary)
clip.unlink();pcm.unlink()
