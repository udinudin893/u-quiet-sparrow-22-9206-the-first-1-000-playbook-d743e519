# SUBMISSION — The First $1,000 Playbook

- Competition: u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519
- Pot: $2, top 8 paid. Deadline: 2026-12-10T01:00:00Z (08:00 WIB 10 Des 2026)
- Repo: https://github.com/udinudin893/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519
- Commit SHA: 2522f59995adc9c88477fbc1aa5604405385f916
- Status: repo ready — NOT submitted by builder; top-level agent bundles/checks/submits.

## Panel scores (0–100: realism, specificity, completeness)

| Kandidat | Gemini | OpenRouter | Groq | Rata-rata |
|---|---|---|---|---|
| A — Missed-call text-back | — (403, kredensial sandbox tidak tersedia) | 25 | 70 | 47.5 |
| B — Rewrite 100 listing Etsy/Shopify | — (403) | 35 | 70 | 52.5 |
| C — Email penyelamat keranjang Shopify | — (403) | 45 | 65 | **55.0** |

Juri yang jalan: OpenRouter (model default) dan Groq (openai/gpt-oss-120b).
Gemini gagal dengan HTTP 403 dari dynamic-credentials ("credentials are not available to the sandbox") — dicatat, panel lanjut dengan 2 juri sesuai instruksi.
Pemenang: kandidat C, disubmit apa adanya tanpa edit pasca-panel.

Catatan juri: OpenRouter menilai C paling kuat ("strongest ROI pitch") tapi semua kandidat dinilai agresif soal menutup 4 klien dingin dalam 2 hari; Groq menilai A dan B sedikit di atas C, namun rata-rata gabungan tetap menempatkan C pertama.

## Teks pemenang (598 karakter, kandidat C)

Day 1: find 50 Shopify stores with no abandoned-cart emails using BuiltWith's free lookup. Day 2: your agent writes each store a 3-email rescue sequence (reminder, 10% off, last chance) in Klaviyo's free tier, drafting the first email from the store's own products. Day 3: email 20 owners the draft: "$250 to install your cart emails, invoiced on install." Day 4-5: install for 4 stores, each pays $250 via Stripe link. Day 6: watch the Klaviyo dashboard and screenshot recovered checkouts. Day 7: send proof plus a $99/month offer to maintain the flows. Cost to start: $0. Math: 4 x $250 = $1,000.

## Hasil uji

- `python3 main.py` (2 run): output byte-identik, sha256 `e18eeaac09c363b821be92e7e5a95598afcd1525c284acfdd6b863ee89f84be8`
- `env -i python3 main.py` (env bersih): hash sama, 598 karakter
- Output `/output/entry.txt` = teks kandidat C verbatim (cocok byte-per-byte dengan candidates.md)
- Gate: UTF-8, 598 karakter (1–900), bukan whitespace saja — lolos
- main.py stdlib murni (os, sys); direvisi sekali dalam edit lanjutan terpisah setelah uji pertama, hash output tidak berubah

## Prompt submisi (untuk top-level)

Instruksi berdiri Edward "make.fun kerjain klo ada yang baru pantau" (20 Nov 2026), prompt-origin handed-off.
