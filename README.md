# AI App Builder Studio

Platform pengembangan aplikasi berbantuan AI yang dirancang agar dapat dikelola melalui browser Android dan Termux.

Proyek ini dikembangkan secara bertahap dengan pendekatan gratis terlebih dahulu, modular, ringan, dan mudah dikembangkan.

> **Status:** Early Development — generator saat ini masih menggunakan template statis, belum menghasilkan kode melalui model AI.

## Tujuan Proyek

Membangun studio yang nantinya dapat membantu pengguna:
- Membuat website dan web app.
- Membuat aplikasi bisnis.
- Membuat REST API.
- Mengelola dan mengedit source code.
- Melihat preview proyek.
- Menjalankan pengujian dan debugging.
- Menghasilkan file ZIP dan dokumentasi.
- Mengembangkan aplikasi Android dan menghasilkan APK/AAB melalui build jarak jauh.

Fitur yang masih direncanakan tidak dianggap tersedia sebelum selesai dibuat dan diuji.

## Fitur yang Sudah Tersedia

- Dashboard berbasis web.
- AI App Generator dengan pilihan jenis aplikasi.
- Generator proyek berbasis template statis.
- Penyimpanan proyek di direktori output.
- Daftar proyek dan file.
- Membaca file proyek melalui backend.
- Project Workspace.
- Editor kode CodeMirror 5.
- Menyimpan perubahan file.
- Status perubahan Saved dan Unsaved.
- Peringatan perubahan yang belum disimpan.
- Desain UI dari Google Stitch.

## Teknologi

- HTML, CSS, dan JavaScript.
- Python standard library.
- Python HTTP server.
- CodeMirror 5.
- Git dan GitHub.
- Termux pada Android.

## Struktur Proyek

```text
ai-app-builder/
├── app/              # Frontend
├── engine/           # Backend dan generator
├── design/           # Hasil desain Google Stitch
├── output/           # Proyek hasil generasi
├── templates/        # Template terpisah (pengembangan)
├── tools/            # Skrip pemeliharaan
├── backups/          # Backup lokal
├── AGENTS.md         # Instruksi AI coding
├── PRD.md            # Product requirements
├── ARCHITECTURE.md   # Arsitektur teknis
├── CHANGELOG.md      # Riwayat perubahan
└── PROJECT_HANDOFF.md
```

## Menjalankan di Termux

Pastikan Python sudah tersedia.

Masuk ke direktori proyek:

```bash
cd ~/workspace/ai-app-builder
```

Jalankan server:

```bash
python engine/server.py
```

Buka browser Android:

```text
http://127.0.0.1:8080
```

Hentikan server dengan `Ctrl+C` pada sesi Termux yang menjalankannya.

## Generator Saat Ini

Generator mendukung:
- `web`
- `api`
- `business`

Generator menggunakan template statis. Prompt pengguna saat ini disimpan sebagai `PROMPT.txt` dan belum dikirim ke model AI.

## Roadmap

1. Merapikan dokumentasi dan struktur proyek.
2. Menyempurnakan Project Workspace dan editor.
3. Mengembangkan sistem template.
4. Mengintegrasikan AI provider yang dapat diganti.
5. Menambahkan preview, testing, dan debugging.
6. Mengembangkan ekspor proyek dan integrasi GitHub.
7. Mengembangkan remote build untuk APK/AAB.
8. Menambahkan keamanan dan pengelolaan proyek yang lebih matang.

## Prinsip Pengembangan

- Gratis terlebih dahulu.
- Mobile-first.
- Ringan untuk Android.
- Modular dan mudah dipelihara.
- Validasi semua input.
- Jangan menyimpan API key di frontend.
- Jangan menjalankan kode proyek tanpa isolasi yang aman.
- Dokumentasikan setiap perubahan penting.

## Dokumentasi

- [AGENTS.md](AGENTS.md)
- [PRD.md](PRD.md)
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [CHANGELOG.md](CHANGELOG.md)
- [PROJECT_HANDOFF.md](PROJECT_HANDOFF.md)

## Repository

GitHub: https://github.com/proyekakbar1/ai-app-builder

## Status

Proyek masih dalam tahap pengembangan aktif. Fitur, arsitektur, dan roadmap dapat berubah mengikuti hasil pengujian.
