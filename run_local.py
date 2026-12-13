"""Start a local preview server for Indices Explorer."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
ADDRESS = ("127.0.0.1", 8000)
print("Indices Explorer is available at http://127.0.0.1:8000")
print("Press Ctrl+C to stop the preview server.")
ThreadingHTTPServer(ADDRESS, SimpleHTTPRequestHandler).serve_forever()
