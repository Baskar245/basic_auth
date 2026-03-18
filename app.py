from http.server import BaseHTTPRequestHandler, HTTPServer
import base64
import os

class AuthHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        auth_header = self.headers.get('Authorization')

        # If no credentials → keep asking
        if auth_header is None:
            self.request_auth()
            return

        # Decode credentials
        try:
            encoded = auth_header.split(' ')[1]
            decoded = base64.b64decode(encoded).decode('utf-8')
            username, password = decoded.split(':')
        except:
            self.request_auth()
            return

        # Check password
        if password == "admin":
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            # Only load page after correct login
            self.wfile.write(f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>Basic Auth</title>
                </head>
                <body style="background:black;color:white;text-align:center;margin-top:150px;font-family:Arial;">
                    <h1 style="color:lightgreen;">Welcome {username} 🎉</h1>
                    <p>Access Granted</p>
                </body>
                </html>
            """.encode())
        else:
            # Wrong password → ask again
            self.request_auth()

    def request_auth(self):
        self.send_response(401)
        self.send_header('WWW-Authenticate', 'Basic realm="Basic Auth"')
        self.end_headers()


# Run server
PORT = int(os.environ.get("PORT", 8000))
server = HTTPServer(("0.0.0.0", PORT), AuthHandler)
server.serve_forever()