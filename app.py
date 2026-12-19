import logging
from http.server import BaseHTTPRequestHandler, HTTPServer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            logging.info("GET / -> 200 OK")
            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Hello from DevOps Final Project (Lab 15)!")
        else:
            logging.warning(f"GET {self.path} -> 404 Not Found")
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    logging.info("Starting server on port 5000")
    server = HTTPServer(("0.0.0.0", 5000), Handler)
    server.serve_forever()
