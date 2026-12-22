from kit import *
kalem='''<rect x="90" y="60" width="720" height="400" rx="16" fill="#f8ecd6"/><rect x="60" y="44" width="780" height="40" rx="20" fill="#d9b878"/><rect x="60" y="436" width="780" height="40" rx="20" fill="#d9b878"/>
<path id="yz" data-ciz="3.2" d="M170 200 q30-70 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 M170 330 q30-70 60 0 t60 0 t60 0 t60 0 t60 0" fill="none"/><path data-ciz="2.06" d="M170 200 q30-70 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#16224a" stroke-width="11" stroke-linecap="round"/><path data-ciz="1.14" data-bas="2.06" d="M170 330 q30-70 60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#16224a" stroke-width="11" stroke-linecap="round"/>
<g data-yol="yz"><path d="M0 0 L16-52 L150-240 L186-214 L52-26 Z" fill="#c98a2b"/><path d="M0 0 L16-52 L52-26 Z" fill="#16224a"/></g>'''
igne='''<path d="M60 130 Q450 70 840 130 L840 430 Q450 490 60 430 Z" fill="#1f8f5a"/><path d="M60 280 Q450 340 840 280 L840 430 Q450 490 60 430 Z" fill="#177349"/>
<path id="dk" data-ciz="3.6" d="M110 285 L790 285" stroke="none" fill="none"/><path data-ciz="3.6" d="M110 285 L790 285" stroke="#f0ae36" stroke-width="12" fill="none"/>
<path d="M130 285 h660" stroke="#1b8152" stroke-width="16" stroke-dasharray="16 34" fill="none"/>
<g data-yol="dk"><path d="M0 0 L150-120 L162-106 Z" fill="#e9eef7"/><circle cx="148" cy="-108" r="5" fill="#16224a"/></g>'''

kat=''.join(f'<path d="M{450-r} 500 A{r} {r} 0 0 1 {450+r} 500" fill="none" stroke="{"#f0ae36" if n==4 else "#6f86c4"}" stroke-width="{16 if n==4 else 6}"/>' for n,r in enumerate(range(100,450,55),1))+'<circle cx="450" cy="235" r="22" fill="#fff3d6"/><circle cx="450" cy="235" r="44" fill="#f0ae36" opacity=".28"/>'
ETIKET='HZ. İDRİS'
KAPAK=dict(ust='Hz. İdris’in',alt='Hayatı',not_='İlk kalem · İlk terzi')
S=[
V(["Kur'an, onun adını yalnızca iki yerde anar."],[pil('SADECE İKİ YERDE','blue',C,170),pil('Meryem Suresi, 56','cream',620,480,.8,54),pil('Enbiyâ Suresi, 85','cream',1300,480,1.6,54)]),
V(["Ama hakkında öyle bir cümle söyler ki:","“Biz onu yüce bir yere yükselttik.”"],[pil('TEK BİR CÜMLE','blue',C,170),K('Biz onu *yüce_bir_yere yükselttik.','Meryem Suresi, 57')],1),
V(["Kimdi bu peygamber?","Ve bu yükseliş, bugün bize ne söylüyor?"],[B('?',fs=400)]),
V(["Hz. İdris aleyhisselam."],[B('HZ. İDRİS')],1),
V(["Âlimlerin çoğuna göre Hz. Âdem'den sonra, Hz. Nuh'tan önce yaşadı."],[pil('İKİ PEYGAMBER ARASINDA','blue',C,170),pil('HZ. ÂDEM','cream',430,480,.3,56),B('→',1,110,700),pil('HZ. İDRİS','gold',C,480,1.3,68),B('→',2,110,1220),pil('HZ. NUH','cream',1490,480,2.4,56)]),
V(["Allah onu şöyle tanıtır:","“Kitap'ta İdris'i de zikret, çünkü o dosdoğru bir peygamberdi.”"],[pil('ALLAH ONU NASIL TANITIR?','blue',C,170),K("Kitap'ta İdris'i de zikret, çünkü o *dosdoğru bir peygamberdi.",'Meryem Suresi, 56')]),
V(["Tefsirlerde asıl adının Uhnûh olduğu nakledilir.","İdris adı ise “ders” kelimesine bağlanır; çünkü ilimle çok meşgul olurdu."],[pil('TEFSİRLERE GÖRE ADI','blue',C,170),B('UHNÛH',.3,170,C,440),pil('İDRİS → DERS','gold',C,660,3.6,58)]),
V(["Rivayete göre kalemle ilk yazı yazan insan oydu."],[pil('RİVAYETE GÖRE: İLK KALEM','gold',C,170),dict(k='svg',w=900,h=520,svg=kalem,x=C,y=530,d=.2)]),
V(["Yine rivayete göre ilk dikiş diken, yani ilk terzi de oydu."],[pil('RİVAYETE GÖRE: İLK TERZİ','gold',C,170),dict(k='svg',w=900,h=520,svg=igne,x=C,y=520,d=.2)]),
V(["Kendisine otuz sahife indirildiği rivayet edilir."],[B('30',fs=300,y=450),pil('SAHİFE · RİVAYETE GÖRE','blue',C,700,.6)]),
V(["Gönderildiği toplumun, haramı helal sayacak kadar bozulduğu anlatılır."],[pil('BOZULAN BİR TOPLUM','red',C,170),pil('HARAM','red',640,480,.6,72),B('=',1.2,130),pil('HELAL','red',1260,480,1.7,72),B('?',2.4,150,1530)]),
V(["Şimdi düşün: Herkesin yanlışa alıştığı bir yerde doğru kalmak…"],[pil('YANLIŞ','red',500,300,.2),pil('YANLIŞ','red',C,260,.4),pil('YANLIŞ','red',1420,300,.6),pil('YANLIŞ','red',440,520,.8),pil('YANLIŞ','red',1480,520,1),pil('YANLIŞ','red',660,730,1.2),pil('YANLIŞ','red',1260,730,1.4),pil('DOĞRU','green',C,500,2.4,88)],1),
V(["Kur'an'ın ona verdiği sıfat tam da budur: Sıddîk.","Özü sözü bir, dosdoğru insan."],[B('SIDDÎK'),pil('ÖZÜ SÖZÜ BİR','green',C,680,4.2,54)],1),
V(["Ama doğru kalmak kolay değildir. Sabır ister."],[B('SABIR',1.4)]),
V(["Rabbimiz onu sabrıyla da anar:","“İsmail, İdris ve Zülkifl hakkında anlattığımızı da an; onların her biri sabredenlerdendi.”"],[pil('SABREDENLERDEN','blue',C,170),K('İsmail, İdris ve Zülkifl hakkında anlattığımızı da an; onların her biri *sabredenlerdendi.','Enbiyâ Suresi, 85')]),
V(["Hemen ardından da karşılığını haber verir:","“Onları rahmetimizin içine aldık; doğrusu onlar iyilerdendi.”"],[pil('KARŞILIĞI','blue',C,170),K('Onları *rahmetimizin_içine aldık; doğrusu onlar iyilerdendi.','Enbiyâ Suresi, 86')],1),
V(["Peki, yükseltildiği o yüce yer neresiydi?"],[B('NERESİ?',fs=200)]),
V(["Âlimler farklı görüşler bildirmiştir:","Kimi Allah'a yakın bir mertebe, kimi cennet, kimi de dördüncü kat semâ demiştir.","Doğrusunu Allah bilir."],[pil('ÜÇ GÖRÜŞ','blue',C,170),pil("ALLAH'A YAKINLIK",'cream',C,340,3.2,56),pil('CENNET','cream',C,480,5.2,56),pil('DÖRDÜNCÜ KAT SEMÂ','cream',C,620,7,56)]),
V(["Buhârî ve Müslim'deki Mirac hadisine göre,","Peygamber Efendimiz onunla dördüncü kat semâda karşılaştı."],[pil('MİRAC GECESİ','blue',C,130),dict(k='svg',w=900,h=520,svg=kat,x=C,y=520,d=.2),pil('4. KAT','gold',C,690,3.8)]),
V(["Ve Hz. İdris onu şöyle selamladı:","“Merhaba salih kardeş, salih peygamber!”"],[pil('SELAMLAMA','blue',C,170),K('Merhaba *salih_kardeş, *salih_peygamber!','Buhârî, Bed\'ü\'l-Halk, 6')],1),
V(["Dikkat et. Kur'an onu anlatırken servetinden, gücünden, şöhretinden söz etmez."],[pil('<s>SERVET</s>','red',480,480,1.6,68),pil('<s>GÜÇ</s>','red',C,480,2.4,68),pil('<s>ŞÖHRET</s>','red',1440,480,3.2,68)]),
V(["Öne çıkan iki şey vardır: Doğruluk ve sabır."],[pil('Meryem, 56 · Enbiyâ, 85','src',C,170,.3),pil('DOĞRULUK','green',640,480,1.3,72),B('+',2,120),pil('SABIR','green',1240,480,2.5,72)],1),
V(["Rivayetlerdeki İdris, elinde kalem ve iğne olan bir peygamberdir.","Demek ki Allah'a yaklaşmak için işini bırakman gerekmez.","İşini dosdoğru yapman gerekir."],[pil('KALEM','cream',620,330,.8,62),pil('İĞNE','cream',1300,330,1.5,62),B('DOSDOĞRU',9.4,190,C,560)]),
V(["Peki sen, kimse görmese de doğru kaldığın bir anı hatırlıyor musun?","Yorumlara yaz."],[B('YA SEN?',fs=220)]),
V(["Allah bizi özü sözü bir, sabreden kullarından eylesin."],[B('ÂMİN',1.8)],1),
V(["Sıradaki durağımız, kavmi arasında dokuz yüz elli yıl kalan bir peygamber:","Hz. Nuh."],[pil('SIRADAKİ BÖLÜM','blue',C,170),B('950 YIL',1.6,200,C,440),pil('HZ. NUH','gold',C,670,5.8,64)]),
V(["Peygamberin İzinde kanalına abone ol, bu yolculuğu birlikte sürdürelim."],[B('PEYGAMBERİN İZİNDE',fs=130,y=430),pil('ABONE OL','red',C,640,1.2,64)],1),
]
