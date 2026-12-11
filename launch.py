#!/usr/bin/env python3
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import threading, webbrowser, socket, time

ROOT = Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def log_message(self, fmt, *args):
        print("[EHO]", fmt % args)

with socket.socket() as sock:
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
url = f"http://127.0.0.1:{port}/"
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
print("\nЭ.Х.О. — физическая песочница")
print(f"Открываю: {url}")
print("Сервер работает. Для остановки нажми Ctrl+C в этом окне.\n")
time.sleep(0.3)
webbrowser.open(url)
try:
    while thread.is_alive():
        thread.join(1)
except KeyboardInterrupt:
    print("\nОстанавливаю локальный сервер…")
finally:
    server.shutdown()
    server.server_close()
