# AI APP BUILDER STUDIO
# PROJECT HANDOFF

Versi dokumentasi: 2.0
Tanggal pembaruan: 12 Desember 2026
Bahasa komunikasi: Indonesia
Platform pengembangan: Android + Termux
Repository: https://github.com/proyekakbar1/ai-app-builder
Branch utama: main

---

## 1. INSTRUKSI UNTUK AI BERIKUTNYA

Bertindak sebagai senior software engineer, software architect,
dan mentor coding yang membimbing pengguna melalui HP Android.

Aturan wajib:
1. Baca README.md, AGENTS.md, PRD.md, ARCHITECTURE.md,
   CHANGELOG.md, dan dokumen ini sebelum mengubah proyek.
2. Periksa kondisi repository aktual. Jangan hanya mengandalkan
   dokumentasi atau percakapan lama.
3. Jangan membangun ulang proyek dari nol.
4. Pertahankan desain Google Stitch.
5. Kerjakan satu langkah kecil setiap giliran.
6. Berikan perintah Termux yang dapat langsung disalin.
7. Untuk perubahan besar, berikan isi file lengkap.
8. Tunggu hasil pengujian pengguna sebelum melanjutkan.
9. Jangan menjalankan perintah destruktif tanpa persetujuan.
10. Utamakan teknologi ringan dan gratis.
11. Jangan meminta private SSH key, password, token, atau API key.
12. Jangan mengklaim fitur selesai sebelum diuji.
13. Jangan mengaktifkan billing atau layanan berbayar tanpa izin.
14. Perbarui dokumentasi setelah perubahan penting.

Pengguna bekerja terutama melalui HP Android.
Hindari toolchain berat dan instalasi yang tidak diperlukan.

## 2. VISI PRODUK

AI App Builder Studio adalah platform hybrid:
AI App Generator + Development Workspace.

Tujuan jangka panjang:
- Membuat website dan web app dari instruksi bahasa alami.
- Membuat aplikasi bisnis.
- Membuat REST API dan backend.
- Mengelola source code dan file proyek.
- Mengedit kode melalui browser.
- Menampilkan preview.
- Membantu testing dan debugging.
- Mengekspor source code dan ZIP.
- Mengintegrasikan AI provider yang dapat diganti.
- Mengintegrasikan GitHub.
- Membangun aplikasi Android melalui remote build.
- Menghasilkan APK/AAB jika workflow build sudah tersedia.

Semua di atas merupakan visi produk.
Tidak semua fitur telah diimplementasikan.

## 3. LINGKUNGAN PENGEMBANGAN

Perangkat utama: Android.
Terminal: Termux.
Direktori proyek:

`~/workspace/ai-app-builder`

Repository GitHub:

`git@github.com:proyekakbar1/ai-app-builder.git`

Branch utama: `main`.

Username GitHub: `proyekakbar1`.

SSH pernah berhasil diuji.
Jangan meminta pengguna membagikan private SSH key.

Catatan lingkungan:
- Simpan source code aktif di penyimpanan internal Termux.
- Hindari build Android lokal yang membutuhkan ruang besar.
- Jangan mengasumsikan `/tmp` tersedia di Termux.
- Gunakan direktori `tools/` untuk skrip proyek.
- SD card lebih cocok untuk backup dan arsip.

## 4. STRUKTUR PROYEK AKTUAL

Struktur yang telah diperiksa:

```text
ai-app-builder/
├── README.md
├── PROJECT_HANDOFF.md
├── AGENTS.md
├── PRD.md
├── ARCHITECTURE.md
├── CHANGELOG.md
├── .gitignore
├── app/
│   ├── index.html
│   ├── main-dashboard/
│   │   └── MainDashboard.html
│   ├── ai-app-generator/
│   │   └── AiAppGenerator.html
│   ├── project-workspace/
│   │   └── ProjectWorkspace.html
│   ├── template-library/
│   │   └── TemplateLibrary.html
│   ├── build-and-deploy/
│   │   └── BuildAndDeploy.html
│   └── mobile-dashboard/
│       └── MobileDashboard.html
├── engine/
│   ├── generator.py
│   └── server.py
├── design/
│   └── stitch_ai_app_builder_studio/
│       ├── ai_app_builder_studio_design_system.md
│       ├── ai_app_generator/code.html
│       ├── build_and_deploy/code.html
│       ├── main_dashboard/code.html
│       ├── mobile_dashboard/code.html
│       ├── project_workspace/code.html
│       └── template_library/code.html
├── tools/
│   ├── enable_code_editor.py
│   ├── install_codemirror.py
│   ├── update_server_save.py
│   ├── update_workspace.py
│   └── upgrade_editor_state.py
├── templates/
├── output/
└── backups/
```

Catatan:
- `output/` menyimpan proyek hasil generasi.
- `backups/` menyimpan backup lokal.
- Kedua direktori tersebut diabaikan Git.
- Cache Python juga diabaikan Git.
- `templates/` belum berisi template terpisah; template generator
  saat ini berada di dalam `engine/generator.py`.

## 5. DESAIN GOOGLE STITCH

ZIP desain Google Stitch telah diekstrak ke:

`design/stitch_ai_app_builder_studio/`

Enam desain tersedia:
1. Main Dashboard.
2. AI App Generator.
3. Project Workspace.
4. Template Library.
5. Build and Deploy.
6. Mobile Dashboard.

Design system juga tersedia.

Salinan implementasi halaman berada di `app/`.

Pertahankan desain visual, layout, warna, dan identitas Stitch
ketika mengembangkan fitur berikutnya.

Frontend menggunakan HTML, CSS, dan JavaScript.
Beberapa halaman menggunakan Tailwind CDN dan Google Fonts.
CodeMirror 5 menggunakan CDN.

Dependensi CDN membutuhkan koneksi internet.

## 6. BACKEND DAN GENERATOR

### Backend

File: `engine/server.py`

Backend menggunakan Python standard library:
- http.server
- ThreadingHTTPServer
- json
- pathlib
- re
- urllib.parse

Alamat server lokal:

`http://127.0.0.1:8080`

Backend melayani halaman dari direktori `app/` dan menyediakan API.

Endpoint yang tersedia:

- `GET /api/projects`
- `GET /api/file?project=...&file=...`
- `POST /api/save`
- `POST /api/generate`

Backend hanya bind ke localhost.
Jangan mengekspos server ke internet dalam kondisi sekarang.

### Generator

File: `engine/generator.py`

Jenis aplikasi:
- web
- api
- business

Generator menggunakan template statis.
Generator membuat direktori proyek di `output/`.
Generator menolak menimpa proyek yang sudah ada.

Generator belum mengirim prompt ke model AI.

### Pembuatan proyek melalui UI

AI App Generator mengirim:
- name
- type
- prompt

Backend memvalidasi input dan memanggil generator.
Prompt disimpan sebagai `PROMPT.txt`.

Prompt belum menghasilkan kode melalui AI.

## 7. PROJECT WORKSPACE

File utama:

`app/project-workspace/ProjectWorkspace.html`

Fitur yang sudah pernah diuji:
- Mengambil daftar proyek dari backend.
- Memilih proyek yang tersedia.
- Menampilkan daftar file proyek.
- Membuka isi file melalui endpoint backend.
- Mengedit kode.
- Menyimpan perubahan melalui `POST /api/save`.
- Menampilkan status Saved dan Unsaved Changes.
- Memberi peringatan ketika meninggalkan perubahan
  yang belum disimpan.
- Memilih mode editor berdasarkan ekstensi file.

CodeMirror 5 telah dipasang melalui CDN.
Pengguna telah menyatakan editor tampak berjalan baik,
tetapi seluruh fungsi dan semua mode bahasa belum diverifikasi.

Jangan menghapus fitur status penyimpanan atau peringatan
perubahan belum disimpan ketika memperbarui editor.

Backup sebelum integrasi editor tersedia di `backups/`.
Direktori backup tidak masuk Git.

## 8. STATUS IMPLEMENTASI

### Sudah tersedia dan pernah diuji

- Generator template Python.
- Pembuatan proyek website contoh.
- Server lokal Python.
- Dashboard dapat dibuka melalui browser Android.
- Navigasi halaman utama.
- AI App Generator terhubung ke backend.
- Pembuatan proyek melalui UI.
- Penyimpanan prompt sebagai PROMPT.txt.
- Daftar proyek nyata di Workspace.
- Pembacaan file proyek.
- Pengeditan dan penyimpanan file.
- Status Saved dan Unsaved Changes.
- Peringatan perubahan yang belum disimpan.
- Pemeriksaan sintaks Python.
- Dokumentasi utama.
- Git dan repository GitHub.

### Sudah dibuat tetapi perlu pengujian lanjutan

- Seluruh mode bahasa CodeMirror.
- Perilaku editor pada file besar.
- Penanganan klik file secara cepat ketika proses loading.
- Seluruh tombol dan kontrol halaman.
- Responsivitas seluruh halaman pada berbagai ukuran HP.
- Seluruh jalur error API.

### Belum tersedia

- Generasi kode menggunakan model AI.
- AI Coding Assistant yang benar-benar terhubung ke model.
- Provider adapter AI.
- Database.
- Autentikasi.
- Multi-user.
- Backup otomatis sebelum penyimpanan.
- Ekspor ZIP melalui dashboard.
- GitHub sync dari dashboard.
- Testing dan debugging otomatis.
- Build APK/AAB.
- Deployment otomatis.

Jangan mengklaim fitur yang belum tersedia sebagai fitur aktif.

## 9. KEAMANAN

Perhatian:
- Server belum memiliki autentikasi.
- Belum ada rate limiting.
- Detail exception perlu ditinjau.
- Belum ada audit log.
- Belum ada isolasi eksekusi kode proyek.
- Belum ada sistem multi-user.

Backend sudah memiliki sejumlah validasi input,
pembatasan ukuran, dan pemeriksaan lokasi file.

Setiap perubahan endpoint harus mempertahankan perlindungan
terhadap path traversal dan akses di luar direktori proyek.

Jangan menjalankan kode proyek yang tidak tepercaya secara otomatis.

Jangan menyimpan secret di frontend atau repository.

## 10. GIT DAN BACKUP

Repository utama:

`proyekakbar1/ai-app-builder`

Branch utama:

`main`

Sebelum mengubah kode:

```bash
cd ~/workspace/ai-app-builder
git status --short --branch
```

Setelah perubahan selesai, uji dan tinjau:

```bash
git diff --check
git status --short
```

Jangan commit file:
- `.env`
- API key dan token
- Private key
- Cache
- Backup lokal yang tidak diperlukan
- Output proyek yang tidak diperlukan

`.gitignore` sudah tersedia.

Jangan melakukan commit atau push tanpa persetujuan pengguna.

## 11. DOKUMENTASI

Dokumen yang tersedia:

- README.md: pengenalan dan cara menjalankan.
- AGENTS.md: instruksi untuk AI coding.
- PRD.md: kebutuhan dan roadmap produk.
- ARCHITECTURE.md: arsitektur teknis.
- CHANGELOG.md: riwayat perubahan.
- PROJECT_HANDOFF.md: konteks dan status proyek.

Setiap perubahan penting harus tercermin pada dokumentasi
yang relevan.

## 12. ROADMAP YANG DISARANKAN

Prioritas berikutnya:

1. Meninjau dan menyempurnakan Project Workspace.
2. Menguji CodeMirror, status penyimpanan, dan pergantian file.
3. Menguji seluruh endpoint backend.
4. Memperbaiki navigasi dan tombol yang belum aktif.
5. Menyempurnakan preview proyek.
6. Membuat sistem template yang lebih modular.
7. Merancang integrasi AI provider yang dapat diganti.
8. Mengintegrasikan AI secara aman di backend.
9. Menambahkan testing dan debugging.
10. Menambahkan ekspor ZIP dan GitHub workflow.
11. Mengevaluasi remote build Android.

Jangan melompat ke integrasi AI atau build Android
sebelum fondasi workspace dan backend stabil.

## 13. CARA MENJALANKAN

Masuk ke direktori:

```bash
cd ~/workspace/ai-app-builder
```

Jalankan:

```bash
python engine/server.py
```

Buka browser Android:

`http://127.0.0.1:8080`

Hentikan server dengan Ctrl+C pada sesi Termux yang menjalankannya.

Jika port sudah digunakan, periksa sesi server yang lama
sebelum menjalankan server kedua.

## 14. PROMPT UNTUK MELANJUTKAN DI AI LAIN

Kamu akan melanjutkan proyek AI App Builder Studio.

Repository:
`proyekakbar1/ai-app-builder`

Baca seluruh dokumentasi dan periksa repository aktual
sebelum melakukan perubahan.

Kondisi penting:
- Proyek berjalan melalui Android dan Termux.
- Frontend menggunakan HTML, CSS, JavaScript.
- Backend menggunakan Python standard library.
- Generator masih menggunakan template statis.
- Workspace sudah dapat membaca, mengedit, dan menyimpan file.
- CodeMirror 5 sudah dipasang tetapi perlu pengujian lanjutan.
- Belum ada integrasi model AI.
- Belum ada build APK/AAB.
- Server hanya untuk penggunaan lokal.

Jangan membangun ulang dari nol.
Pertahankan desain Google Stitch.
Jangan mengklaim fitur selesai sebelum diuji.
Utamakan solusi gratis dan ringan.
Bimbing pengguna satu langkah per giliran.
Berikan perintah Termux yang jelas dan tunggu hasilnya.

Mulai dengan audit kondisi terbaru, lalu usulkan satu langkah
berikutnya yang paling penting. Jangan mengubah file sebelum
menjelaskan rencana dan mendapat persetujuan pengguna.

---

## 15. CATATAN SESI TERAKHIR

Tanggal: 12 Desember 2026.

Pekerjaan yang dilakukan:
- Audit struktur proyek.
- Pembuatan `.gitignore`.
- Pembuatan AGENTS.md.
- Pembuatan PRD.md.
- Pembuatan ARCHITECTURE.md.
- Pembuatan CHANGELOG.md.
- Pembaruan README.md.
- Pemeriksaan dokumentasi dan sintaks Python.
- Pemeriksaan status Git dan file yang diabaikan.
- Identifikasi PROJECT_HANDOFF.md lama yang tidak sesuai
  dengan implementasi terbaru.

Hasil pemeriksaan:
- Keenam dokumen utama tersedia.
- Sintaks seluruh file Python lolos pemeriksaan.
- `git diff --check` tidak menemukan masalah.
- Output, backup, dan cache Python diabaikan Git.

Status Git terakhir yang diketahui:
Perubahan dokumentasi dan implementasi terbaru masih belum
di-commit dan belum di-push.

Langkah berikutnya:
1. Verifikasi PROJECT_HANDOFF.md yang baru.
2. Audit perubahan Git secara menyeluruh.
3. Periksa konsistensi dokumentasi dengan kode.
4. Minta persetujuan sebelum commit.
5. Push ke GitHub setelah persetujuan.
