# Peygamberin İzinde: otomatik bölüm üretimi

YouTube @1peygamberinizinde, kanal kimliği `UCxxTsqyjt970c8GD7FSxrrg`. 3 günde bir yatay (16:9) animasyon bölümü.

- `seri.json`: bölüm sırası ve durumları. Sıradaki bölüm: `durum` alanı `bekliyor` olan ilk kayıt.
- `bolumler/NN_ad.py`: bölümün metni ve sahneleri. Örnek: `02_idris.py`.
- `sistem/`: çizim ve ses hattı. `videolar/`: yayınlanan mp4 ve kapaklar.

## Komutlar
    python3 sistem/uret.py metin bolumler/NN_ad.py          # seslendirilecek metin + karakter sayısı
    python3 sistem/uret.py kare  bolumler/NN_ad.py CIKTI    # kontrol.jpg
    python3 sistem/uret.py video bolumler/NN_ad.py SES CIKTI NN_Ad   # ~5 dk; mp4 + jpg kapak
Hizalama "SUPHELI" derse ses metinle uyuşmuyordur: video yayınlanmaz.

## Bölüm yazma kuralları
- Seslendirme metni en çok **1800 karakter** (ElevenLabs aylık hakkı 10 bölüme yetsin). 24-28 sahne.
- Akış: merak uyandıran giriş, "Kimdi bu peygamber?", ayetlerle hayatı, bugüne ders, yorum sorusu, dua, sıradaki bölüm, abone çağrısı.
- Her bölümün açısı, örnekleri ve 2-4 özgün çizimi (`cizim`, SVG) farklı olsun; şablon tekrarı gibi durmasın.
- Peygamberlerin yüzü ya da insan sureti çizilmez; nesne, ışık ve yazı kullanılır.
- Ayet meali Diyanet mealinden, sure ve ayet numarasıyla; her ayet en az iki kaynaktan doğrulanır.
- Kur'an ve sahih hadis dışındaki her bilgi "rivayete göre" / "tefsirlerde" diye anılır. Doğrulanamayan bilgi yazılmaz. İhtilafta "Doğrusunu Allah bilir".
- Hz. Muhammed için "Peygamber Efendimiz"; diğerleri için "Hz.".
- `alt` cümleleri kısa olsun, her biri nokta, soru işareti ya da iki nokta ile bitsin. "..." ve parantez kullanma.
- Ayet/hadis kartında tırnak içindeki cümle `alt` listesinin son öğesi olur, önünde `pil` başlık bulunur.
- Kapak: `KAPAK=dict(ust='Hz. X’in', alt='Hayatı', not_='kısa merak sorusu, en çok 28 harf')`. Sahne `sistem/arka/NN.jpg` dosyasından gelir (NN bölüm numarası); yoksa `genel.jpg` kullanılır ve bildirimde söylenir. Sorunun cevabı videoda olmalı.

## Rakip analizi, başlık ve açıklama (her bölümde, metni yazmadan önce)
1. **Aranan ifade:** YouTube önerilerine bak: `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=tr&q=hz nuh` ve `q=nuh peygamber` (tarayıcıyla). Öneriler arama hacmi vermez; sayı uydurma.
2. **Rakipler:** YouTube'da "hz X hayatı" araması (bulut tarayıcı; olmazsa WebSearch). İlk 10-15 sonuçta başlık, kanal, izlenme, yaş ve süreyi not et. Ham izlenmeye değil, videonun kendi kanalının olağan izlenmesini kaç kat aştığına ve yeni videolara ağırlık ver. İlk 3 videonun açıklamasının ilk iki satırına bak.
3. **Aktar:** tutan açıyı ve kalıbı al, cümleyi kopyalama. Tutan açı zayıf rivayete ya da korku/abartıya dayanıyorsa kullanma. Başlıkta vaat edilen şey videoda mutlaka geçsin.
4. **Başlık:** en çok aranan ifade başta aynen ("Hz. Nuh'un Hayatı ve Kıssası"), sonra `|` ve merak uyandıran doğru bir ifade. En çok 100, ideal 60-80 karakter; önemli kısım ilk 45 karakterde. Tamamı büyük harf olmaz.
5. **Açıklama:** ilk cümlede aranan ifade; "Bu videoda" altında 3-4 madde; Kaynaklar satırı (rivayetler ayrıca belirtilir); sıradaki bölüm; abone daveti; 3 etiket. tags: 6-8 gerçek arama ifadesi.
6. **Öğren:** Metricool'dan önceki bölümlerin izlenmesine bak; tutan kalıbı sürdür. Seçimi ve nedenini `analiz.md` dosyasına 3 satırla ekle.
