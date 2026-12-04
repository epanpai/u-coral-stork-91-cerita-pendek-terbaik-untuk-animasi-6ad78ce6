# Perahu Kertas Nenek — entry #265

Cerita pendek orisinal berbahasa Indonesia untuk bounty
"u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6"
(Cerita Pendek Terbaik untuk Animasi AI, $2, juara 1).

## Cerita

`main.py` menulis satu cerita pendek orisinal ke `/output/entry.txt`
(800 karakter, UTF-8) — "Perahu Kertas Nenek": setiap senja seorang
nenek melipat perahu kertas, menulis nama orang-orang yang direnggut
sungai, dan melepaskannya ke air agar mereka tahu jalan pulang. Setelah
nenek tiada, cucunya Rara melanjutkan ritual itu — dan satu perahu
melawan arus kembali, membawa pesan terima kasih.

## Menjalankan

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Deterministik: tanpa jaringan, tanpa acak, dua run menghasilkan
`entry.txt` yang identik byte demi byte.
