
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

TEMPLATES = {
    "web": {
        "index.html": """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main>
        <h1>{name}</h1>
        <p>Aplikasi berhasil dibuat!</p>
    </main>
    <script src="script.js"></script>
</body>
</html>
""",
        "style.css": """body {
    font-family: Arial, sans-serif;
    background: #f4f4f4;
    margin: 0;
    padding: 40px;
}

main {
    max-width: 600px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 12px;
}
""",
        "script.js": """console.log("Aplikasi {name} berhasil dijalankan!");
"""
    },

    "api": {
        "app.py": """from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class API(BaseHTTPRequestHandler):
    def do_GET(self):
        data = {
            "app": "{name}",
            "status": "success"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

server = HTTPServer(("0.0.0.0", 8000), API)

print("API berjalan di port 8000")
server.serve_forever()
"""
    },

    "business": {
        "index.html": """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name}</title>
</head>
<body>
    <h1>Dashboard {name}</h1>
    <p>Selamat datang di aplikasi bisnis Anda.</p>
</body>
</html>
"""
    }
}


def generate(name, app_type):
    if app_type not in TEMPLATES:
        print("Jenis aplikasi tidak tersedia.")
        print("Pilihan: web, api, business")
        return

    safe_name = "".join(
        c if c.isalnum() or c in "-_" else "-"
        for c in name
    ).strip("-_")

    if not safe_name:
        print("Nama aplikasi tidak valid.")
        return

    project_dir = OUTPUT_DIR / safe_name

    if project_dir.exists():
        print("Proyek sudah ada. Tidak ada file yang ditimpa.")
        return

    project_dir.mkdir(parents=True)

    for filename, content in TEMPLATES[app_type].items():
        file_path = project_dir / filename

        file_path.write_text(
            content.replace("{name}", name),
            encoding="utf-8"
        )

    print("\nBERHASIL!")
    print("Nama:", name)
    print("Jenis:", app_type)
    print("Lokasi:", project_dir)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("CARA PAKAI:")
        print("python engine/generator.py NAMA JENIS")
        print("\nJenis aplikasi:")
        print("web")
        print("api")
        print("business")
    else:
        generate(sys.argv[1], sys.argv[2])

