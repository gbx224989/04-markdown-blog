"""Simple dev server for previewing the blog."""
import argparse
import sys
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler


def serve():
    """Start a simple HTTP server to preview the blog."""
    parser = argparse.ArgumentParser(
        description='Preview the generated blog locally'
    )
    parser.add_argument(
        '--dir', '-d',
        default='.',
        help='Directory to serve (default: current directory)'
    )
    parser.add_argument(
        '--port', '-p',
        type=int,
        default=8000,
        help='Port to serve on (default: 8000)'
    )
    
    args = parser.parse_args()
    
    serve_dir = Path(args.dir)
    if not serve_dir.exists():
        print(f"Error: Directory '{serve_dir}' does not exist")
        sys.exit(1)
    
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(serve_dir), **kw)
        
        def log_message(self, format, *a):
            print(f"{self.client_address[0]} - {format % a}")
    
    server = HTTPServer(('', args.port), Handler)
    print(f"Serving {serve_dir} at http://localhost:{args.port}")
    print("Press Ctrl+C to stop")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()
