# Laporan Praktikum Agentic AI (LibFlow AI)

Nama / NIM: Tanwirul Khasanah (24090023)

## Status pengerjaan
- Kode Latihan 2.1, 2.3, 3.2, dan 3.3 selesai.
- Uji chat dengan model AI **belum berhasil**: server menolak API key (Error 401). Karena itu tidak ada data iterasi, token, latensi, atau perilaku agen.
![Error 401](screenshot/error-401.png)
- Hasil di bawah berasal dari uji logika tanpa AI (`uji_logika.py`) dan `pytest` yang saya jalankan di laptop saya.
- Kode, skrip uji, dan laporan ini disusun dengan bantuan asisten AI (Claude).

## Praktikum 1 (hanya logika tool, bukan lewat agen)
| Skenario | Tool | Hasil |
|---|---|---|
| A Pinjam normal | borrow_book | Pinjaman ACTIVE |
| A diulang | borrow_book | `replay: True`, stok BK-001 tetap 1 |
| B Stok habis | borrow_book BK-003 | OUT_OF_STOCK |
| C Ruang bentrok | book_meeting_room RM-B 13-15 | CONFLICT |
| D Aksi berisiko | book_meeting_room 3 jam; pinjam oleh Nadia | WAITING_APPROVAL |

Lembar pengamatan (iterasi, token, latensi), Latihan 1.1, dan 1.2: tidak dilakukan.

## Praktikum 2
- 2.0 (model salah) dan 2.2 (eksperimen prompt): tidak dilakukan.
- 2.1 `list_my_loans` dan 2.3 `get_room_detail`: kode ditambahkan di `schemas.py` dan `graph.py`.

Diskusi (jawaban konsep, tidak diuji lewat chat):
1. Deskripsi tool terutama memengaruhi kapan model memilih tool. Isi jawaban juga bergantung pada data hasil tool.
2. Filter `ACTIVE` mengurangi token dan data pribadi yang dikirim ke penyedia model.
3. `nim` berasal dari LLM, sehingga pinjaman orang lain bisa diminta. Perbaikannya memakai `state["nim"]` (belum diterapkan).

## Praktikum 3
- 3.1: booking 3 jam masuk antrean lalu disetujui (APPROVED). Pinjaman Nadia masuk antrean lalu ditolak (REJECTED). `bypass_approval` tidak boleh diatur LLM karena HITL bisa dilewati.
- 3.2: batas durasi 2 jam yang ditulis hardcode di layanan diganti dengan nilai dari konfigurasi. Saat batas diubah ke 3 jam, `test_booking_guardrail_flags_over_two_hours` gagal (1 failed, 11 passed) karena test itu mengasumsikan batas 2 jam.
- 3.3: booking 10 hari ke depan menghasilkan WAITING_APPROVAL.
- 3.4: gangguan katalog menghasilkan 1 retry lalu SERVICE_UNAVAILABLE.

## Pengujian
`pytest`: 12 passed.

## Bukti

### Hasil pytest
![Hasil pytest](screenshot/pytest.png)

### Hasil uji logika tanpa AI
![Hasil uji logika](screenshot/uji-logika.png)

### Latihan 3.2: test lama saat batas 3 jam
![Test gagal saat batas 3 jam](screenshot/pytest-3jam.png)

### Uji di demo dosen (agentic.nouren.web.id)
Skenario A dicoba, tetapi gagal dengan pesan `Request timed out` setelah 183,6 detik.
![Demo timeout](screenshot/demo-timeout.png)

