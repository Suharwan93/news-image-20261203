#!/usr/bin/env python3
"""Salin gambar entri ke direktori keluaran make.fun.

Skrip kecil ini hanya memakai pustaka standar. Ia mencari berkas
``entry.png`` yang duduk berdampingan dengan skrip ini, lalu
menyalinnya ke direktori yang ditunjuk oleh variabel lingkungan
``MAKEFUN_OUTPUT_DIR`` dengan nama yang sama.
"""

import os
import shutil
import sys


NAMA_BERKAS = "entry.png"
NAMA_VAR_OUTPUT = "MAKEFUN_OUTPUT_DIR"


def _folder_skrip():
    """Folder tempat skrip ini berada, apa pun cwd pemanggilnya."""
    return os.path.dirname(os.path.abspath(__file__))


def _jalur_sumber(folder):
    """Jalur lengkap berkas gambar di samping skrip ini."""
    return os.path.join(folder, NAMA_BERKAS)


def _jalur_tujuan(folder_keluaran):
    """Jalur lengkap berkas tujuan di dalam folder keluaran."""
    return os.path.join(folder_keluaran, NAMA_BERKAS)


def _keluh(pesan, kode):
    """Cetak pesan ke stderr dan kembalikan kode keluar gagal."""
    print("main.py: " + pesan, file=sys.stderr)
    return kode


def main():
    folder = _folder_skrip()
    sumber = _jalur_sumber(folder)

    # Berkas sumber wajib ada; tanpa gambar tidak ada yang disalin.
    if not os.path.isfile(sumber):
        return _keluh("berkas sumber tidak ditemukan: " + sumber, 2)

    folder_keluaran = os.environ.get(NAMA_VAR_OUTPUT)
    if not folder_keluaran:
        return _keluh("variabel lingkungan MAKEFUN_OUTPUT_DIR belum diset", 3)

    # Folder keluaran wajib tersedia; buat bila belum ada.
    if not os.path.isdir(folder_keluaran):
        try:
            os.makedirs(folder_keluaran, exist_ok=True)
        except OSError as galat:
            return _keluh("tidak bisa membuat folder keluaran: " + str(galat), 4)

    tujuan = _jalur_tujuan(folder_keluaran)
    try:
        shutil.copyfile(sumber, tujuan)
    except OSError as galat:
        return _keluh("gagal menyalin gambar: " + str(galat), 5)

    # Pastikan hasil salinan benar-benar ada dan ukurannya sama.
    if not os.path.isfile(tujuan):
        return _keluh("berkas tujuan hilang setelah disalin: " + tujuan, 6)
    if os.path.getsize(tujuan) != os.path.getsize(sumber):
        return _keluh("ukuran berkas tujuan tidak sama dengan sumber", 7)

    print("disalin: " + sumber + " -> " + tujuan)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
