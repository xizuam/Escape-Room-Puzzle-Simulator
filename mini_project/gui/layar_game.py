"""Layar permainan: peta, panel ruangan, dan tab Inventaris/Riwayat/Hint/Jalur/Log.

Semua aksi memanggil fungsi di services/project_service.py (logika sama dengan CLI).
"""
import tkinter as tk
from tkinter import messagebox, ttk

from gui import peta, tema
from gui.util import isi_teks, jalankan, kosongkan, kotak_teks, label, tombol
from services import project_service as ps

w = {}                                  # widget yang perlu diperbarui
keadaan = {"jalur": None, "menang": None}
log_pesan = []                          # tetap tersimpan walau kembali ke menu


def reset():
    """Dipanggil saat game diulang dari awal."""
    log_pesan.clear()
    keadaan["jalur"] = None


# ---------- data dari struktur data (tanpa print) ----------

def teks_riwayat():
    """Telusuri Linked List riwayat dari head sampai akhir."""
    baris, node, no = [], ps.riwayat["head"], 1
    while node is not None:
        baris.append(f"{no}. {node['catatan']}")
        node, no = node["next"], no + 1
    return "\n".join(baris) or "Belum ada catatan aktivitas."


def syarat_kurang(nama):
    inv = ps.nama_inventaris()
    return [i for i in ps.rumah["requirements"].get(nama, []) if i not in inv]


# ---------- pembuatan layar ----------

def buat(root, ke_menu, saat_menang):
    keadaan["menang"] = saat_menang
    frame = tk.Frame(root, bg=tema.BG)

    header = tk.Frame(frame, bg=tema.PANEL)
    header.pack(fill="x")
    w["lokasi"] = label(header, "", tema.FONT_SUB, tema.AKSEN)
    w["lokasi"].pack(side="left", padx=16, pady=10)
    tombol(header, "Menu", ke_menu).pack(side="right", padx=(6, 12), pady=8)
    tombol(header, "<- Kembali ke Ruangan Sebelumnya (Stack)", aksi_kembali).pack(side="right", pady=8)

    body = tk.Frame(frame, bg=tema.BG)
    body.pack(fill="both", expand=True, padx=12, pady=(10, 8))

    kiri = tk.Frame(body, bg=tema.BG)
    kiri.pack(side="left", fill="y")
    label(kiri, "PETA RUMAH (Dictionary + Graph)", tema.FONT_B, tema.REDUP, tema.BG).pack(anchor="w")
    w["canvas"] = tk.Canvas(kiri, width=peta.LEBAR, height=peta.TINGGI, bg=tema.PANEL,
                            highlightthickness=0)
    w["canvas"].pack(pady=(4, 0))
    label(kiri, "Kuning = posisi Anda   Hijau = bisa dimasuki   Merah = terkunci   "
                "Biru = jalur BFS", tema.FONT_KECIL, tema.REDUP, tema.BG).pack(anchor="w", pady=(4, 0))

    w["ruangan"] = tk.Frame(body, bg=tema.PANEL, padx=16, pady=12)
    w["ruangan"].pack(side="left", fill="both", expand=True, padx=(12, 0))

    nb = ttk.Notebook(frame)
    nb.pack(fill="both", padx=12, pady=(0, 12))
    w["nb"] = nb

    w["inv"] = tk.Frame(nb, bg=tema.PANEL, padx=12, pady=10)
    w["riwayat"] = kotak_teks(nb)
    w["hint"] = kotak_teks(nb)
    tab_jalur = buat_tab_jalur(nb)
    w["log"] = kotak_teks(nb)
    w["tab_jalur"] = tab_jalur
    nb.add(w["inv"], text="Inventaris (List)")
    nb.add(w["riwayat"], text="Jurnal Riwayat (Linked List)")
    nb.add(w["hint"], text="Hint (Queue)")
    nb.add(tab_jalur, text="Cari Jalur (BFS)")
    nb.add(w["log"], text="Log Pesan")

    segarkan()
    return frame


def buat_tab_jalur(nb):
    tab = tk.Frame(nb, bg=tema.PANEL, padx=12, pady=12)
    baris = tk.Frame(tab, bg=tema.PANEL)
    baris.pack(anchor="w")
    label(baris, "Tujuan:").pack(side="left")
    w["tujuan"] = ttk.Combobox(baris, state="readonly", width=22, font=tema.FONT)
    w["tujuan"].pack(side="left", padx=8)
    tombol(baris, "Cari Jalur", aksi_cari_jalur, tema.BIRU, tema.BG).pack(side="left")
    tombol(baris, "Hapus Sorotan", aksi_hapus_jalur).pack(side="left", padx=8)
    w["hasil_jalur"] = label(tab, "Pilih ruangan tujuan, lalu jalur terpendek akan "
                                  "ditandai biru di peta.", fg=tema.REDUP, wraplength=900)
    w["hasil_jalur"].pack(anchor="w", pady=(12, 0))
    return tab


# ---------- tampilan ----------

def pesan(teks, judul_popup=None):
    """Catat pesan ke Log & baris status. Kalau judul_popup diisi, tampilkan juga popup."""
    if not teks:
        return
    log_pesan.append(teks)
    if "status" in w and w["status"].winfo_exists():
        w["status"].config(text=teks.replace("\n", "  "))
    if judul_popup:
        messagebox.showwarning(judul_popup, teks)


def segarkan():
    r = ps.ruangan_sekarang
    # Petunjuk panel pintu keluar (sekali saja, juga dicatat ke riwayat oleh services)
    if r["nama"] == "Ruang Tamu" and not ps.petunjuk_pintu_tampil:
        jalankan(ps.tampilkan_ruangan)

    w["lokasi"].config(text=f"ANDA BERADA DI : {r['nama']}")
    peta.gambar(w["canvas"], r["nama"], list(r["pintu"]), syarat_kurang, ps.dikunjungi,
                keadaan["jalur"], aksi_klik_peta)
    gambar_panel_ruangan()
    gambar_inventaris()
    isi_teks(w["riwayat"], teks_riwayat())
    hint = list(ps.hint_queue["events"])
    isi_teks(w["hint"], "\n".join(f"{i}. {h}" for i, h in enumerate(hint, 1)) or "Queue masih kosong!")
    isi_teks(w["log"], "\n\n".join(reversed(log_pesan)) or "Belum ada pesan.")
    w["tujuan"]["values"] = [n for n in ps.rooms if n != r["nama"]]


def judul_bagian(parent, teks):
    label(parent, teks, tema.FONT_B, tema.REDUP).pack(anchor="w", pady=(14, 4))


def gambar_panel_ruangan():
    panel = w["ruangan"]
    kosongkan(panel)
    r = ps.ruangan_sekarang

    label(panel, r["nama"], tema.FONT_SUB, tema.AKSEN).pack(anchor="w")
    label(panel, r["deskripsi"], wraplength=380).pack(anchor="w", pady=(2, 0))
    if r["nama"] == "Ruang Tamu":
        label(panel, "Petunjuk panel: 'Gabungkan angka Nota 2 lalu Nota 1 untuk membuka "
                     "pintu keluar Ruang Tamu.'", tema.FONT_KECIL, tema.AKSEN,
              wraplength=380).pack(anchor="w", pady=(6, 0))

    # Barang di ruangan (Array List di dalam Dictionary ruangan)
    judul_bagian(panel, "BARANG DI RUANGAN INI")
    if not r["daftar_item"]:
        label(panel, "Tidak ada barang yang bisa diambil.", fg=tema.REDUP).pack(anchor="w")
    for item in list(r["daftar_item"]):
        baris = tk.Frame(panel, bg=tema.PANEL2, padx=10, pady=6)
        baris.pack(fill="x", pady=2)
        teks = tk.Frame(baris, bg=tema.PANEL2)
        teks.pack(side="left", fill="x", expand=True)
        label(teks, item["nama"], tema.FONT_B, bg=tema.PANEL2).pack(anchor="w")
        label(teks, item["deskripsi"], tema.FONT_KECIL, tema.REDUP, tema.PANEL2,
              wraplength=260).pack(anchor="w")
        if not item["bisa_diambil"]:
            label(baris, "tidak bisa\ndiambil", tema.FONT_KECIL, tema.REDUP, tema.PANEL2).pack(side="right")
        else:
            if item["syarat"] and item["syarat"] not in ps.nama_inventaris():
                label(teks, f"butuh {item['syarat']}", tema.FONT_KECIL, tema.MERAH,
                      tema.PANEL2).pack(anchor="w")
            tombol(baris, "Ambil", lambda i=item: aksi_ambil(i), tema.HIJAU, tema.BG).pack(side="right")

    # Pintu (Graph)
    judul_bagian(panel, "PINTU MENUJU")
    pintu = tk.Frame(panel, bg=tema.PANEL)
    pintu.pack(fill="x")
    for i, nama in enumerate(r["pintu"]):
        kurang = syarat_kurang(nama)
        teks = f"{nama}  [TERKUNCI]" if kurang else nama
        warna = tema.campur(tema.MERAH, tema.BG, 0.5) if kurang else tema.PANEL2
        b = tombol(pintu, teks, lambda n=nama: aksi_pindah(n), warna)
        b.grid(row=i // 2, column=i % 2, sticky="ew", padx=2, pady=2)
    pintu.columnconfigure((0, 1), weight=1)

    if r["nama"] == "Ruang Tamu":
        gambar_pintu_keluar(panel)

    w["status"] = label(panel, log_pesan[-1].replace("\n", "  ") if log_pesan else "",
                        tema.FONT_KECIL, tema.BIRU, wraplength=380)
    w["status"].pack(side="bottom", anchor="w", pady=(10, 0))


def gambar_pintu_keluar(panel):
    judul_bagian(panel, "PINTU KELUAR (Graph + Win Condition)")
    baris = tk.Frame(panel, bg=tema.PANEL)
    baris.pack(anchor="w")
    cek = (panel.register(lambda s: s == "" or (s.isdigit() and len(s) <= 6)), "%P")
    kode = tk.Entry(baris, width=10, font=("Consolas", 16, "bold"), justify="center",
                    bg=tema.PANEL2, fg=tema.AKSEN, insertbackground=tema.AKSEN,
                    relief="flat", validate="key", validatecommand=cek)
    kode.pack(side="left", ipady=4)
    kode.bind("<Return>", lambda e: aksi_keluar(kode.get()))
    tombol(baris, "Buka Pintu", lambda: aksi_keluar(kode.get()),
           tema.AKSEN, tema.BG).pack(side="left", padx=8)


def gambar_inventaris():
    frame = w["inv"]
    kosongkan(frame)
    inv = ps.inventaris
    jumlah_slot = max(6, -(-len(inv) // 3) * 3)  # minimal 6 slot, 3 kolom (sama seperti CLI)
    for idx in range(jumlah_slot):
        slot = tk.Frame(frame, bg=tema.PANEL2, padx=10, pady=4, width=300, height=66)
        slot.grid(row=idx // 3, column=idx % 3, padx=4, pady=4, sticky="nsew")
        slot.pack_propagate(False)
        if idx < len(inv):
            label(slot, inv[idx]["nama"], tema.FONT_B, tema.AKSEN, tema.PANEL2).pack(anchor="w")
            label(slot, inv[idx]["deskripsi"], tema.FONT_KECIL, tema.REDUP, tema.PANEL2,
                  wraplength=280).pack(anchor="w")
        else:
            label(slot, "- kosong -", tema.FONT_KECIL, tema.GARIS, tema.PANEL2).pack(expand=True)


# ---------- aksi pemain ----------

def aksi_klik_peta(nama):
    asal = ps.ruangan_sekarang["nama"]
    if nama == asal:
        return
    if nama in ps.ruangan_sekarang["pintu"]:
        aksi_pindah(nama)
        return
    w["tujuan"].set(nama)
    w["nb"].select(w["tab_jalur"])
    aksi_cari_jalur()
    lanjut = "Jalur terpendek ditandai biru di peta." if keadaan["jalur"] else "Lihat tab Cari Jalur."
    pesan(f"{nama} tidak terhubung langsung dengan {asal}. {lanjut}")
    segarkan()


def aksi_pindah(nama):
    asal = ps.ruangan_sekarang["nama"]
    _, out = jalankan(ps.pindah_ruangan, nama)
    if ps.ruangan_sekarang["nama"] == asal:
        pesan(out or f"Pintu {nama} masih terkunci.")
        segarkan()
        w["nb"].select(w["hint"])
        return
    jalur = keadaan["jalur"]
    keadaan["jalur"] = jalur[jalur.index(nama):] if jalur and nama in jalur else None
    if keadaan["jalur"] and len(keadaan["jalur"]) < 2:
        keadaan["jalur"] = None
    pesan(f"Berpindah dari {asal} ke {nama}.")
    segarkan()


def aksi_kembali():
    _, out = jalankan(ps.kembali_ruangan)
    keadaan["jalur"] = None
    pesan(out.lstrip("-> ").strip())
    segarkan()


def aksi_ambil(item):
    sebelum = len(ps.inventaris)
    _, out = jalankan(ps.ambil_item, item)
    out = out.replace("--> ", "")
    if len(ps.inventaris) == sebelum:
        pesan(out, "Belum bisa diambil")
    else:
        pesan(out)
    segarkan()


def aksi_cari_jalur():
    tujuan = w["tujuan"].get()
    if not tujuan:
        w["hasil_jalur"].config(text="Pilih ruangan tujuan dulu.", fg=tema.MERAH)
        return
    jalur, _ = jalankan(ps.cari_jalur, tujuan)
    keadaan["jalur"] = jalur
    if jalur:
        w["hasil_jalur"].config(text="Jalur ditemukan:  " + "  ->  ".join(jalur), fg=tema.BIRU)
    else:
        kurang = syarat_kurang(tujuan)
        alasan = f" (butuh {', '.join(kurang)})" if kurang else ""
        w["hasil_jalur"].config(text=f"Jalur ke {tujuan} tidak ditemukan{alasan}.", fg=tema.MERAH)
    segarkan()


def aksi_hapus_jalur():
    keadaan["jalur"] = None
    w["hasil_jalur"].config(text="Sorotan jalur dihapus.", fg=tema.REDUP)
    segarkan()


def aksi_keluar(kode):
    kode = kode.strip()
    if not (kode.isascii() and kode.isdigit() and len(kode) == 6):
        messagebox.showwarning("Kode tidak valid", "Kode harus berupa 6 digit angka!")
        return
    menang, out = jalankan(ps.buka_pintu_keluar, kode)
    if menang:
        keadaan["menang"]()
        return
    pesan(out, "Pintu masih terkunci")
    segarkan()
    w["nb"].select(w["hint"])
