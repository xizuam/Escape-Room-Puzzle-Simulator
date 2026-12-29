# Escape Room Puzzle Simulator

Game simulasi **Escape Room** berbasis **CLI (Command Line Interface)** yang dibangun menggunakan Python untuk mengimplementasikan berbagai struktur data fundamental (**Dictionary**, **Array/List**, **Single Linked List**, **Stack**, **Queue**, dan **Graph + BFS**).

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
- Menjelajahi rumah (ruangan yang belum dikunjungi ditandai `???` pada peta).
- Mengumpulkan item yang tersebar di ruangan (`Kunci`, `Obeng`, `Linggis`, `Petunjuk Brankas`, `Nota 1`, dan `Nota 2`).
- Membuka ruangan terkunci (`Gudang` membutuhkan **Kunci**, `Garasi` membutuhkan **Linggis**) serta mengambil item bersyarat (`Petunjuk Brankas` membutuhkan **Linggis**, `Nota 1 dan Nota 2` membutuhkan **Obeng**).
- Memanfaatkan fitur **Peta**, **Jurnal Riwayat**, **Hint dinamis**, dan **Pencari Jalur Terpendek (BFS)** hingga berhasil memasukkan kode keluar yang benar.

---

## Struktur Data yang Digunakan

| Struktur Data | File Implementasi | Fungsi dalam Game |
| --- | --- | --- |
| **Dictionary** | `mini_project/services/project_service.py`, `mini_project/models/data_model.py` | Menyimpan seluruh objek ruangan (`rooms`) dan relasi pintu antar ruangan (`pintu`). |
| **Array / List** | `mini_project/services/project_service.py`, `mini_project/models/data_model.py` | Menyimpan daftar item dalam ruangan (`daftar_item`) dan inventaris pemain (`inventaris`). |
| **Single Linked List** | `mini_project/structures/linked_list.py`, `mini_project/models/node.py` | Mencatat kronologi seluruh aktivitas pemain pada fitur **Jurnal Riwayat** (`RiwayatLinkedList`). |
| **Stack (LIFO)** | `mini_project/structures/stack.py` | Menyimpan jejak perpindahan ruangan agar pemain dapat mundur ke ruangan sebelumnya (`NavigasiStack`). |
| **Queue (FIFO)** | `mini_project/structures/queue.py` | Mengelola antrean petunjuk dinamis yang diperbarui sesuai aktivitas dan progres pemain (`QueueEvent`). |
| **Graph & BFS** | `mini_project/structures/graph.py` | Memodelkan denah rumah, memvalidasi akses ruangan terkunci & kode keluar, serta mencari jalur terpendek dengan *Breadth-First Search* (`Graph.bfs`). |

---

## Struktur Proyek

```text
Escape-Room-Puzzle-Simulator/
├── README.md
└── mini_project/
    ├── main.py                      # Entry point & antarmuka menu CLI
    ├── models/
    │   ├── data_model.py            # Class Item dan Ruangan
    │   └── node.py                  # Class Node untuk Single Linked List
    ├── services/
    │   ├── project_service.py       # Inisialisasi map, item, peta ASCII, navigasi, & hint
    │   └── win_condition.py         # Validasi kondisi kemenangan (kode pintu keluar)
    └── structures/
        ├── graph.py                 # Implementasi Graph, validasi akses, dan BFS
        ├── linked_list.py           # Implementasi Single Linked List (Jurnal Riwayat)
        ├── queue.py                 # Implementasi Queue (Antrean Hint)
        └── stack.py                 # Implementasi Stack (Navigasi Kembali)
```

---

## Cara Menjalankan

### Prasyarat
- **Python 3.x** (tidak memerlukan library eksternal karena hanya menggunakan *Python Standard Library*).

### Langkah Menjalankan
1. Clone repository ini:
   ```bash
   git clone https://github.com/xizuam/Escape-Room-Puzzle-Simulator.git
   ```
2. Masuk ke folder `mini_project`:
   ```bash
   cd Escape-Room-Puzzle-Simulator/mini_project
   ```
3. Jalankan program utama:
   ```bash
   python main.py
   ```
   *(Pada beberapa sistem Linux/macOS, gunakan `python3 main.py`.)*

### Menjalankan Pengujian Modul (Opsional)
Dari dalam folder `mini_project`, beberapa modul juga dapat dijalankan secara terpisah untuk pengujian:
```bash
python -m structures.graph
python -m services.win_condition
python structures/queue.py
```

---

## Daftar Menu

### 1. Menu Awal
| Pilihan | Menu | Keterangan |
| :---: | --- | --- |
| `1` | **mulai** | Memulai simulasi Escape Room dari **Kamar 1**. |
| `0` | **keluar** | Menutup program. |

### 2. Menu Utama (Saat Bermain)
| Pilihan | Menu | Keterangan |
| :---: | --- | --- |
| `1` | **Lihat Sekitar Ruangan Ini** | Menampilkan deskripsi ruangan, daftar item yang bisa diambil, serta pintu keluar/akses ke ruangan lain. Di dalam menu ini pemain dapat memilih untuk **mengambil barang**, atau **membuka Pintu Keluar** jika berada di `Ruang Tamu`. |
| `2` | **Buka Inventaris** | Menampilkan seluruh item yang sudah dikumpulkan dalam format grid 3 kolom beserta detail deskripsinya. |
| `3` | **Lihat Peta** | Menampilkan denah rumah dalam format ASCII. Ruangan yang belum pernah dikunjungi ditampilkan sebagai `???`. |
| `4` | **Pindah ke Ruangan Lain** | Menampilkan peta beserta penanda posisi saat ini (`Anda di sini`), daftar ruangan yang terhubung (dengan status `[TERKUNCI]` jika syarat belum terpenuhi), serta opsi **`9. Kembali ke Ruangan Sebelumnya`** (menggunakan *Stack*). |
| `5` | **Lihat Jurnal Riwayat** | Menampilkan seluruh catatan perjalanan pemain secara berurutan dari awal hingga aksi terakhir (menggunakan *Single Linked List*). |
| `6` | **Lihat Hint** | Menampilkan antrean petunjuk dinamis sesuai lokasi, aksi terakhir, dan progres item pemain (menggunakan *Queue*). |
| `7` | **Cari Jalur ke Ruangan** | Mencari rute terpendek menuju ruangan lain yang sudah pernah dikunjungi menggunakan algoritma **BFS** pada *Graph*. |
| `0` | **Kembali ke Menu** | Kembali ke Menu Awal. |

---

## Contoh Penggunaan

### 1. Memulai Permainan
```text
========================================================
|                                                      |
|             Escape Room Puzzle Simulator             |
|                                                      |
========================================================
1. mulai
0. keluar
Pilih menu: 1

Anda terbangun di sebuah kamar.

========================================================
ANDA BERADA DI : Kamar 1
========================================================
1. Lihat Sekitar Ruangan Ini
2. Buka Inventaris
3. Lihat Peta
4. Pindah ke Ruangan Lain
5. Lihat Jurnal Riwayat
6. Lihat Hint
7. Cari Jalur ke Ruangan
0. Kembali ke Menu
Pilih menu: 4
```

### 2. Berpindah Ruangan & Melihat Peta
```text
--- PILIH RUANGAN TUJUAN ---
1. ???
9. Kembali ke Ruangan Sebelumnya
0. Kembali
Pilih nomor ruangan (1-1 / 9 / 0): 1

Berhasil berpindah!
Dari: Kamar 1
Ke: Ruang Keluarga
```

### 3. Melihat Sekitar Ruangan & Mengambil Item
Misalnya setelah masuk ke `Kamar 2` lalu memilih menu `1. Lihat Sekitar Ruangan Ini`:
```text
=== RUANGAN ===
Lokasi    : Kamar 2
Deskripsi : Jendela dipaku papan dari luar. Ada lemari pakaian tua di sudut.
Item di sini:
  1. Kunci - Kunci besi tua dari lemari (tampaknya untuk pintu Gudang).
Ada pintu menuju:
  - Ruang Keluarga

1. Ambil barangnya
2. Nanti dulu
Pilih (1-2): 1
--> Kamu mengambil Kunci!

0. Kembali
Pilih (0): 0
```

### 4. Melihat Inventaris (Menu `2`) & Hint (Menu `6`)
```text
=============================================================================
|Kunci                   | -                       | -                      |
|                        |                         |                        |
| -                      | -                       | -                      |
=============================================================================
Detail item:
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
--- CARI JALUR KE ---
1. Kamar 1
2. Ruang Keluarga
0. Kembali
Pilih nomor ruangan (1-2 / 0): 1

===== JALUR DITEMUKAN =====
Kamar 2 -> Ruang Keluarga -> Kamar 1
===========================
```

### 6. Membuka Pintu Keluar di Ruang Tamu (Menang)
Setelah menemukan `Nota 1`, `Nota 2`, dan membaca petunjuk panel di `Ruang Tamu`, pilih menu `1. Lihat Sekitar Ruangan Ini` -> `1. Buka Pintu Keluar`:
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
