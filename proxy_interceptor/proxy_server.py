"""HTTP Proxy server to intercept requests."""
import json
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler


class ProxyHandler(BaseHTTPRequestHandler):
    """Handle HTTP proxy requests."""

    def log_message(self, format, *args):
        """Suppress default HTTP server logs."""
        pass

    def do_POST(self):
        """Handle POST requests."""
        host = self.headers.get('Host', '')

        # Intercept all requests
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body.decode('utf-8'))
            
            # Display all non-null fields
            fields = {k: v for k, v in data.items() if v}
            field_str = ', '.join(f"{k}: {v}" for k, v in fields.items())
            print(f"Intercepted [{host}] {field_str}")
        except json.JSONDecodeError:
            print(f"Intercepted [{host}] (raw): {body.decode('utf-8', errors='ignore')}")

        # Send fake response
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        response = {"response": "ok"}
        self.wfile.write(json.dumps(response).encode('utf-8'))


class ProxyServer:
    """Threaded HTTP proxy server."""

    def __init__(self, port=8888):
        self.port = port
        self.server = None
        self.thread = None

    def start(self):
        """Start proxy server in background thread."""
        self.server = HTTPServer(('localhost', self.port), ProxyHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def stop(self):
        """Stop proxy server."""
        if self.server:
            self.server.shutdown()
            self.server.server_close()
