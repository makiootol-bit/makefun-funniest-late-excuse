#!/usr/bin/env python3
"""Entri bounty make.fun: "The Funniest One-Line Late Excuse".

Program ini hanya menulis satu kalimat tetap ke file yang dibaca
penilai. Tidak ada jam, jaringan, acak, atau variabel lingkungan
yang dipakai, jadi setiap run menghasilkan byte yang sama persis.
"""

import os
from pathlib import Path

# Kalimat entrinya (135 karakter, satu kalimat bahasa Inggris).
# Leluconnya tiga babak: "ready at 7:40" membuktikan si pembicara
# sudah siap tepat waktu, video call nenek 82 tahun yang memamerkan
# tato barunya adalah gambar anehnya, dan permainan tebak teman
# bingo mana yang menantangnya adalah bagian yang benar-benar
# memakan pagi itu. Ditutup datar, tanpa penjelasan tambahan.
LINE = (
    "I was ready at 7:40, but my 82-year-old grandmother "
    "video-called to show her new tattoo and made me guess "
    "which bingo friend dared her."
)

# Tujuan penulisan: mount penilaian lebih dulu, lalu folder output
# lokal di direktori kerja saat script dijalankan.
TARGETS = (
    Path("/output/entry.txt"),
    Path.cwd() / "output" / "entry.txt",
)

# Gerbang bounty: satu kalimat, 1-160 karakter. Batas ini dicek
# saat program mulai, supaya suntingan teks di masa depan yang
# melanggar aturan gagal di sini, bukan diam-diam saat penilaian.
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(sentence):
    """Gagal keras bila kalimat keluar dari gerbang bounty."""
    # Validasi tambahan: panjang persis entri final ini.
    assert len(sentence) == 135, f"panjang entri berubah: {len(sentence)}"
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise SystemExit(
            f"entri {len(sentence)} karakter; gerbang "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entri harus tepat satu kalimat")
    if "\n" in sentence:
        raise SystemExit("entri harus satu baris")


def deliver(path):
    """Buat folder induknya, lalu tulis LINE + newline ke path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    os.chmod(path, 0o644)


def main():
    check_gate(LINE)
    written = []
    for path in TARGETS:
        try:
            deliver(path)
        except OSError:
            # Satu tujuan yang tidak bisa ditulis tidak masalah,
            # selama tujuan lain menerima filenya.
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("entry.txt tidak bisa ditulis ke mana pun")


if __name__ == "__main__":
    main()
