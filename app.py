
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class LabHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()

            self.wfile.write(b"""
            <html>
            <head><title>My Local Security Lab</title></head>
            <body>
                <h1>Welcome to My Local Lab</h1>

                <form action="/submit" method="GET">
                    <label>Username:</label>
                    <input type="text" name="username">
                    <button type="submit">Submit</button>
                </form>
            </body>
            </html>
            """)

        elif path == "/about":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"About page of my local lab")

        elif path == "/submit":
            username = parse_qs(urlparse(self.path).query).get(
                "username", ["Guest"]
            )[0]

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()

            message = (
                "<h1>Form Submitted Successfully</h1>"
                "<p>Username: " + username + "</p>"
                '<a href="/">Go Back</a>'
            )

            self.wfile.write(message.encode("utf-8"))

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Page not found")


server = HTTPServer(("127.0.0.1", 8000), LabHandler)

print("Local lab running at http://127.0.0.1:8000")

server.serve_forever()
