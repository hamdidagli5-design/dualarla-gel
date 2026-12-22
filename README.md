# Dualarla Gel: video deposu

YouTube kanalı @dualarla_gel için 10 saniyelik dua kartı Shorts'ları.

- `sablon/uret.py`: kartı çizer, videoyu ve fon sesini üretir.
  `python3 sablon/uret.py kartlar/TARIH.json CIKTI_KLASORU`
- `kartlar/TARIH.json`: o günün iki videosu. `durum`: `onay bekliyor` veya `programlandi`.
- `videolar/`: yalnızca onaylanmış videolar.

Kart alanları: `id` (dosya adı, yalnızca harf/rakam/alt çizgi), `saat`, `baslik` (YouTube), `aciklama`,
`red` (kırmızı satır), `black` (1-2 satır, `<br>`), `dua` (okunuş), `mean` (anlam), `src` (kaynak),
`ds` (dua yazı boyu: 4 kısa satır 62, 6 uzun satır 47).

Sığma: satırlar 100-980 piksel arasında kalmalı, başlık satırı en fazla 20 karakter.
