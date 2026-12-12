# CHANGELOG
# AI App Builder Studio

Semua perubahan penting proyek dicatat di sini.
Format mengikuti prinsip Keep a Changelog.

## [Unreleased]

### Added
- Dashboard berbasis HTML, CSS, dan JavaScript.
- Halaman AI App Generator.
- Halaman Project Workspace.
- Halaman Template Library.
- Halaman Build and Deploy.
- Halaman Mobile Dashboard.
- Integrasi desain dari Google Stitch.
- Backend lokal menggunakan Python standard library.
- Generator template untuk web, API, dan business app.
- API untuk daftar proyek dan membaca file.
- API untuk menyimpan perubahan file.
- Editor kode menggunakan CodeMirror 5 melalui CDN.
- Status Saved dan Unsaved Changes.
- Peringatan sebelum meninggalkan perubahan yang belum disimpan.
- Dokumentasi README, AGENTS, PRD, dan ARCHITECTURE.

### Changed
- Workspace dihubungkan dengan proyek nyata dari direktori output.
- Daftar file dan konten editor diambil dari backend.
- Proses penyimpanan editor menggunakan endpoint backend.

### Security
- Validasi nama proyek dan input generator.
- Pembatasan ukuran file dan request.
- Validasi lokasi file untuk mencegah path traversal.
- Direktori output dan backup lokal dikecualikan dari Git.

### Known Limitations
- Generator masih menggunakan template statis, belum menggunakan AI.
- Belum ada integrasi API provider AI.
- Belum ada build APK atau AAB.
- Belum ada integrasi GitHub dari dalam dashboard.
- Belum ada autentikasi pengguna.
- Belum ada database.
- Beberapa halaman dan kontrol UI belum terhubung ke backend.
- CodeMirror menggunakan CDN sehingga memerlukan internet.

## [0.1.0] - Initial Development

### Added
- Repository GitHub.
- Struktur awal proyek.
- Generator berbasis template.
- Contoh proyek website.
- Desain awal menggunakan Google Stitch.
- Dokumentasi serah terima proyek.
