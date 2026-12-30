#!/usr/bin/env python3
import argparse, hashlib, json, pathlib, re, subprocess, urllib.request
p=argparse.ArgumentParser();p.add_argument('--revision');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[1];dest=root/'public/assets/engine';dest.mkdir(parents=True,exist_ok=True)
revision=a.revision or subprocess.check_output(['git','ls-remote','https://github.com/dkaraush/tinyasr.git','refs/heads/main'],text=True).split()[0]
if not re.fullmatch(r'[0-9a-f]{40}',revision):raise SystemExit('Specify a full commit SHA')
base=f'https://raw.githubusercontent.com/dkaraush/tinyasr/{revision}/'
items={'tinyasr.wasm':'web/tinyasr.wasm','en-es-it-pt.tzf.gz':'models/en-es-it-pt.tzf.gz','silero_vad.onnx.gz':'models/silero_vad.onnx.gz'}
files=[]
for name,path in items.items():
 print('Download',name,flush=True)
 with urllib.request.urlopen(base+path,timeout=120) as r: data=r.read()
 if not data.startswith(b'\x00asm' if name.endswith('.wasm') else b'\x1f\x8b'):raise SystemExit('Unexpected asset format: '+name)
 (dest/name).write_bytes(data);files.append({'name':name,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
with urllib.request.urlopen(base+'LICENSE',timeout=60) as r:(dest/'TinyASR-LICENSE.txt').write_bytes(r.read())
(dest/'lock.json').write_text(json.dumps({'revision':revision,'source':base,'files':files},indent=2)+'\n')
print('Asset pronti. Revision:',revision)
