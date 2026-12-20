# Cara Memakai Class \LaTeX\ IEEEtran

Michael Shell, Member, IEEE
*(Paper undangan)*

Diterjemahkan ke bahasa Indonesia dari `IEEEtran_HOWTO.pdf` (naskah dibuat 25 Februari 2002, direvisi 26 Agustus 2015). Perintah LaTeX, nama berkas, nama paket, dan sitasi tetap dalam bentuk aslinya. Terjemahan ini untuk membantu pemahaman; rujukan resminya adalah versi bahasa Inggris.

**Abstrak** — Artikel ini menjelaskan cara memakai class IEEEtran dengan \LaTeX\ untuk menghasilkan paper berkualitas tinggi yang layak dikirim ke Institute of Electrical and Electronics Engineers (IEEE). IEEEtran dapat menghasilkan paper konferensi, jurnal, dan catatan teknis (korespondensi) dengan pemilihan opsi class yang sesuai. Dokumen ini dibuat memakai IEEEtran dalam mode jurnal.

**Index Terms** — Class, IEEEtran, \LaTeX, paper, style, template, typesetting.

---

## I. Pendahuluan

Dengan berkas class IEEEtran yang mutakhir, komputer yang menjalankan \LaTeX, dan pemahaman dasar bahasa \LaTeX, seorang penulis dapat menghasilkan paper penelitian dengan kualitas profesional dengan cepat, murah, dan usaha minimal. Tujuan artikel ini adalah menjadi panduan pengguna class \LaTeX\ IEEEtran serta mendokumentasikan fitur dan perilaku uniknya.

Dokumen ini berlaku untuk versi 1.8b dan setelahnya dari IEEEtran. Versi sebelumnya tidak memiliki semua fitur yang dijelaskan di sini. IEEEtran akan menampilkan nomor versi pada konsol pengguna saat dokumen yang memakainya dikompilasi. Versi terbaru IEEEtran dan berkas pendukungnya bisa diperoleh dari situs web IEEE [1] atau CTAN [2]. Situs CTAN mungkin memiliki materi tambahan, seperti versi beta dan berkas terkait penggunaan IEEEtran di luar IEEE. Lihat halaman utama IEEEtran [3] untuk pertanyaan yang sering diajukan dan berita terbaru.

Sebagai pelengkap dokumen ini adalah berkas¹ `bare_conf.tex`, `bare_jrnl.tex`, `bare_jrnl_comsoc.tex`, `bare_conf_compsoc.tex`, `bare_jrnl_compsoc.tex`, dan `bare_jrnl_transmag.tex`, yang merupakan contoh (template) "polos" berturut-turut untuk paper konferensi, jurnal, jurnal IEEE Communications Society, konferensi IEEE Computer Society, jurnal IEEE Computer Society, dan paper IEEE TRANSACTIONS ON MAGNETICS. Penulis bisa dengan cepat mendapatkan dokumen yang berfungsi dengan memakai berkas-berkas ini sebagai titik awal. Contoh lebih lanjut yang menampilkan pemakaian paket opsional dan teknik penggunaan yang lebih kompleks bisa ditemukan di `bare_adv.tex`.

¹ Perlu dicatat, dokumen ini mengikuti konvensi tidak memotong nama perintah atau berkas dengan tanda hubung dan menampilkannya dengan font mesin tik. Di dalam konstruksi seperti itu, spasi tidak tersirat pada pemenggalan baris dan akan dibawa secara eksplisit ke awal baris berikutnya. Perilaku ini bukan fitur IEEEtran, melainkan dipakai di sini untuk menampilkan perintah komputer secara apa adanya.

Diasumsikan pembaca memiliki pengetahuan kerja minimal tentang \LaTeX. Bagi yang belum, sangat dianjurkan membaca beberapa literatur baik tentang subjek ini [4]–[6]. Khususnya, *The Not So Short Introduction to \LaTeX\ 2ε* karya Tobias Oetiker [5] yang memberi gambaran umum bekerja dengan \LaTeX, dan *How to Typeset Equations in \LaTeX* karya Stefan M. Moser [6] yang fokus pada format persamaan bergaya IEEE memakai perintah `IEEEeqnarray` dari IEEEtran, keduanya tersedia gratis secara daring.

Dukungan umum untuk pertanyaan terkait \LaTeX bisa diperoleh di newsgroup internet `comp.text.tex`. Ada juga daftar pertanyaan yang sering diajukan tentang \LaTeX yang bisa dicari [7]. Perhatikan bahwa bagian apendiks memuat informasi tentang memasang berkas class IEEEtran maupun tips menghindari kesalahan umum.

## II. Opsi Class

Ada sejumlah opsi class untuk mengontrol mode dan perilaku keseluruhan IEEEtran. Opsi tersebut ditentukan dengan cara \LaTeX\ tradisional. Misalnya,

```tex
\documentclass[9pt,technote]{IEEEtran}
```

dipakai untuk paper korespondensi/brief/technote. Kategori opsi akan dibahas satu per satu. Untuk setiap kategori, opsi **default** ditampilkan dengan huruf tebal. Pengguna harus menentukan satu opsi dari setiap kategori yang default-nya bukan yang diinginkan. Berbagai kategori ini benar-benar saling bebas—perubahan pada satu kategori tidak memengaruhi default kategori lain.

### A. 9pt, 10pt, 11pt, 12pt

Ada empat nilai yang mungkin untuk ukuran teks normal. **10pt** dipakai oleh mayoritas paper. Pengecualian penting adalah paper technote yang memakai teks 9pt dan pengiriman awal ke beberapa konferensi yang memakai 11pt.

Perlu diingat bahwa publikasi IEEE Computer Society memakai ukuran titik "PostScript" (yaitu "big point", bp), sehingga 72 bp = 1 inci, bukan titik pencetak tradisional (72.27 pt = 1 inci). Selain itu, paper jurnal IEEE Computer Society "10pt" sebenarnya memakai ukuran font sedikit lebih kecil, 9.5 bp (mungkin untuk mengompensasi sifat font Palatino yang agak lebih lebar). IEEEtran akan menyesuaikan ukuran font yang dipilih sesuai kebutuhan tergantung mode.

### B. draft, draftcls, draftclsnofoot, final

IEEEtran menyediakan tiga mode draft serta mode normal `final`. Mode draft memberi jarak baris ganda (lebih besar) agar ada ruang untuk catatan sunting dan margin satu inci di keempat sisi paper. Opsi `draft` standar menempatkan semua paket yang dipakai ke dalam mode draft. Pada kebanyakan paket grafik, ini berarti gambar tidak dirender. Jika tidak diinginkan, pakai opsi `draftcls` agar mode draft tetap terbatas di dalam class IEEEtran sehingga gambar tetap disertakan seperti biasa. `draftclsnofoot` mirip `draftcls`, tetapi tidak menampilkan kata "DRAFT" beserta tanggal di kaki setiap halaman. Baik mode `draft` maupun `draftclsnofoot` mencakup `draftcls` (yang merupakan himpunan bagian dari keduanya). Saat memakai salah satu mode draft, kebanyakan pengguna juga ingin memilih opsi `onecolumn`.

### C. conference, journal, technote, peerreview, peerreviewca

IEEEtran menawarkan lima mode utama: conference, journal, korespondensi (brief/technote), dan paper tinjauan sejawat. Mode journal dan technote menghasilkan paper yang sangat mirip dengan yang tampil di banyak jurnal IEEE TRANSACTIONS. Saat memakai technote, kebanyakan pengguna juga memilih opsi 9pt. Mode `peerreview` mirip mode journal, tetapi menghasilkan halaman sampul satu kolom (berisi judul, nama penulis, dan abstrak) untuk memudahkan tinjauan sejawat anonim. Judul diulang (tanpa nama penulis dan abstrak) pada halaman pertama setelah sampul.² Paper yang memakai opsi tinjauan sejawat memerlukan perintah `\IEEEpeerreviewmaketitle` (selain dan setelah `\maketitle` tradisional) yang dijalankan pada titik tempat sampul berakhir—biasanya tepat setelah abstrak. Perintah ini diabaikan tanpa suara pada mode non-peerreview. Lihat berkas template `bare` untuk contoh penempatan perintah ini. Mode `peerreviewca` mirip `peerreview`, tetapi membolehkan informasi nama penulis dimasukkan dan diformat seperti pada mode conference (lihat Bagian IV-B2) agar afiliasi dan informasi kontak lebih terlihat oleh editor.

² Halaman kosong bisa disisipkan setelah halaman sampul saat memakai opsi `twoside` (cetak bolak-balik) agar awal paper tidak muncul di belakang halaman sampul.

**1) Detail Mode Conference:** Mode conference membuat sejumlah perubahan penting terhadap perilaku IEEEtran:

- Margin diperbesar karena tinggi teks dikurangi menjadi sekitar 9.25 inci. Khususnya, margin bawah menjadi lebih besar daripada margin atas karena IEEE menginginkan ruang ekstra di bawah. Tinggi teks tidak persis 9.25 inci, tetapi sedikit bervariasi mengikuti ukuran font normal untuk memastikan jumlah baris bulat dalam satu kolom.
- Heading dan nomor halaman tidak ditampilkan di header atau footer. Bersama margin horizontal yang simetris, ini berarti tidak ada perbedaan nyata antara opsi one-sided dan two-sided.
- Teks `\author` ditempatkan dalam lingkungan `tabular` agar format nama dan afiliasi penulis bisa banyak kolom. Beberapa perintah diaktifkan untuk memudahkan pemformatan ini (lihat Bagian IV-B2).
- Spasi setelah nama penulis dikurangi. Begitu pula spasi di sekitar nama bagian.
- Pemberitahuan khusus paper (jika dipakai) muncul antara nama penulis dan judul (bukan setelahnya seperti pada jurnal).
- Caption gambar dipusatkan.
- Perintah berikut sengaja dinonaktifkan: `\thanks`, `\IEEEPARstart`, `\IEEEbiography`, `\IEEEbiographynophoto`, `\IEEEpubid`, `\IEEEpubidadjcol`, `\IEEEmembership`, dan `\IEEEaftertitletext`. Jika diperlukan, bisa diaktifkan kembali dengan perintah `\IEEEoverridecommandlockouts`.
- Berbagai pemberitahuan pengingat (terkait hasil cetak akhir) dan peringatan diaktifkan.

Saat memakai mode conference, kebanyakan pengguna juga ingin menyamakan panjang kolom di halaman terakhir (lihat Bagian XIV).

### D. comsoc, compsoc, transmag

Opsi yang saling eksklusif ini memanggil mode khusus yang membuat IEEEtran menghasilkan format publikasi IEEE Communications Society, IEEE Computer Society, dan IEEE TRANSACTIONS ON MAGNETICS. Tidak ada yang aktif secara default.

**1) Mode Comsoc:** Mode comsoc hanya memengaruhi font matematika agar lebih cocok dengan teks utama Times Roman. Paket `newtxmath` gratis milik Michael Sharpe [8] (versi 1.451, 28 Juli 2015 atau lebih baru disarankan) ataupun font matematika komersial MathTime [9] (sebagai `mtpro2.sty`, `mt11p.sty`, atau `mathtime.sty`) dapat dipakai. Di bawah mode comsoc, jika salah satu paket itu belum dimuat pengguna di awal dokumen, IEEEtran akan mencoba memaksa penggunaannya berdasarkan yang tersedia di sistem. Cara dan urutan memuat `newtxmath` yang disarankan:

```tex
\usepackage[T1]{fontenc} % opsional
\usepackage{amsmath}
\usepackage[cmintegrals]{newtxmath}
\usepackage{bm} % opsional
```

Opsi `cmintegrals`, yang ditetapkan IEEEtran sebagai default saat memuat `newtxmath`, diperlukan untuk mendapatkan gaya simbol integral khusus yang dipakai IEEE Communications Society. Paket `bm` [10] opsional menyediakan matematika tebal selektif. Perlu diketahui bahwa paket `amssymb` dari AMS Math [11] tidak diperlukan dan sebaiknya tidak dimuat karena fungsinya sudah dibangun dan disediakan oleh `newtxmath` maupun MathTime. Jangan memuat paket `newtxtext.sty` karena akan mengubah font teks utama.

*a) Mode Comsoc Conference:* Paper konferensi comsoc saat ini dibuat sama seperti paper konferensi tradisional (`bare_conf.tex`), sehingga tidak perlu berkas contoh tambahan. Kecuali konferensi tujuan memberi petunjuk lain, jangan memakai opsi `comsoc` untuk paper konferensi.

**2) Mode Compsoc:** Fitur format penting mode compsoc antara lain:

- font teks default diubah dari Times Roman menjadi Palatino/Palladio (hanya pada mode compsoc non-konferensi);
- margin direvisi;
- penomoran bagian memakai angka Arab;
- perintah `\IEEEcompsocitemizethanks` dan `\IEEEcompsocthanksitem` diaktifkan untuk menghasilkan daftar afiliasi penulis berbutir pada `\thanks` (catatan kaki pertama);
- perintah `\IEEEtitleabstractindextext` diaktifkan untuk menghasilkan abstrak dan index terms satu kolom (lihat Bagian V);
- berbagai perubahan gaya lain (kebanyakan hanya berlaku pada mode compsoc non-konferensi), seperti font sans serif (Helvetica) untuk judul dan heading, garis di atas area catatan kaki pertama, label referensi rata kiri, dll.

*a) Mode Compsoc Conference:* IEEEtran mengikuti pedoman paper konferensi IEEE Computer Society. Mungkin agak mengejutkan, format ini membatalkan banyak fitur unik jurnal compsoc dan tidak terlalu beda dari mode conference tradisional. Namun, penomoran bagian dengan angka Arab tetap dipertahankan. Perlu disebut bahwa class \LaTeX\ IEEEconf milik Scott Pakin [12] juga menghasilkan format ini. Perhatikan banyak konferensi IEEE Computer Society memakai format conference tradisional, sehingga mode compsoc tidak boleh dipakai untuk konferensi tersebut.

**3) Mode Transmag:** Untuk mode `transmag`:

- teks di dalam `\author` dimasukkan dalam bentuk panjang seperti mode conference;
- perintah `\IEEEtitleabstractindextext` diaktifkan untuk abstrak dan index terms satu kolom (lihat Bagian V);
- `\IEEEauthorrefmark` menghasilkan simbol afiliasi penulis berupa angka Arab;
- heading subsection dan subsubsection serta/atau spasinya sedikit berbeda;
- judul memakai font lebih kecil dan tebal daripada biasanya.

Mode `transmag` (demikian pula mode journal standar) juga dapat diterima untuk pengiriman ke IEEE Magnetics Letters. Penulis yang ingin gambar dan tabel muncul di akhir paper bisa memakai paket `endfloat.sty` [13].

### E. letterpaper, a4paper, cspaper

IEEEtran sepenuhnya mendukung ukuran kertas AS letter (8.5 inci × 11 inci) maupun A4 (210 mm × 297 mm). Karena IEEE terutama memakai letter, penulis biasanya memilih opsi `letterpaper` sebelum mengirim karya ke IEEE—kecuali diberitahu lain (umumnya oleh konferensi di luar Amerika Serikat). Mengubah ukuran kertas pada mode journal dan conference standar tidak mengubah tata letak dokumen—hanya margin yang berubah. Khususnya, dokumen dengan opsi `a4paper` memiliki margin samping lebih kecil (A4 lebih sempit dari letter) dan margin bawah lebih panjang (A4 lebih panjang dari letter). Pada kedua kasus, margin atas sama dan teks dipusatkan secara horizontal.

Untuk mode compsoc conference dan mode draft, yang tetap konstan adalah margin, sehingga luas area teks berubah mengikuti ukuran kertas.

Opsi `cspaper` adalah ukuran kertas "trim" khusus (7.875 inci × 10.75 inci) yang dipakai pada publikasi aktual jurnal IEEE Computer Society. Di bawah mode compsoc journal, opsi ini tidak mengubah tata letak dokumen. Penulis hanya boleh memanggil opsi ini jika diminta oleh editor jurnal tertentu yang dituju.

Perhatikan bahwa penulis harus memastikan semua pasca-pemrosesan (PS, PDF, dll.) memakai spesifikasi kertas yang sama dengan dokumen `.tex`. Masalah ini adalah penyebab utama margin yang salah. Lihat Apendiks B untuk detail.

Untuk ukuran `cspaper` khusus, perlu diketahui bahwa meskipun IEEEtran otomatis mengonfigurasi ukuran kertas yang benar untuk mode PDF pdf\LaTeX\ (seperti yang dilakukannya untuk semua ukuran kertas), sistem `dvips` (aplikasi konversi DVI ke PS) tidak mengenali kertas khusus "ieeecs" kecuali ada entri seperti ini di berkas konfigurasi `config.ps` milik dvips:

```tex
% Special paper size for the IEEE Computer Society Journals
@ ieeecs 7.875in 10.75in
@+ ! %%DocumentPaperSizes: ieeecs
@+ %%BeginPaperSize: ieeecs
@+ /setpagedevice where
@+ { pop << /PageSize [567 774] >> setpagedevice }
@+ if
@+ %%EndPaperSize
```

Sebagian besar perangkat lunak konversi PS ke PDF modern akan menangani ukuran kustom seperti itu dengan benar selama tidak ada ukuran kertas berbeda yang diminta secara eksplisit untuk proses konversi.

### F. oneside, twoside

Opsi ini mengontrol apakah tata letak mengikuti cetak satu sisi atau dua sisi (bolak-balik). Karena margin samping biasanya dipusatkan, perbedaan paling mencolok ada pada format running heading.

### G. onecolumn, twocolumn

Opsi ini memilih format teks satu atau dua kolom. Karena IEEE selalu memakai teks dua kolom, opsi `onecolumn` hanya menarik untuk paper draft.

### H. romanappendices

IEEEtran secara default memberi nomor apendiks dengan huruf (mis. A, B, dll.). Panggil opsi ini untuk mendapatkan penomoran Romana.

### I. captionsoff

Memanggil opsi ini mencegah caption ditampilkan di dalam gambar dan tabel. Caranya tetap menjaga kerja `\label` di dalam `\caption`. Opsi ini ditujukan untuk jurnal seperti IEEE TRANSACTIONS ON POWER ELECTRONICS (TPE) yang mengharuskan gambar dan tabel ditempatkan tanpa caption pada halaman tersendiri di akhir dokumen. Penempatan seperti itu bisa dilakukan dengan paket `endfloat.sty` [13]:

```tex
\usepackage[nomarkers]{endfloat}
```

Perhatikan bahwa TPE memiliki persyaratan format lain yang tidak biasa, antara lain opsi `draftclassnofoot` dan `onecolumn`, serta penyisipan pemenggalan halaman (`\newpage`) tepat sebelum bagian pertama dan daftar pustaka. Perintah semacam itu bisa diaktifkan bersyarat memakai kondisional `\ifCLASSOPTIONcaptionsoff` (Bagian III-A).

### J. nofonttune

IEEEtran biasanya mengubah jarak antarkata default agar menyerupai yang dipakai publikasi IEEE. Hasilnya adalah teks yang lebih sedikit memerlukan pemenggalan kata dan umumnya tampak lebih menyenangkan, terutama untuk teks dua kolom. Opsi `nofonttune` menonaktifkan penyesuaian parameter font ini. Opsi ini hanya menarik bagi mereka yang memakai font yang memang dirancang atau dimodifikasi untuk teks dua kolom.

<<<PAGEBREAK>>>

## III. Kontrol CLASSINPUT, CLASSOPTION, dan CLASSINFO

IEEEtran menyediakan tiga kategori perintah khusus yang memungkinkan informasi mengalir antara berkas class dan dokumen pengguna:

- **CLASSINPUT** adalah masukan yang menyediakan cara menyesuaikan operasi IEEEtran dengan menimpa beberapa pengaturan default (pada saat IEEEtran dimuat);
- **CLASSOPTION** adalah keluaran yang memungkinkan kompilasi bersyarat berdasarkan opsi class IEEEtran yang dipilih;
- **CLASSINFO** adalah keluaran yang memberi pengguna cara mengakses informasi tambahan tentang lingkungan runtime IEEEtran.

### A. CLASSINPUT

CLASSINPUT yang tersedia meliputi `\CLASSINPUTbaselinestretch` yang menetapkan jarak baris dokumen; `\CLASSINPUTinnersidemargin` yang menetapkan margin pada sisi dalam (penjilidan); `\CLASSINPUToutersidemargin` untuk sisi luar; `\CLASSINPUTtoptextmargin` untuk margin atas; dan `\CLASSINPUTbottomtextmargin` untuk margin bawah. Tentu saja, parameter semacam itu bisa ditetapkan lewat antarmuka \LaTeX\ tradisional (`\oddsidemargin`, `\topmargin`, dll.). Keuntungan pendekatan CLASSINPUT adalah IEEEtran bisa menyesuaikan parameter internal lain dan melakukan perhitungan tambahan sesuai kebutuhan. Misalnya, menetapkan margin samping dalam \LaTeX\ memerlukan pengaturan cermat `\oddsidemargin`, `\evensidemargin`, dan `\textwidth` dengan mempertimbangkan ukuran kertas dan apakah cetak bolak-balik dipakai.

Untuk memanggil CLASSINPUT, cukup definisikan CLASSINPUT yang bersangkutan sesuai keinginan sebelum IEEEtran dimuat. Misalnya,

```tex
\newcommand{\CLASSINPUTinnersidemargin}{17mm}
\documentclass{IEEEtran}
```

akan menghasilkan dokumen dengan margin samping 17 mm—jika hanya salah satu pasangan inner/outer (atau top/bottom) yang ditentukan, IEEEtran mengasumsikan pengguna menginginkan margin samping (atau atas/bawah) simetris dan menetapkan kedua nilai pasangan yang bersangkutan ke nilai tunggal yang diberikan pengguna.

IEEEtran memakai nilai tetap 12 pt dan 0.25 inci masing-masing untuk `\headheight` dan `\headsep`. Posisi header bisa diubah setelah IEEEtran dimuat tanpa mengubah margin selama jumlah `\topmargin`, `\headheight`, dan `\headsep` tetap terjaga. Misalnya, header bisa digeser ke atas 0.2 inci dengan:

```tex
\addtolength{\headsep}{0.2in}
\addtolength{\topmargin}{-0.2in}
```

Demikian pula `\footskip`, yang nilainya default 0.4 inci, bisa diubah dengan mudah untuk menggeser posisi footer di dalam margin bawah.

Saat memakai `\CLASSINPUTbaselinestretch`, IEEEtran otomatis "mendigitalkan" `\textheight` agar sejumlah baris bulat muat pada satu halaman (seperti pada mode draft). Digitalisasi tidak dilakukan ketika margin atas atau bawah ditetapkan lewat CLASSINPUT. Pengguna diingatkan bahwa kontrol CLASSINPUT bisa menghasilkan dokumen yang tidak sesuai standar IEEE. Penggunaan yang dimaksud meliputi: (1) konferensi atau perkumpulan dengan persyaratan format tidak lazim; (2) menghasilkan salinan dengan margin nonstandar, misalnya untuk penjilidan pribadi; dan (3) pekerjaan di luar IEEE.

### B. CLASSOPTION

CLASSOPTION terutama berupa kondisional \TeX\ `\if` yang otomatis ditetapkan berdasarkan opsi IEEEtran yang dipakai. Dengan demikian, konstruksi seperti

```tex
\ifCLASSOPTIONconference
\typeout{in conference mode}
\else
\typeout{not in conference mode}
\fi
```

bisa dipakai untuk menjalankan kode bersyarat. Perhatikan, seperti disebut Bagian II-B, opsi `draft` dan `draftclsnofoot` mencakup `draftcls`. Jadi, kebanyakan pengguna ingin menguji `\ifCLASSOPTIONdraftcls` untuk mendeteksi mode draft.

Untuk opsi ukuran titik dokumen, `\CLASSOPTIONpt` didefinisikan sebagai makro yang mengembang ke bagian angka dari nilai titik yang dipilih (mis. 9, 10, 11, atau 12). Untuk opsi ukuran kertas, `\CLASSOPTIONpaper` adalah makro yang berisi spesifikasi kertas (mis. `letter`, `a4`). Memakai keduanya sebagai kondisional memerlukan perbandingan makro string:

```tex
\newcommand{\myninestring}{9}
\ifx\CLASSOPTIONpt\myninestring
\typeout{document is 9pt}
\fi
```

Pengguna sebaiknya memperlakukan CLASSOPTION sebagai "read-only" dan tidak mengubah nilainya secara manual karena IEEEtran memakainya secara internal sebagai penanda untuk menentukan opsi mana yang dipilih—mengubah penanda ini kemungkinan besar menghasilkan format yang salah.

### C. CLASSINFO

CLASSINFO yang tersedia meliputi kondisional `\ifCLASSINFOpdf` yang bekerja mirip paket `ifpdf.sty` milik Heiko Oberdiek [14] untuk menandakan keluaran PDF (dari pdf\LaTeX\) sedang dipakai:

```tex
\ifCLASSINFOpdf
\typeout{PDF mode}
\fi
```

`IEEEtran.cls` juga menyediakan panjang `\CLASSINFOnormalsizebaselineskip`, yaitu `\baselineskip` dari font normalsize, dan `\CLASSINFOnormalsizeunitybaselineskip`, yaitu `\baselineskip` font normalsize di bawah `\baselinestretch` satuan.

Terakhir, ada makro string (bukan kondisional maupun panjang) `\CLASSINFOpaperwidth` dan `\CLASSINFOpaperheight` yang berisi dimensi kertas dalam spesifikasi asli beserta satunya (mis. 8.5in, 22mm, dll.). Sama seperti CLASSOPTION, pengguna tidak boleh mengubah CLASSINFO.

<<<PAGEBREAK>>>

## IV. Halaman Judul

Bagian dokumen yang khusus untuk area judul dibuat dengan perintah \LaTeX\ standar `\maketitle`. Sebelum perintah itu dipanggil, penulis harus mendeklarasikan semua objek teks yang akan muncul di area judul.

### A. Judul Paper

Judul paper dideklarasikan seperti:

```tex
\title{A Heuristic Coconut-based Algorithm}
```

dengan cara \LaTeX\ standar. Judul umumnya memakai huruf kapital kecuali kata seperti *a, an, and, as, at, but, by, for, in, nor, of, on, or, the, to,* dan *up*, yang biasanya tidak dikapitalisasi kecuali merupakan kata pertama atau terakhir judul. Pemenggalan baris (`\\`) boleh dipakai untuk menyamakan panjang tiap baris judul. **Jangan pakai matematika atau simbol khusus dalam judul.**

### B. Nama Penulis

Nama dan informasi terkait dideklarasikan dengan perintah `\author`. Perilaku `\author` sedikit berbeda tergantung mode dokumen.

**1) Nama pada Mode Journal/Technote:** Perintah `\author` tipikal untuk paper jurnal atau technote kira-kira seperti ini:

```tex
\author{Michael~Shell,~\IEEEmembership{Member,~IEEE,}
 John~Doe,~\IEEEmembership{Fellow,~OSA,} and~Jane~Doe,~\IEEEmembership{Life~Fellow,~IEEE}%
\thanks{Manuscript received January 20, 2002; revised August 26, 2015. This work was supported by the IEEE.}%
\thanks{M. Shell was with the Georgia Institute of Technology.}}
```

Perintah `\IEEEmembership` dipakai untuk menghasilkan font miring yang menandakan status keanggotaan IEEE penulis. Perintah `\thanks` menghasilkan "catatan kaki pertama". Karena `\thanks` dari \LaTeX\ tidak dirancang untuk memuat banyak paragraf³, penulis harus memakai `\thanks` terpisah untuk setiap paragraf. Jika perlu, pemenggalan baris biasa (`\\`) boleh dipakai di dalam `\thanks`. Untuk mendapatkan pemenggalan dan spasi yang tepat, penting untuk menggunakan dan mengontrol spasi di dalam `\author` dengan benar. Gunakan spasi tak-putus (`~`) agar pasangan nama/keanggotaan tetap bersama. Kesalahan kecil yang mudah terjadi adalah lupa mencegah spasi tak diinginkan di antara perintah yang memakai argumen bertanda kurung (`{}`). Perhatikan dua tanda `%` yang berfungsi mencegah pemenggalan baris kode pada baris yang diakhiri `}` menjadi spasi tak diinginkan. Spasi seperti itu tidak akan diabaikan sebagai spasi akhir baris karena, secara teknis, `\thanks` terakhir adalah perintah terakhir pada baris tersebut. Spasi "hantu" seperti ini akan melekat pada akhir nama penulis terakhir, sehingga baris nama yang seharusnya terpusat bergeser sangat sedikit ke kiri.

³ Meskipun `IEEEtran.cls` mendukungnya, class standar tidak mendukung.

**2) Nama pada Mode Conference:** Area nama penulis lebih kompleks pada mode conference karena juga memuat afiliasi penulis. Untuk itu, pada mode conference, isi `\author{}` ditempatkan ke dalam lingkungan `tabular` yang dimodifikasi. Perintah `\IEEEauthorblockN{}` dan `\IEEEauthorblockA{}` juga disediakan agar nama dan afiliasi penulis mudah diformat dengan benar. Untuk paper dengan tiga afiliasi atau kurang, format banyak kolom lebih disukai:

```tex
\author{\IEEEauthorblockN{Michael Shell}
\IEEEauthorblockA{School of Electrical and\\
Computer Engineering\\
Georgia Institute of Technology\\
Atlanta, Georgia 30332--0250\\
Email: mshell@ece.gatech.edu}
\and
\IEEEauthorblockN{Homer Simpson}
\IEEEauthorblockA{Twentieth Century Fox\\
Springfield, USA\\
Email: homer@thesimpsons.com}
\and
\IEEEauthorblockN{James Kirk\\
and Montgomery Scott}
\IEEEauthorblockA{Starfleet Academy\\
San Francisco, California 96678-2391\\
Telephone: (800) 555--1212\\
Fax: (888) 555--1212}}
```

Gunakan `\and` untuk memisahkan kolom afiliasi. Kolom akan otomatis terpusat satu terhadap yang lain dan terhadap margin samping.

Jika ada lebih dari tiga penulis dan/atau teks terlalu lebar untuk muat melintasi halaman, pakai format panjang alternatif:

```tex
\author{\IEEEauthorblockN{Michael Shell\IEEEauthorrefmark{1}, Homer Simpson\IEEEauthorrefmark{2}, James Kirk\IEEEauthorrefmark{3}, Montgomery Scott\IEEEauthorrefmark{3} and Eldon Tyrell\IEEEauthorrefmark{4}}
\IEEEauthorblockA{\IEEEauthorrefmark{1}School of Electrical and Computer Engineering\\
Georgia Institute of Technology, Atlanta, Georgia 30332--0250\\
Email: mshell@ece.gatech.edu}
\IEEEauthorblockA{\IEEEauthorrefmark{2}Twentieth Century Fox, Springfield, USA\\
Email: homer@thesimpsons.com}
\IEEEauthorblockA{\IEEEauthorrefmark{3}Starfleet Academy, San Francisco, California 96678-2391\\
Telephone: (800) 555--1212, Fax: (888) 555--1212}
\IEEEauthorblockA{\IEEEauthorrefmark{4}Tyrell Inc., 123 Replicant Street, Los Angeles, California 90210--4321}}
```

Perintah `\IEEEauthorrefmark{}` menghasilkan simbol catatan kaki yang sesuai dengan angka pada argumennya. Gunakan ini untuk menghubungkan nama penulis dengan afiliasinya masing-masing. Tidak perlu mencegah spasi di antara `\IEEEauthorblock` karena setiap blok memulai kelompok baris baru dan \LaTeX\ mengabaikan spasi di akhir dan awal baris.

**3) Nama pada Mode Jurnal Compsoc:** Salah satu fitur unik jurnal IEEE Computer Society adalah afiliasi penulis diformat sebagai daftar berbutir di dalam `\thanks` (catatan kaki) pertama. Pada mode compsoc, IEEEtran menyediakan bentuk khusus `\thanks`, yaitu `\IEEEcompsocitemizethanks`, untuk mendapatkan efek itu:

```tex
\author{Michael~Shell,~\IEEEmembership{Member,~IEEE,}
 John~Doe,~\IEEEmembership{Fellow,~OSA,} and~Jane~Doe,~\IEEEmembership{Life~Fellow,~IEEE}%
\IEEEcompsocitemizethanks{\IEEEcompsocthanksitem M. Shell is with the Georgia Institute of Technology.
\IEEEcompsocthanksitem J. Doe and J. Doe are with Anonymous University.}%
\thanks{Manuscript received January 20, 2002; revised August 26, 2015.}}
```

Di dalam `\IEEEcompsocitemizethanks`, `\IEEEcompsocthanksitem` bekerja seperti `\item` untuk menghasilkan kelompok afiliasi berbutir. Untuk memudahkan kompilasi ganda, pada mode non-compsoc IEEEtran memperlakukan `\IEEEcompsocitemizethanks` sebagai `\thanks` dan menetapkan `\IEEEcompsocthanksitem` untuk menghasilkan pemenggalan baris dengan indentasi. Namun, ini tidak sepenuhnya memuaskan karena jurnal IEEE Computer Society menempatkan afiliasi penulis **sebelum** baris "manuscript received", sedangkan jurnal IEEE tradisional menggunakan urutan sebaliknya. Jika kompilasi ganda yang benar diperlukan, kondisional CLASSOPTION bisa dipakai untuk menukar urutan tersebut.

**4) Nama pada Mode Compsoc Conference:** Nama pada mode compsoc conference dibuat sama seperti mode conference tradisional.

**5) Nama pada Mode Jurnal Transmag:** Paper IEEE TRANSACTIONS ON MAGNETICS biasanya memakai format panjang conference untuk nama penulis, tetapi berusaha menjaga setiap pasangan nama dan alamat tetap pada satu baris tanpa alamat email atau nomor telepon. Selain itu, `\thanks` tersedia pada mode jurnal transmag meskipun nama dimasukkan mirip format panjang conference. Lihat berkas `bare_jrnl_transmag.tex` untuk contoh entri penulis pada mode transmag.

### C. Running Heading

Running heading dideklarasikan dengan perintah `\markboth{}{}`. Argumen pertama berisi informasi nama jurnal dan argumen kedua berisi nama penulis serta judul paper. Misalnya:

```tex
\markboth{Journal of Quantum Telecommunications,~Vol.~1, No.~1,~January~2025}{Shell \MakeLowercase{\textit{et al.}}: A Novel Tin Can Link}
```

Perhatikan karena teks pada running heading otomatis dikapitalisasi, perintah `\MakeLowercase{}` harus dipakai untuk mendapatkan teks huruf kecil. Argumen kedua dipakai sebagai heading halaman hanya pada halaman ganjil setelah halaman judul untuk paper jurnal two-sided (cetak bolak-balik). Halaman ini adalah contohnya. Paper technote tidak memakai argumen kedua. Paper conference tidak memiliki running heading, sehingga `\markboth{}{}` tidak berpengaruh pada mode conference. Penulis tidak boleh memasukkan informasi nama pada heading (jika dipakai) dari paper tinjauan sejawat anonim.

### D. Tanda ID Publikasi

Tanda ID publikasi bisa ditempatkan pada halaman judul paper jurnal dan technote lewat perintah `\IEEEpubid{}`:

```tex
\IEEEpubid{0000--0000/00\$00.00~\copyright~2015 IEEE}
```

Meskipun penulis belum memiliki ID publikasi yang valid saat pengiriman paper, `\IEEEpubid{}` berguna karena memberi cara melihat seberapa besar area teks halaman judul yang tidak tersedia pada publikasi akhir. Ini penting khususnya pada paper technote karena pada beberapa jurnal ruang ID publikasi bisa memakan lebih dari satu baris teks. Jika `\IEEEpubid{}` dipakai, perintah kedua, `\IEEEpubidadjcol`, harus dikeluarkan di suatu tempat pada kolom kedua halaman judul. Ini diperlukan karena \LaTeX\ mengatur ulang tinggi teks di awal setiap kolom. `\IEEEpubidadjcol` "menarik naik" teks pada kolom kedua agar tidak menabrak ID publikasi.

Tanda ID publikasi tidak boleh ditempatkan penulis pada paper conference camera-ready, sehingga `\IEEEpubid{}` dinonaktifkan pada mode conference. Sebaliknya, margin bawah otomatis diperbesar oleh IEEEtran pada mode conference untuk memberi ruang bagi IEEE menaruh tanda itu saat publikasi. Pada mode draft, tanda ID penerbit tidak dicetak di bawah halaman judul, tetapi ruangnya tetap disiapkan.

Tanda ID publikasi mungkin kurang penting pada paper compsoc karena jurnal IEEE Computer Society menempatkan tanda ID penerbit di dalam margin bawah agar tidak mengurangi ruang teks.

### E. Pemberitahuan Khusus Paper

Pemberitahuan khusus paper, seperti untuk paper undangan, bisa dideklarasikan dengan:

```tex
\IEEEspecialpapernotice{(Invited Paper)}
```

Pemberitahuan khusus paper pada paper jurnal dan technote muncul antara nama penulis dan teks utama. Halaman judul dokumen ini memberi contoh. Untuk paper conference, pemberitahuan khusus ditempatkan antara judul dan nama penulis.

Lebih jarang, kadang diperlukan akses ke ruang melintang kedua kolom tepat di atas teks utama. Misalnya, paper bisa memiliki dedikasi [15]. IEEEtran menyediakan perintah `\IEEEaftertitletext{}` yang bisa dipakai untuk menyisipkan teks atau mengubah spasi antara area judul dan teks utama:

```tex
\IEEEaftertitletext{\vspace{-1\baselineskip}}
```

Penulis harus sadar bahwa IEEEtran menghitung dengan cermat spasi antara area judul dan teks utama agar tinggi teks utama halaman pertama selalu sama dengan jumlah baris bulat berukuran normal (kecuali margin atas atau bawah ditimpa lewat CLASSINPUT). Kegagalan melakukan ini bisa menghasilkan galeri *underfull vbox* dan paragraf yang "tertarik terpisah" pada kolom kedua halaman pertama jika tidak ada panjang karet (seperti di sekitar heading bagian) di kolom itu. Isi `\IEEEaftertitletext{}` sengaja diizinkan melewati mekanisme "spasi judul yang ditentukan secara dinamis" ini, sehingga penulis mungkin harus menyesuaikan sendiri tinggi isi `\IEEEaftertitletext{}` (beberapa poin) untuk menghindari peringatan *underfull vbox*.

<<<PAGEBREAK>>>

## V. Abstrak dan Index Terms

Abstrak umumnya adalah bagian pertama paper setelah `\maketitle`. Teks abstrak ditempatkan di dalam lingkungan `abstract`:

```tex
\begin{abstract}
We propose ...
\end{abstract}
```

Matematika, simbol khusus, dan/atau sitasi umumnya tidak boleh dipakai dalam abstrak.⁴

Paper jurnal dan technote juga memiliki daftar kata kunci (index terms) yang bisa dideklarasikan dengan:

```tex
\begin{IEEEkeywords}
Broad band networks, quality of service, WDM.
\end{IEEEkeywords}
```

Untuk mendapat daftar kata kunci resmi IEEE, kirim saja email kosong ke `keywords@ieee.org`. Daftar kata kunci yang disetujui IEEE Computer Society bisa diperoleh di `http://www.computer.org/mc/keywords/keywords.htm`. Jangan pakai matematika atau simbol khusus pada kata kunci.

Format IEEE Computer Society dan IEEE TRANSACTIONS ON MAGNETICS menghadapi kesulitan karena paper jurnal compsoc dan transmag (tetapi bukan compsoc conference) menempatkan abstrak dan index terms dalam format satu kolom tepat di bawah nama penulis, sedangkan format IEEE lain menempatkannya di kolom pertama teks utama sebelum bagian pertama. Untuk mengatasi ini, IEEEtran menawarkan perintah `\IEEEtitleabstractindextext` yang dideklarasikan sebelum `\maketitle`, dengan satu argumen berisi teks/bagian yang akan tampil dalam format satu kolom setelah nama penulis:

```tex
\IEEEtitleabstractindextext{%
\begin{abstract}
We propose ...
\end{abstract}
\begin{IEEEkeywords}
Broad band networks, quality of service, WDM.
\end{IEEEkeywords}}
```

⁴ Meski begitu, jika diizinkan atau diwajibkan, perhatikan bahwa untuk menjaga perbedaan antara konstruksi seperti bentuk vektor dan skalar, IEEEtran secara default memakai matematika tidak tebal di dalam abstrak. Namun, matematika tebal lebih cocok dengan font teks tebal yang dipakai pada teks abstrak. Jika font matematika tebal diinginkan, keluarkan perintah `\boldmath` di awal abstrak.

Untuk memudahkan kompilasi ganda, IEEEtran menyediakan perintah lain, `\IEEEdisplaynontitleabstractindextext`, yang akan "menjadi" apa pun yang dideklarasikan dalam `\IEEEtitleabstractindextext` saat berada pada mode non-compsoc, non-transmag, atau conference (karena compsoc conference memakai penempatan abstrak dan index terms yang sama seperti conference tradisional). Dengan kata lain, bagian abstrak dan index terms bisa otomatis "dipindahkan" ke tempat yang sesuai tergantung mode dokumen. `\IEEEdisplaynontitleabstractindextext` biasanya ditempatkan tepat setelah `\maketitle` (dan sebelum `\IEEEpeerreviewmaketitle` jika dipakai).

## VI. Bagian

Bagian dan heading-nya dideklarasikan dengan cara \LaTeX\ biasa lewat `\section`, `\subsection`, `\subsubsection`, dan `\paragraph`. Pada mode non-compsoc, penomoran bagian itu berturut-turut memakai huruf Romana kapital, huruf kapital, angka Arab, dan huruf kecil. Pada mode compsoc, angka Arab dipakai secara eksklusif untuk penomoran (sub)bagian.

Bagian `\paragraph` tidak diizinkan untuk technote maupun compsoc conference karena keduanya umumnya tidak memperbolehkan kedalaman bersarang bagian sampai situ. Jika diperlukan, `\paragraph` bisa dikembalikan dengan mengeluarkan perintah `\setcounter{secnumdepth}{4}` di preamble dokumen.

Perlu diketahui bahwa jurnal IEEE Computer Society (tetapi **bukan** konferensi!) memiliki keanehan karena menaikkan heading bagian pertama (pendahuluan) di atas awal teks. IEEEtran menyediakan perintah untuk efek itu:

```tex
\IEEEraisesectionheading{\section{Introduction}\label{sec:introduction}}
```

Perintah ini tidak dimaksudkan untuk penggunaan selain bagian pendahuluan pada mode jurnal compsoc. Perhatikan perlunya menjaga `\label` yang merujuk ke bagian itu tetap tepat setelah `\section` seperti di atas, karena `\IEEEraisesectionheading` menempatkan `\section` di dalam kotak yang dinaikkan.

### A. Huruf Drop Cap Awal

Huruf pertama paper jurnal adalah huruf kapital besar yang turun satu baris di bawah garis dasar. Huruf seperti itu disebut *drop cap*. Huruf lain pada kata pertama dirender dengan huruf kapital. Efek ini bisa dihasilkan dengan tepat memakai perintah IEEEtran `\IEEEPARstart{}{}`. Argumen pertama adalah huruf pertama dari kata pertama, argumen kedua memuat huruf sisanya. Drop cap dokumen ini dihasilkan dengan:

```tex
\IEEEPARstart{W}{ith}
```

Perhatikan beberapa jurnal juga merender kata kedua dengan huruf kapital—terutama jika kata pertama sangat pendek. Untuk contoh penggunaan lain, lihat berkas contoh `bare_jrnl.tex`.

<<<PAGEBREAK>>>

## VII. Sitasi

Sitasi dibuat dengan perintah `\cite` seperti biasa. IEEEtran akan menghasilkan nomor sitasi yang masing-masing diapit tanda kurung siku gaya IEEE ("[1], [5]", bukan bentuk lebih umum "[1, 5]"). IEEEtran dasar tidak mengurutkan atau mengompresi menjadi "rentang" ketika ada tiga nomor sitasi berurutan atau lebih. Namun, IEEEtran telah mendefinisikan beberapa makro kontrol format untuk memudahkan pemakaian paket `cite.sty` milik Donald Arseneau [16]. Jadi, yang perlu dilakukan penulis hanyalah memanggil `cite.sty`:

```tex
\usepackage{cite}
```

dan nomor sitasi yang berurutan akan otomatis diurutkan dan dikompresi (dibuat rentang) sesuai gaya IEEE. (Tentu saja, beberapa sitasi berurutan sebaiknya selalu dideklarasikan di dalam satu `\cite`, dipisah koma, agar ini bekerja.) Panggil opsi `noadjust` dari `cite.sty` untuk mencegah spasi depan yang tidak diinginkan jika suatu sitasi perlu diapit tanda kurung.

Satu komplikasi pada mode compsoc adalah IEEE Computer Society tidak mengompresi, tetapi mengurutkan, nomor sitasi yang berurutan. Versi 4.0 dan setelahnya dari `cite.sty` menyediakan opsi `nocompress` yang menonaktifkan kompresi tetapi tetap mengurutkan. Dengan demikian,

```tex
\ifCLASSOPTIONcompsoc
% requires cite.sty v4.0 or later (November 2003)
\usepackage[nocompress]{cite}
\else
\usepackage{cite}
\fi
```

bisa dipakai secara universal.

Perhatikan bahwa, jika diperlukan (mis. di samping karakter bukan tanda baca dan bukan spasi), perintah `\cite` dari `cite.sty` akan otomatis menambah spasi depan. Yaitu, `(\cite{mshell01})` akan menjadi seperti "( [1])". Jika perilaku itu tidak diinginkan, pakai opsi `noadjust` dari paket cite (`cite.sty` V3.8 dan setelahnya) yang mematikan spasi tambahan itu:

```tex
\usepackage[noadjust]{cite}
```

`\cite` juga membolehkan catatan opsional (mis. `\cite[Th. 7.1]{mshell01}`). Jika `\cite` dengan catatan memuat lebih dari satu referensi, catatan itu akan diterapkan pada referensi terakhir dalam daftar. Umumnya diinginkan bahwa jika catatan diberikan, hanya satu referensi yang dicantumkan dalam `\cite` itu.

## VIII. Persamaan

Persamaan dibuat memakai lingkungan `equation` tradisional:

```tex
\begin{equation}
\label{eqn_example}
x = \sum\limits_{i=0}^{z} 2^{i}Q
\end{equation}
```

yang menghasilkan

```text
x = Σ dari i=0 sampai z dari 2^i Q.  (1)
```

Gunakan lingkungan `displaymath` jika nomor persamaan tidak diinginkan. Saat merujuk persamaan, artikel publikasi IEEE biasanya tidak memakai kata "equation", melainkan hanya mengapit nomor persamaan dengan tanda kurung, misalnya:

```text
... as can be seen in (\ref{eqn_example}).
```

Format dua kolom IEEE memberi batasan serius terhadap lebar persamaan. Oleh karena itu, cukup besar bagian dari upaya memformat persamaan biasanya harus dicurahkan untuk memecahnya dengan benar. Penulis bertanggung jawab memastikan semua persamaan muat dalam lebar kolom yang diberikan. Dalam kasus langka, beberapa persamaan boleh membentang dua kolom (lihat Bagian X-D1), tetapi mayoritas persamaan terlalu panjang harus dipecah menjadi beberapa baris.

## IX. Persamaan Banyak Baris

Cara mungkin paling nyaman dan populer untuk menghasilkan persamaan banyak baris adalah lingkungan `eqnarray` dari \LaTeX\ 2ε. Namun, `eqnarray` memiliki beberapa kelemahan serius:

1. pemakaian `2×\arraycolsep` sebagai spasi pemisah kolom tidak memberi spasi matematika alami pada konfigurasi default;
2. definisi kolom tidak bisa diubah;
3. hanya terbatas pada tiga kolom perataan;
4. perataan kolom tidak bisa ditimpa pada sel individual.

Ada sejumlah paket jauh lebih unggul untuk memformat matematika banyak baris. Mungkin yang paling populer adalah paket `amsmath` [11]. Amsmath adalah karya komprehensif yang memuat banyak alat berguna selain lingkungan perataan banyak baris yang ditingkatkan. Oleh karena itu, semua penulis sebaiknya sungguh-sungguh mempertimbangkan pemakaiannya—terlepas dari apa pun yang dipakai untuk menghasilkan persamaan sejajar. Satu hal yang perlu diketahui: saat dimuat, `amsmath` mengonfigurasi \LaTeX\ untuk melarang pemenggalan halaman di dalam persamaan banyak baris (bahkan di dalam lingkungan non-amsmath). Filosofinya adalah penulis sebaiknya menyisipkan pemenggalan secara manual di titik yang diinginkan agar pemenggalan hanya terjadi di tempat yang bisa diterima. Untuk mengembalikan kemampuan IEEEtran memotong halaman di dalam persamaan banyak baris, muat `amsmath` seperti:

```tex
\usepackage{amsmath}
\interdisplaylinepenalty=2500
```

Satu rangkaian alat perataan lain yang sangat kuat, salah satunya adalah lingkungan `eqnarray` yang ditulis ulang sepenuhnya, disediakan oleh `mathenv.sty` yang merupakan bagian dari MDW Tools milik Mark Wooding [17].

Akhirnya, IEEEtran menyediakan keluarga perintah khusus `IEEEeqnarray` yang terintegrasi penuh (lihat Apendiks F) yang dirancang agar hampir universal untuk berbagai situasi perataan.

Meski demikian, berguna untuk menampilkan contoh sederhana memakai `eqnarray` standar guna menjelaskan beberapa hal yang halus tentang spasi matematika di bawah \LaTeX. Seperti tampil pada Tabel I, \TeX\ biasanya memakai empat jenis spasi berbeda saat menyusun matematika. Untuk menghasilkan perataan matematika yang presisi (dan benar), sangat penting memahami cara mengontrol spasi tersebut. Perhatikan persamaan banyak baris:

```text
Z = x1 + x2 + x3 + x4 + x5 + x6
  +a + b   (1)
  +a + b   (2)
  + a + b  (3)
  + a + b  (4)
```

yang dihasilkan oleh:

```tex
\setlength{\arraycolsep}{0.0em}
\begin{eqnarray}
Z&{}={}&x_1 + x_2 + x_3 + x_4 + x_5 + x_6\nonumber\\
&&+a + b\\
&&+{}a + b\\
&&{}+a + b\\
&&{+}\:a + b
\end{eqnarray}
\setlength{\arraycolsep}{5pt}
```

Baris satu sampai empat menunjukkan beberapa cara mungkin menuliskan baris `+ a + b`.⁵ Hanya cara keempat yang benar untuk kebanyakan keperluan IEEE. Dalam mode matematika \TeX, spasi di sekitar operator bisa ditekan dengan mengapitnya dalam tanda kurung kurawal (mis. `{=}`) atau dipaksa dengan mengelilinginya dengan "empty ord" (mis. `{}={}`). Penting untuk dipahami bahwa empty ord sendiri tidak memiliki lebar. Namun, keberadaannya menyebabkan \TeX\ menempatkan spasi di sekitar operator seolah-olah operator itu "berdampingan dengan sesuatu". Dengan pengertian itu, langkah pertama pada contoh adalah menetapkan `\arraycolsep` ke nol untuk mencegah `eqnarray` memasukkan spasi antarkolom buatan yang tidak diinginkan. Menempatkan empty ord di sekitar tanda sama dengan lalu memaksa spasi alami yang benar. Alternatifnya, `\arraycolsep` bisa ditetapkan ke 0.14 em dan empty ord di sekitar tanda sama dengan dihilangkan.⁶ Penting untuk diingat mengembalikan `\arraycolsep` ke nilai default 5 pt setelah `eqnarray` selesai karena lingkungan lain (seperti `array`) bergantung padanya. (Alternatifnya, struktur bisa diapit dalam sekelompok tanda kurung agar perubahan bersifat lokal—keuntungan tambahannya adalah pengguna tidak perlu mengingat nilai default yang benar.)

⁵ Dalam contoh ini, sistem penomoran persamaan "disalahgunakan" untuk menandai baris.

⁶ Ini mengasumsikan 1 em pada font teks memiliki lebar sama dengan 1 em pada font matematika. Untuk font standar, memang demikian.

Baris pertama salah karena `a` ditandai sebagai besaran positif, bukan sesuatu yang harus ditambahkan ke baris sebelumnya. (Dengan kata lain, `+` diperlakukan sebagai operator uner, bukan biner.) Pada baris dua, menambahkan empty ord di sisi kanan tanda plus tidak melakukan apa-apa, kecuali menunjukkan bahwa empty ord memiliki lebar nol. Menambahkan empty ord di sisi kiri tanda plus (baris tiga) memang mengaktifkan spasi biner, tetapi menyebabkan pergeseran kanan yang tidak diinginkan pada baris itu.⁷ Akhirnya, menambahkan spasi sedang secara manual hanya pada sisi kanan tanda plus pada baris empatlah yang berhasil. Penekanan spasi otomatis di sekitar tanda plus (`{+}`) tidak diperlukan dalam kasus ini, tetapi mungkin diperlukan pada lingkungan perataan lain yang secara default "mengembangkan" operator tersebut.

⁷ IEEE biasanya menginginkan semua baris rata kiri, tetapi ada kasus ketika indentasi semacam itu memang diinginkan.

Cara lain mengatasi masalah spasi adalah memakai hanya dua kolom perataan (seperti yang dilakukan `\align` dari `amsmath.sty`). Misalnya, pada contoh sebelumnya, "Z =" akan berada di kolom pertama.

### A. Struktur Cases

Secara kebetulan, lingkungan `numcases` (atau `subnumcases`) dari paket `cases.sty` milik Donald Arseneau [18] sebaiknya dipakai ketika struktur "cases" diperlukan di mana setiap cabang bisa dirujuk dengan nomor persamaan (atau subpersamaan) berbeda:

```text
|x| = { x, untuk x ≥ 0   (5a)
      -x, untuk x < 0    (5b)
```

karena struktur yang dibangun dari lingkungan `array` atau `cases` dari amsmath akan memiliki satu nomor persamaan yang mencakup kedua cabang.

Perlu diketahui bahwa jika `amsmath` (yang akan dimuat otomatis pada mode comsoc jika pengguna tidak melakukannya) dipakai bersama `cases.sty`, paket yang terakhir harus dimuat setelah yang pertama, jika tidak galat "Command \subequations already defined" bisa terjadi.

<<<PAGEBREAK>>>

## X. Struktur Melayang

Penulis hendaknya mengingat saat memilih argumen penempatan opsional untuk lingkungan gambar/tabel bahwa sebagian besar jurnal IEEE sangat mengutamakan penempatan struktur melayang di bagian atas halaman dan hampir tidak pernah memakai penempatan bawah. Jurnal IEEE Computer Society juga lebih menyukai penempatan atas, tetapi kadang memakai penempatan bawah. Lebih lanjut, jurnal IEEE tidak pernah menempatkan struktur melayang di kolom pertama halaman pertama dan jarang (jika pernah) di kolom kedua halaman pertama. Penempatan di tengah teks ("here") biasanya tidak dipakai untuk karya IEEE, dengan satu pengecualian penting—konferensi IEEE Computer Society.

Perhatikan bahwa rutinitas struktur melayang \LaTeX\ 2ε menempatkan catatan kaki di atas struktur melayang bawah. Untuk mengubahnya agar catatan kaki muncul di bawah struktur melayang bawah (seperti yang dilakukan IEEE), panggil perintah `\fnbelowfloat` yang disediakan paket `stfloats` milik Sigitas Tolušis [19] (lihat Bagian X-D untuk fitur lain paket `stfloats`).

### A. Gambar

Gambar ditangani dengan cara \LaTeX\ standar. Misalnya:

```tex
\begin{figure}[!t]
\centering
\includegraphics[width=2.5in]{myfigure}
\caption{Simulation results for the network.}
\label{fig_sim}
\end{figure}
```

Perhatikan bahwa (1) gambar harus dipusatkan dengan perintah `\centering` dari \LaTeX—ini lebih baik daripada memakai lingkungan `center` yang menambah spasi vertikal tak diinginkan; (2) caption mengikuti grafik; dan (3) label apa pun harus dideklarasikan setelah (atau di dalam) perintah caption.

Saat merujuk gambar pada paper IEEE pada umumnya, penulis harus memakai singkatan "Fig.", tetapi pada paper konferensi IEEE Computer Society harus memakai kata lengkap "Figure". IEEEtran menyediakan makro string `\figurename` yang berisi nama benar untuk mode format yang diberikan.

Perintah `\includegraphics` adalah cara modern yang lebih disukai untuk menyertakan gambar dan menyediakan antarmuka fleksibel yang memudahkan penskalaan grafik. Untuk memakainya, paket `graphics` atau `graphicx` (yang terakhir disarankan) harus dimuat lebih dulu.

Sangat dianjurkan agar penulis membaca dokumentasi paket graphics [20] serta karya sangat baik Keith Reckdahl *Using Imported Graphics in \LaTeX\ 2ε* [21]. Pembaca diingatkan bahwa opsi class `draftcls` atau `draftclsnofoot`, **bukan** `draft`, harus dipilih untuk mendapat paper draft dengan gambar yang tetap terlihat.

Seperti dijelaskan Apendiks D, Encapsulated PostScript (EPS) atau Portable Document Format (PDF) adalah format grafik yang lebih disukai untuk karya \LaTeX. Selain itu, aplikasi menggambar/grafik penulis sebaiknya mampu mengeluarkan langsung bentuk vektor EPS (atau PDF) (yang tidak akan menurun atau berpiksel saat diperbesar)—meskipun foto kemungkinan harus berbentuk bitmap (EPS/PDF/JPEG/PNG). Perhatikan bahwa pemakaian pdf\LaTeX\ diperlukan untuk format gambar selain EPS.

Paket `psfrag` [22] mungkin juga menarik. Psfrag membolehkan pengguna "masuk ke" grafik EPS dan mengganti string teks di dalamnya dengan kode \LaTeX\ sungguhan. Dengan demikian, dukungan luas \LaTeX\ terhadap simbol matematika dan font bisa diperluas ke gambar yang dibuat dengan aplikasi yang dukungan glifnya lebih terbatas. Memakai psfrag memerlukan langkah konversi DVI ke PostScript lewat `dvips` (bukan mode PDF pdf\LaTeX\) karena beberapa fitur bahasa PostScript harus dipakai.⁸ Pengguna pdf\LaTeX\ bisa memakai psfrag dengan "praproses" gambar: mengimpornya ke dokumen dummy memakai psfrag, menjalankan \LaTeX\ lalu `dvips`, lalu mengonversi keluaran PostScript menjadi grafik PDF untuk diimpor langsung ke dokumen utama yang diproses dengan pdf\LaTeX. Informasi penggunaan tambahan psfrag ada dalam panduan *Using Imported Graphics in \LaTeX\ 2ε* [21].

⁸ PDF mirip sekali dengan himpunan bagian PostScript—yang terakhir adalah bahasa pemrograman lengkap Turing, yang pertama bukan.

**1) Subgambar:** Subgambar bisa diperoleh dengan paket `subfigure` [23] atau `subfig` [24] milik Steven Douglas Cochran. Perlu diingat bahwa yang pertama sudah tidak dipelihara lagi dan, meskipun mandiri dan kompatibel dengan IEEEtran, menjadi tidak kompatibel dengan makin banyak paket \LaTeX\ lain termasuk `fixltx2e.sty`. Karena itu, `subfigure.sty` tidak disarankan untuk karya baru dan tidak akan dibahas di sini.

Perhatikan bahwa opsi paket `subfig.sty` biasanya diperlukan untuk mendapat caption subgambar yang sesuai IEEE. Selain itu, format compsoc memerlukan font sans serif lebih besar daripada font catatan kaki serif yang dipakai pada format IEEE tradisional. Kerumitan lain dengan `subfig.sty` adalah paket ini bergantung pada `caption.sty`, yang dalam konfigurasi default akan menimpa penanganan caption oleh IEEEtran—menghasilkan caption utama bergaya non-IEEE. Untuk mencegahnya, pastikan memanggil opsi `caption=false` dari `subfig.sty`, yang tersedia sejak versi 1.3 (28 Juni 2005). Dengan demikian, cara disarankan memuat `subfig.sty` adalah:

```tex
\ifCLASSOPTIONcompsoc
\usepackage[caption=false,font=normalsize,labelfont=sf,textfont=sf]{subfig}
\else
\usepackage[caption=false,font=footnotesize]{subfig}
\fi
```

Karena beberapa subgambar biasanya memerlukan lebar lebih dari yang tersedia dalam satu kolom, subgambar sering dipakai di dalam lingkungan gambar dua kolom (Bagian X-D):

```tex
\begin{figure*}[!t]
\centering
\subfloat[Case I]{\includegraphics[width=2.5in]{subfigcase1}
\label{fig_first_case}}
\hfil
\subfloat[Case II]{\includegraphics[width=2.5in]{subfigcase2}
\label{fig_second_case}}
\caption{Simulation results for the network.}
\label{fig_sim}
\end{figure*}
```

Perhatikan bagaimana caption bisa ditandai pada masing-masing subgambar maupun pada gambar keseluruhan lewat argumen opsional perintah `\subfloat`. Namun, kebanyakan penulis/jurnal IEEE tidak memakai caption subgambar, melainkan merujuk/menjelaskan semua subgambar (a), (b), dll., di dalam caption utama. Perhatikan bahwa agar `subfig.sty` menghasilkan label subgambar (a), (b), dll., argumen opsional `\subfloat` harus ada. Jika subcaption tidak diinginkan, biarkan isinya kosong (mis. `\subfloat[]`). `\hfil` dipakai sebagai pemisah subgambar agar jarak di sekitar grafik sama. Implementasi lebih kompleks memungkinkan. Perhatikan bahwa total lebar semua subgambar pada satu baris harus lebih kecil dari lebar teks, jika tidak pemenggalan baris tak diinginkan akan terjadi. Beberapa baris subgambar bisa dipakai di dalam satu gambar jika perlu. Lihat dokumentasi `subfig.sty` dan panduan *Using Imported Graphics in \LaTeX\ 2ε* [21] untuk detail.

Paket `subcaption.sty` modern dan aktif dipelihara milik Axel Sommerfeldt [25] saat ini tidak bisa disarankan karena tidak menyediakan opsi untuk mencegah `caption.sty` yang mendasarinya mengambil alih format caption utama dari IEEEtran.

### B. Algoritma

Publikasi IEEE memakai lingkungan `figure` untuk memuat algoritma yang tidak merupakan bagian dari aliran teks utama. Paket `algorithmic.sty` milik Peter Williams dan Rogerio Brito [26] atau paket `algorithmicx.sty` milik Szász János [27] (yang terakhir dirancang lebih dapat disesuaikan) bisa membantu menghasilkan struktur seperti algoritma (meskipun penulis tentu bebas memakai perintah \LaTeX\ apa pun yang paling nyaman). Namun, **jangan** pakai lingkungan `algorithm` melayang dari `algorithm.sty` (juga milik Williams dan Brito) atau `algorithm2e.sty` (milik Christophe Fiorio), karena satu-satunya struktur melayang yang dipakai IEEE adalah gambar dan tabel. Selain itu, IEEEtran tidak akan mengontrol gaya caption non-IEEE yang dihasilkan lingkungan melayang `algorithm.sty` atau `algorithm2e.sty`.

### C. Tabel

Tabel ditangani dengan cara serupa, tetapi dengan beberapa perbedaan penting. Misalnya, kode:

```tex
\begin{table}[!t]
\renewcommand{\arraystretch}{1.3}
\caption{A Simple Example Table}
\label{table_example}
\centering
\begin{tabular}{c||c}
\hline
\bfseries First & \bfseries Next\\
\hline\hline
1.0 & 2.0\\
\hline
\end{tabular}
\end{table}
```

menghasilkan Tabel II. Perhatikan bahwa IEEE menempatkan caption tabel **sebelum** tabel dan, karena berfungsi seperti judul, biasanya memakai huruf kapital kecuali kata seperti *a, an, and, as, at, but, by, for, in, nor, of, on, or, the, to,* dan *up*, yang biasanya tidak dikapitalisasi kecuali kata pertama atau terakhir caption.

Perlu diketahui bahwa, untuk mencegah perubahan makna yang diakibatkan perubahan huruf, IEEE umumnya memakai font teks standar, bukan font small caps, saat merender satuan maupun huruf dalam matematika pada caption tabel. Ini bisa dilakukan lewat `\upshape`:

```tex
\caption{Diagnosis of Rotor Faults in a DRFOC Drive Using the VCT(Flux Loop Bandwidth (FLB) = 10 {\upshape Hz}; 75\% Load; 1450 {\upshape r/min})}
```

Terima kasih kepada Zhaowen Hou yang memberikan informasi tentang topik ini dan contoh di atas.

Di dalam lingkungan `table`, ukuran teks default adalah `footnotesize`, yang memang biasa dipakai IEEE untuk tabel. Saat memakai lingkungan `tabular` untuk membangun tabel, biasanya baik menaikkan nilai `\arraystretch` di atas satu untuk "membuka" baris tabel sedikit. Selain itu, IEEE sering memakai tabel dengan "sisi terbuka" (tanpa garis vertikal di kedua sisi), meskipun bentuk "sisi tertutup" (mis. Tabel I) lebih sering dipakai untuk tabel dalam dokumen ini.

Sayangnya, lingkungan `tabular` standar \LaTeX\ 2ε memiliki sejumlah kelemahan. Dua masalah penting adalah (1) sudut tempat garis bertemu dibentuk dengan tidak tepat; dan (2) fleksibilitas kontrol pengguna kurang. Untuk alasan itu, penulis dianjurkan melihat paket lain untuk membuat tabel. Paket yang baik dan menyediakan "pengganti drop-in" untuk lingkungan `tabular` maupun `array` adalah paket `array` milik Frank Mittelbach dan David Carlisle [28]. Lebih kuat (dan lebih kompleks) adalah lingkungan `tabular` dan `array` dari `mdwtab.sty`, bagian dari MDW Tools milik Mark Wooding [17].

Sebagai alternatif, IEEEtran menawarkan perintah `IEEEeqnarraybox` yang juga bisa dipakai untuk menghasilkan tabel⁹ berkualitas tinggi. Lihat Apendiks F untuk detail.

⁹ Tabel I dibuat dengan perintah ini.

**1) Catatan Kaki di Dalam Tabel:** Catatan kaki biasanya tidak bisa ditempatkan langsung di dalam beberapa perintah dan lingkungan seperti `\parbox`, `tabular`, dll., karena mereka "terjebak" di dalamnya. Salah satu jalan keluar adalah memisahkan tempat penanda catatan kaki (`\footnotemark`) berada (di dalam tabel) dari tempat teks catatan kaki dideklarasikan (di luar tabel memakai `\footnotetext`).

Pendekatan lain adalah memakai paket `footnote.sty` (bagian dari MDW Tools milik Mark Wooding [17]) yang membolehkan lingkungan dikonfigurasi agar tidak menjebak catatan kaki:

```tex
\usepackage{footnote}
\makesavenoteenv{tabular}
```

Perhatikan bahwa mungkin bukan ide yang baik memakai catatan kaki pada struktur melayang (seperti tabel) karena posisi masing-masing bisa bergeser relatif satu sama lain. Untuk menaruh catatan kaki di akhir tabel, bukan di bawah halaman, cukup apit `tabular`, dll., di dalam `minipage` (tidak perlu paket footnote). Pendekatan sangat baik untuk menangani catatan kaki di dalam tabel (termasuk yang melayang) adalah memakai paket `threeparttable` milik Donald Arseneau [29] yang dipakai untuk menghasilkan Tabel III (kodenya adalah contoh dalam berkas `threeparttable.sty`).

### D. Struktur Melayang Dua Kolom

Lingkungan `figure*` dan `table*` dari \LaTeX\ menghasilkan gambar dan tabel yang membentang kedua kolom. Kemampuan ini kadang diperlukan untuk struktur yang terlalu lebar bagi satu kolom.

Adalah keterbatasan kernel \LaTeX\ 2ε bahwa struktur melayang dua kolom tidak bisa ditempatkan di bawah halaman. Dengan kata lain, `\begin{figure*}[!b]` biasanya tidak bekerja seperti diharapkan. Penulis yang memerlukan kemampuan ini harus memperoleh dan memuat paket `stfloats` milik Sigitas Tolušis [19] yang menambal rutinitas keluaran \LaTeX\ 2ε agar bisa menangani struktur melayang dua kolom di bawah halaman. Perhatikan bahwa `stfloats` adalah paket yang sangat invasif dan mungkin tidak bekerja dengan versi \LaTeX\ selain rilis \LaTeX\ 2ε standar serta bisa menimbulkan masalah dengan paket lain yang mengubah rutinitas keluaran dan/atau struktur melayang (seperti paket penyeimbang kolom, pengubah penempatan gambar melayang, dll.). Penulis IEEE diberi peringatan untuk tidak memakai paket yang membolehkan materi ditempatkan melintang di tengah dua kolom teks (seperti `cuted.sty`, `midfloat.sty`, dll.) karena IEEE tidak melakukan hal itu.

Keterbatasan \LaTeX\ 2ε lain (ditambal atau tidak dengan `stfloats`) adalah struktur melayang dua kolom tidak akan muncul pada halaman yang sama tempat ia didefinisikan. Jadi, pengguna harus mendefinisikannya sebelum halaman tempat ia (mungkin) muncul. \LaTeX\ 2ε (ditambal atau tidak dengan `stfloats`) juga tidak berusaha menjaga agar struktur melayang dua kolom dan satu kolom tetap berurutan satu sama lain. Ini bisa diperbaiki dengan memuat paket `fixltx2e` milik Frank Mittelbach, David Carlisle, dan Chris Rowley (sudah terpasang di kebanyakan sistem \LaTeX) [30]. Perhatikan bahwa `fixltx2e.sty` adalah pengganti (dan himpunan tambahan) dari `fix2col.sty` yang lebih lama [30]. Namun, `fixltx2e`/`fix2col` tidak boleh dipakai bersama paket `stfloats` karena keduanya mengubah beberapa rutinitas struktur melayang yang sama dengan cara berbeda.

Perhatikan bahwa kernel \LaTeX\ 2ε yang bertanggal 2015 dan setelahnya sudah memiliki koreksi `fixltx2e.sty` bawaan, sehingga peringatan akan dikeluarkan jika ada upaya memuat `fixltx2e.sty` karena tidak diperlukan lagi.

Paket `dblfloatfix` milik Morten Høgholm [31] menyediakan fungsi gabungan `fixltx2e` dan `stfloats` serta kini menjadi cara disarankan untuk mendapat fitur-fitur itu.

Akhirnya, penulis juga perlu sadar bahwa kernel \LaTeX\ 2ε (ditambal atau tidak dengan `stfloats`) memiliki keterbatasan lama: tidak mengizinkan *rubber space* yang membentang kedua kolom untuk meregang atau menyusut sesuai kebutuhan masing-masing kolom teks utama. Karena itu, struktur melayang dua kolom bisa menyebabkan galeri *underfull vbox* karena sisa tinggi teks mungkin bukan jumlah baris bulat berukuran normal. Masalah ini bisa terjadi pada kolom teks utama (di halaman dengan struktur melayang dua kolom) yang tidak memiliki spasi vertikal karet (seperti di sekitar heading bagian, persamaan, dll.) dan menghasilkan peringatan *underfull vbox* disertai paragraf yang "tertarik terpisah". Untuk memperbaikinya, pengguna bisa menyesuaikan sendiri jumlah spasi antara struktur dua kolom dan teks utama dengan menyisipkan perintah seperti:

```tex
\vspace*{-3pt}
```

(disesuaikan seperlunya) di dalam struktur dua kolom. Secara kebetulan, IEEEtran otomatis mengompensasi masalah ini saat membentuk judul paper.

**1) Persamaan Dua Kolom:** Memungkinkan, tetapi tidak menyenangkan, memakai `figure*` untuk mendapat persamaan dua kolom. IEEE jarang memakai persamaan dua kolom karena bisa membuang ruang, sehingga kemampuan ini mudah disalahgunakan. Penulis yang mempertimbangkan persamaan dua kolom sebaiknya memastikan ada beberapa contohnya pada paper yang sebelumnya diterbitkan di jurnal yang akan dituju.

Ada komplikasi. Meskipun IEEE tidak memberi batasan urutan persamaan dua kolom relatif terhadap persamaan teks utama (dengan kata lain, sekumpulan persamaan dua kolom bisa berada di atas atau bawah halaman tempat ia biasanya muncul di tengah jika berupa persamaan biasa), nomor persamaan dua kolom harus meningkat saat membaca ke bawah halaman (yaitu persamaan dua kolom di bawah halaman harus bernomor lebih tinggi daripada yang di atas). Selain itu, persamaan dua kolom harus muncul pada halaman yang sama tempat ia dirujuk (halaman tempat ia akan muncul seandainya persamaan biasa). Makin rumit karena \LaTeX\ 2ε tidak akan menempatkan persamaan dua kolom pada halaman yang sama tempat ia didefinisikan. Terakhir, IEEE umumnya tidak mengizinkan gambar atau tabel lain muncul di antara persamaan dua kolom dan teks utama (yang dipisahkan oleh garis). Semua ini berarti tempat persamaan dua kolom harus didefinisikan "terputus" dari tempat ia akhirnya dirujuk dalam teks—dan pengguna harus campur tangan secara manual pada sistem penomoran persamaan.

Karena itu, pengguna harus (1) mendefinisikan persamaan dua kolom pada halaman sebelum halaman tempat ia muncul; (2) mengatur ulang penghitung persamaan saat persamaan dua kolom didefinisikan agar tidak mengganggu nomor persamaan biasa; (3) menetapkan secara manual nomor persamaan dua kolom; dan (4) menaikkan penghitung persamaan pada titik tempat persamaan dua kolom dirujuk dalam teks agar dihitung dalam penomoran persamaan biasa setelahnya.

Untuk melakukan semua itu, berguna memiliki penghitung "scratch pad" untuk menyimpan sementara nomor persamaan. Ini bisa dilakukan dengan perintah seperti:

```tex
\newcounter{MYtempeqncnt}
```

di preamble dokumen. Sekarang, persamaan dua kolom didefinisikan pada halaman sebelum halaman tempat ia muncul (dan pada contoh ini diasumsikan akan menjadi persamaan nomor enam dan tujuh):

```tex
\begin{figure*}[!t]
% ensure that we have normalsize text
\normalsize
% Store the current equation number.
\setcounter{MYtempeqncnt}{\value{equation}}
% Set the equation number to one less than the one
% desired for the first equation here.
% The value here will have to changed if equations
% are added or removed prior to the place these
% equations are referenced in the main text.
\setcounter{equation}{5}
\begin{equation}
\label{eqn_dbl_x}
x = 5 + 7 + 9 + 11 + 13 + 15 + 17 + 19 + 21+ 23 + 25
+ 27 + 29 + 31
\end{equation}
\begin{equation}
\label{eqn_dbl_y}
y = 4 + 6 + 8 + 10 + 12 + 14 + 16 + 18 + 20+ 22 + 24
+ 26 + 28 + 30
\end{equation}
% Restore the current equation number.
\setcounter{equation}{\value{MYtempeqncnt}}
% The IEEE uses as a separator
\hrulefill
% The spacer can be tweaked to stop underfull vboxes.
\vspace*{4pt}
\end{figure*}
```

yang hasilnya tampil di bagian atas halaman 12 dokumen asli. Teknik ini membolehkan definisi persamaan diposisikan sembarang sesuai kebutuhan agar persamaan melayang itu muncul di tempat yang diinginkan. Opsi `[!t]` memaksa \LaTeX\ melakukan yang terbaik untuk menempatkan persamaan di atas halaman berikutnya. Seandainya `[!b]`, paket `stfloats` (atau lebih baik `dblfloatfix`) harus dimuat dan perintah `\vspace` yang diikuti `\hrulefill` harus ditempatkan sebelum persamaan di dalam figure.

Persamaan dua kolom lalu bisa dirujuk dalam teks utama seperti:

```tex
% The previous equation was number five.
% Account for the double column equations here.
\addtocounter{equation}{2}
As can be seen in (\ref{eqn_dbl_x}) and
(\ref{eqn_dbl_y}) at the top of the page ...
```

Syukurlah, persamaan dua kolom itu langka.

<<<PAGEBREAK>>>

## XI. Daftar

Lingkungan daftar tradisional \LaTeX\ `itemize`, `enumerate`, dan `description` (IED) kurang cocok untuk menghasilkan gaya daftar yang dipakai publikasi IEEE. Masalah utamanya adalah tidak memberi pengguna cara mengontrol parameter daftar yang dihasilkan. Selain itu, mengubah secara global parameter `\list` yang mendasari akan (sering kali tanpa disadari pengguna) menyebabkan perilaku salah pada perintah lain yang bergantung padanya, seperti `\quote`. Terakhir, `\list` dari \LaTeX\ menganggap margin kiri teks daftar sebagai titik acuan yang menentukan posisi daftar relatif terhadap margin kiri teks utama:

```text
\labelwidth  → Label
\labelsep    → (spasi)
\leftmargin  → List Text
```

Ini berbeda dengan daftar IEEE yang memakai kotak label sebagai titik acuan struktur daftar. Yaitu, untuk suatu keadaan tertentu, label daftar akan diindentasi sejumlah tertentu, blok teks daftar diindentasi dari kotak label sejumlah tertentu, dan jarak-jarak inilah yang menentukan posisi teks daftar.

Untuk alasan itu, IEEEtran menyediakan lingkungan IED yang ditingkatkan sehingga jauh lebih mudah menghasilkan daftar bergaya IEEE. `\list` yang mendasari tetap sama seperti \LaTeX\ tradisional agar tidak merusak kode yang bergantung padanya. IEEEtran memakai variabel panjang baru, `\IEEElabelindent`, agar pengguna bisa menentukan struktur daftar IED langsung dengan cara IEEE:

```text
\IEEElabelindent → Label  → List Text
```

Daftar IED IEEEtran mengabaikan semua perubahan "eksternal" pada parameter panjang daftar. Sebaliknya, daftar IED dikontrol secara eksklusif lewat dua antarmuka:

1. kontrol "global" lewat perintah `\IEEEiedlistdecl`;
2. kontrol "local" lewat argumen opsional yang bisa diberikan kepada `\itemize`, `\enumerate`, dan `\description`.

Misalnya, dengan mendeklarasikan

```tex
\renewcommand{\IEEEiedlistdecl}{\settowidth{\labelwidth}{Hello}}
```

dalam dokumen IEEEtran, lebar default kotak label pada semua daftar IED berikutnya akan sama dengan lebar "Hello". Catatan: Karena mengatur `\labelwidth` sangat sering dilakukan, IEEEtran menyediakan perintah `\IEEEsetlabelwidth{X}` yang merupakan bentuk pendek dari `\settowidth{\labelwidth}{X}`.

Kontrol lokal dipakai jika parameter hanya berlaku untuk satu daftar IED:

```tex
\begin{itemize}[\IEEEsetlabelwidth{$\gamma$}]
```

Di dalam daftar IED, kontrol lokal dijalankan tepat setelah kontrol global, sehingga perintah pada kontrol lokal bisa menambah maupun membatalkan perintah pada kontrol global. Perhatikan bahwa kode dalam kontrol lokal dan global dijalankan seperti kode \LaTeX\ biasa. Karena itu, pengguna harus memastikan tidak muncul spasi kosong tak diinginkan dalam kontrol. Jika definisi kontrol terlalu panjang untuk satu baris, lindungi akhir baris dengan "%" agar tidak ditafsirkan sebagai spasi (Bagian IV-B1 memuat informasi tentang ini). Perhatikan juga bahwa parser \LaTeX\ mensyaratkan tanda kurung ditempatkan di sekitar perintah dengan argumen opsional yang ditempatkan langsung di dalam argumen opsional perintah lain:

```tex
\begin{itemize}[{\mycmd[1]{example}}]
```

Implementasi IED IEEEtran ini memudahkan kontrol daftar IED, bahkan ketika bersarang dalam.

Spasi default yang dipakai daftar IED disimpan dalam sejumlah perintah panjang (bukan makro). Perubahan pada "master" default ini jarang diperlukan dan sebaiknya dilakukan hanya di awal dokumen, bukan dalam kontrol daftar IED. Konstanta-konstanta itu akan dijelaskan singkat sekarang.

`\IEEEilabelindent`: panjang ini adalah jumlah default kotak label daftar *itemize* diindentasi dari margin kiri. IEEE tampaknya memakai setidaknya dua nilai berbeda. Misalnya, pada IEEE/OSA JOURNAL OF LIGHTWAVE TECHNOLOGY dan IEEE JOURNAL ON SELECTED AREAS IN COMMUNICATIONS, mereka cenderung memakai indentasi sama dengan `\parindent`, sedangkan pada IEEE TRANSACTIONS ON COMMUNICATIONS mereka cenderung mengindentasi daftar *itemize* sedikit lebih jauh (1.3\parindent). Panjang yang lebih pendek disimpan sebagai `\IEEEilabelindentA` dan yang lebih panjang sebagai `\IEEEilabelindentB`. Default memakai versi pendek. Untuk memakai versi panjang, lakukan:

```tex
\setlength{\IEEEilabelindent}{\IEEEilabelindentB}
```

di awal dokumen.

`\IEEEelabelindent`: panjang default kotak label daftar *enumerate* diindentasi dari margin kiri. Biasanya sama dengan `\parindent`.

`\IEEEdlabelindent`: sama untuk label daftar *description*. Biasanya juga sama dengan `\parindent`.

`\IEEEiednormlabelsep`: panjang spasi normal default antara kotak label daftar IED dan teks daftar.

`\IEEEiedmathlabelsep`: untuk daftar deskripsi notasi (daftar simbol matematika dan penjelasannya), IEEE biasanya menambah jarak antara istilah dan definisi. Panjang ini lebih besar dari normal. Untuk memakainya, keluarkan perintah `\IEEEusemathlabelsep` dalam kontrol daftar.

`\IEEEiedtopsep`: panjang pemisah vertikal ekstra yang ditempatkan di atas dan bawah setiap daftar IED. IEEE biasanya memberi sedikit spasi ekstra di sekitar setiap daftar. Namun, spasi ekstra ini hampir tidak terlihat.

`\IEEElabelindentfactori` sampai `\IEEElabelindentfactorvi`: memuat faktor pengurang `\IEEElabelindent` efektif seiring meningkatnya kedalaman bersarang daftar. IEEE normalnya mengurangi jumlah indentasi saat level bersarang naik karena ruang untuk indentasi tidak banyak pada teks dua kolom. IEEEtran memiliki fitur "automatic indention cut-back" untuk perilaku ini. Jumlah aktual kotak label diindentasi adalah `\IEEElabelindent` dikali `\IEEElabelindentfactorX` yang sesuai dengan kedalaman bersarang (dengan "X" adalah kedalaman dalam angka Romana). Ini memberi cara mengubah `\IEEElabelindent` efektif untuk level yang lebih dalam. Mungkin tidak ada nilai "standar IEEE" yang benar karena praktik IEEE bergantung keadaan. Level daftar pertama hampir selalu indentasi penuh. Level kedua biasanya hanya 75% indentasi normal. Level ketiga dan lebih dalam sangat langka dan mungkin tidak memakai indentasi sama sekali. Faktor-faktor ini bukan panjang, melainkan makro konstanta seperti `\baselinestretch`, sehingga `\renewcommand` yang harus dipakai jika diubah. Nilai default:

```tex
\IEEElabelindentfactori    1.0
\IEEElabelindentfactorii   0.75
\IEEElabelindentfactoriii  0.0
\IEEElabelindentfactoriv   0.0
\IEEElabelindentfactorv    0.0
\IEEElabelindentfactorvi   0.0
```

Pemakaian faktor-faktor ini pada daftar IED bisa dimatikan dengan mengeluarkan perintah `\IEEEnolabelindentfactortrue` dalam kontrol daftar (efeknya sama dengan menetapkan semua faktor indentasi ke 1.0).

Biasanya IEEEtran otomatis menghitung `\leftmargin` berdasarkan nilai `\IEEElabelindent`, `\labelwidth`, dan `\labelsep` saat ini. Untuk menghentikan kalkulasi otomatis agar nilai `\leftmargin` yang ditentukan manual dipakai, gunakan `\IEEEnocalcleftmargintrue` dalam kontrol daftar. Fitur ini sebaiknya tidak perlu dipakai dalam karya IEEE normal.

IEEEtran menyediakan cara menentukan secara manual perataan di dalam kotak label daftar IED. Perintah `\IEEEiedlabeljustifyl`, `\IEEEiedlabeljustifyc`, dan `\IEEEiedlabeljustifyr` bisa dipakai dalam kontrol daftar untuk meratakan label ke kiri, tengah, dan kanan. Daftar *itemize* dan *enumerate* otomatis memakai rata kanan, sedangkan *description* memakai rata kiri. Perintah perataan ini sebaiknya tidak perlu dipakai dalam karya IEEE normal.

Selain mengubah perilaku `itemize`, `enumerate`, dan `description`, IEEEtran menyediakan alias masing-masing `IEEEitemize`, `IEEEenumerate`, dan `IEEEdescription`, yang memberi cara mengakses lingkungan daftar bergaya IEEE meskipun paket lain dimuat yang menimpa lingkungan IED. Untuk aplikasi khusus, lingkungan IED \LaTeX\ asli tetap tersedia sebagai `LaTeXitemize`, `LaTeXenumerate`, dan `LaTeXdescription`.

### A. Itemize

Daftar *itemize* biasanya otomatis menghitung lebar simbol yang dipakai level daftar saat ini, sehingga pengguna cukup memanggil `\begin{itemize}...\end{itemize}` tanpa melakukan apa-apa khusus. Selain itu, fitur lebar-label-otomatis akan bekerja dengan benar meskipun `\labelitemX` didefinisikan ulang (dengan "X" menunjukkan "i,ii, .. iv" sesuai level) sebelum daftar dimulai. Namun, jika simbol item akan ditentukan lewat `\item[X]` (ini langka dan mungkin tidak standar untuk karya IEEE), bentuk berikut bisa dipakai:

```tex
\begin{itemize}[\IEEEsetlabelwidth{Z}]
\item[X] blah
\item[Y] blah
...
\end{itemize}
```

di mana "Z" adalah label terpanjang dalam daftar.

### B. Enumerate

Hal penting pada daftar *enumerate* adalah `\labelwidth` secara default sama dengan panjang "9)" pada ukuran dan gaya normal. Karena itu, lebar label terpanjang harus ditentukan manual jika salah satu kondisi berikut benar:

1. daftar level atas memiliki lebih dari 9 item;
2. `\labelenumX` atau `\theenumX` yang relevan telah didefinisikan ulang;
3. `\item[X]` dipakai untuk menentukan label secara manual;
4. label memakai font yang bukan ukuran dan gaya normal;
5. daftar *enumerate* bersarang (bukan level atas) sehingga tidak memakai angka Arab sebagai label.

Misalnya:

```tex
\begin{enumerate}[\IEEEsetlabelwidth{12)}]
\item blah
\item blah
...
% 12 items total
\end{enumerate}
```

### C. Description

Secara umum, lebar label terpanjang hampir selalu harus ditentukan untuk daftar *description*. Selain itu, penulis mungkin ingin memakai `\IEEEmathlabelsep` sebagai `\labelsep` saat menyusun daftar simbol matematika. Misalnya:

```tex
\begin{description}[\IEEEsetlabelwidth{$\alpha\omega\pi\theta\mu$}\IEEEusemathlabelsep]
\item[$\gamma\delta\beta$] Is the index of..
\item[$\alpha\omega\pi\theta\mu$] Gives the..
...
\end{description}
```

Terkadang sulit menentukan dengan melihat saja label mana yang terpanjang. Untuk kasus itu, sedikit kode diagnostik bisa membantu mengukur panjang lalu menampilkannya di konsol:

```tex
\newlength{\mydiaglen} % put in preamble
...
\settowidth{\mydiaglen}{$\alpha\beta\gamma$}
\showthe\mydiaglen
```

<<<PAGEBREAK>>>

## XII. Teorema dan Pembuktian

Teorema dan struktur terkait seperti aksioma, korelari, dan lemma ditangani dengan cara \LaTeX\ tradisional. Pengguna harus lebih dulu mendeklarasikan nama struktur lewat perintah

```tex
\newtheorem{struct_type}{struct_title}[in_counter]
```

di mana `struct_type` adalah pengenal struktur pilihan pengguna, `struct_title` adalah heading yang dipakai untuk struktur, dan `in_counter` adalah nama opsional penghitung yang nomornya akan ditampilkan bersama nomor struktur dan pembaruannya akan mengatur ulang penghitung struktur. Kebanyakan paper IEEE memakai penomoran teorema berurutan di seluruh karya, sehingga `in_counter` biasanya tidak ditentukan. Namun, paper yang memakai `in_counter` umumnya memakai "section" agar nomor bagian menjadi bagian pertama nomor teorema. Setelah struktur didefinisikan, ia bisa dipakai lewat:

```tex
\begin{struct_type}[extra_title]
...
\end{struct_type}
```

di mana `extra_title` adalah nama opsional yang ditampilkan bersama struktur.

Misalnya, cara paling umum membuat teorema adalah memakai

```tex
\newtheorem{theorem}{Theorem}
```

diikuti sesuai kebutuhan oleh lingkungan seperti

```tex
\begin{theorem}[Einstein-Podolsky-Rosenberg]
```

Terkadang diinginkan suatu struktur berbagi penghitung dengan struktur lain. Ini bisa dilakukan dengan bentuk alternatif `\newtheorem`:

```tex
\newtheorem{struct_type}[num_like]{struct_title}
```

di mana `num_like` adalah nama struktur yang sudah ada.

Nomor teorema IEEE diawali nomor bagian tempat ia didefinisikan (mis. 2.5). Ini menimbulkan kesulitan pada apendiks (terutama yang bernomor Romana) karena nomor teorema tidak akan unik. Untuk mengatasinya, di dalam apendiks bernomor Romana IEEEtran menambah awalan "A" (mis. A2.5). Untuk apendiks bernomor huruf, penomoran teorema lebih lurus (mis. A.5, B.5, dll.). Untuk apendiks tunggal, awalan konstan "A" dipakai (mis. A.5).

### A. Pembuktian

Pembuktian mudah ditangani dengan lingkungan `IEEEproof` yang sudah didefinisikan:

```tex
\begin{IEEEproof}
...
\end{IEEEproof}
```

Simbol Q.E.D. otomatis ditempatkan di akhir setiap pembuktian. Jika perlu, simbol itu bisa diakses manual lewat perintah `\IEEEQED`. Bentuk tertutup (default) dan terbuka disediakan masing-masing sebagai `\IEEEQEDclosed` dan `\IEEEQEDopen`. Untuk mengubah default dari tertutup ke terbuka (beberapa jurnal dan/atau penulis lebih suka bentuk terbuka), cukup mendefinisikan ulang `\IEEEQED`:

```tex
\renewcommand{\IEEEQED}{\IEEEQEDopen}
```

`IEEEproof` juga mendukung argumen opsional yang membolehkan string default "Proof" ditimpa:

```tex
\begin{IEEEproof}[Proof of Theorem \ref{thm:my}]
```

## XIII. Bagian Akhir

### A. Apendiks

Perintah `\appendix` dipakai untuk memulai satu apendiks. Argumen opsional bisa dipakai untuk menentukan judul:

```tex
\appendix[Proof of the Zonklar Equations]
```

Setelah `\appendix` dikeluarkan, perintah `\section` dinonaktifkan dan setiap upaya memakainya akan diabaikan serta menghasilkan pesan peringatan. (Apendiks tunggal menandai akhir bagian bernomor dan penghitung bagian dibekukan di nol—seseorang tidak mengatakan "lihat Apendiks A" jika hanya ada satu apendiks, melainkan "lihat Apendiks".) Namun, semua perintah `\subsection` yang lebih rendah dan bentuk `\section*` tetap bekerja sebagaimana biasanya karena masih mungkin diperlukan untuk hal seperti ucapan terima kasih.

`\appendices` dipakai ketika ada lebih dari satu bagian apendiks. `\section` lalu dipakai untuk mendeklarasikan setiap apendiks:

```tex
\section{Proof of the First Zonklar Equation}
```

Argumen wajib `\section` boleh dikosongkan (`\section{}`) jika judul tidak diinginkan. Penting diingat untuk mendeklarasikan suatu bagian sebelum subbagian atau label tambahan apa pun yang merujuk ke nomor bagian (atau subbagian, dll.). Sama seperti `\appendix`, perintah `\section*` dan perintah `\subsection` yang lebih rendah tetap bekerja seperti biasa.

Ada dua konvensi penomoran apendiks yang dipakai IEEE. Huruf kapital (mis. "Appendix B") dan angka Romana (mis. "Appendix II"). Yang pertama tampaknya lebih populer dan merupakan default IEEEtran. Pakai opsi class `romanappendices` untuk mendapat apendiks bernomor Romana.

Sebagian penulis lebih suka nomor apendiks menjadi bagian dari nomor persamaan untuk persamaan yang muncul di apendiks. Ini bisa dilakukan dengan mendefinisikan ulang penomoran persamaan:

```tex
\renewcommand{\theequation}{\thesection.\arabic{equation}}
```

sebelum persamaan apendiks pertama. Untuk apendiks tunggal, konstanta "A" harus dipakai menggantikan `\thesection`.

### B. Ucapan Terima Kasih

Ucapan terima kasih dan bagian tanpa nomor lain dibuat dengan perintah `\section*`:

```tex
\section*{Acknowledgment}
\addcontentsline{toc}{section}{Acknowledgment}
```

Perintah kedua, opsional, diperlukan untuk menambahkan bagian semacam itu secara manual ke daftar isi (yang jarang dipakai, tetapi sebagian penulis mungkin melakukannya pada paper draft) serta bookmark PDF dokumen (jika memakai `hyperref.sty`).

Perhatikan bahwa paper IEEE Computer Society biasanya memakai bentuk jamak "Acknowledgments".

### C. Daftar Pustaka

Daftar pustaka paling mudah (dan paling benar) dihasilkan dengan paket BIBTeX IEEEtran [32] yang dipanggil dengan:

```tex
\bibliographystyle{IEEEtran}
\bibliography{IEEEabrv,mybibfile}
```

Lihat dokumentasi paket BIBTeX IEEEtran untuk informasi lebih lanjut.

Saat mengirim berkas sumber dokumen (`.tex`) ke pihak luar, sangat dianjurkan berkas `.bbl` dari BIBTeX disalin manual ke dalam dokumen (di dalam lingkungan daftar pustaka \LaTeX\ tradisional) agar tidak bergantung pada berkas eksternal untuk menghasilkan daftar pustaka dan mencegah kemungkinan perubahan di dalamnya.

### D. Biografi

Biografi artikel jurnal dibuat dengan lingkungan `IEEEbiography` yang mendukung argumen opsional untuk menyertakan foto:

```tex
\begin{IEEEbiography}[{\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{./shell}}]{Michael Shell}
...
\end{IEEEbiography}
```

Perhatikan tanda kurung kurawal tambahan yang diperlukan agar parser \LaTeX\ tidak bingung ketika perintah dengan argumen opsional dipakai di dalam argumen opsional perintah lain. Alternatifnya, makro \LaTeX\ (perintah) bisa didefinisikan untuk notasi singkat foto penulis. Jika argumen opsional tidak dipakai, ruang tetap disiapkan untuk foto dan pesan "PLACE PHOTO HERE" ditampilkan menggantikan foto.

IEEEtran agak terlalu berhati-hati dalam mencegah area foto `IEEEbiography` terpotong halaman. Jika tampaknya biografi bisa "didesak" di akhir halaman, tetapi malah mulai di halaman baru, coba sisipkan

```tex
\vspace*{-2\baselineskip}
```

atau sekitar itu sebelum `IEEEbiography` dan lihat apakah muat.

Algoritma IEEE untuk spasi di sekitar biografi bisa agak kompleks karena estetika harus dipertimbangkan. IEEEtran menempatkan `\vfil` di atas biografi. Ini membolehkan pengguna mendorong biografi ke bawah atau ke atas sesuai keinginan dengan menempatkan `\vfill` yang jauh lebih elastis sebelum atau sesudah biografi.

Area foto selebar 1 inci dan panjang 1.25 inci. IEEE menyarankan citra foto penulis beresolusi 220 dpi (dot per inci) dan berupa skala abu-abu dengan 8 bit/sampel. Jika tidak ada foto, lingkungan `\IEEEbiographynophoto`, yang tidak mendukung argumen opsional maupun menyiapkan ruang foto, bisa dipakai sebagai gantinya.

## XIV. Penyeimbangan Kolom Halaman Terakhir

IEEE (secara kasar) menyamakan panjang kolom di halaman terakhir. Keseimbangan itu kasar karena entri pustaka atau `IEEEbiography` biasanya tidak dipecah—sehingga panjang kolom tidak persis sama.

Menyeimbangkan dua kolom terakhir sangat penting untuk hasil cetak akhir (camera ready). Disarankan penulis memakai cara manual dengan menaruh `\newpage` pada titik tepat atau `\enlargethispage{-X.Yin}` di suatu tempat di bagian atas kolom pertama halaman terakhir, di mana "X.Yin" adalah jumlah yang secara efektif memendekkan tinggi teks halaman itu. Terkadang perintah seperti itu harus ditempatkan di antara entri pustaka. Ini bisa menjadi masalah karena, meskipun perintah bisa ditempatkan di dalam berkas `.bbl`, perintah itu akan ditimpa saat BIBTeX dijalankan berikutnya. Untuk situasi itu, IEEEtran menyediakan cara memanggil perintah tepat sebelum nomor referensi tertentu lewat perintah `\IEEEtriggeratref{}`.

Misalnya, mengeluarkan perintah

```tex
\IEEEtriggeratref{10}
```

sebelum daftar pustaka akan menyisipkan pemenggalan halaman tepat sebelum referensi nomor sepuluh. Perintah yang dijalankan secara default adalah `\newpage`. Namun, ini bisa diubah lewat perintah `\IEEEtriggercmd`:

```tex
\IEEEtriggercmd{\enlargethispage{-5.35in}}
```

Perhatikan titik pemenggalan atau ukuran halaman yang ditetapkan manual harus disesuaikan kembali jika isi dokumen berubah.

Ada paket \LaTeX\ seperti `balance.sty` [33] dan `flushend.sty` [34] yang dirancang untuk menyeimbangkan otomatis kolom di halaman terakhir. Flushend tidak memerlukan penempatan perintah khusus di kolom pertama halaman terakhir, sedangkan `balance.sty` mungkin memerlukannya. Namun, pemakaian paket ini tidak disarankan karena diketahui kurang sepenuhnya andal. Penulis `balance.sty` tidak menjaminnya bekerja untuk semua jenis halaman, terutama halaman dengan gambar. Pada kondisi tertentu `flushend.sty` bisa menyebabkan anomali spasi antara dua baris dalam satu referensi di kolom kedua halaman terakhir (spasi menjadi lebih besar daripada spasi antarreferensi). Masalah ini tampaknya timbul karena daftar pustaka di IEEEtran adalah daftar dengan spasi nol antaritem yang berukuran `footnotesize`. Masalah yang sama juga bisa terjadi pada `article.cls` untuk jenis daftar yang sama. Mungkin memperbaiki anomali flushend secara manual dengan menyesuaikan spacer pada pemenggalan kolom memakai perintah flushend seperti `\atColsBreak{\vskip-2pt}`, tetapi harus melakukan itu sebagian menggagalkan tujuan memakai paket itu sejak awal. Jika memakai `flushend.sty` atau `balance.sty`, periksa dokumen dengan cermat untuk setiap masalah spasi—terutama di halaman terakhir.

<<<PAGEBREAK>>>

## Apendiks A — Memasang IEEEtran

Pertama-tama, pengguna perlu sadar bahwa, tergantung sistem operasi sasaran paket arsip IEEEtran (mis. `.tar.gz` untuk Unix atau `.zip` untuk MS Windows), berkas IEEEtran berbasis teks polos (`.bst`, `.cls`, `.sty`, `.tex`, dll.) bisa memakai salah satu dari dua konvensi karakter akhir baris. Sistem Unix (termasuk Mac OS X) memakai *line feed* `<lf>` (0x0A), sedangkan sistem MS Windows memakai pasangan *carriage return/line feed* `<cr><lf>` (0x0D 0x0A).¹⁰ Kebanyakan sistem \LaTeX\ modern toleran terhadap konvensi akhir baris yang berbeda, tetapi beberapa editor teks tidak. (Gejalanya antara lain teks tampil semua dalam satu baris panjang, spasi ganda, dll.)

¹⁰ Fakta bahwa konvensi berbeda ada untuk teks polos tentu saja merupakan keanehan tersendiri. Lihat artikel Wikipedia "Newline" di `http://en.wikipedia.org/wiki/Newline` untuk sejarah dan detail.

Berkas `.cls` \LaTeX\ bisa diakses secara sistem-wide bila ditempatkan di direktori `<texmf>/tex/latex`, di mana `<texmf>` adalah direktori akar instalasi \TeX\ pengguna. Pada sistem yang memiliki pohon texmf lokal (`<texmflocal>`), yang bisa bernama "texmf-local" atau "localtexmf", sebaiknya paket dipasang di `<texmflocal>` daripada `<texmf>` karena isi yang pertama, tidak seperti yang terakhir, tetap tersimpan setelah sistem \LaTeX\ dipasang ulang dan/atau ditingkatkan.

Disarankan pengguna membuat subdirektori `<texmf atau texmflocal>/tex/latex/IEEE` untuk semua berkas class dan paket \LaTeX\ terkait IEEE. Pada beberapa sistem \LaTeX, tabel pencarian direktori perlu disegarkan setelah penambahan atau penghapusan berkas sistem. Untuk sistem TEX Live, ini dilakukan dengan menjalankan sebagai root:

```tex
texhash
```

Pengguna MiKTEX bisa menjalankan:

```tex
initexmf -u
```

untuk melakukan hal yang sama.

Pengguna yang tidak bersedia atau tidak bisa memasang berkas secara sistem-wide bisa memasangnya di direktori pribadi, tetapi lalu harus menyertakan path (lengkap atau relatif) selain nama berkas saat merujuknya di \LaTeX.

## Apendiks B — Keluaran PostScript/PDF

Beberapa sistem \LaTeX\ tidak dikonfigurasi dengan benar untuk menghasilkan keluaran PostScript dan/atau PDF berkualitas. Secara historis ini lebih sering menjadi masalah pada karya terkait IEEE karena kombinasi font unik yang dipakai IEEE diketahui memicu masalah pada beberapa pengaturan \LaTeX. Untungnya, jenis masalah ini kini relatif jarang pada sistem \LaTeX\ modern.

Untuk membantu penulis IEEE mendeteksi dan memperbaiki masalah pembuatan PostScript/PDF \LaTeX, rangkaian diagnostik "Testflow" dikembangkan [35]. Penulis dianjurkan meluangkan waktu menjalani diagnostik testflow serta mengidentifikasi dan memperbaiki masalah potensial sebelum sistem \LaTeX\ diandalkan untuk karya produksi. Paper dengan masalah seperti margin salah, jenis font salah, kesalahan format PDF, dan/atau penyematan font yang tidak benar bisa mengalami keterlambatan dalam proses penerimaan naskah.

## Apendiks C — Paket Eksternal Berguna atau Terkait Lainnya

### A. Paket acronym.sty

Paket `acronym.sty` milik Tobias Oetiker [36] mungkin berguna untuk paper dengan banyak akronim. Namun, waspadai masalah kompatibilitas antara lingkungan `acronym` dan daftar `description` IEEEtran (lihat Apendiks E).

### B. Paket url.sty

Paper yang memuat URL, alamat email, dll., kemungkinan besar mendapat manfaat dari paket \LaTeX\ `url.sty` milik Donald Arseneau [37] yang menyediakan pemenggalan baris lebih cerdas dalam struktur semacam itu. Perhatikan bahwa `IEEEtran.cls` otomatis menetapkan gaya font url dari `url.sty` ke "same" (yaitu URL dirender dengan font yang sama dengan teks di sekitarnya) sebagaimana dilakukan jurnal IEEE. Untuk menimpanya, penulis harus menempatkan `\urlstyle` setelah `\begin{document}`.

### C. Paket IEEEtrantools

Beberapa perintah unik yang disediakan class \LaTeX\ IEEEtran mungkin berguna untuk karya di luar IEEE yang memakai berkas class lain (mis. disertasi, laporan teknis, dll.). Paket `IEEEtrantools.sty` [38] menyediakan beberapa perintah IEEEtran populer, termasuk `\IEEEPARstart`, lingkungan daftar IED bergaya IEEE, keluarga perintah `IEEEeqnarray`, lingkungan `IEEEproof`, dan `\IEEEauthorrefmark`. Paket IEEEtrantools tidak diperlukan di bawah class IEEEtran dan sebaiknya tidak dimuat bersamanya. Lihat dokumentasi IEEEtrantools untuk detail.

## Apendiks D — Kesalahan Pengguna Umum

Banyak kesalahan pengguna dengan IEEEtran justru karena melakukan terlalu banyak, bukan terlalu sedikit. Class lama mungkin memerlukan trik agar formatnya mendekati IEEE. Penyesuaian itu tidak lagi diperlukan. Pengguna sebaiknya memeriksa dengan cermat semua paket yang dimuat untuk memastikan masih berguna di bawah versi IEEEtran terbaru. Jangan memuat paket hanya karena "selalu dilakukan dengan cara itu". Hal yang sama berlaku untuk spasi, margin, ukuran kertas, dll., yang disesuaikan manual.

Berikut beberapa kesalahan yang paling sering dijumpai untuk dihindari.

**Menempatkan label sebelum caption:** Ini dianggap sebagai salah satu kesalahan paling sering dalam sejarah \LaTeX. Ingat bahwa `\label` harus ditempatkan setelah atau di dalam `\caption` agar gambar/tabel bisa dirujuk dengan benar. Karena `\caption`-lah yang menetapkan penghitung referensi, `\label` yang ditempatkan sebelum `\caption` akan merujuk ke nomor bagian, bukan nomor gambar/tabel yang diinginkan.

**Mengubah font default:** Penulis sebaiknya membiarkan IEEEtran mengelola font. Kecuali ada petunjuk khusus lain, seperti pada mode comsoc atau dalam petunjuk penulis konferensi/jurnal tertentu yang dituju, jangan mencoba memakai paket yang menimpa font default seperti `pslatex`, `mathptm`, dll.

**Mengubah spasi default, gaya heading bagian, margin, atau gaya kolom:** Penulis tidak boleh mengubah margin, ukuran kertas (kecuali lewat opsi class IEEEtran), atau memakai paket yang melakukan itu (`geometry.sty`, dll.). Seharusnya tidak perlu menambah spasi di sekitar gambar, persamaan, dll. (kecuali mungkin untuk struktur melayang dua kolom seperti dijelaskan Bagian X-D).

**Memakai grafik bitmap untuk gambar garis:** \LaTeX\ selalu lebih menyukai Encapsulated PostScript (EPS) atau, di bawah pdf\LaTeX, Portable Document Format (PDF) (yang bisa dianggap himpunan bagian PostScript), untuk grafik (lihat Bagian X-A untuk informasi lebih lanjut), dan alasan yang baik. EPS/PDF mendukung gambar vektor (yaitu memuat objek seperti garis, lingkaran, dll. yang dideskripsikan secara matematis) maupun bitmap (yaitu hanya memuat sampel berupa piksel). Yang pertama selalu harus dipakai untuk gambar, grafik, diagram, dll., sedangkan yang terakhir biasanya harus dipakai untuk foto (karena isinya umumnya tidak bisa dideskripsikan secara matematis dengan mudah). Alat menggambar dan membuat grafik yang dipakai penulis sebaiknya mampu mengeluarkan langsung¹¹ dalam bentuk vektor (EPS atau PDF). Citra EPS/PDF vektor bisa diskalakan, diputar, dan diperbesar tanpa mengalami degradasi seperti pikselasi atau menjadi abu-abu dan "bergerigi". Untuk foto, IEEE menyarankan EPS/PDF (yang mudah diimpor langsung ke (pdf)\LaTeX\ secara portabel), PNG, atau TIFF. Untuk foto penulis, JPEG (JPG) biasanya bisa diterima. Pemakaian format grafik lain seperti BMP, EMF, VSD, dll., tidak dapat diterima untuk jurnal IEEE.

¹¹ Setelah citra dalam bentuk vektor EPS/PDF dikonversi ke bentuk bitmap (GIF, PNG, TIFF, JPEG, dll.), citra itu hampir selalu terkunci secara permanen dalam bentuk bitmap meskipun kemudian dikonversi kembali ke EPS/PDF.

Beberapa konferensi IEEE mungkin lebih longgar terkait jenis format grafik yang diterima.

**Memakai font bitmap dan/atau tidak menyematkan serta mensubset semua font dokumen:** Penulis sebaiknya memeriksa sistemnya dengan diagnostik `testflow` [35] untuk memastikan hanya font vektor (Type 1) yang dipakai dan semua font disematkan serta disubset. Dokumen yang memakai font bitmap dan/atau gagal memuat semua (dan hanya) glif font yang dibutuhkan bisa ditolak IEEE. Waspadai aplikasi gambar yang menghasilkan keluaran dengan masalah ini (curigalah jika masalah hilang saat gambar tidak disertakan).

**Memakai paket grafik lama:** Penulis sebaiknya tidak memakai apa-apa selain paket `graphics` dan/atau `graphicx` (yang terakhir lebih disukai) untuk gambar. Antarmuka lama seperti `psfig`, `epsf`, dll., sudah usang bertahun-tahun.

**Gagal memecah persamaan panjang dengan benar:** Penulis bertanggung jawab memastikan semua persamaan muat dalam lebar kolomnya. Memang, memecah persamaan tidak selalu mudah dan format dua kolom memberi batasan serius pada lebar persamaan yang diizinkan. Namun, hanya penulislah yang bisa memecah persamaannya tanpa secara tidak sengaja mengubah maknanya atau memengaruhi keterbacaan. Memakai subfungsi adalah cara yang sah untuk mengurangi lebar persamaan, tetapi mengubah ukuran font matematika bukanlah cara yang sah.

**Memformat referensi secara manual:** Selain rawan kesalahan, ini juga memerlukan banyak kerja. Lebih baik pakai gaya BIBTeX IEEEtran [32].

<<<PAGEBREAK>>>

## Apendiks E — Masalah yang Diketahui

**acronym.sty:** Lingkungan `acronym` akan mengalami masalah dengan IEEEtran karena lingkungan daftar `description` bergaya IEEE yang dimodifikasi. Argumen opsional lingkungan `acronym` tidak bisa dipakai untuk menetapkan lebar label terpanjang. Solusi alternatifnya adalah memakai `\IEEEiedlistdecl` untuk melakukan hal yang sama:

```tex
\renewcommand{\IEEEiedlistdecl}{\IEEEsetlabelwidth{SONET}}
\begin{acronym}
.
.
\end{acronym}
\renewcommand{\IEEEiedlistdecl}{\relax}% reset back
```

**cite.sty:** Versi sebelum 5.0 (2009-03-20) tidak akan menghubungkan (hyperlink) nomor sitasi di bawah `hyperref.sty`.

**hyperref.sty:** Versi sebelum 6.72u akan mengganggu argumen opsional `\appendix`.

**Variasi font small caps:** Font small caps yang dipakai pada sistem \LaTeX\ gratis memiliki tinggi sekitar 80% dari huruf berukuran normal. Namun, font small caps yang dipakai IEEE di jurnalnya sedikit lebih kecil dengan rasio sekitar 75%. Karena itu, lebar heading bagian yang dihasilkan pada sistem \LaTeX\ gratis akan sedikit lebih lebar daripada yang dipakai pada jurnal aktual. Font small caps yang dipakai pada banyak sistem \LaTeX\ komersial (seperti dari YandY) memiliki rasio sekitar 65%, sehingga sistem itu menghasilkan heading bagian yang lebih sempit daripada publikasi IEEE. Variasi semacam ini tidak perlu dikhawatirkan.

## Apendiks F — Perintah IEEEeqnarray

*(Opsional—untuk pengguna lanjutan)*

Hampir semua perintah perataan \LaTeX\ seperti `eqnarray`, `array`, dan `tabular` didasarkan pada perintah \TeX\ `\halign`. Tujuan \LaTeX\ menyederhanakan pemakaian `\halign` mulia. Namun, dengan menyembunyikan sebagian besar antarmuka tingkat rendah, fleksibilitas yang cukup besar hilang. Hal ini memicu pengembangan beberapa paket seperti `amsmath` [11], `array.sty` [28], dan MDW Tools [17], yang masing-masing menyediakan struktur perataan jauh lebih kuat.

IEEEtran juga menyediakan rangkaian alat perataan uniknya sendiri yang dikenal sebagai keluarga `IEEEeqnarray`. Filosofi desain keluarga ini adalah menyediakan antarmuka perataan \LaTeX\ yang lebih dekat ke `\halign` yang mendasari, dipasangkan dengan manajemen definisi kolom tingkat tinggi dan mekanisme pembangunan preamble otomatis (yang melelahkan dilakukan dalam \TeX). Hasilnya, keluarga perintah `IEEEeqnarray` cukup fleksibel untuk menjadi pengganti hampir universal dari semua perintah \LaTeX\ lain untuk menghasilkan persamaan banyak baris dan struktur kotak sejajar seperti matriks serta tabel teks dan/atau matematika. Karena pengguna lebih sedikit "dilindungi" dari dasar `\halign`, aturan operasinya lebih rumit. Maka, perintah `IEEEeqnarray` terutama ditujukan kepada pengguna \LaTeX\ lebih lanjut.

Pemakaian alat keluarga `IEEEeqnarray` yang dijelaskan di bagian ini sepenuhnya opsional. Kode `IEEEeqnarray` mandiri dan tidak bergantung pada paket perataan lain—paket lain bisa dipakai di sampingnya atau menggantikannya. Paket `IEEEtrantools.sty` (lihat Apendiks C-C) tersedia bagi mereka yang ingin memakai keluarga `IEEEeqnarray` di luar `IEEEtran.cls`.

Sumber informasi yang disarankan tentang pemakaian `IEEEeqnarray` antara lain *How to Typeset Equations in \LaTeX* karya Stefan M. Moser [6] dan *The Not So Short Introduction to \LaTeX\ 2ε* karya Tobias Oetiker [5].

### A. IEEEeqnarray

Lingkungan `IEEEeqnarray` ditujukan untuk persamaan banyak baris yang menempati seluruh kolom. Pemakaiannya mirip `eqnarray`, tetapi dengan dua argumen tambahan, satu wajib dan satu opsional:

```tex
\begin{IEEEeqnarray}[decl]{cols}
...
\end{IEEEeqnarray}
```

Argumen opsional untuk perintah yang dijalankan di dalam lingkungan sebelum perataan benar-benar dimulai. Ini mirip kontrol lokal lingkungan daftar IED IEEEtran. Ada juga kontrol global, `\IEEEeqnarraydecl`, yang dijalankan tepat sebelum kontrol lokal. Secara default, `\IEEEeqnarraydecl` didefinisikan sebagai `\relax`. Seperti disebut Bagian XI, pengguna harus berhati-hati agar spasi tak diinginkan tidak muncul dalam kontrol ini karena akan tampil tepat sebelum struktur `IEEEeqnarray`. Selain itu, ingat bahwa untuk mencegah parser \LaTeX\ bingung, isi argumen opsional harus diapit tanda kurung kurawal jika memuat perintah yang memiliki argumen opsional.

Argumen wajib `cols` memuat penentu jenis kolom dan spasi pemisah antarkolom ("inter-column tabskip glue" dalam istilah \TeX). Jenis kolom ditandai huruf. Beberapa jenis kolom sudah didefinisikan sebagaimana Tabel IV. Ada dua jenis *glue*. Jenis glue bawaan ditandai tanda baca berbeda sebagaimana Tabel V. Jenis glue buatan pengguna ditandai angka. Aturan penempatan penentunya adalah: (1) tidak boleh dua penentu glue berdampingan—keduanya tidak aditif dan harus dipisah minimal satu penentu kolom; (2) spasi antarkolom nol dianggap ada di antara penentu kolom yang berdampingan; (3) karena aturan satu, angka berdampingan dianggap satu glue yang dinyatakan oleh seluruh digit yang membentuk nilainya; (4) penentu kolom multisurat bisa diakses dengan mengapit hurufnya dalam tanda kurung kurawal (jika tidak, akan ditafsirkan sebagai beberapa penentu kolom huruf tunggal); karena aturan tiga, tanda kurung tidak diperlukan untuk penentu glue multidigit; (5) harus ada minimal satu penentu kolom, tetapi tidak ada batas atas jumlah kolom yang didukung; dan (6) untuk `IEEEeqnarray`, glue pemusat "+" dianggap ada di tiap ujung spesifikasi `cols` jika tidak ada glue kolom yang ditentukan di sana. Ini menghasilkan struktur terpusat seperti `eqnarray` (glue 1000pt minus 1000pt di tiap sisi "mengompres" sesuai kebutuhan dari sisi kolom teks utama untuk memusatkan apa pun di antaranya). Selain itu, `IEEEeqnarray` otomatis menambah kolom tersembunyi untuk nomor persamaan di kanan kolom terakhir yang ditentukan. Saat ini belum ada dukungan nomor persamaan di sisi kiri.¹²

¹² Ini tidak berarti mustahil dengan kemampuan yang ada, hanya jelek.

**Tabel IV — Jenis Kolom Bawaan IEEEeqnarray**

| Kode | Keterangan | Kode | Keterangan |
|---|---|---|---|
| `l` | matematika rata kiri | `v` | garis vertikal |
| `c` | matematika terpusat | `vv` | dua garis vertikal |
| `r` | matematika rata kanan | `V` | garis vertikal ganda |
| `L` | matematika kiri dengan ords | `VV` | dua garis vertikal ganda |
| `C` | matematika tengah dengan ords | `h` | garis horizontal |
| `R` | matematika kanan dengan ords | `H` | garis horizontal ganda |
| `s` | teks kiri | `x` | kosong |
| `t` | teks tengah | `X` | matematika kosong |
| `u` | teks kanan | | |

Catatan: `S`, `T`, `U`, `p`, dan `P` kemungkinan dipakai pada versi mendatang.

**Tabel V — Jenis Glue Pemisah Kolom Bawaan IEEEeqnarray**

| Kode | Lebar* | Kode | Lebar |
|---|---|---|---|
| `!` | −1/6 em | `.` | 0.5\arraycolsep |
| `,` | 1/6 em | `/` | 1.0\arraycolsep |
| `:` | 2/9 em | `?` | 2.0\arraycolsep |
| `;` | 5/18 em | `*` | 0pt plus 1fil |
| `'` | 1 em + 1000pt minus 1000pt | `-` | 0pt |
| `"` | 2 em | | |

\*Semua nilai em mengacu pada font matematika. 1 em = `\quad`, 2 em = `\qquad`.

### B. Mendefinisikan Jenis Kolom

Jenis kolom baru didefinisikan dengan perintah:

```tex
\IEEEeqnarraydefcol{col_id}{predef}{postdef}
```

Argumen `col_id` memuat nama penentu kolom yang hanya boleh terdiri dari satu atau lebih huruf. Penentu kolom tertentu, bahkan yang bawaan, bisa didefinisikan ulang kapan saja tanpa peringatan atau galat.¹³ Argumen `predef` memuat perintah yang disisipkan sebelum tiap sel pada kolom. Argumen `postdef` memuat perintah yang disisipkan setelah tiap sel. Misalnya,

```tex
\IEEEeqnarraydefcol{g}{\hfil$\clubsuit$}{$\diamondsuit$\hfil}
```

akan mendefinisikan kolom teks "g" yang menaruh simbol klub dan wajik di kedua sisi isi sel dan memusatkan strukturnya di dalam sel, mis. ♣Hello♦.

Memakai `\hfil` untuk mengontrol perataan sel membolehkan pengguna menimpa perataan kolom per sel dengan menempatkan `\hfill` yang jauh lebih elastis pada satu atau kedua sisi isi sel. `\hfill` bahkan bisa ditempatkan di antara item dalam sel untuk memaksanya menjauh dan menempel ke "dinding sel". Kolom bawaan `IEEEeqnarray` dirancang agar penimpaan lewat `\hfill` sejauh mungkin bisa (bahkan untuk sel mode matematika).

Perhatikan bahwa \TeX\ tidak mengizinkan tanda kurung kurawal tak berpasangan dalam argumen perintah. Jika tanda kurung diperlukan, misalnya untuk argumen suatu perintah, tanda itu harus disediakan di dalam sel itu sendiri. Misalnya,

```tex
\IEEEeqnarraydefcol{myp}{\parbox[c]{0.5in}}{}
\begin{IEEEeqnarraybox}{{myp}c}
{first\\second}&\alpha\\
&\beta%
\end{IEEEeqnarraybox}
```

mendefinisikan jenis kolom bernama "myp" yang menempatkan teks dalam `parbox` selebar 0.5 inci yang terpusat pada garis dasar sel. Perhatikan karena nama jenis kolom terdiri lebih dari satu huruf, ia harus diapit satu set tanda kurung kurawal ekstra dalam spesifikasi kolom, jika tidak akan ditafsirkan sebagai tiga kolom berdampingan "m", "y", dan "p". Selain itu, isi sel harus diapit tanda kurung kurawal agar (1) perintah `\parbox` melihat seluruh isi sebagai argumennya; dan (2) pemenggalan baris dalam `parbox` tidak ditafsirkan sebagai akhir baris perataan. Perhatikan pula bisa terjadi suatu kolom diberi sel kosong, seperti baris kedua contoh, atau saat memasukkan baris pemisah kosong. Saat itu, `\relax` akan muncul di kolom dan diperoleh sebagai argumen perintah. Karena itu, perintah dalam definisi kolom yang menerima argumen dari sel sebaiknya tidak "tersedak" jika diberi `\relax`.

¹³ Dengan demikian jenis kolom bawaan baru bisa ditambahkan tanpa merusak kode yang ada.

Untuk rujukan, definisi jenis kolom bawaan ditampilkan di sini:

```tex
% math
\IEEEeqnarraydefcol{l}{$\IEEEeqnarraymathstyle}{$\hfil}
\IEEEeqnarraydefcol{c}{\hfil$\IEEEeqnarraymathstyle}{$\hfil}
\IEEEeqnarraydefcol{r}{\hfil$\IEEEeqnarraymathstyle}{$}
\IEEEeqnarraydefcol{L}{$\IEEEeqnarraymathstyle{}}{{}$\hfil}
\IEEEeqnarraydefcol{C}{\hfil$\IEEEeqnarraymathstyle{}}{{}$\hfil}
\IEEEeqnarraydefcol{R}{\hfil$\IEEEeqnarraymathstyle{}}{{}$}
% text
\IEEEeqnarraydefcol{s}{\IEEEeqnarraytextstyle}{\hfil}
\IEEEeqnarraydefcol{t}{\hfil\IEEEeqnarraytextstyle}{\hfil}
\IEEEeqnarraydefcol{u}{\hfil\IEEEeqnarraytextstyle}{}
% vertical rules
\IEEEeqnarraydefcol{v}{}{\vrule width\arrayrulewidth}
\IEEEeqnarraydefcol{vv}{\vrule width\arrayrulewidth\hfil}{\hfil\vrule width\arrayrulewidth}
\IEEEeqnarraydefcol{V}{}{\vrule width\arrayrulewidth\hskip\doublerulesep\vrule width\arrayrulewidth}
\IEEEeqnarraydefcol{VV}{\vrule width\arrayrulewidth\hskip\doublerulesep\vrule width\arrayrulewidth\hfil}%
{\hfil\vrule width\arrayrulewidth\hskip\doublerulesep\vrule width\arrayrulewidth}
% horizontal rules
\IEEEeqnarraydefcol{h}{}{\leaders\hrule height\arrayrulewidth\hfil}
\IEEEeqnarraydefcol{H}{}{\leaders\vbox{\hrule width\arrayrulewidth\vskip\doublerulesep\hrule width\arrayrulewidth}\hfil}
% plain
\IEEEeqnarraydefcol{x}{}{}
\IEEEeqnarraydefcol{X}{$}{$}
```

Perhatikan penyertaan perintah `\IEEEeqnarraymathstyle` dan `\IEEEeqnarraytextstyle` pada kolom matematika dan teks masing-masing. Perintah ini membolehkan pengguna mengontrol gaya semua kolom matematika dan teks. Namun, karena perubahan berlaku untuk semua kolom, pengguna harus mendefinisikan jenis kolom baru jika gaya berbeda diperlukan dalam satu perataan (atau gaya berbeda bisa ditentukan manual di tiap sel). Definisi default perintah itu adalah:

```tex
\newcommand{\IEEEeqnarraymathstyle}{\displaystyle}
\newcommand{\IEEEeqnarraytextstyle}{\relax}
```

yang membuat kolom teks memakai gaya apa pun yang berlaku saat perataan dimulai dan gaya matematika default berupa display style, tetapi bisa diubah dengan mudah. Misalnya,

```tex
\begin{IEEEeqnarray}[\renewcommand{\IEEEeqnarraymathstyle}{\scriptstyle}]{rCl}
```

akan menghasilkan kolom matematika bergaya *script style*.

Kolom yang berkaitan dengan garis vertikal dan horizontal akan dibahas di Apendiks F-K karena biasanya hanya dipakai saat membuat tabel.

Kolom "x" dan "X" adalah kolom teks dan matematika kosong dasar tanpa kontrol format atau gaya tambahan.

### C. Mendefinisikan Jenis Glue

Jenis glue pemisah kolom baru didefinisikan dengan perintah:

```tex
\IEEEeqnarraydefcolsep{colsep_id}{def}
```

Argumen `colsep_id` memuat nomor penentu glue pemisah kolom yang hanya boleh berupa angka. Nama jenis glue yang berbeda harus memiliki nilai numerik berbeda. (Jangan terlalu kreatif—"007" identik dengan "7".) Penentu glue kolom buatan pengguna bisa didefinisikan ulang kapan saja tanpa peringatan atau galat. Argumen `def` memuat lebar jenis glue tersebut. Lebar bisa ditentukan sebagai nilai absolut maupun perintah panjang acuan:

```tex
\IEEEeqnarraydefcolsep{9}{10pt}
\IEEEeqnarraydefcolsep{11}{2\tabcolsep}
```

Lebar glue tidak dievaluasi saat didefinisikan, melainkan setiap kali ia benar-benar dirujuk sebagai penentu kolom `IEEEeqnarray`. Dengan demikian, pada definisi kedua di atas, jika `\tabcolsep` diubah setelah jenis glue didefinisikan, nilai yang diperbarui lah yang dipakai.

Panjang karet juga diizinkan. Fakta bahwa glue pemusat "+" bernilai diketahui bisa dimanfaatkan untuk efek menarik. Misalnya,

```tex
\IEEEeqnarraydefcolsep{17}{200pt minus 200pt}
```

akan menghasilkan glue pemisah kolom yang selalu 1/5 lebar jarak dari sisi persamaan ke ujung kolom teks utama. Dan, tentu saja, "+" bisa dipakai seperlunya untuk menghasilkan kelompok persamaan yang jaraknya sama seperti `\align` pada `amsmath`:

```tex
\begin{IEEEeqnarray}{Rl+Rl+Rl}
```

### D. Contoh Sederhana Pemakaian

Contoh pada Bagian IX bisa diterapkan dengan `IEEEeqnarray` sebagai:

```tex
\begin{IEEEeqnarray}{rCl}
Z&=&x_1 + x_2 + x_3 + x_4 + x_5 + x_6\IEEEnonumber\\
&&+\:a + b%
\end{IEEEeqnarray}
```

Seperti tampil pada Tabel IV, jenis kolom "C" adalah kolom matematika terpusat dengan empty ords (`{}`) di kedua sisinya. Jadi, tidak perlu menaruh empty ord di sekitar tanda sama dengan. Sama seperti `eqnarray`, tanda `&` memisahkan sel kolom dan menjadi tempat glue pemisah antarkolom muncul (ketika tidak nol). Perhatikan keberadaan `%` di akhir baris kedua. \TeX\ tidak mengabaikan spasi yang muncul sebelum perintah atau pembatas kolom `&`, tetapi mengabaikan yang muncul setelahnya. Kebanyakan implementasi perataan \LaTeX\ melindungi pengguna dari perilaku ini dengan membuang semua spasi sebelum `&`, `\\`, dan `\end`. Keluarga `IEEEeqnarray` **tidak** melakukan itu! Jadi, penting mencegah spasi (termasuk spasi tersirat di akhir baris) muncul sebelum perintah semacam itu kecuali memang diinginkan. Curigalah masalah ini jika ada pergeseran tak bisa dijelaskan di dalam kolom. Pada contoh itu, spasi tak diinginkan bukan masalah karena spasi akhir diabaikan dalam mode matematika. Namun, akan menjadi masalah jika kolom memakai mode teks.

Alternatifnya, bisa dipakai bentuk dua kolom:

```tex
\begin{IEEEeqnarray}{Rl}
Z=&x_1 + x_2 + x_3 + x_4 + x_5 + x_6\IEEEnonumber\\
&+\:a + b%
\end{IEEEeqnarray}
```

### E. Penomoran Persamaan

Seperti `eqnarray`, `IEEEeqnarray` memiliki "bentuk bintang", `IEEEeqnarray*`, yang secara default tidak menempatkan nomor persamaan di akhir tiap baris. Perilaku default tiap baris bisa ditimpa dengan menempatkan perintah `\IEEEyesnumber` atau `\IEEEnonumber` seperlunya pada kolom terakhir. `IEEEeqnarray` juga menyediakan `\IEEEyessubnumber` dan `\IEEEnosubnumber` yang bisa dipakai untuk mengaktifkan atau menonaktifkan nomor subpersamaan untuk baris tertentu. Untuk mendukung fitur ini, IEEEtran mendefinisikan penghitung `IEEEsubequation` sendiri (diatur ulang bersama perubahan `equation`) dan perintah `\theIEEEsubequation`.¹⁴

Mulai versi 1.8 IEEEtran, bentuk bintang `\IEEEyesnumber*`, `\IEEEnonumber*`, `\IEEEyessubnumber*`, dan `\IEEEnosubnumber*` tersedia yang bertahan lintas baris sampai dibatalkan perintah bintang lain. Perilaku baris individual berikutnya bisa ditimpa secara selektif dengan bentuk non-bintang seperlunya.

Meskipun ada empat perintah penomoran, berguna untuk diingat bahwa hanya ada tiga mode penomoran `IEEEeqnarray`:

1. Tidak menampilkan apa-apa dan tidak mengubah penghitung (`\IEEEnonumber`);
2. Menaikkan penghitung persamaan dan menampilkan nomor persamaan tanpa bagian subpersamaan (`\IEEEyesnumber`);
3. Menaikkan penghitung subpersamaan dan menampilkan nomor persamaan dengan nomor subpersamaan (`\IEEEyessubnumber`).

`\IEEEnosubnumber` sebenarnya tidak terlalu diperlukan dan perilakunya mirip `\IEEEyesnumber`, hanya saja yang pertama tidak juga mengaktifkan penomoran persamaan jika belum aktif (dan tidak mengubah sifat penomoran baris saat ini jika penomoran persamaan mati).

Secara umum, hanya satu perintah penomoran yang sebaiknya dipakai per baris. Khususnya, mencampur perintah yes dan no pada satu baris bisa menghasilkan operasi tak diinginkan. Namun, pengecualian penting adalah kombinasi `\IEEEyesnumber\IEEEyessubnumber` yang sangat berguna untuk memulai urutan subpersamaan baru. Misalnya,

```tex
\begin{IEEEeqnarray}{c}
x1\IEEEyesnumber\IEEEyessubnumber*\\
x2\\
x3\IEEEyesnumber\IEEEyessubnumber\label{eqn:expl}\\
x4\\
x5\IEEEyesnumber*\\
x6
\end{IEEEeqnarray}
```

menghasilkan:

```text
x1  (8a)
x2  (8b)
x3  (9a)
x4  (9b)
x5  (10)
x6  (11)
```

¹⁴ Yang sebenarnya ditampilkan adalah perintah `\theIEEEsubequationdis`.

Perintah `\IEEEyesnumber` menaikkan penghitung persamaan dari apa yang seharusnya menjadi baris subpersamaan, mengatur ulang penghitung subpersamaan, dan mematikan penomoran subpersamaan. `\IEEEyessubnumber` berikutnya lalu menaikkan penghitung subpersamaan satu dan mengaktifkan kembali penomoran subpersamaan.¹⁵

Perhatikan label untuk (sub)persamaan apa pun harus ditempatkan setelah perintah kontrol penomoran apa pun karena, sebelum itu, label akan merujuk ke nomor persamaan yang akan dipakai seandainya tidak ada perintah kontrol penomoran.

Perlu diketahui bahwa `\IEEEeqnarray`, seperti `eqnarray`, akan, jika persamaan cukup panjang, menimpa nomor persamaan tanpa peringatan!¹⁶ Untuk kasus itu, pengguna bisa menyisipkan perintah `\IEEEeqnarraynumspace` di akhir baris (setelah `\IEEEyessubnumber` jika dipakai) yang akan menyisipkan spasi selebar nomor persamaan yang ditampilkan:

```tex
··· + x_z \IEEEyessubnumber\IEEEeqnarraynumspace\\
```

Sebagai hasilnya, seluruh persamaan banyak baris akan bergeser sedikit ke kiri. IEEE sering melakukan hal yang sama di jurnalnya saat menghadapi situasi ini. Jika terjadi *overfull hbox*, baris persamaan yang bersalah harus dibagi lebih lanjut.

¹⁵ Memanggil hanya `\IEEEyessubnumber` setelah baris nomor persamaan normal akan menghasilkan urutan seperti 14, 14a. IEEE biasanya tidak memakai nomor persamaan normal yang diikuti subpersamaan yang membawa nomor dasar yang sama, tetapi kemampuan itu tersedia jika diperlukan. Versi IEEEtran sebelum v1.8 berbeda di sini karena otomatis menaikkan nomor persamaan pada pemanggilan "pertama" `\IEEEyessubnumber` sehingga tidak memiliki tingkat fleksibilitas ini.

¹⁶ Perilaku ini sangat sulit dihindari jika baris persamaan harus tetap terpusat terlepas dari lebar nomor persamaan—apalagi mempertimbangkan pertanyaan subjektif tentang seberapa dekat itu terlalu dekat untuk tiap keadaan!

### F. Spasi Vertikal Ekstra dan Pemenggalan Halaman

Seperti `eqnarray`, perintah `\\` dari `IEEEeqnarray` mendukung bentuk bintang yang mencegah pemenggalan halaman pada baris itu serta argumen opsional spasi vertikal ekstra:

```tex
&+\:a + b\\*[5pt]
```

Pembaca diingatkan dari Bagian IX bahwa `amsmath` akan mengonfigurasi \LaTeX\ untuk melarang pemenggalan halaman di dalam persamaan banyak baris—termasuk yang dibuat oleh `IEEEeqnarray` karena ia juga mematuhi nilai `\interdisplaylinepenalty`.

Juga seperti `eqnarray`, `IEEEeqnarray` biasanya menempatkan sedikit spasi ekstra (sebagaimana ditentukan panjang `\jot`) antarbaris untuk "membuka" persamaan serta mencegah simbol besar terlalu dekat dengan baris di atasnya.

### G. IEEEeqnarraybox

`\IEEEeqnarray` tidak cocok untuk menghasilkan struktur seperti matriks dan tabel karena ia harus memiliki akses eksklusif ke kolom teks utama dan tidak bisa bersarang di struktur lain. Untuk aplikasi itu disediakan perintah `\IEEEeqnarraybox`. `\IEEEeqnarraybox` berbeda dari `\IEEEeqnarray` dalam hal:

1. seluruh isi dibungkus dalam kotak sehingga bisa bersarang di struktur display atau perataan lain (seperti `\equation`, `\IEEEeqnarray`, atau `\IEEEeqnarraybox` lain). Perhatikan bahwa, seperti semua struktur kotak, pemenggalan halaman tidak diizinkan antarbaris `\IEEEeqnarraybox`;
2. glue default pada ujung luar kolom pertama dan terakhir adalah 0 pt ("-"), bukan glue pemusat "+" seperti pada `\IEEEeqnarray`;
3. tidak disediakan kolom nomor persamaan otomatis (tersembunyi);
4. bentuk bintang `\IEEEeqnarraybox*` mematikan spasi vertikal `\jot` ekstra setelah tiap baris;
5. `\IEEEeqnarrayboxdecl` adalah kontrol global.

Ada dua subbentuk: `\IEEEeqnarrayboxm` untuk dipakai di dalam mode matematika dan mirip `\array`; serta `\IEEEeqnarrayboxt` untuk dipakai di dalam mode teks dan mirip `\tabular`. Jika dipanggil lewat `\IEEEeqnarraybox`, mode matematika/teks saat ini terdeteksi otomatis dan subbentuk yang tepat dipilih otomatis. Karena itu, `\IEEEeqnarraybox` bisa menggantikan `\array` maupun `\tabular`.

Sintaks `\IEEEeqnarraybox` mirip `\IEEEeqnarray`, tetapi dengan dua argumen opsional tambahan:

```tex
\begin{IEEEeqnarraybox}[decl][pos][width]{cols}
...
\end{IEEEeqnarraybox}
```

Argumen `pos` bisa berupa `t`, `c`, atau `b` untuk mengontrol posisi vertikal kotak relatif terhadap garis dasar saat ini: `t` di baris atas; `c` di tengah;¹⁷ `b` di baris bawah. Default adalah `b`.

Argumen `width` menentukan lebar kotak. **Peringatan:** jika lebar ditentukan, harus ada satu atau lebih panjang karet pada penentu glue antarkolom (seperti "*" atau "+") agar kotak bisa diatur ukurannya. Jika tidak ada glue semacam itu, atau glue yang diberikan tidak cukup meregang/menyusut, kotak tidak bisa disesuaikan dengan lebar dan galeri *underfull* atau *overfull hbox* akan terjadi. Jika argumen lebar tidak diberikan, kotak akan memakai lebar alaminya (dan pemakaian glue antarkolom karet tidak diperlukan).

`\IEEEeqnarraybox` memakai penentu dan definisi jenis kolom serta glue yang sama dengan `\IEEEeqnarray`.

¹⁷ Pemusatan sebenarnya dilakukan sepanjang "sumbu matematika" (tidak persis pada garis dasar teks, tetapi sangat dekat). Banyak pengguna \LaTeX\ tidak menyadari perbedaan kecil ini.

### H. Spasi Baris dalam \LaTeX

Sebelum membahas aspek lanjutan kontrol spasi vertikal dalam keluarga `IEEEeqnarray`, penting meninjau detail algoritma spasi baris \LaTeX. Biasanya garis dasar dipisah sejumlah yang diberikan panjang `\baselineskip`. Pada setiap perubahan ukuran font, `\baselineskip` diatur ulang ke nilai default untuk ukuran font itu (dikalikan `\baselinestretch`). Lalu nilai `\baselineskip` disimpan ke variabel panjang `\normalbaselineskip` (agar nilai normal bisa dirujuk kemudian meskipun `\baselineskip` diubah pengguna). Namun, jika bagian atas suatu baris pernah lebih dekat daripada `\lineskiplimit` ke bawah baris di atasnya, pemakaian `\baselineskip` ditangguhkan dan spasi `\lineskip` ditempatkan di antara kedua baris.¹⁸

Sistem ini bekerja baik untuk teks. Namun, untuk matematika, yang simbolnya memiliki rentang tinggi dan kedalaman jauh lebih besar, biasanya lebih baik menambahkan terus sejumlah spasi tetap ekstra (`\jot`) seperti disebut Apendiks F-F.

Saat keluarga `IEEEeqnarray` dimuat, panjang perintah baru didefinisikan, `\IEEEnormaljot`, yang menyimpan nilai nominal `\jot`,¹⁹ sehingga selalu bisa dirujuk meskipun nilai lain sedang dipakai.

Di awal `\IEEEeqnarray`/box, tetapi sebelum kontrol lokal maupun global, inisialisasi berikut terjadi:

```tex
\lineskip=0pt
\lineskiplimit=0pt
\baselineskip=\normalbaselineskip
\jot=\IEEEnormaljot
```

Dengan demikian, `\baselineskip` ditetapkan ke nilai normal untuk font saat ini, `\jot` dikembalikan ke nilai nominal, dan sistem `\lineskiplimit` dinonaktifkan.²⁰

Sistem ini dirancang untuk memudahkan struktur `\IEEEeqnarraybox` bersarang serta membantu mencegah pengguna menemui perilaku spasi yang seolah tak bisa dikontrol (mis. "Bagaimana cara menghilangkan spasi yang tidak diinginkan itu?!").

¹⁸ Di dalam `IEEEtran.cls`, `\lineskiplimit` dan `\lineskip` adalah nol—jika sesuatu terlalu dekat, menjadi tanggung jawab pengguna memperbaikinya tanpa IEEEtran menebak-nebak maksud penulis.

¹⁹ Di dalam `IEEEtran.cls`, nilai nominal `\jot` adalah 25% dari `\baselineskip` font normalsize.

²⁰ Selama baris tidak boleh memiliki tinggi negatif.

### I. Sistem Strut IEEEeqnarray

Saat membuat tabel, terutama tabel dengan garis vertikal, spasi vertikal antarbaris umumnya tidak diinginkan karena spasi itu akan menangguhkan definisi sel kolom dan "memotong" garis vertikal yang ada. Meski demikian, harus ada cara menjaga baris tetap terpisah cukup jauh. Untuk mengatasi ini, perintah `IEEEeqnarray`/box menyediakan sistem terintegrasi untuk mengelola *struts*²¹ yang terkandung dalam kolom tersembunyi di ujung kanan tiap struktur `IEEEeqnarray`/box.

Strut pada tiap baris akan ditetapkan ke tinggi dan kedalaman strut default. Biasanya tinggi dan kedalaman default diinisialisasi nol, sehingga strut secara efektif tidak ada. Pengguna bisa menetapkan nilai default lewat:

```tex
\IEEEeqnarraystrutsize{height}{depth}[decl]
```

yang bisa ditempatkan dalam kontrol lokal maupun global. Argumen opsional untuk perintah yang dijalankan sebelum evaluasi argumen tinggi dan kedalaman. Dengan demikian,

```tex
\IEEEeqnarraystrutsize{0.5\baselineskip}{}[\large]
```

menetapkan tinggi strut default setengah `\baselineskip` yang dipakai font ukuran large, meskipun `\baselineskip` (dan/atau ukuran font) saat ini berbeda. Perintah dalam argumen opsional terkandung dalam lingkungannya sendiri agar tidak berpengaruh di luar perintah `\IEEEeqnarraystrutsize`. Untuk meniru perilaku `\baselineskip`, tinggi dan kedalaman strut yang biasanya disarankan berturut-turut 70% dan 30% dari `\normalbaselineskip`.²² `\IEEEeqnarraystrutsize` akan mengasumsikan nilai-nilai itu jika argumen tinggi dan/atau kedalamannya dikosongkan. Misalnya, pada contoh sebelumnya kedalaman strut akan ditetapkan 30% dari `\normalbaselineskip` untuk ukuran font large.

Ada juga perintah:

```tex
\IEEEeqnarraystrutsizeadd{height}{depth}[decl]
```

yang menambah nilai strut default saat ini dan bisa dipakai mirip parameter `\extrarowheight` dari paket `array.sty`. Argumen kosong dianggap 0 pt.

`\IEEEeqnarraystrutsize` dan `\IEEEeqnarraystrutsizeadd` juga bisa dipakai di akhir kolom terakhir untuk mengubah ukuran strut pada baris tertentu (nilai default baris lain tidak terpengaruh).

Selain itu ada:

```tex
\IEEEstrut[height][depth][decl]
```

yang menghasilkan sebuah strut. Ini bisa dipakai kapan pun strut "manual" diperlukan—bahkan di luar lingkungan `IEEEeqnarray`/box. Jika argumen tinggi atau kedalaman tidak diberikan (atau kosong), nilainya dianggap seperti pada `\IEEEeqnarraystrutsize`.

Untuk keperluan diagnostik (melihat apakah objek baris melebihi tinggi strut), perintah `\IEEEvisiblestrutstrue` bisa ditempatkan bersama kontrol `IEEEeqnarray`/box atau `\IEEEstrut` untuk membuat strut terlihat.

Saat memakai `\IEEEeqnarraybox` untuk menghasilkan tabel yang memuat garis vertikal, biasanya diinginkan mematikan sistem `\baselineskip` dan beralih ke spasi strut murni. Urutan perintah berikut, ditempatkan dalam kontrol lokal atau global, melakukan itu:

```tex
\IEEEeqnarraystrutsize{0.7\normalbaselineskip}{0.3\normalbaselineskip}[\relax]
\setlength{\baselineskip}{0pt}%
\setlength{\lineskip}{0pt}%
\setlength{\lineskiplimit}{0pt}%
\setlength{\jot}{0pt}%
```

Perhatikan pemakaian "%" untuk mencegah akhir baris yang diakhiri tanda kurung kurawal ditafsirkan sebagai spasi tak diinginkan. Karena seringnya urutan ini diperlukan, keluarga `IEEEeqnarray` menyediakan perintah `\IEEEeqnarraystrutmode` yang melakukan hal yang sama.

²¹ "Struts" adalah garis vertikal selebar nol, tetapi dengan tinggi terbatas.

²² Ini bukan `\baselineskip` normalsize, melainkan `\baselineskip` normal untuk ukuran font saat ini.

### J. Menimpa Jenis Kolom

Di dalam satu baris, satu atau lebih jenis kolom bisa ditimpa dengan menempatkan perintah

```tex
\IEEEeqnarraymulticol{num_cols}{col_type}{text}
```

sebagai perintah **pertama** dalam satu sel. Perintah ini adalah padanan `IEEEeqnarray` dari `\multicolumn`. Argumen pertama adalah jumlah kolom yang ditimpa (memotong glue antarkolom seperlunya). Argumen kedua adalah penentu jenis kolom yang dipakai. Argumen ketiga memuat teks sel. Argumen ketiga harus diapit satu set tanda kurung kurawal ekstra jika jenis kolom akan menerimanya sebagai argumen—seperti pada jenis kolom `parbox` "myp" pada contoh sebelumnya (Apendiks F-B).

Ada juga perintah `\IEEEeqnarrayomit` yang,saat dipakai sebagai perintah pertama dalam sel, menangguhkan pemakaian jenis kolom normal untuk sel itu. Ini agak seperti versi cepat dari `\IEEEeqnarraymulticol{1}{x}{}`.

Pengguna diingatkan untuk tidak memakai perintah seperti ini (mis. `\multicolumn`) yang dirancang untuk lingkungan perataan lain.²³

²³ Mereka yang akrab dengan \TeX\ mungkin tertarik bahwa `\omit`, `\span`, dan `\multispan` dari \TeX\ sebaiknya bekerja di `\IEEEeqnarraybox`, tetapi tidak di `\IEEEeqnarray` karena perlunya melacak pemakaian kolom dengan penghitung tersembunyi pada yang terakhir.

### K. Jenis Kolom Bawaan untuk Garis

Beberapa jenis kolom bawaan menghasilkan garis vertikal atau horizontal. Perhatikan bahwa dalam keluarga `IEEEeqnarray`, garis dideklarasikan dan diperlakukan sebagai jenis kolom biasa—mereka tidak disembunyikan. Meskipun pendekatan ini bisa menambah jumlah kolom yang harus dilacak pengguna, terutama saat membuat tabel, ia menawarkan fleksibilitas besar dengan membolehkan pengguna menimpa atau memanipulasi jenis kolom apa pun (termasuk yang menghasilkan garis) kapan saja.

Semua jenis kolom garis bawaan memakai panjang `\arrayrulewidth` untuk menentukan ketebalan garis dan `\doublerulesep` untuk jarak garis ganda.

Jenis kolom "v" menghasilkan garis vertikal, "vv" menghasilkan dua garis vertikal berdampingan yang tampak sebagai satu garis dengan ketebalan dua kali normal. "V" menghasilkan garis vertikal ganda dengan jarak `\doublerulesep` di antara keduanya. "VV" menghasilkan dua garis vertikal ganda berdampingan yang tampak seperti tiga garis vertikal, dengan garis tengah dua kali lebih tebal dari yang lain. Memungkinkan "menggeser" jenis "vv" dan "VV" dengan menempatkan spaser di dalam kolomnya—dengan demikian bisa dipakai untuk menghasilkan dua garis vertikal tunggal maupun ganda dengan jarak yang bisa diatur.

Jenis "h" dan "H" menghasilkan garis horizontal tunggal dan ganda. Jenis garis horizontal biasanya tidak dipakai dalam spesifikasi kolom, melainkan dengan perintah `\IEEEeqnarraymulticol` untuk menggambar garis horizontal melintasi satu atau lebih kolom.

Perhatikan bahwa perintah garis dari lingkungan perataan lain mungkin tidak bekerja dengan benar di dalam keluarga `IEEEeqnarray` yang menyediakan caranya sendiri. Khususnya, `\cline` benar-benar tidak kompatibel—pengguna sebaiknya memakai `\IEEEeqnarraymulticol{num_cols}{h}{}`. Namun, `\vline` dan `\hline` sebaiknya bekerja—kecuali paket \LaTeX\ lain mendefinisikan ulangnya dengan cara yang tidak kompatibel. Keluarga `IEEEeqnarray` menyediakan versi `\vline` sendiri:

```tex
\IEEEeqnarrayvrule[rule_thickness]
```

yang menghasilkan garis vertikal dari atas ke bawah sel tanpa menimpa jenis kolom. Argumen opsional menentukan ketebalan garis yang secara default `\arrayrulewidth` jika tidak diberikan.

Perintah baris `IEEEeqnarray` (dibahas di bagian berikutnya) menyediakan beberapa alternatif `\hline`.

### L. Perintah Baris

Keluarga `IEEEeqnarray` memiliki beberapa perintah untuk menghasilkan baris khusus yang membentang semua kolom. Kecuali dinyatakan lain, perintah yang dijelaskan di sini harus dikeluarkan sebagai perintah **pertama** pada baris tersebut.

Untuk menghasilkan baris spaser yang memakai sistem strut, gunakan:

```tex
\IEEEeqnarrayseprow[height][decl]
```

Argumen pertama menentukan tinggi baris strut; jika dikosongkan, nilai default 0.25\normalbaselineskip yang dipakai. Argumen opsional kedua untuk perintah yang dijalankan sebelum evaluasi argumen pertama, seperti pada `\IEEEeqnarraystrutsize`. `\IEEEeqnarrayseprow` tidak mengganggu definisi kolom, sehingga tidak memotong garis vertikal. Jika penghentian definisi kolom diinginkan, pakai bentuk pemotong yang menimpa semua jenis kolom pada seluruh baris:

```tex
\IEEEeqnarrayseprowcut[height][decl]
```

Untuk menghasilkan baris garis horizontal, gunakan:

```tex
\IEEEeqnarrayrulerow[rule_thickness]
```

yang akan menimpa semua definisi kolom dengan definisi yang menghasilkan garis horizontal. Jika ketebalan opsional tidak ditentukan, nilai `\arrayrulewidth` dipakai.

Untuk menghasilkan baris garis ganda, gunakan:

```tex
\IEEEeqnarraydblrulerow[rule_thickness][spacing]
```

yang menghasilkan baris garis, baris pemisah (non-pemotong), lalu baris garis lagi. Jika ketebalan opsional tidak ditentukan, nilai `\arrayrulewidth` dipakai untuk tiap baris garis. Jika jarak pemisah opsional tidak ditentukan, nilai `\doublerulesep` dipakai. Ada juga bentuk pemotong:

```tex
\IEEEeqnarraydblrulerowcut[rule_thickness][spacing]
```

yang bekerja sama, hanya saja baris pemisah menimpa semua definisi kolom. (Kolom garis vertikal tidak akan muncul di dalam baris garis ganda yang dihasilkan perintah ini.)

### M. Perintah \TeX\ Bertingkat Rendah yang Berguna

Meskipun pemakaian perintah \TeX\ bertingkat rendah umumnya tidak disukai dalam \LaTeX, beberapa di antaranya terlalu berguna untuk diabaikan.

`\phantom{}` menghasilkan kotak tak terlihat dengan lebar, tinggi, dan kedalaman isinya, tetapi isinya sendiri tidak muncul di keluaran. Ada juga bentuk `\hphantom{}` dan `\vphantom{}` yang masing-masing hanya mempertahankan lebar isi, atau tinggi dan kedalamannya. Sebagai contoh, perhatikan catatan kaki di bawah Tabel V. Tabel itu dibuat dengan perintah `\IEEEeqnarraybox`. Catatan kakinya sebenarnya terkandung dalam dua baris terakhir tabel. Perhatikan bagaimana sisi kiri catatan kaki sejajar, meskipun yang pertama memiliki simbol bintang superscript. Alasan baris kedua sejajar adalah karena di sisi kirinya memakai phantom horizontal dari simbol yang sama:

```tex
\hphantom{\textsuperscript{*}}
```

Phantom vertikal bisa dipakai untuk menyamakan tinggi baris atau spasi—misalnya agar matriks muat dalam kurung berukuran sama meskipun satu memuat simbol "tinggi" dan yang lain tidak.

Kebalikan dari `\hphantom{}` adalah `\rlap{}` yang menampilkan isinya, tetapi dengan lebar nol. Ada pula `\llap{}` yang melakukan hal sama, tetapi objek yang dikandung muncul tepat di kiri titik yang diberikan, bukan setelahnya seperti `\rlap`. Misalnya, perhatikan judul kolom "Width" pertama pada Tabel V. Kata "Width" terpusat terlepas dari tanda bintangnya. Itu karena lebar bintang dinolkan:

```tex
Width\rlap{\textsuperscript{*}}
```

Padanan vertikal `\rlap` adalah `\smash{}` yang mengurangi tinggi dan kedalaman tampak isinya menjadi nol. (`\raisebox{0pt}[0pt][0pt]{}` dari \LaTeX\ melakukan kurang lebih sama dan juga menyediakan offset vertikal yang bisa diatur.) `\smash` bisa dipakai ketika ruang sudah disiapkan untuk suatu objek, tetapi \LaTeX\ tidak "tahu" dan akan mengalokasikan spasi vertikal tambahan yang tidak diinginkan. Salah satu kegunaan baik `smash` adalah untuk objek tabel yang "diselipkan" ke baris tersembunyi bertinggi nol, atau ke baris yang tingginya tidak lebih dari benda "pendek" seperti garis horizontal di kolom lain.

Perintah \TeX\ `\noalign{}` bisa dipakai dalam keluarga `IEEEeqnarray` untuk menyuntikkan teks yang berada di luar struktur perataan. Misalnya,

```tex
\begin{IEEEeqnarray}{rCl}
A_1&=&7\IEEEyesnumber\IEEEyessubnumber\\
A_2&=&b+1\IEEEyessubnumber\\
\noalign{\noindent and\vspace{\jot}}A_3&=&d+2\IEEEyessubnumber%
\end{IEEEeqnarray}
```

menghasilkan:

```text
A1 = 7   (12a)
A2 = b + 1  (12b)
and
A3 = d + 2  (12c)
```

Saat dipakai, `\noalign` harus menjadi perintah pertama dalam baris—bahkan sebelum `\IEEEeqnarraymulticol`, `\IEEEeqnarrayomit`, atau perintah baris.

Perlu diingat pemakaian `\noalign` yang benar bisa rumit. Ada tiga masalah potensial. (1) Ingat bahwa `\noalign` menempatkan isinya di luar perataan. Jadi, kontrol spasi baris perintah `IEEEeqnarray` tidak berlaku. Pengguna mungkin harus menambah `\baselineskip` dan/atau `\jot` secara manual seperlunya (seperti dilakukan pada contoh sebelumnya). (2) Selain itu, `\noalign` tidak otomatis menempatkan isinya dalam kotak. Namun, material yang tidak sejajar harus ditempatkan dalam kotak horizontal ketika berada di dalam kotak vertikal yang dihasilkan perintah `\IEEEeqnarraybox`. Karena itu, saat memakai `\noalign` di dalam `\IEEEeqnarraybox`, pastikan membungkusnya dengan `\hbox{}`:

```tex
\noalign{\hbox{and therefore}}
```

(3) Terakhir, mungkin ada masalah terkait kemudahan pemenggalan halaman di sekitar baris `\noalign`. Ini hanya masalah pada `\IEEEeqnarray` karena pemenggalan halaman tidak bisa terjadi di dalam kotak yang dihasilkan `\IEEEeqnarraybox`. Jika perlu, kemauan pemenggalan halaman bisa diubah dengan memasukkan `\pagebreak` atau `\nopagebreak`, dll., di akhir isi `\noalign`.

### N. Contoh Pemakaian Lebih Praktis

Pemakaian `IEEEeqnarray` agak rumit. Namun, setelah blok bangunan dan konsep inti dipahami, pengguna mungkin merasa lebih mudah memakai keluarga `IEEEeqnarray` untuk hampir setiap situasi perataan daripada harus mengingat semua antarmuka dan perilaku unik dari banyak alat berbeda.

Beberapa contoh "dunia nyata" akan ditunjukkan.

**1) Struktur Cases IEEEeqnarray:** Struktur cases bisa diperoleh dengan `\IEEEeqnarraybox`:

```text
|x| = { x, untuk x ≥ 0
      -x, untuk x < 0   (13)
```

yang dihasilkan dengan kode:

```tex
\begin{equation}
\setlength{\nulldelimiterspace}{0pt}
|x|=\left\{\begin{IEEEeqnarraybox}[\relax][c]{l's}
x,&for $x \geq 0$\\
-x,&for $x < 0$%
\end{IEEEeqnarraybox}\right.
\end{equation}
```

Perhatikan pemakaian spasi `\quad` (1 em) besar sebelum pernyataan kondisional. Mengnolkan `\nulldelimiterspace`, yang opsional, menghilangkan lebar kurung penutup tak terlihat `\right.` agar bagian persamaan yang terlihat terpusat sempurna.²⁵

Perhatikan kedua cabang berbagi satu nomor persamaan. Jika nomor persamaan (sub) diinginkan untuk tiap cabang, solusi yang lebih disukai adalah memakai paket `cases.sty` seperti dibahas Bagian IX-A. Namun, memungkinkan membangunnya dengan `\IEEEeqnarray`—meskipun memerlukan kerja ekstra dan beberapa trik. Misalnya,

```text
|x| = { x, untuk x ≥ 0  (14a)
      -x, untuk x < 0   (14b)
```

dihasilkan dengan kode:

```tex
\begin{IEEEeqnarray}[\setlength{\nulldelimiterspace}
{0pt}]{rl's}
&x,&for $x \geq 0$\IEEEyesnumber\IEEEyessubnumber\\*
[-0.625\normalbaselineskip]
\smash{|x|=\left\{\IEEEstrut[3\jot][3\jot]\right.}&&
\nonumber\\*[-0.625\normalbaselineskip]
&-x,&for $x < 0$\IEEEyessubnumber
\end{IEEEeqnarray}
```

Baris tengah tersembunyi dipakai untuk menampung sisi kiri persamaan. Agar baris itu tidak mengubah spasi antara kedua cabang, tingginya harus di-*smash* dan spasi baris ekstra (yang terdiri dari `\baselineskip` ditambah `\jot`, yang normalnya 0.25\baselineskip untuk `IEEEtran.cls`) harus dihilangkan, setengah dari atas dan setengah dari bawah—seolah baris tengah itu tidak pernah ada. Karena kurung besar tidak bisa "melihat" tinggi cabang, ukurannya harus ditentukan manual dengan strut. Bentuk bintang perintah baris baru dipakai untuk mencegah kemungkinan pemenggalan halaman di dalam struktur.

²⁵ Lebar delimiter null biasanya hanya 1.2 pt, sehingga umumnya bisa diabaikan dengan aman.

**2) Matriks:** Matriks display mudah dibuat dengan `\IEEEeqnarraybox`:

```text
I = ( 1 0 0
      0 1 0
      0 0 1 )  (15)
```

Kode contohnya sangat sederhana:

```tex
\begin{equation}
I = \left(\begin{IEEEeqnarraybox*}[][c]{,c/c/c,}
1&0&0\\
0&1&0\\
0&0&1%
\end{IEEEeqnarraybox*}\right)
\end{equation}
```

Karena matriks contoh memiliki elemen tinggi normal, bentuk bintang `\IEEEeqnarraybox` bisa dipakai untuk mematikan komponen `\jot` ekstra pada spasi baris agar matriks lebih ringkas. Jika simbol lebih besar dipakai dalam matriks, bentuk non-bintang lebih baik. `\arraycolsep` biasanya cukup baik sebagai pemisah kolom elemen. Spasi matematika kecil ditambahkan di ujung matriks untuk memberi jarak dengan kurung yang mengapitnya.

Menarik untuk menunjukkan cara membangun matriks "kecil":²⁶

```text
S = [ 1/2 0
      0 3/4 ]  (16)
```

yang dihasilkan lewat:

```tex
\newcommand{\mysmallarraydecl}{\renewcommand{%
\IEEEeqnarraymathstyle}{\scriptscriptstyle}%
\renewcommand{\IEEEeqnarraytextstyle}{\scriptsize}%
\renewcommand{\baselinestretch}{1.1}%
\settowidth{\normalbaselineskip}{\scriptsize
\hspace{\baselinestretch\baselineskip}}%
\setlength{\baselineskip}{\normalbaselineskip}%
\setlength{\jot}{0.25\normalbaselineskip}%
\setlength{\arraycolsep}{2pt}}
%
\begin{equation}
S=\left[\begin{IEEEeqnarraybox*}[\mysmallarraydecl]
[c]{,c/c,}
1/2&0\\
0&3/4%
\end{IEEEeqnarraybox*}\right]
\end{equation}
```

Pemakaian perintah buatan pengguna `\mysmallarraydecl` untuk memuat kode pengaturan `IEEEeqnarray` menunjukkan bagaimana pengguna bisa dengan mudah membuat ulang struktur yang paling sering dipakai dengan memanfaatkan sepenuhnya konfigurasi on-the-fly keluarga `IEEEeqnarray`.

Contoh ini lebih kompleks dari perlu untuk menunjukkan beberapa teknik. Akan mudah saja menetapkan `\baselineskip` ke nilai yang diinginkan, tetapi andaikan baris matriks akan diberi jarak beberapa kali `\baselineskip` font `\scriptsize`. Makin rumit karena kebanyakan berkas class \LaTeX\ tidak mengizinkan pengguna menjalankan perintah ukuran font teks di dalam mode matematika—dan matriks itu berada di dalam persamaan. Jadi, `\scriptsize` tidak bisa dipakai langsung untuk menetapkan `\baselineskip`.

Langkah pertama adalah menetapkan gaya yang diinginkan pada kolom matematika dan teks. Lalu `\baselinestretch` disiapkan untuk dipakai seperti `\arraystretch`. Triknya adalah menjalankan `\scriptsize` di dalam `\settowidth`, yang menyimpan `\baselineskip` font `\scriptsize` yang dikali `\baselinestretch` ke dalam `\normalbaselineskip`, lalu dipakai untuk menetapkan `\baselineskip`, `\jot`, dll. Terakhir, `\arraycolsep` dikurangi agar lebih sesuai dengan font lebih kecil. Perhatikan pemakaian "%" untuk mencegah spasi tak diinginkan muncul setelah tanda kurung kurawal di akhir baris dalam `\mysmallarraydecl`.

²⁶ Penulis IEEE perlu mencatat pemakaian matriks kecil tidak disarankan karena IEEE biasanya tidak mengurangi ukuran font dalam persamaan atau mengubah baselineskip teks utama untuk mengakomodasi matematika dalam teks.

**3) Tabel:** Tabel, terutama yang memuat garis, cenderung agak lebih rumit. Tabel VI dibuat dengan kode:

```tex
\begin{table}[!t]
\centering
\caption{Network Delay as a Function of Load}
\label{table_delay}
\begin{IEEEeqnarraybox}[\IEEEeqnarraystrutmode\IEEEeqnarraystrutsizeadd{2pt}{0pt}]{x/r/Vx/r/v/r/x}
\IEEEeqnarraydblrulerowcut\\
&&&&\IEEEeqnarraymulticol{3}{t}{Average Delay}&\\
&\hfill\raisebox{-3pt}[0pt][0pt]{$\beta$}\hfill&&\IEEEeqnarraymulticol{5}{h}{}%
\IEEEeqnarraystrutsize{0pt}{0pt}\\
&&&&\hfill\lambda_{\mbox{min}}\hfill&&\hfill
\lambda_{\mbox{max\vphantom{i}}}\hfill&\IEEEeqnarraystrutsizeadd{0pt}{2pt}\\
\IEEEeqnarraydblrulerowcut\\
&1&&& 0.057&& 0.172&\\
&10&&& 0.124&& 0.536&\\
&100&&& 0.830&& 0.905\rlap{\textsuperscript{*}}&\\
\IEEEeqnarraydblrulerowcut\\
&\IEEEeqnarraymulticol{7}{s}{\scriptsize\textsuperscript{*}limited usability}%
\end{IEEEeqnarraybox}
\end{table}
```

Karena tabel ini memuat garis, langkah pertama adalah mengaktifkan mode spasi baris strut. Tinggi strut lalu ditambah beberapa poin untuk memberi ruang sedikit lebih banyak di atas huruf.²⁷ Tabel ini memakai garis horizontal pemotong dan sisi terbuka sebagaimana biasa dilakukan publikasi IEEE. Ada tiga kolom "x" ekstra yang berfungsi sebagai penampung. Kolom "x" di tiap ujung memberi cara cepat membuat garis horizontal sedikit melewati isi tabel. Kolom "x" tengah menjadi titik lampiran garis horizontal di bawah "Average Delay". Tanpa kolom ekstra itu, sisi kiri garis horizontal tersebut akan memotong garis vertikal ganda tengah.²⁸ Perhatikan bagaimana "β" diselundupkan sebagai bagian dari baris yang memuat garis horizontal. β harus di-*smash* agar tidak menambah spasi vertikal tak diinginkan. Demikian pula, strut baris itu dinonaktifkan. Selain itu, `\raisebox` dipakai, bukan `\smash`, agar β bisa diturunkan secara vertikal—jika tidak, ia akan muncul pada garis dasarnya yang terlalu tinggi untuk keperluan ini. `\hfill` di kedua sisi β mengubah perataan sel itu menjadi terpusat. Subskrip "min" dan "max" biasanya tidak akan duduk pada level sama karena huruf "i" pada min sedikit lebih tinggi daripada huruf pada "max". Untuk memperbaikinya, `\vphantom` huruf "i" ditambahkan pada "max". Karena subskrip itu duduk sangat rendah, kedalaman strut baris itu ditambah beberapa poin. Alternatifnya, huruf "i" bisa di-*smash* saja. Tanda bintang di samping "0.905" dinolkan lebarannya dengan `\rlap` agar tidak memengaruhi lebar atau perataan selnya. Contoh ini juga menunjukkan cara mengintegrasikan catatan kaki tabel ke akhir tabel tanpa bantuan paket eksternal.

²⁷ Knuth menyebut langkah ekstra ini sebagai tanda mutu.

²⁸ Sebagian orang bahkan mungkin berpendapat akan lebih baik begitu, tetapi kami ingin menunjukkan beberapa trik dalam contoh ini.

Spasi strut tidak bekerja baik untuk baris yang memuat simbol tinggi karena objek semacam itu rutin melebihi tinggi strut. Selain itu, menaikkan tinggi strut sering bukan pilihan karena (1) tinggi dan kedalaman simbol tinggi harus diukur atau ditebak; dan (2) mungkin ada baris lain dengan tinggi baris normal. Tabel VII mengilustrasikan situasi itu. Kodenya:

```tex
\begin{table}[!t]
\centering
\caption{Possible $\Omega$ Functions}
\label{table_omega}
\begin{IEEEeqnarraybox}[\IEEEeqnarraystrutmode\IEEEeqnarraystrutsizeadd{2pt}{1pt}]{v/c/v/c/v}
\IEEEeqnarrayrulerow\\
&\mbox{Range}&&\Omega(m)&\\
\IEEEeqnarraydblrulerow\\
\IEEEeqnarrayseprow[3pt]\\
&x < 0&&\Omega(m)=\sum\limits_{i=0}^{m}K^{-i}&\IEEEeqnarraystrutsize{0pt}{0pt}\\
\IEEEeqnarrayseprow[3pt]\\
\IEEEeqnarrayrulerow\\
\IEEEeqnarrayseprow[3pt]\\
&x \ge 0&&\Omega(m)=\sqrt{m}\hfill&\IEEEeqnarraystrutsize{0pt}{0pt}\\
\IEEEeqnarrayseprow[3pt]\\
\IEEEeqnarrayrulerow
\end{IEEEeqnarraybox}
\end{table}
```

Solusinya adalah memakai `\IEEEeqnarrayseprow` untuk menambah manual sejumlah spasi ekstra seperlunya. Dengan demikian, `\IEEEeqnarrayseprow` bisa melakukan untuk tabel bergaris apa yang `\jot` lakukan untuk persamaan banyak baris. Tentu saja, dengan metode ini garis dasar baris tidak lagi berjarak sama.

`\hfill` pada sel akar kuadrat adalah cara murah tetapi efektif membuat tanda sama dengan sejajar tanpa memerlukan kolom tambahan.

## Ucapan Terima Kasih

Penulis ingin berterima kasih kepada Ken Rawson, Kevin Lisankie, Kimberly Sperka, Steve Wareham, Patrick Kellenberger, Laura Hyslop, dan Cathy Cardon dari IEEE atas bantuan dan dukungan mereka dalam mewujudkan karya ini. Pengetahuan dan karya sebelumnya dari pakar \TeX\ seperti Donald Arseneau, Fred Bartlett, David Carlisle, Tony Liu, Frank Mittelbach, Piet van Oostrum, Roland Winkler, dan Mark Wooding sangat berperan dalam mengembangkan keluarga perintah `IEEEeqnarray` yang kompleks. Penulis juga berterima kasih kepada Peter Wilson dan Donald Arseneau yang mengizinkan penyertaan perintah `\@ifmtarg` mereka.

Akhirnya, karya ini mungkin tidak terwujud tanpa upaya pengembang IEEEtran sebelumnya: Gerry Murray, Silvano Balemi, Jon Dixion, Peter Nüchter, dan Juergen von Hagen. Karya mereka masih hidup sampai batas tertentu di dalam IEEEtran.

## Daftar Pustaka

1. (2015, Jul) Situs web IEEE. [Online]. Tersedia: http://www.ieee.org/
2. M. Shell. (2015, Aug) Paket `IEEEtran.cls`. [Online]. Tersedia: http://www.ctan.org/pkg/ieeetran
3. ——. (2015, Jul) Halaman utama IEEEtran. [Online]. Tersedia: http://www.michaelshell.org/tex/ieeetran/
4. H. Kopka dan P. W. Daly, *Guide to \LaTeX*, ed. ke-4. Harlow, England: Addison-Wesley, 2003.
5. T. Oetiker, H. Partl, I. Hyna, dan E. Schlegl. (2015, Jul) *The not so short introduction to \LaTeX\ 2ε*. [Online]. Tersedia: http://www.ctan.org/pkg/lshort
6. S. M. Moser. (2013, Aug) *How to Typeset Equations in \LaTeX*. [Online]. Tersedia: http://moser.cm.nctu.edu.tw/manuals.html#eqlatex
7. R. Fairbairns. (2014, Jun) *The \TeX\ FAQ*. [Online]. Tersedia: http://www.tex.ac.uk/
8. M. Sharpe. (2015, Jul) Paket `newtx`. [Online]. Tersedia: http://www.ctan.org/pkg/newtx
9. (2015, Jul) Font matematika profesional Mathtime. Personal \TeX, Inc. [Online]. Tersedia: http://www.pctex.com/mtpro2.html
10. D. Carlisle dan F. Mittelbach. (2015, Apr) Paket `bm`. [Online]. Tersedia: http://www.ctan.org/pkg/bm
11. (2013, Jan) Paket `amsmath`. The American Mathematical Society. [Online]. Tersedia: http://www.ctan.org/pkg/amsmath
12. S. Pakin. (2009, Apr) Paket `IEEEconf.cls`. [Online]. Tersedia: http://www.ctan.org/pkg/ieeeconf
13. J. D. McCauley, J. Goldberg, dan A. Sommerfeldt. (2011, Des) Paket `endfloat`. [Online]. Tersedia: http://www.ctan.org/pkg/endfloat
14. H. Oberdiek. (2012, Mei) Paket `ifpdf`. [Online]. Tersedia: http://www.ctan.org/pkg/ifpdf
15. A. Gefen, "Simulations of foot stability during gait characteristic of ankle dorsiflexor weakness in the elderly," IEEE Trans. Neural Syst. Rehab. Eng., vol. 9, no. 4, hlm. 333–337, Des 2001.
16. D. Arseneau. (2015, Mar) Paket `cite`. [Online]. Tersedia: http://www.ctan.org/pkg/cite
17. M. D. Wooding. (1999, Mar) Paket MDW tools. [Online]. Tersedia: http://www.ctan.org/pkg/mdwtools
18. D. Arseneau. (2010, Feb) Paket `cases`. [Online]. Tersedia: http://www.ctan.org/pkg/cases
19. S. Tolušis dan V. Statulevičius. (2013, Okt) Paket `stfloats`. [Online]. Tersedia: http://www.ctan.org/pkg/stfloats
20. D. Carlisle. (2015, Apr) Paket dalam bundle 'graphics'. grfguide.pdf. [Online]. Tersedia: http://www.ctan.org/pkg/graphics
21. K. Reckdahl. (2006, Jan) *Using imported graphics in \LaTeX\ 2ε*. [Online]. Tersedia: http://www.ctan.org/pkg/epslatex
22. C. Barratt, M. C. Grant, dan D. Carlisle. (1998, Mei) Paket `psfrag`. [Online]. Tersedia: http://www.ctan.org/pkg/psfrag
23. S. D. Cochran. (2005, Jul) Paket `subfigure`. [Online]. Tersedia: http://www.ctan.org/pkg/subfigure
24. S. D. Cochran, V. Karen-Pahlav, Z. Mehran, dan V. Khalighi. (2005, Jul) Paket `subfig`. [Online]. Tersedia: http://www.ctan.org/pkg/subfig
25. A. Sommerfeldt. (2013, Mei) Paket `subcaption`. [Online]. Tersedia: http://www.ctan.org/pkg/subcaption
26. P. Williams dan R. Brito. (2009, Agu) Paket `algorithmic`. [Online]. Tersedia: http://www.ctan.org/pkg/algorithms

---

*Catatan penerjemah: seluruh isi teknis, perintah, dan contoh kode di atas diterjemahkan dari dokumentasi resmi IEEEtran di bawah Lisensi Publik Proyek \LaTeX\ (LPPL) versi 1.3. Terjemahan ini tidak menggantikan dokumentasi asli dan tidak membentuk bagian dari spesifikasi resmi IEEE.*


