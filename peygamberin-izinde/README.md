# Peygamberin İzinde: otomatik bölüm üretimi

YouTube @1peygamberinizinde, kanal kimliği `UCxxTsqyjt970c8GD7FSxrrg`. 3 günde bir yatay (16:9) animasyon bölümü.
Bu klasör, depodaki Dualarla Gel dosyalarından bağımsızdır; onlara dokunulmaz.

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
- Kapakta `KAPAK=dict(ust=..., alt='Hayatı', not_=..., svg=...)`; svg x 40-450, y 200-660 arasına çizilir.
