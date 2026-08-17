import http.server
import socketserver
import os

# Set the port number for your local music server API
PORT = 8000

class MusicAPIHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # If the frontend requests the track list
        if self.path == '/tracks':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            # A simple JSON database listing your song files
            track_list = '["song1.mp3", "song2.mp3", "song3.mp3"]'
            self.wfile.write(bytes(track_list, "utf-8"))
        else:
            # Serve music files normally
            super().do_GET()

# Start the music logic streaming engine
with socketserver.TCPServer(("", PORT), MusicAPIHandler) as httpd:
    print(f"Music Backend Server running locally on port {PORT}")
    print("Your phone app can now connect to this machine to fetch audio!")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server safely.")
