"""Gambar denah rumah di Canvas (versi grafis dari PETA ASCII di project_service)."""
from gui import tema

# Posisi ruangan dalam satuan kolom/baris denah ASCII: (x1, y1, x2, y2)
KOTAK = {
    "Kamar Mandi 1":  (0, 0, 18, 4),
    "Gudang":         (0, 4, 18, 8),
    "Kamar Mandi 2":  (0, 8, 18, 12),
    "Ruang Keluarga": (18, 0, 58, 12),
    "Kamar 2":        (58, 0, 76, 4),
    "Kamar 1":        (58, 4, 76, 8),
    "Ruang Makan":    (58, 8, 76, 12),
    "Garasi":         (0, 12, 29, 18),
    "Ruang Tamu":     (29, 12, 50, 18),
    "Dapur":          (50, 12, 76, 18),
}

SX, SY, PAD = 9, 24, 12
LEBAR = 76 * SX + 2 * PAD
TINGGI = 18 * SY + 2 * PAD + 26  # ruang ekstra untuk label pintu keluar


def kotak_px(nama):
    x1, y1, x2, y2 = KOTAK[nama]
    return PAD + x1 * SX, PAD + y1 * SY, PAD + x2 * SX, PAD + y2 * SY


def pusat(nama):
    x1, y1, x2, y2 = kotak_px(nama)
    return (x1 + x2) / 2, (y1 + y2) / 2


def gambar(canvas, saat_ini, tetangga, syarat_kurang, dikunjungi, jalur, klik):
    """Gambar ulang seluruh peta.

    syarat_kurang : fungsi(nama) -> list item yang belum dimiliki (kosong = tidak terkunci)
    klik          : fungsi(nama) dipanggil saat ruangan diklik
    """
    canvas.delete("all")
    for nama in KOTAK:
        x1, y1, x2, y2 = kotak_px(nama)
        tag = "r_" + nama.replace(" ", "_")
        kurang = syarat_kurang(nama)

        if nama == saat_ini:
            isi, garis, tebal, ket = tema.campur(tema.AKSEN, tema.BG, 0.6), tema.AKSEN, 3, "ANDA DI SINI"
        elif nama in tetangga and kurang:
            isi, garis, tebal, ket = tema.campur(tema.MERAH, tema.BG, 0.75), tema.MERAH, 2, "TERKUNCI"
        elif nama in tetangga:
            isi, garis, tebal, ket = tema.campur(tema.HIJAU, tema.BG, 0.75), tema.HIJAU, 2, "klik untuk masuk"
        else:
            isi = tema.PANEL2 if nama in dikunjungi else tema.campur(tema.PANEL2, tema.BG, 0.5)
            garis, tebal = tema.GARIS, 1
            ket = "terkunci" if kurang else ("" if nama in dikunjungi else "belum dikunjungi")

        canvas.create_rectangle(x1 + 2, y1 + 2, x2 - 2, y2 - 2, fill=isi,
                                outline=garis, width=tebal, tags=(tag,))
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        canvas.create_text(cx, cy - 8, text=nama, fill=tema.TEKS, font=tema.FONT_B, tags=(tag,))
        if kurang and ket.lower() == "terkunci":
            ket += f" (butuh {', '.join(kurang)})"
        warna_ket = tema.AKSEN if nama == saat_ini else (tema.MERAH if kurang else tema.REDUP)
        canvas.create_text(cx, cy + 10, text=ket, fill=warna_ket, font=tema.FONT_KECIL,
                           width=x2 - x1 - 10, justify="center", tags=(tag,))

        canvas.tag_bind(tag, "<Button-1>", lambda e, n=nama: klik(n))
        if nama in tetangga:
            canvas.tag_bind(tag, "<Enter>", lambda e: canvas.config(cursor="hand2"))
            canvas.tag_bind(tag, "<Leave>", lambda e: canvas.config(cursor=""))
        else:
            canvas.tag_bind(tag, "<Enter>", lambda e: canvas.config(cursor=""))

    # Pintu keluar di dinding bawah Ruang Tamu
    x1, _, x2, y2 = kotak_px("Ruang Tamu")
    cx = (x1 + x2) / 2
    canvas.create_rectangle(cx - 40, y2 - 4, cx + 40, y2 + 4, fill=tema.MERAH, outline="")
    canvas.create_text(cx, y2 + 16, text="PINTU KELUAR (kode 6 digit)",
                       fill=tema.MERAH, font=tema.FONT_KECIL)

    # Jalur hasil BFS
    if jalur and len(jalur) > 1:
        titik = [k for n in jalur if n in KOTAK for k in pusat(n)]
        canvas.create_line(*titik, fill=tema.BIRU, width=3, dash=(8, 4),
                           arrow="last", arrowshape=(14, 16, 6))
        for n in jalur:
            if n in KOTAK:
                px, py = pusat(n)
                canvas.create_oval(px - 5, py - 5, px + 5, py + 5, fill=tema.BIRU, outline="")
