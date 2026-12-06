from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import time

posts = [
    {
        "userId": 1,
        "id": i,
        "title": f"Test Post {i}",
        "body": "Performance testing sample data"
    }
    for i in range(1, 101)
]

class TestAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(0.1)
        status = 200

        if self.path == "/posts":
            data = posts
        elif self.path.startswith("/posts/"):
            parts = self.path.split("/")
            try:
                post_id = int(parts[2])
                if 1 <= post_id <= 100:
                    if len(parts) == 4 and parts[3] == "comments":
                        data = [{"postId": post_id, "body": "Test comment"}]
                    else:
                        data = posts[post_id - 1]
                else:
                    data = {}
                    status = 404
            except ValueError:
                data = {}
                status = 404
        else:
            data = {}
            status = 404

        response = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, format, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 8000), TestAPI)
print("Test API running at http://localhost:8000")
server.serve_forever()