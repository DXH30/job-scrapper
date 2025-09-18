from http.server import BaseHTTPRequestHandler, HTTPServer
import json, sqlite3

conn = sqlite3.connect('loker.db')

class SimpleAPI(BaseHTTPRequestHandler):
    def _set_headers(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()

    def do_GET(self):
        if self.path == "/hello":
            self._set_headers()
            self.wfile.write(json.dumps({"message": "Hello World"}).encode())
        if self.path == "/loker":
            c = conn.cursor()
            rows = c.fetchall()


    def do_POST(self):
        if self.path == "/sum":
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            data = json.loads(body)
            result = data['a'] + data['b']
            self._set_headers()
            self.wfile.write(json.dumps({"result": result}).encode())

def run(server_class=HTTPServer, handler_class=SimpleAPI, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Server is running on http://localhost:{port}')
    httpd.serve_forever()

if __name__ == "__main__":
    run()
