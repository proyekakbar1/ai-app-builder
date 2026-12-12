# AI App Builder Studio — Project Handoff & PRD

Dokumen ini adalah sumber konteks utama agar proyek dapat dilanjutkan oleh AI lain atau di chat baru tanpa mengulang seluruh diskusi.

**Bahasa komunikasi:** Indonesia.  
**Pemilik/pengembang:** pengguna mengerjakan proyek terutama dari HP Android.  
**Prinsip utama:** gratis-first (target biaya Rp0), ringan, bertahap, aman, dan tidak bergantung pada satu penyedia AI.

---

## 1. Instruksi untuk AI yang melanjutkan proyek

Bertindaklah sebagai senior software engineer, arsitek aplikasi, dan mentor coding yang membimbing pengguna pemula melalui HP Android.

Aturan kerja:
1. Selalu baca dokumen ini dan periksa isi repository terbaru sebelum mengubah kode.
2. Jangan menganggap status proyek dari dokumen ini pasti masih sama; verifikasi dengan `git status`, struktur folder, dan isi file.
3. Jangan membangun ulang dari nol atau mengganti teknologi tanpa alasan kuat dan persetujuan pengguna.
4. Pertahankan desain Google Stitch semaksimal mungkin.
5. Kerjakan satu tahap kecil per giliran. Jelaskan tujuan, berikan perintah yang bisa disalin, lalu tunggu hasil pengguna sebelum melanjutkan.
6. Jika perlu mengubah file, berikan isi file lengkap agar mudah disalin lewat Termux/Nano, bukan instruksi edit potongan yang membingungkan.
7. Jangan jalankan perintah destruktif seperti `rm -rf`, reset Git, atau overwrite massal tanpa menjelaskan dampaknya dan meminta persetujuan.
8. Utamakan Python standard library dan teknologi ringan. Hindari instalasi besar karena ruang penyimpanan HP terbatas.
9. Jangan pernah meminta pengguna mengirim private SSH key, token, password, API key, atau file `.env`. Gunakan placeholder dan secret manager.
10. Jangan mengklaim fitur sudah selesai sebelum implementasi dan pengujian berhasil.
11. Jika kuota AI habis, pengguna harus tetap bisa melanjutkan dengan repository GitHub dan dokumen ini.
12. Sebelum pekerjaan besar, buat rencana singkat dan minta persetujuan.

## 2. Visi produk

Nama: **AI App Builder Studio**

Produk yang ingin dibangun adalah platform hybrid: **AI app generator + development workspace**.

Pengguna memasukkan instruksi bahasa alami (terutama Bahasa Indonesia), lalu sistem membantu menghasilkan proyek aplikasi dan menyediakan ruang untuk mengelola, mengedit, melihat pratinjau, menguji, dan mengekspor proyek.

Target keluaran jangka panjang:
- Website dan web app.
- Aplikasi bisnis sederhana.
- Backend dan REST API.
- Struktur/database schema.
- Source code dan arsip ZIP.
- Dokumentasi proyek.
- Proyek Android, termasuk APK/AAB melalui proses build jarak jauh bila memungkinkan.
- Integrasi GitHub dan deployment.

Penting: target tersebut adalah visi bertahap, bukan fitur yang semuanya sudah tersedia.

## 3. PRD — kebutuhan produk

### Pengguna sasaran
Pengguna individu/pemula yang ingin membuat aplikasi dari prompt dan mengembangkan hasilnya melalui dashboard web, dengan perangkat utama Android.

### Masalah yang ingin diselesaikan
Pembuatan aplikasi memerlukan pengetahuan teknis, banyak alat, dan alur kerja yang terpisah. Produk ini ingin menyatukan proses pembuatan awal dan pengelolaan proyek dalam satu workspace.

### Prinsip produk
- Mobile-first dan responsif.
- Antarmuka Bahasa Indonesia dapat ditambahkan/diutamakan.
- Gratis-first; jangan mewajibkan layanan berbayar.
- AI provider harus dapat diganti; jangan mengunci sistem pada satu vendor.
- Hasil harus berupa file proyek yang bisa diunduh dan dimiliki pengguna.
- Pengguna tetap dapat memakai generator dasar tanpa API AI jika kuota AI habis.

### Modul yang direncanakan
1. Main Dashboard — ringkasan proyek, aktivitas, dan pintasan.
2. AI App Generator — prompt, jenis aplikasi, dan opsi konfigurasi.
3. Project Workspace — daftar file, editor/inspeksi kode, preview, dan log.
4. Template Library — template awal yang bisa dipilih.
5. Build & Deploy — proses build, status, dan panduan deployment.
6. AI Coding Assistant — bantuan membuat fitur, menjelaskan kode, dan debugging.
7. Project Management — membuat, membuka, menggandakan, mengarsipkan, dan menghapus proyek dengan aman.
8. GitHub Integration — sinkronisasi source code.
9. Backend/API Builder — endpoint dan struktur data.
10. Android Build — workflow build APK/AAB jarak jauh jika feasible.

### Kriteria MVP
MVP dianggap berguna bila:
- Dashboard dapat dibuka di browser Android.
- Navigasi antarhalaman berfungsi.
- Pengguna dapat membuat proyek dari form/prompt.
- Generator menghasilkan struktur file yang valid.
- Proyek tersimpan di direktori output dan tidak menimpa proyek lama tanpa konfirmasi.
- Website hasil generator dapat dipreview.
- Ada pesan error yang jelas.
- Kode dan proyek dapat dicadangkan melalui GitHub.

Jangan mulai dengan mengimplementasikan semua modul. Prioritaskan dashboard, navigasi, generator, dan preview.

## 4. Desain Google Stitch yang tersedia

Pengguna telah mengekspor ZIP Google Stitch. Isi arsip yang terverifikasi:

```text
stitch_ai_app_builder_studio/
├── ai_app_builder_studio_design_system.md
├── main_dashboard/
│   └── code.html
├── ai_app_generator/
│   └── code.html
├── project_workspace/
│   └── code.html
├── template_library/
│   └── code.html
├── build_and_deploy/
│   └── code.html
└── mobile_dashboard/
    └── code.html
```

Gunakan `ai_app_builder_studio_design_system.md` sebagai acuan visual dan keenam `code.html` sebagai bahan implementasi.
Jangan hanya melihat screenshot atau membuat desain pengganti. Periksa HTML, CSS, JavaScript, dependensi eksternal, dan pola layout yang benar-benar ada di file.

Strategi implementasi yang disarankan:
- Audit semua halaman dan design system.
- Tentukan apakah kode Stitch dapat dipakai langsung atau perlu adaptasi.
- Buat dashboard utama terlebih dahulu.
- Gunakan komponen/layout bersama untuk konsistensi.
- Pastikan tampilan mobile diuji pada lebar layar HP.
- Hubungkan tombol ke backend hanya setelah UI dasar stabil.

## 5. Kondisi teknis terakhir yang diketahui

### Lingkungan pengguna
- Android + Termux.
- Pengembangan dilakukan terutama dari HP.
- Ruang internal terbatas; hindari toolchain besar dan build Android lokal.
- Node.js, npm, Python, dan Git pernah terpasang dan terverifikasi.
- Versi yang pernah terlihat: Python 3.13.13, Node.js 26.3.1, npm 11.17.0, Git 2.54.0. Verifikasi ulang sebelum mengandalkan versi tersebut.
- Direktori kerja utama: `~/workspace/ai-app-builder`
- Repository GitHub: `git@github.com:proyekakbar1/ai-app-builder.git`
- Branch terakhir yang diketahui: `main`.
- Jangan meminta private SSH key. SSH sudah pernah berhasil diuji.

### Struktur proyek terakhir yang diketahui

```text
ai-app-builder/
├── README.md
├── engine/
│   └── generator.py
├── output/
└── templates/
    ├── api/
    ├── business/
    └── web/
```

Folder tambahan `tools/`, `backups/`, atau direktori lain mungkin ada; periksa keadaan aktual.

### Fitur yang sudah pernah berhasil diuji
File `engine/generator.py` adalah generator Python sederhana berbasis standard library. Jenis template yang pernah didukung:
- `web`
- `api`
- `business`

Perintah yang pernah berhasil:
```bash
cd ~/workspace/ai-app-builder
python engine/generator.py TokoSaya web
```

Generator membuat folder proyek di `output/`. Untuk contoh web, file yang pernah dihasilkan:
- `index.html`
- `style.css`
- `script.js`

Website hasil generator pernah berhasil dijalankan dengan:
```bash
cd ~/workspace/ai-app-builder/output/TokoSaya
python -m http.server 8080
```
Lalu dibuka di Chrome:
`http://127.0.0.1:8080`

### Status yang BELUM dipastikan
- Apakah `engine/web_builder.py` sudah dibuat dan diuji.
- Apakah dashboard server sudah berjalan.
- Apakah ZIP Stitch sudah diekstrak ke repository.
- Apakah ada commit baru di GitHub setelah kondisi terakhir.
Selalu periksa; jangan berasumsi.

## 6. Arsitektur dan batasan yang disarankan

Mulai dari arsitektur sederhana yang sesuai dengan kondisi aktual repository. Python standard library dapat dipertahankan untuk generator/backend awal. Frontend dari Stitch dapat diadaptasi sesuai kebutuhan.

Jangan menambah framework besar hanya demi tren. Jika React/Vite atau framework lain dinilai perlu, jelaskan manfaat, ukuran/dependensi, konsekuensi untuk Termux, dan alternatif yang lebih ringan sebelum memilih.

AI provider sebaiknya dibuat sebagai lapisan terpisah (provider adapter), agar Gemini, Qwen, Claude, atau provider lain dapat diganti tanpa menulis ulang generator inti. Jangan menyimpan API key di browser atau repository.

## 7. Kebijakan biaya dan keamanan

Target: Rp0 untuk pengembangan dan penggunaan awal sebisa mungkin.
- Utamakan perangkat lunak open-source dan free tier.
- Free tier memiliki batas, dapat berubah, dan tidak dijamin selamanya.
- Jangan aktifkan layanan berbayar atau billing tanpa persetujuan eksplisit pengguna.
- Jika kuota AI habis, sediakan mode manual/non-AI.
- Jangan memasukkan secret ke GitHub.
- Tambahkan `.env` ke `.gitignore` bila nanti diperlukan.
- Jelaskan privasi/data sebelum mengunggah source code ke layanan AI pihak ketiga.

## 8. Alur kerja Git yang dianjurkan

Sebelum perubahan:
```bash
cd ~/workspace/ai-app-builder
git status
git branch --show-current
```

Setelah perubahan yang sudah diperiksa:
```bash
git diff
git add .
git commit -m "Deskripsi perubahan"
git push origin main
```

Jangan commit file rahasia, cache, file build besar, atau output yang tidak perlu. Tinjau `git status` sebelum `git add .`.

GitHub repository adalah sumber kode utama. Hindari mengedit versi berbeda di beberapa AI secara bersamaan. Jika berpindah AI, pastikan perubahan sebelumnya sudah disimpan/di-commit atau jelaskan perubahan yang belum di-commit.

## 9. Prompt pembuka untuk AI baru

Salin prompt berikut ke AI coding baru, lalu lampirkan ZIP Google Stitch dan dokumen ini. Jika AI dapat mengakses GitHub, berikan akses repository secara aman melalui mekanisme resminya.

> Kamu adalah senior software engineer dan mentor saya untuk melanjutkan proyek AI App Builder Studio. Baca seluruh dokumen PROJECT_HANDOFF.md ini dan periksa ZIP Google Stitch yang saya lampirkan. Repository utama saya adalah `proyekakbar1/ai-app-builder`.
>
> Jangan langsung menulis ulang aplikasi. Pertama, audit isi ZIP dan repository, identifikasi teknologi serta kondisi aktual, bandingkan desain Stitch dengan kode yang sudah ada, dan laporkan:
> 1. Struktur file dan teknologi yang ditemukan.
> 2. Fitur yang sudah benar-benar berjalan.
> 3. Fitur yang belum dibuat.
> 4. Risiko/ketidaksesuaian dan dependensi yang diperlukan.
> 5. Rencana implementasi bertahap yang paling ringan dan gratis.
>
> Pertahankan desain Google Stitch semaksimal mungkin. Target penggunaan utama adalah HP Android melalui Termux, dengan ruang penyimpanan terbatas. Utamakan solusi gratis, Python standard library bila memadai, dan jangan mewajibkan layanan berbayar. Jangan meminta secret/API key.
>
> Setelah audit, berhenti dan minta persetujuan saya sebelum mengubah file. Bimbing saya satu langkah per giliran. Jika memberi kode untuk file, berikan isi file lengkap. Jangan mengklaim sesuatu berhasil sebelum diuji.

## 10. Format catatan setiap sesi

Di akhir setiap sesi pengembangan, minta AI memperbarui bagian status proyek dengan format:
- Tanggal:
- Tujuan sesi:
- File yang dibuat/diubah:
- Fitur yang berhasil diuji:
- Perintah pengujian dan hasil:
- Commit Git:
- Masalah yang tersisa:
- Langkah berikutnya:

Simpan perubahan dokumen ini ke repository sebagai `PROJECT_HANDOFF.md`. Perbarui secara berkala agar AI berikutnya selalu memperoleh keadaan proyek terbaru.
