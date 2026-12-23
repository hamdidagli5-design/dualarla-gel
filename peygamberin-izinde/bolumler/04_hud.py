from kit import *
A='fill="none" stroke-linecap="round" stroke-linejoin="round"'
def bulut(r,x=0,y=0,o=1): return f'<path transform="translate({x},{y}) scale({o})" d="M190 260 a85 85 0 0 1 40-160 a130 130 0 0 1 240-24 a100 100 0 0 1 160 44 a84 84 0 0 1 62 140 Z" fill="{r}"/>'
vadi='<path d="M0 500 L170 330 L300 430 L450 360 L620 440 L760 320 L900 500 Z" fill="#b9803f"/><path d="M0 510 Q240 440 460 490 T900 480 V520 H0Z" fill="#8f5c28"/>'
ufuk=bulut('#8fa3cf',10,10)+vadi
kara=bulut('#59607e',-60,40,1.15)+bulut('#3d4362',160,70,1.05)+vadi
def sutun(x,h,r='#f1dcae'): return f'<rect x="{x}" y="{470-h}" width="62" height="{h}" fill="{r}"/><rect x="{x-14}" y="{452-h}" width="90" height="24" rx="5" fill="#d9b878"/><rect x="{x-14}" y="462" width="90" height="24" rx="5" fill="#d9b878"/>'+''.join(f'<path d="M{x+15+i*16} {482-h} V460" stroke="#d2b276" stroke-width="5"/>' for i in range(3))
sehir='<path d="M40 500 H860" stroke="#c9964a" stroke-width="14" stroke-linecap="round"/>'+''.join(sutun(90+i*150,[230,300,360,300,230][i]) for i in range(5))+'<path d="M60 205 L450 40 L840 205 Z" fill="#e6c482" opacity=".0"/>'
anit=''.join(f'<path d="M{x-150} 490 Q{x} {330-k*20} {x+150} 490 Z" fill="#8f5c28"/><path d="M{x-24} {402-k*10} L{x-12} {190-k*46} L{x} {165-k*46} L{x+12} {190-k*46} L{x+24} {402-k*10} Z" fill="#f0ae36"/>' for k,x in enumerate((180,450,720)))
def girdap(s=1.0): return ''.join(f'<path data-ciz="{1.1*s:.2f}" data-bas="{i*.28:.2f}" d="M{450-w} {y} C{450-w} {y-38} {450+w} {y-38} {450+w} {y} S{450-w*.5:.0f} {y+44} {450-w*.7:.0f} {y+14}" stroke="{r}" stroke-width="15" {A}/>' for i,(y,w,r) in enumerate(((90,300,'#e0b25c'),(170,235,'#f0ae36'),(245,175,'#e0b25c'),(315,120,'#f0ae36'),(378,74,'#e0b25c'),(432,36,'#f0ae36'))))
kutuk='<path d="M20 455 Q450 425 880 455 V500 H20Z" fill="#8f5c28"/>'+''.join(f'<g transform="translate({x},{y}) rotate({a})"><rect x="0" y="0" width="250" height="52" rx="26" fill="#a8662c"/>'+''.join(f'<path d="M{40+j*46} 3 q14 23 0 46" stroke="#7a4517" stroke-width="7" fill="none"/>' for j in range(5))+'<ellipse cx="238" cy="26" rx="17" ry="25" fill="#e6c482"/><ellipse cx="238" cy="26" rx="8" ry="13" fill="#5a3413"/></g>' for x,y,a in ((60,360,8),(330,330,-7),(590,370,5),(200,420,-3),(470,425,4)))
ETIKET='HZ. HÛD'
KAPAK=dict(ust='Hz. Hûd’un',alt='Hayatı',not_='Âd kavmini ne yok etti?')
S=[
V(["Ufukta bir bulut belirdi. Hepsi sevindi.","Çünkü onu yağmur sandılar."],[pil('BEKLENEN BULUT','blue'),cizim(ufuk)]),
V(["Oysa o bulut, onların sonuydu."],[B('SONLARIYDI',.6,190)]),
V(["Kimdi bu kavim? Ve onları kim uyarmıştı?"],[B('?',fs=400)]),
V(["Hz. Hûd aleyhisselam."],[B('HZ. HÛD')],1),
V(["Hz. Nuh'un kavminden sonra gelen Âd kavmine gönderildi."],[pil("A'râf Suresi, 65-69",'src'),pil('NUH KAVMİ','cream',480,480,.3,60),B('→',1.1,120,830,470),pil('ÂD KAVMİ','gold',1260,480,1.6,80)]),
V(["Güçlü bedenleri, yüksek sütunlu yapıları vardı."],[pil('SÜTUNLARIN KAVMİ','blue'),cizim(sehir,y=510),pil('Fecr Suresi, 6-8','src',C,845,1.2)]),
V(["Güçlendikçe büyüklendiler ve şöyle dediler:","“Bizden daha kuvvetli kim vardır?”"],[pil('KİBİR','red'),K('Bizden daha *kuvvetli kim vardır?','Fussilet Suresi, 15')]),
V(["Gösteriş için her yüksek yere bir anıt diktiler."],[pil('HER TEPEYE BİR ANIT','blue'),cizim(anit),pil('Şuarâ Suresi, 128','src',C,840,1.2)]),
V(["Hz. Hûd onlara sordu:","“Temelli kalacağınızı umarak mı büyük konaklar yaparsınız?”"],[pil('BİR SORU','gold'),K('*Temelli_kalacağınızı umarak mı büyük konaklar yaparsınız?','Şuarâ Suresi, 129')]),
V(["Onlardan tek bir şey istedi: Allah'a dönün.","Dönerlerse yağmur da gelecekti, güçlerine güç de katılacaktı."],[pil('Hûd Suresi, 52','src'),pil('TÖVBE','green',460,480,1,80),B('→',4,120,780,470),pil('YAĞMUR','cream',1110,480,4.6,66),pil('KUVVET','cream',1500,480,6,66)]),
V(["Ama onu küçümsediler. Tanrılarımız seni çarpmış, dediler."],[pil('Hûd Suresi, 54','src'),pil('KÜÇÜMSEDİLER','red',C,480,.8,96)]),
V(["O ise tek başına, geri adım atmadan konuştu:","“Ben, benim de Rabbim, sizin de Rabbiniz olan Allah'a dayandım.”"],[pil('TEK BAŞINA','gold'),K("Ben, benim de Rabbim, sizin de Rabbiniz olan *Allah'a_dayandım.",'Hûd Suresi, 56')],1),
V(["Sonunda meydan okudular: Bizi tehdit ettiğin azabı getir!"],[pil('Ahkâf Suresi, 22','src'),B('GETİR!',1.6,230)]),
V(["Ve o bulut göründü. Vadilerine doğru geliyordu."],[pil('YAKLAŞIYOR','red'),cizim(kara)]),
V(["Sevinçle bağırdılar:","“Bu yaygın bulut bize yağmur yağdıracaktır.”"],[pil('YANILDILAR','red'),K('Bu yaygın bulut bize *yağmur yağdıracaktır.','Ahkâf Suresi, 24')]),
V(["Cevap çok ağırdı:","“Hayır, o, acele beklediğiniz şeydir. Can yakıcı azap veren bir rüzgardır.”"],[pil('HAYIR','red'),K('Hayır, o, acele beklediğiniz şeydir. Can yakıcı azap veren bir *rüzgardır.','Ahkâf Suresi, 24')]),
V(["Rüzgar tam yedi gece, sekiz gün esti."],[pil('7 GECE','gold',420,480,1.2,84),pil('8 GÜN','gold',1500,480,2,84),cizim(girdap(),y=470),pil('Hâkka Suresi, 7','src',C,820,1.4)]),
V(["O güçlü insanlar, sökülmüş hurma kütükleri gibi yere serildi."],[pil('YERE SERİLDİLER','red'),cizim(kutuk,y=480),pil('Hâkka Suresi, 7','src',C,800,1.4)]),
V(["Ne güçleri, ne sütunları, ne kaleleri onları kurtardı."],[pil('<s>GÜÇ</s>','red',480,480,.6,72),pil('<s>SÜTUNLAR</s>','red',C,480,1.4,72),pil('<s>KALELER</s>','red',1470,480,2.2,72)]),
V(["Hz. Hûd ve ona inananlar ise Allah'ın rahmetiyle kurtuldu."],[pil('Hûd Suresi, 58','src'),pil('KURTULUŞ','green',C,480,1.4,120)],1),
V(["Düşün: En güçlü kavmi, elle tutulamayan bir rüzgar yıktı."],[pil('EN GÜÇLÜ KAVİM','cream',560,480,.6,66),B('<',1.7,170,C+20,470),pil('RÜZGÂR','gold',1370,480,2.4,86)]),
V(["Bugün biz neye güveniyoruz? Paraya mı, makama mı, sağlığa mı?","Hepsini veren, alabilir de."],[pil('PARA','cream',500,440,1.6,72),pil('MAKAM','cream',C,440,2.4,72),pil('SAĞLIK','cream',1430,440,3.2,72),pil('HEPSİ EMANET','gold',C,660,5.4,72)]),
V(["Peki seni ayakta tutan şey ne?","Yorumlara yaz."],[B('SENİ NE TUTUYOR?',fs=150)]),
V(["Allah bizi gücünü kendinden değil, Rabbinden bilenlerden eylesin."],[B('ÂMİN',1.8)],1),
V(["Sıradaki durağımız, kayaları oyup ev yapan bir kavim ve bir mucize:","Hz. Sâlih."],[pil('SIRADAKİ BÖLÜM','blue'),B('SEMÛD KAVMİ',1.4,170,C,440),pil('HZ. SÂLİH','gold',C,670,5.6,64)]),
V(["Peygamberin İzinde kanalına abone ol, bu yolculuğu birlikte sürdürelim."],[B('PEYGAMBERİN İZİNDE',fs=130,y=430),pil('ABONE OL','red',C,640,1.2,64)],1),
]
