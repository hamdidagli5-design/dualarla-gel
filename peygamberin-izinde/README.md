# Peygamberin İzinde: otomatik bölüm üretimi

YouTube @1peygamberinizinde, kanal kimliği `UCxxTsqyjt970c8GD7FSxrrg`. 3 günde bir yatay (16:9) animasyon bölümü.

- `seri.json`: bölüm sırası ve durumları. Sıradaki bölüm: `durum` alanı `bekliyor` olan ilk kayıt.
- `bolumler/NN_ad.py`: bölümün metni ve sahneleri. Örnek: `02_idris.py`.
- `sistem/`: çizim ve ses hattı. `videolar/`: yayınlanan mp4 ve kapaklar.

## Komutlar
    python3 sistem/uret.py metin bolumler/NN_ad.py          # seslendirilecek metin + karakter sayısı
    python3 sistem/uret.py kare  bolumler/NN_ad.py CIKTI    # kontrol.jpg
    python3 sistem/uret.py video bolumler/NN_ad.py SES CIKTI NN_Ad   # resimli bölümde ~15 dk: arka planda çalıştır, bitmesini bekle; mp4 + jpg kapak (mp4 95 MB'ı geçmemeli, GitHub sınırı)
ElevenLabs sesi (Ömür, `eleven_v4`): mp3 inince `creative_transcribe_audio` ile kelime saatleri alınır, `transcripts[0].words` bir JSON'a yazılıp komutun sonuna eklenir: `... NN_Ad KELIME.json`. `sistem/nefes.py` cümle aralarına nefes ekler.
Render yarıda kesilirse aynı komutu tekrar çalıştır; biten parçaları atlar.
Hizalama "SUPHELI" derse ses metinle uyuşmuyordur: video yayınlanmaz.

## Bölüm yazma kuralları
- Seslendirme metni en çok **1800 karakter** (ElevenLabs Starter, ayda 30.000 hak: ses + kelime dökümü bölüm başına ~2.400 hak; üretimden önce en az 2.500 hak kalmış olmalı, yoksa üretme ve bildir). 24-28 sahne.
- Akış: merak uyandıran giriş, "Kimdi bu peygamber?", ayetlerle hayatı, bugüne ders, yorum sorusu, dua, sıradaki bölüm, abone çağrısı.
- Her sahne resimli ve hareketli olur (aşağıdaki "Görsel dil"). Düz arka planlı eski `V` sahnesi yeni bölümlerde kullanılmaz. Örnek bölüm: `05_salih.py`.
- Peygamberlerin yüzü ya da insan sureti çizilmez; nesne, ışık ve yazı kullanılır.
- Ayet meali Diyanet mealinden, sure ve ayet numarasıyla; her ayet en az iki kaynaktan doğrulanır.
- Kur'an ve sahih hadis dışındaki her bilgi "rivayete göre" / "tefsirlerde" diye anılır. Doğrulanamayan bilgi yazılmaz. İhtilafta "Doğrusunu Allah bilir".
- Hz. Muhammed için "Peygamber Efendimiz"; diğerleri için "Hz.".
- `alt` cümleleri kısa olsun, her biri nokta, soru işareti ya da iki nokta ile bitsin. "..." ve parantez kullanma.
- Ayet/hadis kartında tırnak içindeki cümle `alt` listesinin son öğesi olur, önünde `pil` başlık bulunur.
- Kapak: `KAPAK=dict(ust='Hz. X’in', alt='Hayatı', not_='kısa merak sorusu, en çok 28 harf')`. Sahne `sistem/arka/NN.jpg` dosyasından gelir (NN bölüm numarası); yoksa `genel.jpg` kullanılır ve bildirimde söylenir. Sorunun cevabı videoda olmalı.

## Görsel dil (kullanıcı isteği, 24.12.2026: daha çok görsel, daha çok kamera açısı, her bölüm bir öncekinden iyi)
- Sahne: `Y([R('resim',bas,son,...),...],[altyazı],[yazılar])`. `R` tek kamera çekimidir; alanları `sistem/kit.py` içinde anlatılır. Resimler `sistem/resim/`, kaynak 16:9.
- Bölüm başına en az **14 farklı resim** ve 30-38 çekim. **Geçişler göz yormaz** (kullanıcı isteği): her çekim en az ~3 saniye, yumuşak geçiş, sakin hareket (`SAKIN` katsayısı), bölüm başına en çok 3 yumuşak şimşek. Aynı resim tekrar kullanılacaksa başka kadraj, yön ve ışıkla.
- Açılar sırayla değişsin: kuş bakışı, yerden yukarı, tepeden dik, yakın plan, uzak genel plan, içeriden dışarı, tünelde ilerleme. Art arda iki çekim aynı yöne gitmesin.
- Hareketin anlamı olsun: yaklaşma = gerilim, uzaklaşma = yalnızlık/sonuç, yükselme = umut, sarsıntı ve şimşek yalnız azap anında. Dua ve ayet sahnesi sakin kalır.
- Derinlik (`der`,`nok`) resme göre verilir; öndeki nesne `nok` ile işaretlenir. Merkez yakınlığa göre kenardan taşmamalı (yakınlık z ise merkez 0.5/z ile 1-0.5/z arasında).
- Ayet kartı altta (y=760) durur, resmin konusunu kapatmaz. Büyük yazı bölüm başına en çok 7 kez.
- Resim tarzı: sinematik yağlı boya, altın ve lacivert, hacimli ışık; insan, yüz, heykel, yazı yok. Üretim: ücretsiz Gemini uygulaması (yerleşik tarayıcı). Bulutta resim üretilemiyorsa `sistem/resim/` ve `sistem/arka/` içindeki uygun resimler yeni kadrajlarla kullanılır.
- `kare` çıktısında her çekime bak; `video` bitince farklı saniyelerden kareleri de kontrol et.
- Her bölümden sonra `analiz.md` içine "bir sonrakinde geliştirilecek" diye bir satır yaz ve sonrakinde uygula.

## Rakip analizi, başlık ve açıklama (her bölümde, metni yazmadan önce)
1. **Aranan ifade:** YouTube önerilerine bak: `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=tr&q=hz nuh` ve `q=nuh peygamber` (tarayıcıyla). Öneriler arama hacmi vermez; sayı uydurma.
2. **Rakipler:** YouTube'da "hz X hayatı" araması (bulut tarayıcı; olmazsa WebSearch). İlk 10-15 sonuçta başlık, kanal, izlenme, yaş ve süreyi not et. Ham izlenmeye değil, videonun kendi kanalının olağan izlenmesini kaç kat aştığına ve yeni videolara ağırlık ver. İlk 3 videonun açıklamasının ilk iki satırına bak.
3. **Aktar:** tutan açıyı ve kalıbı al, cümleyi kopyalama. Tutan açı zayıf rivayete ya da korku/abartıya dayanıyorsa kullanma. Başlıkta vaat edilen şey videoda mutlaka geçsin.
4. **Başlık:** en çok aranan ifade başta aynen ("Hz. Nuh'un Hayatı ve Kıssası"), sonra `|` ve merak uyandıran doğru bir ifade. En çok 100, ideal 60-80 karakter; önemli kısım ilk 45 karakterde. Tamamı büyük harf olmaz.
5. **Açıklama:** ilk cümlede aranan ifade; "Bu videoda" altında 3-4 madde; Kaynaklar satırı (rivayetler ayrıca belirtilir); sıradaki bölüm; abone daveti; 3 etiket. tags: 6-8 gerçek arama ifadesi.
6. **Öğren:** Metricool'dan önceki bölümlerin izlenmesine bak; tutan kalıbı sürdür. Seçimi ve nedenini `analiz.md` dosyasına 3 satırla ekle.
