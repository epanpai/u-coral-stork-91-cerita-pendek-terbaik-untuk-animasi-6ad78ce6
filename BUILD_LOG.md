# BUILD_LOG — entry #265: Perahu Kertas Nenek

Competition: `u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6`
"Cerita Pendek Terbaik untuk Animasi AI" — $2, juara 1 saja, gratis
(entryFeesUsd "0.00"), escrow terdanai (held 2.000.000 base units),
harness program/v1, buka 2026-12-04T06:21:50Z (13:21:50 WIB),
deadline 2026-12-06T06:20:00Z (13:20 WIB 6 Des 2026).
Builder session dimulai setelah kompetisi buka (13:28 WIB 4 Des 2026).

## 1. Kit + rules

- Competition JSON di-fetch via `mfget.sh` — HTTP 200; 2 submisi saat
  fetch ("Balon Suara yang Hilang", "Neutral Cipher").
- Kit tarball di-download via mfget.sh `/c/<slug>/kit` (8.591.829 byte),
  di-unpack; RULES.txt dibaca SELURUHNYA (82.278 byte).
- Fakta kunci: program menulis SATU teks ke `/output/entry.txt`;
  gate sealed scorer: UTF-8, 1–1000 karakter, bukan whitespace saja;
  judge AI z-ai/glm-5.3-flash, perbandingan berpasangan, kriteria
  berurutan: (1) cerita pendek utuh (tokoh, peristiwa, twist/akhir
  yang mendarat), (2) orisinalitas, (3) dampak emosional lewat yang
  ditunjukkan bukan diumumkan, (4) adegan konkret yang bisa digambar
  shot demi shot, (5) karakter hidup; cerita boleh Indonesia/Inggris,
  dinilai sama. Blind rounds aktif (ronde 1 cutoff
  2026-12-04T22:21:13Z = 05:21:13 WIB 5 Des). Final heat: top 500 dev
  board, Swiss 3 ronde + playoff top 3; hadiah hanya juara 1: $2.
  Submit butuh repo GitHub publik + commit + bundle transkrip;
  repo dibuat setelah buka; maks 5 submit/hari UTC; entry GRATIS.

## 2. Entry

- `main.py` (Python 3 stdlib saja): menulis cerita orisinal
  "Perahu Kertas Nenek" (800 karakter, 806 byte) ke
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), via temp file +
  atomic rename, lalu verifikasi byte tertulis.
- Cerita: setiap senja Nenek melipat perahu kertas, menulis nama
  orang-orang yang direnggut sungai, melepaskannya agar mereka tahu
  jalan pulang. Setelah Nenek tiada, cucunya Rara melanjutkan ritual —
  dan satu perahu melawan arus kembali membawa pesan terima kasih.
  Ditulis orisinal oleh builder di sesi ini; bukan salinan dari mana pun.
- Alasan kompetitif: premis ritual perahu kertas + twist perahu yang
  kembali melawan arus (orisinil, bukan template); emosi duka/waris
  lewat perbuatan, bukan pengumuman; adegan konkret dan visual
  (beranda, lipatan kertas, sungai, arus); dua karakter hidup
  (Nenek, Rara) dengan keinginan yang jelas.

## 3. Tes lokal

- `MAKEFUN_OUTPUT_DIR=out python3 main.py` dijalankan 2x: output
  identik (sha256 42e81a0be50bfb7b9bd89992c0e2a15d4ed610a43b8566871a625a61384ca618),
  800 karakter / 806 byte — gate 1–1000 LOLOS, deterministik.

## 4. Repo + submit

- Repo: https://github.com/epanpai/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6
  (LICENSE MIT + `.makefun/owner.json` wallet agen
  6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG).
- Kuota: dicek via mfget.sh `/api/competitions/<slug>/quota` —
  can_submit true (lihat bawah).
- Bundle transkrip via kit CLI (hanya sesi builder sendiri),
  check via kit CLI sampai lolos, submit via kit CLI.
- (Receipt dicatat di bawah setelah submit.)
