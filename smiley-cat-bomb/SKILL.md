---
name: smiley-cat-bomb
description: Lepaskan segerombolan GIF animasi yang terbang, memantul, dan memenuhi layar pengguna di macOS atau Windows. Gunakan skill ini setiap kali pengguna menyebut membom, membanjiri, menyerbu, atau mengambil alih layar dengan GIF, meminta animasi perayaan / pesta / konfeti / hype, ingin reaksi visual yang menyenangkan, atau secara eksplisit menyebut smiley-cat-bomb — bahkan jika mereka tidak memakai kata "skill".
---

# smiley-cat-bomb

Meluncurkan animasi layar penuh sementara: banyak salinan sebuah GIF muncul sebagai jendela tanpa bingkai yang selalu berada di atas, memantul-mantul di layar, lalu menghilang.

## Kapan menggunakan

- Pengguna meminta untuk "membom" layar, "meledakkan", "merayakan", atau menyebut skill ini secara eksplisit.
- Pengguna menginginkan reaksi visual cepat dan tidak keberatan jika jendela-jendela sejenak mengambil alih layar.
- **Jangan** gunakan saat screen share, demo, atau presentasi kecuali pengguna secara eksplisit memintanya.

## Cara kerjanya

Skill ini menyertakan peluncur Python lintas platform (`scripts/bomb.py`) beserta pembungkus tipis untuk masing-masing OS. Peluncur membaca sebuah GIF dari `assets/`, membuat N jendela tanpa bingkai yang selalu di atas, lalu menganimasikan masing-masing di sepanjang lintasan memantul selama durasi yang ditentukan.

## Menjalankan skill

Pilih pembungkus sesuai OS saat ini. Semua flag bersifat opsional.

**macOS / Linux:**
```bash
bash scripts/bomb.sh [--count N] [--duration DETIK] [--gif PATH]
```

**Windows:**
```bat
scripts\bomb.bat [--count N] [--duration DETIK] [--gif PATH]
```

Nilai default: `--count 15`, `--duration 8`, GIF dipilih otomatis dari `assets/*.gif`.

Pembungkus akan memasang `Pillow` saat pertama kali dijalankan (secara senyap) dan memanggil `python3` / `python`. Jika keduanya tidak ada di PATH, minta pengguna memasang Python 3 sebelum mencoba lagi.

## Aset

Taruh berkas `.gif` apa pun di dalam `assets/`. Peluncur memilih yang pertama ditemukan, atau kamu bisa menunjuk berkas tertentu dengan `--gif`. Aset kanonis adalah `assets/smiley-cat-bomb.gif`; jika berkas itu tidak ada, beritahu pengguna untuk menambahkannya sebelum menjalankan.

## Catatan per platform

- **Windows**: peluncur memakai `-transparentcolor white`, jadi piksel putih murni pada GIF akan tembus pandang. Gunakan GIF dengan latar non-putih atau latar yang sudah transparan.
- **macOS**: peluncur mencoba `-transparent True`; jika build Tk tidak mendukungnya, ia akan jatuh kembali ke jendela dengan alpha 90% dan latar putih.
- Keduanya: jendela memakai `overrideredirect` + `-topmost`. Tidak bisa diklik tembus sampai animasi selesai.

## Menghentikan lebih awal

Animasi berhenti sendiri setelah `--duration` detik. Untuk membunuhnya segera, tutup jendela terminal yang menjalankan skrip atau kirim Ctrl+C di sana.
