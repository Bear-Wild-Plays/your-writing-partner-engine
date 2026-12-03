import http.server
import os
import socketserver

port = int(os.environ.get("PORT", "8000"))
os.chdir("public")
handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("0.0.0.0", port), handler) as httpd:
    httpd.serve_forever()
