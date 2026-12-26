# video-taman-tasik-editing

Kerja video dan poster iklan Ir Asrima Hartanah.

| Folder | Isi |
|---|---|
| `video/` | Video siap: Taman Tasik Utama (v8), Taman Seri Krubong (v2) dan Taman Tun Rahah (v1) |
| `video/website/` | Video pendek dan gambar muka listing 141 untuk website |
| `iklan/` | 7 poster iklan, ayat iklan dan arahan kempen |
| `skrip/video/` | Skrip Python untuk potong, kapsyen, kabur plat dan cantum video |
| `skrip/poster/` | Skrip poster (`node p.js <folder output>`) |

Video di sini dimampatkan supaya bawah had 100 MB GitHub.

Klip asal, rakaman suara dan model pengecaman suara tidak disimpan di sini. Skrip video perlukan fail itu dalam folder kerja yang diberi sebagai argumen pertama, serta ffmpeg, Pillow, OpenCV, sherpa-onnx dan font Inter Display.
Skrip poster perlukan `npm install`, Playwright, dan gambar dalam `urls.txt` dimuat turun ke `skrip/poster/img/`.
