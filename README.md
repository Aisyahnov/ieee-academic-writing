# IEEE Academic Writing

Toolkit OpenCode untuk menyunting naskah ilmiah berbahasa Inggris dan menerjemahkan draf bahasa Indonesia. Proyek independen tanpa afiliasi IEEE.

## Mulai di Windows

Gunakan Git dan Node.js 18 atau lebih baru. Dari folder yang berisi README ini jalankan `node setup.mjs`. Skrip mengunduh dua skill dari cabang default GitHub, mencetak ID commit, dan melewati folder yang sudah ada. Tinjau berkas hasil unduhan sebelum memakai OpenCode. Skrip tidak menjalankan kode dari repo unduhan. Jalankan OpenCode dari folder ini. Gunakan [prompt](prompts/translate.md) dengan naskah di folder local/ yang diabaikan Git. Periksa izin pemrosesan naskah sebelum mengirim teks ke layanan eksternal.

## Sumber dan cakupan

| Sumber | Isi |
|---|---|
| [Academic Writing Skills](https://github.com/bahayonghang/academic-writing-skills) | Adaptasi latex-paper-en untuk penyuntingan manual. Deskripsi dipersingkat dan instruksi disesuaikan karena skrip otomatis tidak disertakan. [PolyForm Noncommercial 1.0.0](.opencode/skills/latex-paper-en/LICENSE). Gunakan modul ini untuk kegiatan nonkomersial sesuai lisensinya. |
| [Awesome LaTeX Skills](https://github.com/Calix-L/awesome-latex-skills) | latex-polish beserta referensi dan [lisensi MIT](.opencode/skills/latex-polish/LICENSE). |
| [LaTeX Paper Polisher](https://github.com/Dracoqhl/latex-paper-polisher) | Diambil lokal oleh setup. Memerlukan Python untuk skrip validasi. |
| [Research Writing Polish](https://github.com/logicface/codex-local-skills/tree/main/global-skills/research-writing-polish) | Diambil lokal oleh setup. |
| [DeepL MCP](https://github.com/DeepL/deepl-mcp-server) | Konfigurasi untuk paket npm 1.3.16. |

Dua skill hasil unduhan tidak masuk Git. Setiap pengguna menjalankan setup sendiri. Lisensi sumber masing-masing tetap berlaku.

## DeepL opsional

Atur DEEPL_API_KEY sebagai variabel lingkungan pengguna Windows, lalu buka terminal baru. Jangan memasukkan nilai key di repo. Koneksi ChatGPT terpisah dari API lokal. Jika belum ada opencode.json atau opencode.jsonc, jalankan `copy deepl\\opencode.example.json opencode.json` di CMD. Jika sudah ada, gabungkan entri deepl secara manual. Periksa [format versi OpenCode](https://opencode.ai/docs/mcp-servers/) yang digunakan. Pada versi yang menempatkan server langsung di mcp, pindahkan entri deepl satu tingkat ke atas dan hapus pembungkus servers. Jalankan `opencode mcp list` untuk memeriksa koneksi. npx mengambil paket saat server pertama dijalankan. Penggunaan mengikuti kuota akun API.

## Publikasi

Periksa git status sebelum commit. Jangan paksa penambahan berkas yang diabaikan. Simpan manuskrip pribadi di luar repo atau di local/.

## Template konferensi IEEE

[Buka folder template](templates/IEEE-conference-template-062824) · [Contoh PDF](templates/IEEE-conference-template-062824/IEEE-conference-template-062824.pdf) · [Panduan Indonesia](templates/IEEE-conference-template-062824/terjemahan/IEEE_conference_template_ID.md) · [IEEEtran HOWTO Indonesia](templates/IEEE-conference-template-062824/terjemahan/IEEEtran_HOWTO_ID.md)

Salin folder template ke local/ sebelum menulis naskah pribadi. Jalankan `pdflatex IEEE-conference-template-062824.tex` dari folder salinan dengan IEEEtran.cls dan fig1.png di samping berkas .tex. Terjemahan adalah bahan bantu. Ikuti panduan konferensi tujuan. IEEEtran.cls dipertahankan tanpa perubahan beserta pemberitahuan LPPL. [Distribusi IEEEtran lengkap](https://ctan.org/pkg/ieeetran).
