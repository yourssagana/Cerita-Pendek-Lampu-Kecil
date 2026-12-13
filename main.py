#!/usr/bin/env python3
"""Lampu Kecil di Ujung Gang — cerita pendek untuk Animasi AI.

Entry untuk make.fun bounty:
"Cerita Pendek Terbaik untuk Animasi AI — Edisi 3"
"""

STORY = """Lampu Kecil di Ujung Gang

Setiap malam, di ujung gang yang gelap, satu lampu jalan selalu menyala lebih dulu. Namanya Lila. Ia bukan lampu biasa: ia bisa merasakan takut anak-anak yang pulang larut.

Suatu malam hujan, lampu-lampu lain padam satu per satu. Bimo, anak tujuh tahun, tersesat dan menangis di bawah hujan. Lila menguatkan cahayanya, meski tubuhnya bergetar dan nyaris padam.

Dalam cahaya itu, Bimo melihat jalan pulang. Ia berlari, lalu menoleh dan melambaikan tangan.

Keesokan paginya, warga memasang lampu baru di sepanjang gang. Lila tidak lagi sendirian. Sejak malam itu, semua lampu menyala serentak — seolah mereka saling menjaga, seperti Lila menjaga Bimo."""

SCENES = [
    "1. Gang gelap di malam hari, satu lampu jalan (Lila) menyala lebih dulu.",
    "2. Hujan turun, lampu-lampu lain padam satu per satu.",
    "3. Bimo, 7 tahun, tersesat dan menangis di bawah hujan.",
    "4. Lila menguatkan cahayanya yang bergetar; Bimo melihat jalan pulang.",
    "5. Pagi hari, warga memasang lampu baru; semua lampu menyala serentak.",
]


def main() -> None:
    print(STORY)
    print()
    print(f"Jumlah karakter (termasuk judul): {len(STORY)} / 1000")


if __name__ == "__main__":
    main()
