#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Krimifälle — lokaler Spielserver.
  python server.py [--port 8099]

Routen:
  /                        -> index.html (Startseite)
  /fall/<slug>/            -> <slug>/akte.html
  /f/<slug>/<nr>           -> <slug>/code-<nr>.html   (das ist das Ziel der QR-Codes)
  /qr/<slug>/<nr>          -> QR-PNG, das auf /f/<slug>/<nr> zeigt
  /qr/start                -> QR-PNG auf die Startseite
  alles andere             -> Dateien aus diesem Ordner
"""
import sys, os, socket, io, webbrowser, argparse, pathlib, http.server, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent

def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"

def qr_png(data: str, box: int = 8) -> bytes:
    """QR als PNG — robust für jede Handy-Kamera."""
    import qrcode
    from io import BytesIO
    qr = qrcode.QRCode(version=None,
                       error_correction=qrcode.constants.ERROR_CORRECT_M,
                       box_size=box, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

def qr_svg(data: str, box: int = 10) -> str:
    import qrcode
    import qrcode.image.svg
    qr = qrcode.QRCode(version=None,
                       error_correction=qrcode.constants.ERROR_CORRECT_M,
                       box_size=box, border=2,
                       image_factory=qrcode.image.svg.SvgPathImage)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image()
    svg = img.to_string().decode("utf-8")
    svg = svg.replace("<svg", '<svg style="width:100%;height:100%"', 1)
    return svg

class Handler(http.server.SimpleHTTPRequestHandler):
    base = ROOT
    ip = None
    port = 8099

    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(self.base), **kw)

    def log_message(self, fmt, *args):
        sys.stderr.write("  %s\n" % (fmt % args))

    def do_GET(self):
        p = urllib.parse.urlparse(self.path).path
        parts = [x for x in p.split("/") if x]

        if p == "/":
            return self.serve_file("index.html", "text/html; charset=utf-8")

        if p == "/qr/start":
            return self.send_png(qr_png(f"http://{self.ip}:{self.port}/"))

        if p.startswith("/qr/"):
            # /qr/<slug>/<nr>  -> PNG, das auf /f/<slug>/<nr> zeigt
            parts = [x for x in p.split("/") if x][1:]
            if len(parts) == 2:
                slug, nr = parts
                return self.send_png(qr_png(f"http://{self.ip}:{self.port}/f/{slug}/{nr}"))
            return self.err(404, "QR-Ziel unbekannt.")

        if len(parts) == 3 and parts[0] == "f":
            slug, nr = parts[1], parts[2]
            # "4", "04" und "004" sollen alle auf code-04.html zeigen
            if nr.isdigit():
                nr = f"{int(nr):02d}"
            target = f"{slug}/code-{nr}.html"
            if (self.base / target).exists():
                return self.serve_file(target, "text/html; charset=utf-8")
            return self.err(404, f"Code {nr} gibt es in {slug} nicht.")

        if len(parts) >= 2 and parts[0] == "fall":
            slug = parts[1]
            if (self.base / slug / "akte.html").exists():
                self.send_response(302)
                self.send_header("Location", f"/{slug}/akte.html")
                self.end_headers()
                return
            return self.err(404, "Fall nicht gefunden.")

        return super().do_GET()

    def serve_file(self, rel, ctype):
        fp = self.base / rel
        if not fp.exists():
            return self.err(404, "fehlt: " + rel)
        data = fp.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def send_png(self, png):
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(png)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(png)

    def send_svg(self, svg):
        data = svg.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def err(self, code, msg):
        body = f"<html><body style='background:#111;color:#eee;font-family:monospace;padding:40px'><h2>{code}</h2><p>{msg}</p><p><a style='color:#c9a26a' href='/'>Startseite</a></p></body></html>".encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def port_busy(port: int) -> bool:
    """Prüft, ob schon ein Server auf dem Port antwortet.

    Windows erlaubt mit SO_REUSEADDR mehrere gebundene Sockets auf denselben
    Port — dann beantwortet zufällig eine alte Instanz die Anfragen.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8099)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    if port_busy(a.port):
        print("")
        print(f"  Auf Port {a.port} läuft schon ein Server.")
        print("  Entweder im Browser öffnen oder das andere Fenster schließen.")
        print("")
        return
    ip = lan_ip()
    Handler.ip = ip
    Handler.port = a.port
    srv = http.server.ThreadingHTTPServer(("0.0.0.0", a.port), Handler)
    url = f"http://{ip}:{a.port}/"
    print("")
    print("  ╔══════════════════════════════════════════════════════╗")
    print("  ║                 KRIMIFÄLLE  ·  Server                ║")
    print("  ╚══════════════════════════════════════════════════════╝")
    print("")
    print(f"  Am Laptop:   http://localhost:{a.port}/")
    print(f"  Am Handy:    {url}")
    print("               (Handy muss im selben WLAN sein)")
    print("")
    print("  Beenden mit Strg + C")
    print("")
    if not a.no_browser:
        try:
            webbrowser.open(f"http://localhost:{a.port}/")
        except Exception:
            pass
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server beendet.\n")

if __name__ == "__main__":
    main()
