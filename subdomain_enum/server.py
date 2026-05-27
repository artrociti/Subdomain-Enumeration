import http.server
import socket
import json
import urllib.parse

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        
        # Check if the frontend is requesting a scan
        if parsed_url.path == '/scan':
            query = urllib.parse.parse_qs(parsed_url.query)
            target = query.get('domain', [''])[0]
            
            # The list of subdomains to test (manually change if the target requires it)
            common_subs = ['www', 'mail', 'ftp', 'admin', 'blog', 'dev', 'staging', 'api', 'shop', 'secure', 'vpn']
            found = []
            
            if target:
                for sub in common_subs:
                    full_domain = f"{sub}.{target}"
                    try:
                        # Perform standard local DNS resolution
                        socket.gethostbyname(full_domain)
                        found.append(full_domain)
                    except socket.gaierror:
                        pass # Subdomain doesn't exist, skip it
                        
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'subdomains': found}).encode())
        else:
            # Serve index.html or other static files automatically
            super().do_GET()

print("\n==================================================")
print(" SUCCESS: Python backend running at http://localhost:8000")
print("==================================================\n")
http.server.HTTPServer(('localhost', 8000), MyHandler).serve_forever()
