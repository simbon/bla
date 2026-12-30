#!/usr/bin/env python3
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import argparse
p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8000);a=p.parse_args()
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(Path(__file__).resolve().parents[1]/'public'),**kwargs)
 def end_headers(self):
  self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('Permissions-Policy','microphone=(), camera=(), geolocation=()');super().end_headers()
 def do_POST(self):
  self.close_connection=True;self.send_error(405,'Local share only')
 def log_request(self,*args):pass
Handler.extensions_map.update({'.wasm':'application/wasm','.webmanifest':'application/manifest+json','.js':'text/javascript','.json':'application/json'})
print(f'http://localhost:{a.port}',flush=True);ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
