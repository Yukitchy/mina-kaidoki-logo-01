# 常駐受け口: POST multipart (fields: name, file) → ~/mina-kaidoki-logo-01/gen/<name>.png
import sys, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from email.parser import BytesParser
D = os.path.expanduser('~/mina-kaidoki-logo-01/gen')
class H(BaseHTTPRequestHandler):
    def do_POST(s):
        body = s.rfile.read(int(s.headers['Content-Length']))
        msg = BytesParser().parsebytes(b'Content-Type: ' + s.headers['Content-Type'].encode() + b'\r\n\r\n' + body)
        f = {p.get_param('name', header='content-disposition'): p.get_payload(decode=True) for p in msg.get_payload()}
        name = f[b'name' if b'name' in f else 'name'].decode().strip() if isinstance(list(f)[0], bytes) else f['name'].decode().strip()
        open(f'{D}/{name}.png', 'wb').write(f['file']); print('saved', name, len(f['file']), flush=True)
        s.send_response(200); s.send_header('Content-Type', 'text/html'); s.end_headers(); s.wfile.write(f'saved {name}'.encode())
HTTPServer(('127.0.0.1', int(sys.argv[1])), H).serve_forever()
