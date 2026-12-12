from pathlib import Path

path = Path("engine/server.py")
source = path.read_text(encoding="utf-8")

start = source.find("    def do_POST(self):")
end = source.find("\n\nif __name__ == \"__main__\":", start)

if start == -1 or end == -1:
    raise SystemExit("Struktur server.py tidak sesuai. File tidak diubah.")

new_method = '''    def do_POST(self):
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

                if not filename or "\\\\" in filename:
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
'''

path.write_text(
    source[:start] + new_method + source[end:],
    encoding="utf-8"
)

print("Endpoint Save berhasil ditambahkan.")
