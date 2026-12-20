# Template Paper Konferensi IEEE — Terjemahan Bahasa Indonesia

Dokumen ini adalah terjemahan dari `IEEE-conference-template-062824.pdf` (versi template 27 Juni 2024). Perintah LaTeX, nama paket, URL, dan contoh sitasi sengaja tidak diterjemahkan agar tetap dapat dipakai langsung. Terjemahan ini hanya membantu pemahaman; rujukan resminya tetap versi bahasa Inggris.

---

## Judul Paper Konferensi*

\*Catatan: Sub-judul tidak ditangkap oleh `https://ieeexplore.ieee.org` dan sebaiknya tidak digunakan.*

- Nama Depan Penulis ke-1
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID
- Nama Depan Penulis ke-2
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID
- Nama Depan Penulis ke-3
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID
- Nama Depan Penulis ke-4
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID
- Nama Depan Penulis ke-5
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID
- Nama Depan Penulis ke-6
  - nama departemen organisasi (afiliasi)
  - nama organisasi (afiliasi)
  - Kota, Negara
  - alamat email atau ORCID

**Abstrak** — Dokumen ini adalah contoh dan petunjuk untuk \LaTeX. Dokumen ini bersama berkas `IEEEtran.cls` mendefinisikan komponen paper Anda [judul, teks, heading, dll.]. **PENTING: Jangan gunakan simbol, karakter khusus, catatan kaki, atau matematika pada Judul Paper atau Abstrak.**

**Index Terms** — component, formatting, style, styling, insert.

## I. Pendahuluan

Dokumen ini adalah contoh dan petunjuk untuk \LaTeX. Perhatikan batas jumlah halaman konferensi. Untuk informasi lebih lanjut tentang cara menjadi penulis konferensi IEEE atau cara menulis paper, kunjungi situs IEEE Conference Author Center: `https://conferences.ieeeauthorcenter.ieee.org/`.

### A. Menjaga Integritas Spesifikasi

Berkas class `IEEEtran` dipakai untuk memformat paper dan menata gaya teks. Semua margin, lebar kolom, jarak baris, dan font teks sudah ditentukan; **jangan diubah**. Anda mungkin melihat beberapa keanehan. Misalnya, margin atas proporsional lebih besar dari biasanya. Pengukuran ini dan lainnya disengaja, dengan spesifikasi yang menganggap paper Anda sebagai satu bagian dari seluruhProceedings, bukan dokumen mandiri. Jangan mengubah penentuan yang berlaku saat ini.

## II. Siapkan Paper Sebelum Menata Gaya

Sebelum mulai memformat paper, tulis dan simpan dulu isinya dalam berkas teks terpisah. Selesaikan seluruh isi dan penyuntingan struktur sebelum melakukan pemformatan. Lihat bagian II-A sampai II-H di bawah untuk informasi lebih lanjut tentang proofreading, ejaan, dan tata bahasa.

Simpan berkas teks dan berkas grafis terpisah sampai setelah teks diformat dan diberi gaya. **Jangan beri nomor pada heading teks** — \LaTeX akan melakukan itu untuk Anda.

Tentukan lembaga pemberi dana yang relevan di sini. Jika tidak ada, hapus kalimat ini.

### A. Singkatan dan Akronim

Definisikan singkatan dan akronim pada kemunculan pertama dalam teks, meskipun sudah didefinisikan di abstrak. Singkatan seperti IEEE, SI, MKS, CGS, ac, dc, dan rms tidak perlu didefinisikan. Jangan pakai singkatan pada judul atau heading kecuali memang tak terelakkan.

### B. Satuan

- Gunakan SI (MKS) atau CGS sebagai satuan utama. (Satuan SI dianjurkan.) Satuan Inggris boleh dipakai sebagai satuan sekunder di dalam tanda kurung. Pengecualian adalah penggunaan satuan Inggris sebagai penanda dagang, seperti "3.5-inch disk drive".
- Hindari mencampur satuan SI dan CGS, misalnya arus dalam ampere dan medan magnet dalam oersted. Ini sering menimbulk kebingungan karena persamaan tidak seimbang secara dimensional. Jika terpaksa memakai satuan campuran, nyatakan dengan jelas satuan untuk setiap besaran yang dipakai dalam persamaan.
- Jangan mencampur ejaan lengkap dan singkatan satuan: "Wb/m2" atau "webers per square meter", bukan "webers/m2". Eja satuan ketika muncul dalam teks: "... a few henries", bukan "... a few H".
- Gunakan nol sebelum titik desimal: "0.25", bukan ".25". Gunakan "cm3", bukan "cc".

### C. Persamaan

Berikan nomor persamaan secara berurutan. Untuk membuat persamaan lebih ringkas, boleh memakai solidus (`/`), fungsi `exp`, atau eksponen yang sesuai. Miringkan simbol Roman untuk besaran dan variabel, tetapi bukan simbol Yunani. Gunakan tanda hubung panjang, bukan tanda hubung pendek, untuk tanda minus. Beri tanda baca koma atau titik pada persamaan yang merupakan bagian dari kalimat, seperti:

```text
a + b = γ    (1)
```

Pastikan simbol dalam persamaan sudah didefinisikan sebelum atau segera setelah persamaan. Gunakan "(1)", bukan "Eq. (1)" atau "equation (1)", kecuali di awal kalimat: "Equation (1) is ..."

<<<PAGEBREAK>>>

### D. Saran Khusus \LaTeX

Gunakan referensi silang "soft" (mis. `\eqref{Eq}`) daripada referensi "hard" (mis. (1)). Dengan begitu Anda bisa menggabungkan bagian, menambah persamaan, atau mengubah urutan gambar dan sitasi tanpa harus memeriksa berkas baris demi baris.

Jangan pakai lingkungan persamaan `{eqnarray}`. Gunakan `{align}` atau `{IEEEeqnarray}`. Lingkungan `{eqnarray}` meninggalkan spasi yang tidak rapi di sekitar simbol relasi.

Perhatikan bahwa lingkungan `{subequations}` di \LaTeX akan menaikkan penghitung persamaan utama meskipun tidak ada nomor persamaan yang ditampilkan. Jika lupa, Anda bisa menghasilkan artikel dengan nomor persamaan yang melompat dari (17) ke (20), membuat editor naskah bertanya-tanya apakah Anda menemukan metode menghitung baru.

BIBTeX tidak bekerja secara ajaib. Ia tidak mengambil data bibliografi dari udara, melainkan dari berkas `.bib`. Jika Anda memakai BIBTeX untuk menghasilkan daftar pustaka, Anda **harus mengirim berkas `.bib`**.

\LaTeX tidak bisa membaca pikiran Anda. Jika Anda memberi label yang sama pada subsubsection dan tabel, Table I bisa tersalah referensi sebagai Table IV-B3.

\LaTeX tidak memiliki kemampuan premonisi. Jika Anda meletakkan perintah `\label` sebelum perintah yang memperbarui penghitung yang seharusnya dipakai, label akan mengambil penghitung terakhir yang dijadikan referensi silang. Khususnya, perintah `\label` sebaiknya tidak ditempatkan sebelum caption gambar atau tabel.

Jangan pakai `\nonumber` di dalam lingkungan `{array}`. Perintah itu tidak akan menghentikan nomor persamaan di dalam `{array}` (memang tidak ada), tetapi bisa menghentikan nomor persamaan yang diinginkan pada persamaan di sekitarnya.

### E. Kesalahan Umum

- Kata "data" adalah jamak, bukan tunggal.
- Subskrip untuk permeabilitas vakum µ0, dan konstanta ilmiah umum lainnya, adalah nol dengan format subskrip, bukan huruf "o" huruf kecil.
- Dalam bahasa Inggris Amerika, koma, titik koma, titik, tanda tanya, dan tanda seri berada di dalam tanda kutip hanya jika mengutip pemikiran lengkap atau nama, seperti judul atau kutipan penuh. Saat tanda kutip dipakai, bukan huruf tebal atau miring, untuk menonjolkan kata atau frasa, tanda baca diletakkan di luar tanda kutip. Frasa atau pernyataan dalam tanda kurung di akhir kalimat diberi tanda baca di luar kurung penutup (seperti ini). (Kalimat dalam tanda kurung diberi tanda baca di dalam tanda kurung.)
- Grafik di dalam grafik disebut "inset", bukan "insert". Kata `alternatively` lebih disukai daripada `alternately` (kecuali Anda benar-benar bermaksud sesuatu yang bergantian).
- Jangan pakai kata "essentially" untuk bermakna "approximately" atau "effectively".
- Pada judul paper, jika kata "that uses" dapat menggantikan kata "using" secara tepat, huruf "u" harus kapital; jika tidak, biarkan huruf kecil.
- Perhatikan arti berbeda dari kata yang bersuara sama: "affect" dan "effect", "complement" dan "compliment", "discreet" dan "discrete", "principal" dan "principle".
- Jangan mencampuradukkan "imply" dan "infer".
- Awalan "non" bukanlah kata tersendiri; harus digabung dengan kata yang diubahnya, biasanya tanpa tanda hubung.
- Tidak ada titik setelah "et" pada singkatan Latin "et al.".
- Singkatan "i.e." berarti "yaitu", dan "e.g." berarti "misalnya".

Pedoman gaya yang sangat baik untuk penulis sains adalah [7].

### F. Penulis dan Afiliasi

Berkas class dirancang untuk, tetapi tidak terbatas pada, enam penulis. Minimal satu penulis diperlukan untuk semua artikel konferensi. Nama penulis harus ditulis dari kiri ke kanan, lalu turun ke baris berikutnya. Itu adalah urutan penulis yang akan dipakai dalam sitasi di masa depan dan oleh layanan pengindeksan. Nama tidak boleh ditulis dalam kolom atau dikelompokkan berdasarkan afiliasi. Buat afiliasi Anda seringkas mungkin (misalnya, jangan membedakan antardepartemen dalam organisasi yang sama).

### G. Mengidentifikasi Heading

Heading, atau kepala bagian, adalah alat pengatur yang menuntun pembaca menyusuri paper. Ada dua jenis: component head dan text head.

Component head mengidentifikasi bagian-bagian berbeda dari paper dan tidak saling subordinat secara topikal. Contohnya Acknowledgments dan References; untuk ini, gaya yang benar adalah "Heading 5". Gunakan "figure caption" untuk caption gambar dan "table head" untuk judul tabel. Run-in head seperti "Abstract" memerlukan penerapan gaya tambahan (dalam hal ini miring) di samping gaya dari menu drop-down agar berbeda dari teks biasa.

Text head mengatur topik secara relasional dan hierarkis. Misalnya, judul paper adalah text head utama karena semua materi berikutnya berkaitan dan mengembangkan topik tunggal ini. Jika ada dua atau lebih sub-topik, gunakan level heading berikutnya (huruf Romana kapital); sebaliknya, jika tidak ada minimal dua sub-topik, jangan buat subheading.

### H. Gambar dan Tabel

a) **Penempatan gambar dan tabel:** Letakkan gambar dan tabel di bagian atas dan bawah kolom. Hindari menempatkannya di tengah kolom. Gambar dan tabel besar boleh membentang kedua kolom. Caption gambar harus di bawah gambar; judul tabel di atas tabel. Sisipkan gambar dan tabel setelah disebut dalam teks. Gunakan singkatan "Fig. 1", bahkan di awal kalimat.

<<<PAGEBREAK>>>

**TABEL I — GAYA TABEL**

| Table Head | Table Column Head | Subhead | Subhead |
|---|---|---|---|
| copy | More table copyᵃ | | |

ᵃContoh catatan kaki tabel.

**Gambar 1.** Contoh caption gambar.

**Label Gambar:** Gunakan Times New Roman 8 poin untuk label gambar. Gunakan kata, bukan simbol atau singkatan, saat menulis label sumbu gambar agar pembaca tidak bingung. Misalnya, tulis besaran "Magnetization" atau "Magnetization, M", bukan hanya "M". Jika menyertakan satuan dalam label, tampilkan di dalam tanda kurung. Jangan memberi label sumbu hanya dengan satuan. Pada contoh, tulis "Magnetization (A/m)" atau "Magnetization {A[m(1)]}", bukan hanya "A/m". Jangan memberi label sumbu dengan rasio besaran dan satuan. Misalnya, tulis "Temperature (K)", bukan "Temperature/K".

## Ucapan Terima Kasih

Ejaan yang lebih disukai untuk kata "acknowledgment" di Amerika adalah tanpa huruf "e" setelah "g". Hindari ungkapan kaku "one of us (R. B. G.) thanks ...". Sebaliknya, coba "R. B. G. thanks. ...". Letakkan ucapan terima kasih kepada sponsor pada catatan kaki tanpa nomor di halaman pertama.

## Daftar Pustaka

Berikan nomor sitasi secara berurutan di dalam tanda kurung siku [1]. Tanda baca kalimat mengikuti setelah tanda kurung [2]. Rujuk cukup dengan nomor referensi, seperti [3] — jangan pakai "Ref. [3]" atau "reference [3]" kecuali di awal kalimat: "Reference [3] was the first ..."

Berikan nomor catatan kaki terpisah dengan superscript. Letakkan catatan kaki aktual di bawah kolom tempat ia disitasi. Jangan letakkan catatan kaki di abstrak atau daftar pustaka. Gunakan huruf untuk catatan kaki tabel.

Kecuali ada enam penulis atau lebih, cantumkan semua nama penulis; jangan pakai "et al.". Paper yang belum dipublikasikan, meskipun sudah dikirim untuk publikasi, harus disitasi sebagai "unpublished" [4]. Paper yang sudah diterima untuk publikasi harus disitasi sebagai "in press" [5]. Huruf kapital hanya pada kata pertama judul paper, kecuali kata benda khusus dan simbol unsur.

Untuk paper yang diterbitkan dalam jurnal terjemahan, berikan sitasi bahasa Inggris lebih dulu, diikuti sitasi bahasa asli [6].

### Referensi

1. G. Eason, B. Noble, dan I. N. Sneddon, "On certain integrals of Lipschitz-Hankel type involving products of Bessel functions," Phil. Trans. Roy. Soc. London, vol. A247, hlm. 529–551, April 1955.
2. J. Clerk Maxwell, *A Treatise on Electricity and Magnetism*, ed. ke-3, vol. 2. Oxford: Clarendon, 1892, hlm. 68–73.
3. I. S. Jacobs dan C. P. Bean, "Fine particles, thin films and exchange anisotropy," dalam *Magnetism*, vol. III, G. T. Rado dan H. Suhl, Ed. New York: Academic, 1963, hlm. 271–350.
4. K. Elissa, "Title of paper if known," unpublished.
5. R. Nicole, "Title of paper with only first word capitalized," J. Name Stand. Abbrev., in press.
6. Y. Yorozu, M. Hirano, K. Oka, dan Y. Tagawa, "Electron spectroscopy studies on magneto-optical media and plastic substrate interface," IEEE Transl. J. Magn. Japan, vol. 2, hlm. 740–741, Agustus 1987 [Digests 9th Annual Conf. Magnetics Japan, hlm. 301, 1982].
7. M. Young, *The Technical Writer's Handbook*. Mill Valley, CA: University Science, 1989.
8. D. P. Kingma dan M. Welling, "Auto-encoding variational Bayes," 2013, arXiv:1312.6114. [Online]. Tersedia: https://arxiv.org/abs/1312.6114
9. S. Liu, "Wi-Fi Energy Detection Testbed (12MTC)," 2023, repositori GitHub. [Online]. Tersedia: https://github.com/liustone99/Wi-Fi-Energy-Detection-Testbed-12MTC
10. "Treatment episode data set: discharges (TEDS-D): concatenated, 2006 to 2009." U.S. Department of Health and Human Services, Substance Abuse and Mental Health Services Administration, Office of Applied Studies, Agustus 2013, DOI:10.3886/ICPSR30122.v2
11. K. Eves dan J. Valasek, "Adaptive control for singularly perturbed systems examples," Code Ocean, Agu 2023. [Online]. Tersedia: https://codeocean.com/capsule/4989235/tree

Template konferensi IEEE berisi teks panduan untuk menyusun dan memformat paper konferensi. Pastikan **seluruh teks template dihapus** dari paper konferensi Anda sebelum dikirim ke konferensi. Kegagalan menghapus teks template dapat menyebabkan paper Anda tidak dipublikasikan.
