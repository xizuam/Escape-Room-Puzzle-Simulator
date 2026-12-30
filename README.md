# Escape Room Puzzle Simulator

Game simulasi **Escape Room** berbasis **CLI** dan **GUI (Tkinter)** yang dibangun menggunakan Python untuk mengimplementasikan berbagai struktur data fundamental (**Dictionary**, **Array/List**, **Single Linked List**, **Stack**, **Queue**, dan **Graph + BFS**).

## Daftar Isi

- [Deskripsi](#deskripsi)
- [Struktur Data yang Digunakan](#struktur-data-yang-digunakan)
- [Struktur Proyek](#struktur-proyek)
- [Cara Menjalankan](#cara-menjalankan)
- [Daftar Menu](#daftar-menu)
- [Contoh Penggunaan](#contoh-penggunaan)

---

## Deskripsi

Di dalam **Escape Room Puzzle Simulator**, pemain terbangun di **Kamar 1** pada sebuah rumah kosong yang terdiri dari **10 ruangan** yang saling terhubung:
`Kamar 1`, `Kamar 2`, `Kamar Mandi 1`, `Kamar Mandi 2`, `Ruang Keluarga`, `Ruang Makan`, `Dapur`, `Gudang`, `Garasi`, dan `Ruang Tamu`.

Tujuan permainan adalah melarikan diri melalui **Pintu Utama di Ruang Tamu** yang terkunci dengan panel **kode 6 digit**. Untuk mencapainya, pemain harus:
- Menjelajahi rumah.
- Mengumpulkan item yang tersebar di ruangan (`Kunci`, `Obeng`, `Linggis`, `Petunjuk Brankas`, `Nota 1`, dan `Nota 2`).
- Membuka ruangan terkunci (`Gudang` membutuhkan **Kunci**, `Garasi` membutuhkan **Linggis**) serta mengambil item bersyarat (`Petunjuk Brankas` membutuhkan **Linggis**, `Nota 2` membutuhkan **Obeng**).
- Memiliki `Nota 1` dan `Nota 2` di inventaris, lalu memasukkan kode keluar yang benar di `Ruang Tamu`.
- Memanfaatkan fitur **Peta**, **Jurnal Riwayat**, **Hint dinamis**, dan **Pencari Jalur Terpendek (BFS)** bila bingung.

Logika game ada di folder `services/` dan `structures/`. CLI (`main.py`) dan GUI (`gui/`) hanya tampilan yang memanggil logika yang sama.

---

## Struktur Data yang Digunakan

| Struktur Data | File Implementasi | Fungsi dalam Game |
| --- | --- | --- |
| **Dictionary** | `mini_project/services/project_service.py`, `mini_project/models/item.py`, `mini_project/models/ruangan.py` | Menyimpan seluruh data ruangan (`rooms`), item, dan relasi pintu antar ruangan (`pintu`). |
| **Array / List** | `mini_project/services/project_service.py`, `mini_project/models/ruangan.py` | Menyimpan daftar item dalam ruangan (`daftar_item`) dan inventaris pemain (`inventaris`). |
| **Single Linked List** | `mini_project/structures/linked_list.py`, `mini_project/models/node.py` | Mencatat kronologi seluruh aktivitas pemain pada fitur **Jurnal Riwayat** (`tambah_riwayat`). |
| **Stack (LIFO)** | `mini_project/structures/stack.py` | Menyimpan jejak perpindahan ruangan agar pemain dapat mundur ke ruangan sebelumnya (`push_ruangan`, `pop_ruangan`). |
| **Queue (FIFO)** | `mini_project/structures/queue.py` | Mengelola antrean petunjuk dinamis yang diperbarui sesuai aktivitas dan progres pemain (`enqueue`, `dequeue`). |
| **Graph & BFS** | `mini_project/structures/graph.py` | Memodelkan denah rumah, memvalidasi akses ruangan terkunci & kode keluar, serta mencari jalur terpendek dengan *Breadth-First Search* (`bfs`). |

---

## Struktur Proyek

```text
Escape-Room-Puzzle-Simulator/
├── README.md
└── mini_project/
    ├── main.py                      # Entry point & antarmuka menu CLI
    ├── gui/                         # Antarmuka grafis (Tkinter), jalankan: python -m gui
    │   ├── app.py                   # Pengatur perpindahan layar
    │   ├── layar_awal.py            # Layar menu awal
    │   ├── layar_game.py            # Layar permainan (peta, ruangan, tab)
    │   ├── layar_akhir.py           # Layar kemenangan
    │   ├── peta.py                  # Gambar denah rumah di Canvas
    │   ├── tema.py                  # Warna, font, dan gaya
    │   └── util.py                  # Fungsi bantu (tombol, label, tangkap print)
    ├── models/
    │   ├── item.py                  # Data Item (dictionary)
    │   ├── ruangan.py               # Data Ruangan (dictionary)
    │   └── node.py                  # Node untuk Single Linked List
    ├── services/
    │   ├── project_service.py       # Inisialisasi map, item, peta ASCII, navigasi, & hint
    │   └── win_condition.py         # Validasi kondisi kemenangan (nota + kode pintu keluar)
    └── structures/
        ├── graph.py                 # Implementasi Graph, validasi akses, dan BFS
        ├── linked_list.py           # Implementasi Single Linked List (Jurnal Riwayat)
        ├── queue.py                 # Implementasi Queue (Antrean Hint)
        └── stack.py                 # Implementasi Stack (Navigasi Kembali)
```

---

## Cara Menjalankan

### Prasyarat
- **Python 3.x** (tidak memerlukan library eksternal, hanya *Python Standard Library*).
- Untuk GUI: modul `tkinter`. Sudah termasuk di Python untuk Windows dan macOS. Di Linux, pasang dulu, misalnya `sudo apt install python3-tk`.

### Langkah Menjalankan
1. Clone repository ini:
   ```bash
   git clone https://github.com/xizuam/Escape-Room-Puzzle-Simulator.git
   ```
2. Masuk ke folder `mini_project`:
   ```bash
   cd Escape-Room-Puzzle-Simulator/mini_project
   ```
3. Jalankan salah satu:
   ```bash
   python main.py      # versi CLI (terminal)
   python -m gui       # versi GUI (jendela Tkinter)
   ```
   *(Pada beberapa sistem Linux/macOS, gunakan `python3`.)*

> Jalankan CLI di terminal sungguhan (Command Prompt, PowerShell, atau terminal VS Code). Output panel Code Runner tidak bisa menerima input dan tidak bisa menghapus layar.

---

## Daftar Menu

Di CLI, pilihan menu cukup ditekan satu tombol tanpa Enter. Layar dihapus setiap pindah tampilan, dan hasil aksi ditahan dengan `Tekan Enter untuk lanjut...`.

### 1. Menu Awal
| Pilihan | Menu | Keterangan |
| :---: | --- | --- |
| `1` | **Mulai Permainan** / **Lanjutkan Permainan** | Memulai simulasi dari **Kamar 1**, atau melanjutkan permainan yang sedang berjalan. |
| `2` | **Ulang dari Awal** | Hanya muncul kalau permainan sudah dimulai. Mengatur ulang semua item, inventaris, riwayat, dan posisi. |
| `0` | **Keluar** | Menutup program. |

### 2. Menu Utama (Saat Bermain)
| Pilihan | Menu | Keterangan |
| :---: | --- | --- |
| `1` | **Lihat Sekitar Ruangan Ini** | Menampilkan deskripsi ruangan, daftar item yang bisa diambil, serta pintu menuju ruangan lain. Di sini pemain dapat **mengambil barang**, atau **membuka Pintu Keluar** jika berada di `Ruang Tamu`. |
| `2` | **Buka Inventaris** | Menampilkan seluruh item yang sudah dikumpulkan dalam grid 3 kolom beserta detailnya. |
| `3` | **Lihat Peta** | Menampilkan denah rumah dalam format ASCII. |
| `4` | **Pindah ke Ruangan Lain** | Menampilkan peta dengan penanda posisi saat ini (`anda berada di sini`), daftar ruangan yang terhubung (`[TERKUNCI]` jika syarat belum terpenuhi), serta opsi **`9. Kembali ke Ruangan Sebelumnya`** (*Stack*). |
| `5` | **Lihat Jurnal Riwayat** | Menampilkan seluruh catatan perjalanan pemain secara berurutan (*Single Linked List*). |
| `6` | **Lihat Hint** | Menampilkan antrean petunjuk dinamis sesuai lokasi, aksi terakhir, dan progres pemain (*Queue*). |
| `7` | **Cari Jalur ke Ruangan** | Mencari rute terpendek ke ruangan lain dengan algoritma **BFS** pada *Graph*. Jalur hanya melewati pintu yang sudah bisa dibuka. |
| `0` | **Kembali ke Menu** | Kembali ke Menu Awal. |

### 3. Versi GUI
Peta rumah digambar di jendela: klik ruangan hijau untuk masuk, merah berarti terkunci, kuning posisi Anda, biru jalur BFS. Panel kanan untuk mengambil barang dan membuka pintu keluar. Tab di bawah: **Inventaris**, **Jurnal Riwayat**, **Hint**, **Cari Jalur**, dan **Log Pesan**.

---

## Contoh Penggunaan

### 1. Memulai Permainan
```text
========================================================
|                                                      |
|             ESCAPE ROOM PUZZLE SIMULATOR             |
|            TERJEBAK DI RUMAH TERBENGKALAI            |
|                                                      |
========================================================
  Anda terjebak di rumah terbengkalai. Cari jalan keluar!

  Cara bermain:
  1. Jelajahi ruangan (menu Pindah ke Ruangan Lain).
  2. Ambil barang (menu Lihat Sekitar Ruangan Ini).
  3. Pakai barang untuk membuka yang terkunci.
  4. Temukan Nota 1 dan Nota 2.
  5. Masukkan kode 6 digit di Ruang Tamu.

  Bingung? Buka menu Lihat Hint.

--------------------------------------------------------
  [1] Mulai Permainan
  [0] Keluar
--------------------------------------------------------
Pilih menu: 1
```

```text
========================================================
ANDA BERADA DI : Kamar 1
========================================================
1. Lihat Sekitar Ruangan Ini (Dictionary)
2. Buka Inventaris (List)
3. Lihat Peta (Dictionary)
4. Pindah ke Ruangan Lain (Graph)
5. Lihat Jurnal Riwayat (Linked List)
6. Lihat Hint (Queue)
7. Cari Jalur ke Ruangan (BFS)
0. Kembali ke Menu
Pilih menu: 4
```

### 2. Berpindah Ruangan
```text
--- PILIH RUANGAN TUJUAN (Graph) ---
1. Ruang Keluarga
9. Kembali ke Ruangan Sebelumnya (Stack)
0. Kembali
Pilih nomor ruangan (1-1 / 9 / 0): 1

Berhasil berpindah!
Dari: Kamar 1
Ke: Ruang Keluarga
```

Dari `Ruang Keluarga`, `Gudang` masih terkunci sebelum pemain punya `Kunci`:
```text
1. Ruang Tamu
2. Ruang Makan
3. Kamar 1
4. Kamar 2
5. Kamar Mandi 1
6. Kamar Mandi 2
7. Gudang [TERKUNCI]
```

### 3. Melihat Sekitar Ruangan & Mengambil Item
Setelah masuk ke `Kamar 2`, pilih menu `1. Lihat Sekitar Ruangan Ini`:
```text
=== RUANGAN ===
Lokasi    : Kamar 2
Deskripsi : Jendela dipaku papan dari luar. Ada lemari pakaian tua di sudut.
Barang yang tersedia:
  1. Kunci - Kunci besi tua dari lemari (tampaknya untuk pintu Gudang).
Ada pintu menuju:
  - Ruang Keluarga

1. Ambil barangnya (List)
2. Nanti dulu
Pilih (1-2): 1
--> Kamu mengambil Kunci!
```

### 4. Melihat Inventaris (Menu `2`) & Hint (Menu `6`)
```text
=============================================================================
|Kunci                   |-                        |-                       |
|                        |                         |                        |
|-                       |-                        |-                       |
=============================================================================
Detail barang:
  - Kunci - Kunci besi tua dari lemari (tampaknya untuk pintu Gudang).
```

```text
===== HINT =====
1. Kunci ditemukan! Gunakan untuk membuka pintu Gudang dari Ruang Keluarga.
2. Kamu sudah punya Kunci — buka Gudang untuk mengambil Linggis.
================
```

### 5. Mencari Jalur Terpendek dengan BFS (Menu `7`)
```text
--- CARI JALUR KE (BFS) ---
1. Kamar 1
2. Kamar Mandi 1
...
Pilih nomor ruangan (1-9 / 0): 1

===== JALUR DITEMUKAN =====
Kamar 2 -> Ruang Keluarga -> Kamar 1
===========================
```

### 6. Membuka Pintu Keluar di Ruang Tamu (Menang)
Setelah memiliki `Nota 1` dan `Nota 2`, pilih menu `1. Lihat Sekitar Ruangan Ini` -> `1. Buka Pintu Keluar`. Kode harus 6 digit angka. Jika nota belum lengkap atau kode salah, pintu tetap terkunci dan pesannya ditampilkan.
```text
Masukkan 6 digit kode pintu keluar (0 untuk kembali): ******

==============================
SELAMAT! KAMU BERHASIL KELUAR!
==============================

=== JURNAL RIWAYAT DI RUMAH KOSONG ===
1. Terjebak dan memulai eksplorasi awal di Kamar 1.
...
N. Berhasil membuka Pintu Utama Ruang Tamu dan melarikan diri!
=====================================
```

<details>
<summary>Ringkasan Alur Penyelesaian (Spoiler)</summary>

1. Dari **Kamar 1** -> **Ruang Keluarga** -> **Kamar 2**, ambil **Kunci**.
2. Kembali ke **Ruang Keluarga** -> buka **Gudang**, ambil **Linggis**.
3. Pergi ke **Ruang Tamu** (baca petunjuk panel pintu keluar) -> masuk **Garasi**, ambil **Petunjuk Brankas**.
4. Dari **Ruang Tamu** -> masuk **Dapur**, ambil **Obeng**.
5. Kembali ke **Ruang Keluarga** -> masuk **Kamar Mandi 1** untuk mengambil **Nota 1** (`123`), lalu masuk **Kamar Mandi 2** untuk mengambil **Nota 2** (`321`) menggunakan **Obeng**.
6. Kembali ke **Ruang Tamu**, pilih **Lihat Sekitar Ruangan Ini** -> **Buka Pintu Keluar**, lalu masukkan kode gabungan **Nota 2 + Nota 1** (`321123`).

main langsung dengan first person dengan tampilan ASCII animation
https://xizuam.github.io/Escape-Room-Puzzle-Simulator-ASCII/
</details>
