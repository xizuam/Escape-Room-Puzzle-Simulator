"""Data game (dictionary, array list), navigasi, dan fungsi tampilan."""
from models.item import buat_item, teks_item
from models.ruangan import buat_ruangan, tambah_item, hapus_item, hubungkan
from structures.linked_list import buat_riwayat, tambah_riwayat
from structures.stack import buat_stack, push_ruangan, pop_ruangan
from structures.graph import buat_graph_escape_room, is_locked, move, bfs
from structures.queue import buat_queue, enqueue, dequeue, is_empty, display
from services.win_condition import buat_win_condition, cek_password

# DICTIONARY: semua ruangan {nama: objek Ruangan}
rooms = {
    "Kamar 1":        buat_ruangan("Kamar 1", "Kasur tanpa seprai dan foto keluarga yang wajahnya tergores."),
    "Kamar 2":        buat_ruangan("Kamar 2", "Jendela dipaku papan dari luar. Ada lemari pakaian tua di sudut."),
    "Kamar Mandi 1":  buat_ruangan("Kamar Mandi 1", "Kamar mandi dengan lemari kecil di sudut."),
    "Kamar Mandi 2":  buat_ruangan("Kamar Mandi 2", "Kamar mandi dengan lemari yang dikunci rapat dengan sekrup."),
    "Ruang Keluarga": buat_ruangan("Ruang Keluarga", "Televisi tabung tua menyala statis lalu mati sendiri."),
    "Ruang Makan":    buat_ruangan("Ruang Makan", "Meja makan panjang penuh piring berdebu dan lilin meleleh."),
    "Dapur":          buat_ruangan("Dapur", "Dapur berantakan, ada laci meja yang berdebu."),
    "Gudang":         buat_ruangan("Gudang", "Gudang penuh kardus usang, ada lemari perkakas di dekat dinding."),
    "Garasi":         buat_ruangan("Garasi", "Garasi gelap berbau oli, ada brankas besi tua di sudut."),
    "Ruang Tamu":     buat_ruangan("Ruang Tamu", "Pintu Utama rumah terkunci dengan panel kode 6 digit."),
}

# Hubungan antar ruangan (sesuai denah)
hubungan = [
    ("Ruang Tamu", "Garasi"),
    ("Ruang Tamu", "Dapur"),
    ("Ruang Tamu", "Ruang Keluarga"),
    ("Dapur", "Ruang Makan"),
    ("Ruang Makan", "Ruang Keluarga"),
    ("Ruang Keluarga", "Kamar 1"),
    ("Ruang Keluarga", "Kamar 2"),
    ("Ruang Keluarga", "Kamar Mandi 1"),
    ("Ruang Keluarga", "Kamar Mandi 2"),
    ("Ruang Keluarga", "Gudang"),
]
for a, b in hubungan:
    hubungkan(rooms[a], rooms[b])

# Item di tiap ruangan. Nama "Kunci", "Linggis", "Nota 1", "Nota 2"
# harus sama dengan syarat di Graph.requirements.
tambah_item(rooms["Dapur"], buat_item("Obeng", "Obeng pipih dari laci meja Dapur."))
tambah_item(rooms["Kamar 2"], buat_item("Kunci", "Kunci besi tua dari lemari (tampaknya untuk pintu Gudang)."))
tambah_item(rooms["Gudang"], buat_item("Linggis", "Linggis besi kokoh dari lemari perkakas."))
tambah_item(rooms["Garasi"], buat_item("Petunjuk Brankas", "Kertas dari brankas: 'cari 2 nota di ruangan kembar'.", syarat="Linggis"))
tambah_item(rooms["Kamar Mandi 1"], buat_item("Nota 1", "Nota lusuh bertuliskan angka '123'."))
tambah_item(rooms["Kamar Mandi 2"], buat_item("Nota 2", "Nota bertuliskan angka '321' dari lemari berkunci sekrup.", syarat="Obeng"))
tambah_item(rooms["Ruang Keluarga"], 
    buat_item("Sofa", "Sofa robek, terlalu berat.", bisa_diambil=False))

# ARRAY LIST: inventaris pemain (isinya objek Item)
inventaris = []

# Posisi awal pemain: Kamar 1. Riwayat (Linked List) & jejak (Stack).
ruangan_sekarang = rooms["Kamar 1"]
dikunjungi = {ruangan_sekarang['nama']}
petunjuk_pintu_tampil = False
riwayat = buat_riwayat()
navigasi = buat_stack()

# Graph (akses & jalur) dari denah yang sama, kondisi menang, dan antrean hint
rumah = buat_graph_escape_room(hubungan)
win = buat_win_condition(rumah)
hint_queue = buat_queue()

HINT_TERKUNCI = {
    "Gudang": "Pintu Gudang terkunci! Kamu butuh Kunci — periksa kamar lain yang belum dijelajahi.",
    "Garasi": "Pintu Garasi terkunci! Kamu butuh Linggis dari Gudang (buka Gudang dengan Kunci).",
}

HINT_AMBIL = {
    "Kunci": "Kunci ditemukan! Gunakan untuk membuka pintu Gudang dari Ruang Keluarga.",
    "Obeng": "Obeng ditemukan! Gunakan untuk membuka lemari berkunci sekrup di kamar mandi.",
    "Linggis": "Linggis ditemukan! Gunakan untuk membuka brankas di Garasi (akses lewat Ruang Tamu).",
    "Petunjuk Brankas": "Petunjuk Brankas terbaca! Periksa dua kamar mandi untuk menemukan 2 nota.",
    "Nota 1": "Nota 1 didapat! Pastikan kamu juga memiliki Nota 2 untuk menyusun kode 6 digit.",
    "Nota 2": "Nota 2 didapat! Pastikan kamu juga memiliki Nota 1 untuk menyusun kode 6 digit.",
}

tambah_riwayat(riwayat, 
    f"Terjebak dan memulai eksplorasi awal di {ruangan_sekarang['nama']}.")


# Denah rumah (ASCII)
PETA = """\
=============================================================================

+-----------------+---------------------------------------+-----------------+
|                 |                                       |                 |
|   K. Mandi 1                                                  Kamar 2     |
|                 |                                       |                 |
+-----------------+                                       +-----------------+
|                 |                                       |                 |
|     Gudang                                                    Kamar 1     |
|                 |                                       |                 |
+-----------------+              R. Keluarga              +-----------------+
|                 |                                       |                 |
|   K. Mandi 2                                                Ruang Makan   |
|                 |                                       |                 |
+------------------------------------+    +--------+------+   +-------------+
|                             |                    |                        |
|                                                                           |
|          Garasi             |       R. Tamu      |         Dapur          |
|                             |                    |                        |
|                             |                    |                        |
+-------------------------------------     --------+------------------------+

=============================================================================
"""


# nama ruangan: (baris penanda, kolom kiri, kolom kanan) -> ikut ubah kalau PETA diubah
POSISI_PETA = {
    "Kamar Mandi 1": (3, 0, 18),   "Kamar 2":     (3, 58, 76),
    "Gudang":        (7, 0, 18),   "Kamar 1":     (7, 58, 76),
    "Ruang Keluarga": (9, 18, 58),
    "Kamar Mandi 2": (11, 0, 18),  "Ruang Makan": (11, 58, 76),
    "Garasi":        (16, 0, 27),  "Ruang Tamu":  (16, 31, 51),
    "Dapur":         (16, 51, 76),
}


def tampilkan_peta(tandai=None):
    """Cetak denah. Semua ruangan terlihat."""
    baris = PETA.split("\n")
    if tandai in POSISI_PETA:
        r, kiri, kanan = POSISI_PETA[tandai]
        lebar = kanan - kiri - 1
        teks = "anda berada di sini" if lebar >= 21 else "Anda di sini"
        mulai = kiri + 1 + (lebar - len(teks)) // 2
        baris[r] = baris[r][:mulai] + teks + baris[r][mulai + len(teks):]
    print("\n".join(baris))


def tampilkan_ruangan():
    global petunjuk_pintu_tampil
    r = ruangan_sekarang
    print("\n=== RUANGAN ===")
    print(f"Lokasi    : {r['nama']}")
    print(f"Deskripsi : {r['deskripsi']}")
    if r["nama"] == "Ruang Tamu" and not petunjuk_pintu_tampil:
        petunjuk_pintu_tampil = True
        print("Petunjuk  : Tertulis di panel 'Gabungkan angka Nota 2 lalu Nota 1 untuk membuka pintu keluar Ruang Tamu.'")
        tambah_riwayat(riwayat, "Menemukan petunjuk panel Ruang Tamu: gabungkan angka Nota 2 lalu Nota 1.")

    items_ambil = [i for i in r["daftar_item"] if i["bisa_diambil"]]
    print("Barang yang tersedia:")
    if items_ambil:
        for i, item in enumerate(items_ambil, 1):
            print(f"  {i}. {label_item(item)}")
    else:
        print("  tidak ada barang yang bisa diambil")

    print("Ada pintu menuju:")
    for nama in r["pintu"]:
        status = " [TERKUNCI]" if terkunci(nama) else ""
        print(f"  - {nama}{status}")


def tampilkan_inventaris():
    """Grid 3 kolom. Minimal 6 slot, nambah baris kalau item lebih dari 6."""
    lebar, batas = 77, (0, 25, 51, 76)
    baris_item = max(2, -(-len(inventaris) // 3))
    slot = [i["nama"] for i in inventaris] + ["-"] * (baris_item * 3 - len(inventaris))

    def baris(isi):
        r = [" "] * lebar
        for c in batas:
            r[c] = "|"
        for c, teks in zip(batas, isi):
            for i, ch in enumerate(teks[:24]):
                r[c + 1 + i] = ch
        return "".join(r)

    print("=" * lebar)
    for b in range(baris_item):
        print(baris(slot[b * 3:b * 3 + 3]))
        if b < baris_item - 1:
            print(baris([]))
    print("=" * lebar)
    if inventaris:
        print("Detail barang:")
        for item in inventaris:
            print(f"  - {teks_item(item)}")


def daftar_tujuan():
    return list(ruangan_sekarang["pintu"])


def nama_inventaris():
    return [item["nama"] for item in inventaris]


def terkunci(nama_ruangan):
    return is_locked(rumah, nama_ruangan, nama_inventaris())


def _hint_progres(inv):
    if len(dikunjungi) == 1:
        return "Kamu baru di Kamar 1. Pilih 'Pindah ke Ruangan Lain' untuk mulai menjelajahi rumah."
    if "Nota 1" in inv and "Nota 2" in inv:
        if ruangan_sekarang["nama"] == "Ruang Tamu":
            return "Nota 1 & Nota 2 lengkap! Pilih 'Lihat Sekitar Ruangan Ini' -> 'Buka Pintu Keluar'."
        return "Nota 1 & Nota 2 lengkap! Pergi ke Ruang Tamu untuk membuka pintu keluar."
    if "Kunci" not in inv and "Gudang" not in dikunjungi:
        return "Jelajahi ruangan yang belum dikunjungi untuk menemukan Kunci."
    if "Linggis" not in inv:
        return "Kamu sudah punya Kunci — buka Gudang untuk mengambil Linggis."
    if "Petunjuk Brankas" not in inv:
        return "Kamu punya Linggis — masuk ke Garasi lewat Ruang Tamu untuk membuka brankas."
    if "Obeng" not in inv and "Nota 2" not in inv:
        return "Cari Obeng di area dapur untuk membuka lemari berkunci sekrup."
    if "Nota 2" not in inv:
        return "Gunakan Obeng di Kamar Mandi 2 untuk mengambil Nota 2."
    return "Periksa Kamar Mandi 1 untuk mengambil Nota 1."


def perbarui_hint(aksi=None, target=None):
    """Perbarui Queue hint sesuai aktivitas terakhir dan progres pemain."""
    while not is_empty(hint_queue):
        dequeue(hint_queue)

    inv = set(nama_inventaris())
    daftar = []

    if aksi == "terkunci" and target in HINT_TERKUNCI:
        daftar.append(HINT_TERKUNCI[target])
    elif aksi == "butuh_syarat":
        daftar.append(f"Kamu butuh {target['syarat']} untuk mengambil {target['nama']}. Cari di ruangan lain dulu.")
    elif aksi == "ambil" and target in HINT_AMBIL:
        daftar.append(HINT_AMBIL[target])
    elif aksi == "nota_kurang":
        daftar.append("Pintu keluar butuh Nota 1 dan Nota 2. Buka Inventaris untuk cek notamu.")
    elif aksi == "kode_salah":
        daftar.append("Kode pintu keluar salah! Buka Inventaris untuk cek Nota 1 & Nota 2, atau Jurnal Riwayat untuk urutannya.")
    elif aksi == "gagal_kembali":
        daftar.append("Kamu sudah di titik awal. Pilih 'Pindah ke Ruangan Lain' untuk mulai keluar.")

    siap = [i for i in ruangan_sekarang["daftar_item"] if i["bisa_diambil"] and (not i["syarat"] or i["syarat"] in inv)]
    terhalang = [i for i in ruangan_sekarang["daftar_item"] if i["bisa_diambil"] and i["syarat"] and i["syarat"] not in inv]
    if siap:
        daftar.append(f"Di {ruangan_sekarang['nama']} ada barang yang bisa diambil. Pilih 'Lihat Sekitar Ruangan Ini' -> 'Ambil barangnya'.")
    elif terhalang and aksi != "butuh_syarat":
        daftar.append(f"Barang {terhalang[0]['nama']} di ruangan ini butuh {terhalang[0]['syarat']}. Cari di ruangan lain dulu.")

    daftar.append(_hint_progres(inv))

    for h in dict.fromkeys(daftar):
        enqueue(hint_queue, h)


def tampilkan_hint():
    display(hint_queue, "HINT")


perbarui_hint()


def pindah_ruangan(nama_tujuan):
    """Cek akses lewat Graph, lalu push ke Stack, catat ke Linked List & perbarui Hint."""
    global ruangan_sekarang
    asal = ruangan_sekarang["nama"]
    if move(rumah, asal, nama_tujuan, nama_inventaris()) == asal:
        tambah_riwayat(riwayat, 
            f"Mencoba masuk ke {nama_tujuan}, tetapi pintu masih terkunci.")
        perbarui_hint("terkunci", nama_tujuan)
        return
    push_ruangan(navigasi, asal)
    ruangan_sekarang = rooms[nama_tujuan]
    dikunjungi.add(nama_tujuan)
    tambah_riwayat(riwayat, f"Berpindah ke {nama_tujuan}.")
    perbarui_hint()


def kembali_ruangan():
    """Pop Stack untuk kembali ke ruangan sebelumnya."""
    global ruangan_sekarang
    nama = pop_ruangan(navigasi)
    if nama is None:
        print("--> Gagal kembali! Kamu sudah berada di titik awal.")
        perbarui_hint("gagal_kembali")
    else:
        ruangan_sekarang = rooms[nama]
        tambah_riwayat(riwayat, f"Kembali mundur ke {nama}.")
        print(f"--> Kamu mundur kembali ke {nama}.")
        perbarui_hint()


def label_item(item):
    """Nama item + deskripsi, dengan catatan kalau ada syarat."""
    if item["syarat"]:
        return f"{teks_item(item)} [butuh {item['syarat']}]"
    return teks_item(item)


def ambil_item(item):
    """Pindahkan item dari ruangan ke inventaris (cek syarat item)."""
    if item["syarat"] and item["syarat"] not in nama_inventaris():
        print(f"--> Belum bisa diambil! Kamu butuh {item['syarat']}.")
        perbarui_hint("butuh_syarat", item)
    else:
        hapus_item(ruangan_sekarang, item)
        inventaris.append(item)
        print(f"--> Kamu mengambil {item['nama']}!")
        tambah_riwayat(riwayat, f"Mengambil {item['nama']} di {ruangan_sekarang['nama']}.")
        perbarui_hint("ambil", item["nama"])


def cari_jalur(nama_tujuan):
    """Cari jalur terpendek (BFS) ke ruangan mana pun yang syaratnya terpenuhi."""
    return bfs(rumah, ruangan_sekarang["nama"], nama_tujuan, nama_inventaris())


def buka_pintu_keluar(password):
    inv = nama_inventaris()
    menang = cek_password(win, password, inv)
    if menang:
        tambah_riwayat(riwayat, "Berhasil membuka Pintu Utama Ruang Tamu dan melarikan diri!")
    elif any(n not in inv for n in rumah["requirements"]["Keluar"]):
        tambah_riwayat(riwayat, "Memeriksa Pintu Utama Ruang Tamu, tetapi syarat nota belum lengkap.")
        perbarui_hint("nota_kurang")
    else:
        tambah_riwayat(riwayat, "Gagal membuka Pintu Utama Ruang Tamu (kode salah).")
        perbarui_hint("kode_salah")
    return menang
