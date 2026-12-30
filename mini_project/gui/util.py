"""Fungsi bantu GUI: tangkap print() dari services, tombol, dan label."""
import contextlib
import io
import tkinter as tk

from gui import tema


def jalankan(fungsi, *args):
    """Panggil fungsi services dan tangkap semua print()-nya.

    Return (hasil_fungsi, teks_output) supaya pesan CLI bisa ditampilkan di GUI.
    """
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        hasil = fungsi(*args)
    baris = [b.strip() for b in buf.getvalue().splitlines()]
    baris = [b for b in baris if b and not set(b) <= set("=-")]  # buang garis hiasan
    return hasil, "\n".join(baris)


def tombol(parent, teks, perintah, warna=tema.PANEL2, fg=tema.TEKS, **kw):
    hover = tema.campur(warna)
    b = tk.Button(parent, text=teks, command=perintah, bg=warna, fg=fg,
                  activebackground=hover, activeforeground=fg, relief="flat",
                  bd=0, padx=14, pady=6, cursor="hand2", font=tema.FONT_B, **kw)
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=warna))
    return b


def label(parent, teks="", font=tema.FONT, fg=tema.TEKS, bg=tema.PANEL, **kw):
    return tk.Label(parent, text=teks, font=font, fg=fg, bg=bg, justify="left", **kw)


def kosongkan(frame):
    for anak in frame.winfo_children():
        anak.destroy()


def isi_teks(widget, teks):
    """Ganti isi widget Text (yang read-only)."""
    widget.config(state="normal")
    widget.delete("1.0", "end")
    widget.insert("end", teks)
    widget.config(state="disabled")


def kotak_teks(parent, tinggi=7):
    return tk.Text(parent, height=tinggi, bg=tema.PANEL, fg=tema.TEKS, font=tema.FONT,
                   relief="flat", bd=0, padx=12, pady=8, wrap="word",
                   insertbackground=tema.TEKS, state="disabled")
