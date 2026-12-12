import json
import re
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from generator import generate

BASE_DIR = Path(__file__).resolve().parent.parent
APP_DIR = BASE_DIR / "app"
OUTPUT_DIR = BASE_DIR / "output"

APP_TYPES = {
    "Website": "web",
    "Web App": "web",
    "Business App": "business",
    "REST API": "api",
}


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(APP_DIR), **kwargs)

    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/projects":
            projects = []

            OUTPUT_DIR.mkdir(exist_ok=True)

            for folder in sorted(OUTPUT_DIR.iterdir()):
                if not folder.is_dir():
                    continue

                files = sorted(
                    str(p.relative_to(folder))
                    for p in folder.rglob("*")
                    if p.is_file()
                )

                prompt_file = folder / "PROMPT.txt"
                prompt = (
                    prompt_file.read_text(encoding="utf-8")
                    if prompt_file.is_file()
                    else ""
                )

                if "app.py" in files:
                    app_type = "REST API"
                elif "style.css" in files:
                    app_type = "Website / Web App"
                else:
                    app_type = "Business App"

                projects.append({
                    "name": folder.name,
                    "type": app_type,
                    "files": files,
                    "prompt": prompt
                })

            self.send_json(200, {
                "success": True,
                "projects": projects
            })
            return

        if parsed.path == "/api/file":
            params = parse_qs(parsed.query)
            project = params.get("project", [""])[0]
            filename = params.get("file", [""])[0]

            if not re.fullmatch(r"[A-Za-z0-9_-]+", project):
                self.send_json(400, {"success": False, "message": "Nama proyek tidak valid."})
                return

            project_dir = (OUTPUT_DIR / project).resolve()
            file_path = (project_dir / filename).resolve()

            if project_dir not in file_path.parents or not file_path.is_file():
                self.send_json(404, {"success": False, "message": "File tidak ditemukan."})
                return

            if file_path.stat().st_size > 1024 * 1024:
                self.send_json(413, {"success": False, "message": "File terlalu besar untuk ditampilkan."})
                return

            try:
                content = file_path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                self.send_json(415, {"success": False, "message": "File bukan teks UTF-8."})
                return

            self.send_json(200, {
                "success": True,
                "project": project,
                "file": filename,
                "content": content
            })
            return

        super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)

        try:
            length = int(self.headers.get("Content-Length", "0"))

            if length <= 0 or length > 1024 * 1024 + 16384:
                self.send_json(400, {
                    "success": False,
                    "message": "Ukuran permintaan tidak valid."
                })
                return

            payload = json.loads(
                self.rfile.read(length).decode("utf-8")
            )

            if parsed.path == "/api/save":
                project = str(payload.get("project", "")).strip()
                filename = str(payload.get("file", "")).strip()
                content = payload.get("content")

                if not re.fullmatch(r"[A-Za-z0-9_-]+", project):
                    self.send_json(400, {
                        "success": False,
                        "message": "Nama proyek tidak valid."
                    })
                    return

                if not filename or "\\" in filename:
                    self.send_json(400, {
                        "success": False,
                        "message": "Nama file tidak valid."
                    })
                    return

                relative_path = Path(filename)

                if relative_path.is_absolute() or ".." in relative_path.parts:
                    self.send_json(400, {
                        "success": False,
                        "message": "Jalur file tidak diizinkan."
                    })
                    return

                if not isinstance(content, str):
                    self.send_json(400, {
                        "success": False,
                        "message": "Isi file harus berupa teks."
                    })
                    return

                encoded = content.encode("utf-8")

                if len(encoded) > 1024 * 1024:
                    self.send_json(413, {
                        "success": False,
                        "message": "Ukuran file maksimal 1 MB."
                    })
                    return

                project_dir = (OUTPUT_DIR / project).resolve()
                file_path = (project_dir / relative_path).resolve()

                if (
                    not project_dir.is_dir()
                    or project_dir not in file_path.parents
                    or not file_path.is_file()
                ):
                    self.send_json(404, {
                        "success": False,
                        "message": "File proyek tidak ditemukan."
                    })
                    return

                file_path.write_bytes(encoded)

                self.send_json(200, {
                    "success": True,
                    "message": "File berhasil disimpan.",
                    "project": project,
                    "file": filename
                })
                return

            if parsed.path != "/api/generate":
                self.send_json(404, {
                    "success": False,
                    "message": "Endpoint tidak ditemukan."
                })
                return

            name = str(payload.get("name", "")).strip()
            app_type = str(payload.get("type", "")).strip()
            prompt = str(payload.get("prompt", "")).strip()

            if not name or len(name) > 50:
                self.send_json(400, {
                    "success": False,
                    "message": "Nama proyek wajib diisi (maksimal 50 karakter)."
                })
                return

            if not prompt or len(prompt) > 10000:
                self.send_json(400, {
                    "success": False,
                    "message": "Prompt wajib diisi dan maksimal 10.000 karakter."
                })
                return

            if app_type not in APP_TYPES:
                self.send_json(400, {
                    "success": False,
                    "message": "Jenis aplikasi belum didukung."
                })
                return

            safe_name = re.sub(
                r"[^A-Za-z0-9_-]+", "-", name
            ).strip("-_")

            if not safe_name:
                self.send_json(400, {
                    "success": False,
                    "message": "Nama proyek tidak valid."
                })
                return

            project_dir = OUTPUT_DIR / safe_name

            if project_dir.exists():
                self.send_json(409, {
                    "success": False,
                    "message": "Nama proyek sudah digunakan. Silakan gunakan nama lain."
                })
                return

            generate(name, APP_TYPES[app_type])

            if not project_dir.is_dir():
                self.send_json(500, {
                    "success": False,
                    "message": "Proyek gagal dibuat."
                })
                return

            (project_dir / "PROMPT.txt").write_text(
                prompt, encoding="utf-8"
            )

            files = sorted(
                str(p.relative_to(project_dir))
                for p in project_dir.rglob("*")
                if p.is_file()
            )

            self.send_json(200, {
                "success": True,
                "message": "Proyek berhasil dibuat.",
                "name": name,
                "type": app_type,
                "folder": safe_name,
                "files": files
            })

        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {
                "success": False,
                "message": "Data permintaan tidak valid."
            })
        except Exception as error:
            self.send_json(500, {
                "success": False,
                "message": "Terjadi kesalahan pada server.",
                "detail": str(error)
            })


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 8080), AppHandler)
    print("AI App Builder Studio berjalan di http://127.0.0.1:8080")
    print("Tekan CTRL+C untuk menghentikan server.")
    server.serve_forever()
