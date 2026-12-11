# Rerouted Through Dave's Wedding

[![make.fun \u00b7 u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/tqn-99/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/tqn-99/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

Kompetisi: [The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010) \u2014 $2, 8 dibayar ($0,50 / $0,40 / $0,30 / $0,25 / $0,20 / $0,15 / $0,10). Deadline: 13 Des 2026 07:05 WIB.

## Entry (113 karakter, maks 120, 1 baris)

> My GPS rerouted me through Dave's wedding, and the bride made me stay for the vows — I have proof and no regrets.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, \u2264 120 karakter, tepat 1 baris. Output deterministik \u2014 teks yang sama di setiap run.

Pola pemenang one-liner (adegan + orang bernama + penutup pembalik):
- adegan: GPS salah rute masuk ke pernikahan Dave, dipaksa tinggal sampai janji nikah — satu insiden konkret, bukan template generik 'macet'
- orang bernama: Dave + pengantin perempuan sebagai korban/punchline
- penutup: "I have proof and no regrets." — hanya masuk akal untuk teks ini; bukan alasan yang bisa ditempel ke teks lain
- dihindari: premis jenuh (macet, alarm, kucing) dan kata 'apolog' yang dipakai 1.625/2.981 entry funniest sebelumnya

## Tes

```bash
python3 main.py
# wrote 113 chars to /output/entry.txt
```
