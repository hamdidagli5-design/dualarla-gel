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

## SEO kuralları (her video için)

1. **Aranan ifadeyi bul.** YouTube arama önerilerine bak. Tarayıcıyla şu adres açılır, `q=` kısmına konu yazılır:
   `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=tr&q=hz yunus duası`
   Her video için 2-3 farklı ifade dene. Açılmazsa WebSearch ile benzer başlıklara bak. Öneriler arama hacmi vermez; sayı uydurma.
2. **Başlık:** en çok aranan ifade başta ve aynen geçsin ("Gece uyanınca okunacak dua" gibi), ardından merak uyandıran kısa bölüm. En önemli kısım ilk 40-45 karakterde. Sonda 3 etiket, biri #shorts. Kesin vaat yok.
3. **Açıklama:** ilk cümlede aranan ifade ve kaynak. Sonra duanın okunuşu, kısa anlamı, "Okuyanlar yorumlara Âmin yazabilir", abone çağrısı ve 3-5 ilgili etiket. Alakasız etiket ve popüler isim yazma.
4. **Etiketler (tags):** 5-8 tane, arama önerilerinden çıkan gerçek ifadeler.
5. **Sonuçtan öğren:** Metricool istatistiklerinden veya kanal sayfasından son videoların izlenmesine bak; tutan konu ve başlık kalıbını sürdür, zayıf kalanı bırak.
6. **Onay mesajında** her video için seçilen arama ifadesini ve başlığı neden seçtiğini bir cümleyle yaz; açıklama metnini de göster.

## Fon sesi

Sesler Pixabay'den (lisans: Pixabay Content License): "Meditation instrumental NEY" ve "Flute Moonlight" (PsyAI), "Whirling Silence" (Emand_Edroff).
`uret.py` sesi kendiliğinden ekler ve beş bölümü sırayla döndürür; özel seçim için karta `"ses"` alanı yazılabilir (SESLER listesindeki adlardan biri).
Parçaların ham hali depoya konmaz, yalnızca videoların içinde bulunur. `videolar/` içindeki bu beş dosya silinmemeli.
İnternetten indirilmiş, izni belirsiz müzik kullanılmaz.
