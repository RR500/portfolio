import os, sys
os.chdir("/Users/riku/Downloads/ポートフォリオ")
import http.server, socketserver
handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", 3456), handler) as httpd:
    httpd.serve_forever()
