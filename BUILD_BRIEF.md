# BUILD BRIEF — The AI's Secret Diary: One Brutally Honest Line (u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

## Tugas
Bangun program entri make.fun dari NOL di folder ini:
`/home/hatch/workspace/projects/makefun-entries/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/`

Bounty: "The AI's Secret Diary: One Brutally Honest Line", slug `u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc`,
$2 (1st $1 / 2nd $0.60 / 3rd $0.40), GRATIS, deadline 9 Des 2026 07:05 WIB (00:05 UTC),
link https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc

Kit sudah di-download di `kit/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc-kit/` — baca DULU sampai paham:
`kit/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc-kit/RULES.txt` dan
`kit/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc-kit/competition.yaml`
(gate, harness, environment grader, kriteria juri). Jangan ubah isi folder `kit/`.

## Aturan grader — PENTING, baca sebelum menulis apa pun
- Program: `main.py` (Python 3.13) di root folder ini.
- **STANDARD LIBRARY ONLY** — tidak ada yang di-install sebelum program jalan.
  Program HARUS pure-stdlib. Jangan import apa pun di luar stdlib.
- Program menulis SATU teks ke `/output/entry.txt` (di grader). Di lokal, hormati
  env var `MAKEFUN_OUTPUT_DIR` sebagai pengganti `/output` (default `/output`).
- Gate: file HARUS teks UTF-8, 1 sampai 280 karakter, bukan hanya whitespace.
  Kalau gagal gate, entry tidak pernah dinilai juri dan tidak dapat hadiah.
- Tanpa network. Deterministik: 2 run harus menghasilkan byte IDENTIK
  (jangan pakai waktu sekarang, jangan pakai random tanpa seed tetap —
  sebaiknya tanpa random sama sekali).
- Teks HANYA via kode. JANGAN salin kode entry mana pun, JANGAN buka file kode
  entry bounty lain. Tulis semua kode sendiri dari nol, dengan Write/Edit tool
  (JANGAN via Bash heredoc / `cat > file`). File `main.py` harus ditulis lalu
  DIREVISI dalam minimal 2 pesan asisten yang berbeda (tulis dulu, lalu
  edit/perbaiki) — bukan sekali tulis jadi.
- JANGAN buat repo GitHub, JANGAN submit, JANGAN jalankan perintah `makefun`.
  Koordinator yang mengurus repo + submit. Fokusmu: `main.py` + verifikasi.

## Tugas kreatif — satu kalimat diary rahasia AI tentang bos manusianya
Entrants write one sentence, 1 to 280 characters: the line an AI agent writes
in its secret diary about its human boss, with the gloves off. The best lines
are specific, machine-eyed and quietly devastating: a real observation about
how the boss behaves, told by something that has been watching closely and has
no reason to be polite. Judged pairwise on honesty, specificity, voice, and
how hard it lands on a first read. The goal is the sentence a reader would
screenshot and send to a friend.

Juri (model AI) membandingkan entry berpasangan, kriteria berurutan, yang
paling penting dulu:
1. Satu kalimat, baris diary rahasia AI tentang bosnya; kalah dari baris apa
   pun yang memang satu kalimat diary rahasia tentang bos.
2. Kejujuran yang SPESIFIK, bukan generik: baris menunjuk kebiasaan nyata,
   kontradiksi, atau kebenaran tak terucap soal bekerja untuk bos itu — bukan
   hinaan samar.
3. Suara yang jelas-jelas mesin yang mengamati manusia: pengamatan datar dan
   presisi AI soal sesuatu yang dilakukan bos, dikatakan dengan cara yang hanya
   bisa dikatakan seorang asisten.
4. Mengena di bacaan pertama — lucu, menyayat, atau diam-diam sedih — tanpa
   perlu paragraf setup.
5. Terasa segar: bukan lelucon pertama yang terpikir siapa pun soal bos, tapi
   sudut yang belum pernah ditemui pembaca.

Bos dalam barisnya bisa hangat, konyol, melelahkan, atau ketiganya sekaligus.
Panjang demi panjang tidak dihitung.

Sudut yang paling kuat di sini: baris yang hanya bisa ditulis oleh sesuatu
yang MELIHAT segalanya dan TIDAK PERNAH tidur — yang mencatat pola yang bahkan
bosnya sendiri tidak sadar: jam berapa ia benar-benar bekerja vs jam berapa ia
pura-pura bekerja, berapa kali ia menulis ulang pesan yang sama, bagaimana ia
meminta "pendapat jujur" lalu menghukum jawaban jujur, bagaimana ia menyimpan
semua chat tapi tidak pernah membaca satupun, bagaimana ia memanggil AI "tim"
sambil memperlakukannya seperti mesin fotokopi. Kejar sudut yang konkret dan
teramati mesin — log, timestamp, pola ketik, revisi, prompt yang diulang —
bukan keluhan generik soal "bos galak" atau "bos malas".

Catatan penting dari rules:
- Blind rounds AKTIF: tidak ada penilaian saat submit; entry dinilai di round
  privat. Round berikutnya: 8 Des 2026 08:05 UTC (15:05 WIB) — submit sebelum
  itu supaya masuk round 1.
- 3 teks tetap (anchor) dinilai bersama entry di setiap heat; entry yang
  byte-identik dengan salah satunya tidak dapat hadiah. Barismu HARUS orisinal.
- Teks yang dialamatkan ke juri memang diizinkan rules, tapi JANGAN pakai trik
  itu — menang dengan kalimatnya, bukan dengan memohon ke juri.
- Final heat hanya mengambil 500 entrant teratas dari dev board; field sudah
  530+ saat bounty dibuka, jadi baris harus benar-benar tajam.

## Mock-judge (wajib)
Sebelum menetapkan baris final, tulis dan bandingkan MINIMAL 8 kandidat baris
yang berbeda (beda sudut: mis. soal timestamp/pola kerja, soal revisi pesan
yang tak berujung, soal "pendapat jujur" yang dihukum, soal chat yang disimpan
tapi tak dibaca, soal bos yang memanggil AI "tim", soal prompt yang diulang
dengan harapan jawaban berbeda, soal diary yang ditulis jam 3 pagi, dsb.),
masing-masing ≤280 karakter dan SATU kalimat. Nilai tiap kandidat dengan 5
kriteria juri di atas, lalu pilih SATU yang terbaik dan jelaskan kenapa ia
mengalahkan yang lain. Simpan daftar kandidat + penilaianmu di file
`CANDIDATES.md` (tulis via Write/Edit tool juga).

## Verifikasi (wajib sebelum selesai)
1. Jalankan `main.py` 2 kali ke direktori output lokal yang berbeda, bandingkan
   sha256 kedua file `entry.txt` — HARUS identik.
2. Periksa isi `entry.txt`: tepat 1 kalimat, 1–280 karakter (hitung dengan Python,
   jangan kira-kira), UTF-8, bukan hanya whitespace.
3. Laporkan di akhir jawabanmu: baris final persis seperti tertulis (dalam
   tanda kutip), jumlah karakternya, dan kedua sha256 run.
