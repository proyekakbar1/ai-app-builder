# ARCHITECTURE
# AI App Builder Studio

Versi: 1.0
Status: Arsitektur awal berdasarkan implementasi yang diaudit.

---

## 1. Tujuan

Dokumen ini menjelaskan struktur teknis AI App Builder Studio,
hubungan antarbagian, API, alur data, keamanan, dan arah
pengembangan arsitektur.

Arsitektur harus sederhana, modular, ringan, dan dapat
dikembangkan melalui Android dan Termux.

## 2. Prinsip Arsitektur

- Pertahankan teknologi ringan selama masih memadai.
- Backend awal menggunakan Python standard library.
- Frontend menggunakan HTML, CSS, dan JavaScript.
- Pisahkan UI, backend, generator, dan penyimpanan proyek.
- AI provider harus dapat diganti.
- Jangan menyimpan secret pada frontend.
- Jangan menjalankan kode tidak tepercaya tanpa isolasi.
- Dokumentasikan perubahan kontrak API.

## 3. Arsitektur Aktual

### Frontend

Lokasi: `app/`

Halaman:
- `index.html`
- `main-dashboard/MainDashboard.html`
- `ai-app-generator/AiAppGenerator.html`
- `project-workspace/ProjectWorkspace.html`
- `template-library/TemplateLibrary.html`
- `build-and-deploy/BuildAndDeploy.html`
- `mobile-dashboard/MobileDashboard.html`

Teknologi:
- HTML.
- CSS.
- JavaScript.
- Tailwind CDN pada halaman yang menggunakannya.
- CodeMirror 5 melalui CDN pada Project Workspace.

Frontend berjalan melalui browser dan berkomunikasi
dengan backend menggunakan HTTP dan JSON.

Dependensi CDN memerlukan koneksi internet.
Ketersediaan halaman dan editor perlu diuji ketika offline.

### Backend

Lokasi: `engine/server.py`

Teknologi:
- Python.
- http.server.
- ThreadingHTTPServer.
- json.
- pathlib.
- re.
- urllib.parse.

Alamat lokal:
`http://127.0.0.1:8080`

Server:
- Menyediakan file statis dari direktori app.
- Menyediakan endpoint API.
- Mengelola daftar proyek.
- Membaca file proyek.
- Menyimpan perubahan file.
- Membuat proyek melalui generator.

Server saat ini hanya bind ke localhost.
Jangan mengubahnya menjadi server publik tanpa autentikasi,
kontrol akses, dan perlindungan keamanan yang sesuai.

### Generator

Lokasi: `engine/generator.py`

Generator berbasis template statis.

Jenis yang tersedia:
- web
- api
- business

Generator:
1. Memvalidasi jenis aplikasi.
2. Membuat nama folder aman.
3. Menolak menimpa proyek yang sudah ada.
4. Membuat direktori proyek.
5. Menulis file berdasarkan template.

Generator belum memproses prompt melalui model AI.

### Penyimpanan

Lokasi:
- Source code: repository.
- Proyek hasil generasi: `output/`.
- Backup lokal: `backups/`.

Direktori output berisi proyek pengguna dan diabaikan Git
melalui `.gitignore`.

Backup lokal juga diabaikan Git.
Backup penting harus disimpan secara terpisah.

## 4. Diagram Komponen

```text
Android Browser
      |
      | HTTP
      v
Python HTTP Server
      |
      +---- Static App Files
      |
      +---- /api/projects
      |
      +---- /api/file
      |
      +---- /api/save
      |
      +---- /api/generate
                    |
                    v
              Generator
                    |
                    v
              output/<project>
```

Arsitektur target jangka panjang:

```text
Frontend
   |
Backend API
   |
   +---- Project Service
   |
   +---- File Service
   |
   +---- Generator Orchestrator
   |          |
   |          +---- Template Engine
   |          |
   |          +---- AI Provider Adapter
   |
   +---- Validation and Testing
   |
   +---- Build Service
   |
   +---- GitHub Integration
   |
   +---- Storage
```

Diagram target adalah rencana, bukan implementasi saat ini.

## 5. Kontrak API Aktual

### GET /api/projects

Tujuan:
Mengambil daftar proyek di direktori output.

Respons sukses:

```json
{
  "success": true,
  "projects": [
    {
      "name": "ContohProyek",
      "type": "Website / Web App",
      "files": ["index.html", "style.css"],
      "prompt": "Deskripsi proyek"
    }
  ]
}
```

Catatan:
Jenis proyek saat ini ditebak dari keberadaan file
`app.py` atau `style.css`.

### GET /api/file

Parameter:
- project
- file

Contoh:

`/api/file?project=ContohProyek&file=index.html`

Respons sukses:

```json
{
  "success": true,
  "project": "ContohProyek",
  "file": "index.html",
  "content": "<!DOCTYPE html>"
}
```

Batas ukuran file yang dapat dibaca: 1 MB.
File harus berupa teks UTF-8.

### POST /api/save

Tujuan:
Menyimpan isi file proyek yang sudah ada.

Request:

```json
{
  "project": "ContohProyek",
  "file": "index.html",
  "content": "<h1>Halo</h1>"
}
```

Respons sukses:

```json
{
  "success": true,
  "message": "File berhasil disimpan.",
  "project": "ContohProyek",
  "file": "index.html"
}
```

Batas ukuran file: 1 MB.
Endpoint hanya mengizinkan file yang sudah ada dalam
direktori proyek.

### POST /api/generate

Request:

```json
{
  "name": "ContohProyek",
  "type": "Website",
  "prompt": "Buat website sederhana"
}
```

Jenis yang diterima:
- Website
- Web App
- Business App
- REST API

Respons sukses berisi:
- success
- message
- name
- type
- folder
- files

Prompt saat ini hanya disimpan sebagai `PROMPT.txt`.
Prompt belum diteruskan ke model AI.

## 6. Alur Data

### Pembuatan proyek

1. Pengguna membuka AI App Generator.
2. Pengguna memasukkan nama, jenis, dan prompt.
3. Frontend mengirim POST `/api/generate`.
4. Backend memvalidasi input.
5. Backend memanggil generator.
6. Generator membuat file template.
7. Backend menyimpan prompt.
8. Backend mengembalikan daftar file.
9. Frontend menampilkan hasil.

### Membuka proyek

1. Workspace meminta GET `/api/projects`.
2. Backend membaca direktori output.
3. Frontend menampilkan daftar proyek.
4. Pengguna memilih proyek.
5. Pengguna memilih file.
6. Frontend meminta GET `/api/file`.
7. Editor menampilkan konten file.

### Menyimpan file

1. Pengguna mengubah kode.
2. Editor mendeteksi perubahan.
3. UI menampilkan status Unsaved.
4. Pengguna menekan Save.
5. Frontend mengirim POST `/api/save`.
6. Backend memvalidasi lokasi dan isi file.
7. Backend menyimpan file.
8. Frontend memperbarui status menjadi Saved.

## 7. Keamanan

### Validasi input

- Nama proyek dibatasi karakter yang diizinkan.
- Prompt dibatasi panjangnya.
- Jenis aplikasi harus termasuk daftar yang didukung.
- Ukuran request dibatasi.
- Isi file harus berupa teks.

### Path traversal

Endpoint file dan save harus memastikan hasil resolve
tetap berada di dalam direktori proyek.

Setiap perubahan pada logika path harus diuji dengan:
- Path normal.
- Path relatif.
- Path dengan `..`.
- Path absolut.
- Nama proyek tidak valid.
- Symlink jika didukung lingkungan.

### Risiko yang masih perlu ditangani

1. Server belum memiliki autentikasi.
2. Tidak ada pembatasan jumlah request.
3. Detail exception backend dapat dikirim ke klien.
4. Belum ada mekanisme backup otomatis sebelum save.
5. Belum ada isolasi eksekusi proyek.
6. Belum ada sistem hak akses multi-user.
7. Belum ada audit log.

Server hanya boleh digunakan secara lokal dalam kondisi
sekarang. Jangan mengeksposnya ke internet.

## 8. Arsitektur AI Masa Depan

Target dibuat sebagai lapisan terpisah:

```text
Generator Orchestrator
        |
        v
AI Provider Interface
        |
        +---- Provider A
        |
        +---- Provider B
        |
        +---- Provider C
```

Tanggung jawab provider adapter:
- Menerima instruksi generasi.
- Mengirim request ke provider.
- Mengelola konfigurasi model.
- Mengembalikan respons terstruktur.
- Menangani error dan batas kuota.

Ketentuan:
- API key hanya berada di backend.
- Provider dapat diganti.
- Generator template tetap tersedia.
- Respons AI harus divalidasi.
- File yang dihasilkan harus dibatasi ukuran dan jumlahnya.
- Pengguna harus dapat meninjau perubahan.
- Kode tidak tepercaya tidak boleh dijalankan otomatis.

Belum ada provider AI yang diintegrasikan pada versi saat ini.

## 9. Build dan Deployment Masa Depan

Build Android sebaiknya dilakukan melalui runner jarak jauh
seperti CI, bukan toolchain besar di HP.

Alur target:

```text
Project Source
      |
      v
Build Request
      |
      v
Remote Build Runner
      |
      v
Build Logs and Status
      |
      v
APK / AAB / ZIP Artifact
```

Ketersediaan runner gratis, kuota, dan penyimpanan
harus diperiksa sebelum implementasi.

## 10. GitHub dan Version Control

Repository:
`proyekakbar1/ai-app-builder`

Branch utama:
`main`

Git digunakan untuk:
- Version control source code.
- Riwayat perubahan.
- Kolaborasi AI.
- Backup source code.
- Pemulihan versi.

Direktori output dan backup lokal tidak otomatis
masuk repository.

Jangan memasukkan secret, cache, atau file build besar.

## 11. Pengujian Arsitektur

Pengujian yang perlu dipertahankan:

- Python syntax check.
- Generator untuk setiap jenis aplikasi.
- Penolakan nama proyek duplikat.
- Daftar proyek.
- Membaca file.
- Menolak path traversal.
- Menyimpan file.
- Menolak file terlalu besar.
- Validasi input generator.
- Navigasi frontend.
- Status editor.
- Peringatan perubahan belum disimpan.
- Preview website.

Pengujian yang belum dijalankan harus ditandai
sebagai belum diverifikasi.

## 12. Aturan Perubahan Arsitektur

Sebelum mengganti framework atau menambah dependensi besar:
1. Jelaskan masalah yang hendak diselesaikan.
2. Bandingkan minimal satu alternatif ringan.
3. Jelaskan dampak pada Android dan Termux.
4. Jelaskan biaya dan ketergantungan eksternal.
5. Minta persetujuan pengguna.

Setiap perubahan arsitektur harus memperbarui dokumen ini,
PROJECT_HANDOFF.md, dan CHANGELOG.md.

---

Dokumen ini harus mengikuti implementasi aktual.
Jika kode berubah, dokumentasi harus diperbarui.
