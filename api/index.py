# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write("Vercel works!".encode("utf-8"))
        return
