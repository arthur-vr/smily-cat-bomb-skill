# smiley-cat-bomb

Lepaskan segerombolan GIF animasi yang terbang, memantul, dan mengambil alih layar — sebuah Claude Code Skill untuk reaksi visual perayaan / pesta / hype di macOS, Linux, dan Windows.

## Instalasi

Pasang skill ini ke proyek Claude Code kamu dengan satu perintah (memakai CLI [`npx skills`](https://www.npmjs.com/package/skills)):

```bash
npx skills add arthur-vr/smiley-cat-bomb-skill
```

Bentuk URL penuh juga bisa:

```bash
npx skills add https://github.com/arthur-vr/smiley-cat-bomb-skill
```

Perintah di atas akan menyalin folder `smiley-cat-bomb/` ke direktori `.claude/skills/` sehingga Claude bisa menemukannya melalui `SKILL.md`.

### Opsi pemasangan lain

- **Target Claude Code secara eksplisit:**
  ```bash
  npx skills add arthur-vr/smiley-cat-bomb-skill -a claude-code
  ```
- **Non-interaktif (auto-yes):**
  ```bash
  npx skills add arthur-vr/smiley-cat-bomb-skill -y
  ```
- **Clone manual:**
  ```bash
  git clone https://github.com/arthur-vr/smiley-cat-bomb-skill.git
  cp -r smiley-cat-bomb-skill/smiley-cat-bomb .claude/skills/
  ```

## Cara memakai

Setelah terpasang, cukup minta Claude sesuatu seperti:

- "Bom layarku dengan kucing!"
- "Rayakan ini dengan smiley-cat-bomb"
- "Banjiri layar dengan GIF"

Claude akan memanggil skill ini otomatis dan menjalankan salah satu pembungkus berikut:

**macOS / Linux:**
```bash
bash smiley-cat-bomb/scripts/bomb.sh [--count N] [--duration DETIK] [--gif PATH]
```

**Windows:**
```bat
smiley-cat-bomb\scripts\bomb.bat [--count N] [--duration DETIK] [--gif PATH]
```

Nilai default: `--count 15`, `--duration 8`, GIF otomatis diambil dari `assets/smiley-cat-bomb.gif`.

## Prasyarat

- **Python 3** harus ada di PATH (`python3` atau `python`).
- **Pillow** akan dipasang otomatis oleh pembungkus saat pertama kali dijalankan.
- Claude Code versi yang mendukung Skills (fitur `SKILL.md`).

## Struktur

```
smiley-cat-bomb-skill/          (arthur-vr/smiley-cat-bomb-skill)
├── README.md              ← berkas ini
└── smiley-cat-bomb/
    ├── SKILL.md           ← metadata & instruksi untuk Claude
    ├── assets/
    │   └── smiley-cat-bomb.gif
    └── scripts/
        ├── bomb.py        ← peluncur lintas platform
        ├── bomb.sh        ← pembungkus macOS / Linux
        └── bomb.bat       ← pembungkus Windows
```

## Catatan

- **Jangan** jalankan saat screen share, demo, atau presentasi kecuali memang sengaja — jendela akan mengambil alih layar.
- Jendela memakai `overrideredirect` + `-topmost`; tidak bisa diklik tembus sampai animasi selesai.
- Windows memakai `-transparentcolor white`, jadi piksel putih murni akan tembus pandang. Pakai GIF dengan latar non-putih atau transparan.
- Untuk menghentikan lebih awal: tutup terminal yang menjalankan skrip atau tekan Ctrl+C.

## Mengganti GIF

Taruh berkas `.gif` apa pun di `smiley-cat-bomb/assets/` dan rujuk dengan flag `--gif`, atau ganti `smiley-cat-bomb.gif` langsung untuk jadi default baru.

## Lisensi

MIT.
