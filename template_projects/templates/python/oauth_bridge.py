"""Loopback-only callback for the existing public localhost OAuth client."""
import json
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def validate_callback(params, expected, created):
    if time.time() - created > 600 or not secrets.compare_digest(params.get('state', ''), expected):
        raise ValueError('Sign-in state is invalid or expired')
    lifetime = float(params.get('expires_in', '0'))
    if params.get('error') or not params.get('access_token') or params.get('token_type', '').lower() != 'bearer' or not 0 < lifetime < float('inf'):
        raise ValueError('Zooniverse did not return a valid login')
    return {'token': params['access_token'], 'token_expires': time.time() + lifetime}


class Bridge:
    def __init__(self, port=3002):
        self.pending = {}
        self.lock = threading.Lock()
        bridge = self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass  # Never log tokens or callback data.

            def reply(self, status, body, mime='text/plain'):
                self.send_response(status)
                self.send_header('Content-Type', mime)
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Referrer-Policy', 'no-referrer')
                self.send_header('X-Content-Type-Options', 'nosniff')
                self.end_headers()
                self.wfile.write(body.encode())

            def do_GET(self):
                self.reply(200, '''<!doctype html><meta charset="utf-8"><title>Zooniverse sign-in</title>
<p id="status">Completing sign-in…</p><script>
const params = Object.fromEntries(new URLSearchParams(location.hash.slice(1)));
history.replaceState(null, '', '/');
fetch('/callback', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(params)})
.then(r => {
  if (!r.ok) {
    document.getElementById('status').textContent = 'Sign-in failed or expired. Return to the classifier and try again.';
    return;
  }
  document.getElementById('status').textContent = 'Signed in. Closing this tab…';
  window.close();
  // This remains visible only when browser policy prevents closing the tab.
  setTimeout(() => {
    document.getElementById('status').textContent = 'Signed in. Your original classifier tab is ready. You can close this tab.';
  }, 300);
})
.catch(() => {document.getElementById('status').textContent = 'Callback failed. Return to Streamlit.';});
</script>''', 'text/html; charset=utf-8')

            def do_POST(self):
                if self.path != '/callback' or self.headers.get('Origin') != f'http://localhost:{bridge.server.server_port}':
                    self.reply(403, 'Invalid callback origin')
                    return
                try:
                    size = int(self.headers.get('Content-Length', '0'))
                    if not 0 < size <= 16384:
                        raise ValueError()
                    params = json.loads(self.rfile.read(size))
                    with bridge.lock:
                        state = params.get('state', '')
                        pending = bridge.pending[state]
                        if pending.get('result'):
                            raise ValueError()
                        pending['result'] = validate_callback(params, state, pending['created'])
                    self.reply(200, 'ok')
                except (ValueError, KeyError, TypeError, AttributeError, UnicodeDecodeError):
                    self.reply(400, 'Invalid or expired callback')
        self.server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def register(self, state):
        with self.lock:
            self.pending = {k:v for k,v in self.pending.items() if time.time()-v['created'] <= 600}
            self.pending[state] = {'created': time.time()}

    def consume(self, state):
        with self.lock:
            pending = self.pending.get(state)
            if not pending:
                return None
            if time.time()-pending['created'] > 600:
                del self.pending[state]
                return None
            if pending.get('result'):
                result = self.pending.pop(state)['result']
                return result if result['token_expires'] > time.time() else None

    def close(self):
        self.server.shutdown()
        self.server.server_close()
