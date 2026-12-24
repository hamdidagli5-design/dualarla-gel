from kit import *
ETIKET='HZ. SÂLİH'
KAPAK=dict(ust='Hz. Sâlih’in',alt='Hayatı',not_='Neden 3 günleri kaldı?')
AL=760  # kartlar altta dursun, resim gorunsun
def KA(t,s): return dict(K(t,s),y=AL)

# resimlerin derinlik haritalari
SK=dict(der=('zemin',.28),nok=[(.93,.62,.11,.32,.95),(.1,.55,.17,.3,.7),(.62,.3,.3,.12,.05)])   # sehir_kizil, firtina, harabe ayni kadraj
KN=dict(der=('tunel',.6,.62,.62)); MS=dict(der=('tunel',.56,.63,.6)); HZ=dict(der=('tunel',.5,.62,.7))
OD=dict(der=('zemin',.15),nok=[(.73,.5,.09,.24,0),(.3,.75,.24,.14,.85),(.17,.42,.12,.2,.35)])
DV=dict(der=('zemin',.6),nok=[(.41,.6,.13,.24,.75),(.9,.5,.14,.5,.8),(.66,.35,.05,.3,0)])
DY=dict(der=('zemin',.75),nok=[(.44,.36,.3,.3,.9),(.22,.78,.25,.3,.95),(.88,.35,.16,.4,0)])
KY=dict(der=('zemin',-1),nok=[(.5,.52,.13,.24,0),(.72,.2,.09,.14,.95)])
BK=dict(der=('zemin',.3),nok=[(.57,.55,.2,.15,.6),(.78,.8,.11,.1,.95)])
EV=dict(der=('zemin',.45),nok=[(.15,.6,.12,.25,.8),(.27,.8,.09,.12,.95),(.29,.25,.1,.12,.25)])
S=[
Y([R('sehir_kizil',(.6,.38,1.5),(.5,.5,1.06),kay=(0,.05),isik=(.87,.2,.5,2),**SK),R('sehir_kizil',(.27,.42,2.3),(.33,.46,1.95),kay=(.05,0),toz=.9,**SK)],["Onlara üç gün verildi.","Sadece üç gün."],[B('3 GÜN',2.7,250,C,470)]),
Y(R('oda',(.36,.66,2.2),(.52,.5,1.12),gir=(.25,0),odak=(.85,.2),isik=(.34,.69,.35,9),**OD),["Kayaların içinde yaşayan bu kavim, neyi kaybettiğini çok geç anladı."]),
Y(R('kanyon',(.5,.52,1.06),(.58,.45,1.75),gir=(0,.45),isik=(.56,.28,.8,3),toz=.9,**KN),["Hz. Sâlih aleyhisselam."],[B('HZ. SÂLİH',.3,190,C,440)]),
Y(R('sehir_kizil',(.3,.52,1.9),(.52,.5,1.25),kay=(.07,0),ayna=1,isik=(.87,.2,.4,2),renk=(1.12,1.04,.9,.8),**SK),["Âd kavminden sonra yeryüzüne yerleşen Semûd kavmine gönderildi."],[pil('SEMÛD KAVMİ','gold',d=1.6,fs=60),pil("A'râf Suresi, 73-74",'src',C,262,2.2)]),
Y(R('cephe',(.5,.74,1.75,.06),(.52,.38,1.2,-.05),der=('duvar',.9,.1),kay=(0,.06),sis=.12),["Düzlüklere saraylar kurar, dağları yontup evler yaparlardı."],[pil("A'râf Suresi, 74",'src',d=1)]),
Y([R('bahce',(.35,.68,1.6),(.55,.6,1.35),kay=(.07,0),nok=[(.17,.35,.09,.3,.8),(.93,.35,.1,.4,.95)],su=(.5,.86,.2,.12),isik=(.6,.2,.35,2),sis=.12),R('bahce',(.75,.3,2.0),(.62,.34,1.7),kay=(-.05,0),nok=[(.93,.35,.1,.4,.95)],sis=.12)],["Bahçeleri, pınarları, ekinleri ve hurmalıkları vardı."],[pil('Şuarâ Suresi, 147-148','src',d=1)]),
Y([R('oda',(.72,.48,2.6),(.66,.5,2.0),kay=(.04,0),odak=(0,0),isik=(.34,.69,.3,9),**OD),R('oda',(.38,.66,1.7),(.36,.67,2.2),odak=(.8,.8),isik=(.34,.69,.4,9),**OD)],["Hz. Sâlih'i severlerdi. Ona büyük ümit bağlamışlardı."],[pil('ÜMİT','gold',d=2,fs=60),pil('Hûd Suresi, 62','src',C,262,2.4)]),
Y(R('huzme',(.5,.62,1.7),(.5,.48,1.08),gir=(.3,0),isik=(.5,.06,.7,2),toz=1,**HZ),["Ta ki onları yalnız Allah'a kulluğa çağırana kadar."]),
Y(R('kaya',(.5,.55,1.1),(.52,.5,1.95),der=('zemin',.62),nok=[(.48,.5,.2,.28,.7)],gir=(0,.3),isik=(.52,.5,.8,5),kor=.25,renk=(.35,.42,.7,.75),renk2=0),["İnanmadılar. Ondan bir mucize istediler."],[pil('Şuarâ Suresi, 154','src',d=1.6)]),
Y([R('deve',(.42,.62,1.75),(.47,.44,1.6),kay=(0,.05),isik=(.66,.22,.7,3),toz=.9,**DV),R('kaya',(.52,.48,2.3),(.5,.5,1.3),der=('zemin',.62),nok=[(.48,.5,.2,.28,.7)],isik=(.52,.5,1,5),kor=.5,simsek=[0])],["Ve dişi bir deve geldi.","Rivayete göre kayanın içinden çıktı."],[pil('MUCİZE','gold',d=1,fs=60)]),
Y([R('deve',(.36,.55,1.45),(.5,.5,1.1),kay=(.06,0),isik=(.66,.22,.6,3),**DV),R('otlak',(.44,.62,1.9),(.5,.5,1.06),der=('zemin',.55),nok=[(.39,.77,.05,.07,.55)],sis=.35)],["Hz. Sâlih onları uyardı:","“Onu bırakın, Allah'ın toprağında otlasın. Ona kötülük etmeyin.”"],[dict(K("Onu bırakın, Allah'ın toprağında otlasın. Ona *kötülük_etmeyin.","A'râf Suresi, 73"),y=270)]),
Y([R('kuyu',(.5,.62,2.6,.2),(.5,.5,1.7,.05),su=(.49,.71,.11,.1),sis=0,toz=.35,gir=(.35,.1),**KY),R('kuyu',(.52,.5,1.65,.05),(.5,.5,1.18,-.1),su=(.49,.71,.11,.1),sis=0,toz=.35,**KY)],["Su da paylaşıldı:","Bir gün deve içecekti, belli bir gün de onlar."],[pil('1 GÜN DEVE','gold',520,170,2.6,56),pil('1 GÜN KAVİM','cream',1360,170,4,56),pil('Şuarâ Suresi, 155','src',C,262,4.6)]),
Y(R('deve_yakin',(.52,.5,1.1),(.42,.38,1.85),kay=(.05,0),odak=(.1,.9),isik=(.81,.47,.5,2),**DY),["Sınav bu kadar basitti. Bir deveye dokunmamak."]),
Y(R('mesale',(.5,.52,1.08),(.56,.55,2.0),gir=(0,.5),kor=.7,isi=1,**MS),["Ama şehirde bozgunculuk yapan dokuz kişi vardı."],[B('9 KİŞİ',1.9,190,C,440),pil('Neml Suresi, 48','src',d=2.4)]),
Y(R('bos_kuyu',(.72,.72,2.0),(.55,.52,1.12),gir=(.3,0),odak=(.95,.5),sis=.5,renk=(.62,.66,.85,.0),renk2=.7,**BK),["Ve deveyi kestiler."],[pil('Hûd Suresi, 65','src',d=.8)]),
Y([R('sehir_kizil',(.66,.36,1.9),(.72,.34,2.1),isik=(.87,.2,.6,2),**SK),R('sehir_kizil',(.42,.55,1.6),(.5,.48,1.1),kay=(-.05,0),isik=(.87,.2,.5,2),renk=(1,.6,.5,.35),**SK)],["Hz. Sâlih'in cevabı kısaydı:","“Yurdunuzda üç gün daha yaşayın!”"],[KA('Yurdunuzda *üç_gün daha yaşayın!','Hûd Suresi, 65')]),
Y([R('mesale',(.24,.45,2.2),(.3,.5,1.9),kay=(.06,0),kor=.8,isi=1,cerc=-.9,**MS),R('mesale',(.8,.45,2.1),(.7,.5,1.7),kay=(-.06,0),kor=.8,isi=1,cerc=.9,**MS)],["O dokuz kişi, Hz. Sâlih'i de bir gece baskınıyla öldürmeye yemin etti."],[pil('Neml Suresi, 49','src',d=1.4)]),
Y(R('mesale',(.56,.56,1.9),(.5,.5,1.08),gir=(.4,0),sis=.6,soguk=1,kor=.15,renk=(.16,.2,.36,0),renk2=.92,**MS),["Ama kurdukları tuzak kendi sonları oldu."],[pil('Neml Suresi, 50-51','src',d=1.2)]),
Y([R('sehir_kizil',(.5,.5,1.1),(.5,.5,1.16),renk=(.95,1.1,1.3,.85),isik=(.87,.2,.25,2),gec=.3,**SK),R('sehir_kizil',(.5,.5,1.16),(.5,.5,1.22),renk=(1,.62,.5,.55),isik=(.87,.2,.5,2),gec=.3,**SK),R('firtina',(.5,.5,1.22),(.5,.5,1.3),simsek=[.55],gec=.3,renk=(.7,.6,.7,.5),**SK)],["Birinci gün.","İkinci gün.","Üçüncü gün."],[pil('1. GÜN','cream',560,170,.2,56),pil('2. GÜN','gold',C,170,2.2,56),pil('3. GÜN','red',1360,170,4.4,56)]),
Y([R('firtina',(.45,.45,1.2),(.36,.4,1.9),gir=(0,.35),simsek=[.12,.55],sars=.5,sarsbas=.6,sis=.5,**SK),R('firtina',(.28,.55,2.3,.05),(.4,.55,1.8,-.05),sars=1.6,simsek=[.1,.45],sis=.8,toz=1,gec=.12,**SK)],["Sonra korkunç bir ses duyuldu.","Ve yer sarsıldı."],[pil("Hûd Suresi, 67 ve A'râf Suresi, 78",'src',d=1.2)]),
Y(R('oda',(.45,.55,1.25,-.03),(.58,.5,1.6,.03),sars=.7,sis=.9,toz=1,renk=(.55,.5,.55,.2),renk2=.8,simsek=[.3],**OD),["Kayadan evleri onları korumadı."],[pil('Hicr Suresi, 82-84','src',d=1)]),
Y([R('harabe',(.4,.45,1.9),(.45,.5,1.5),soguk=1,sis=.45,isik=(.68,.11,.12,1),gec=1.1,**SK),R('harabe',(.56,.42,1.45),(.5,.5,1.06),kay=(0,-.05),soguk=1,sis=.45,toz=.3,**SK)],["Geriye sessizlik kaldı:","“Sanki orada hiç oturmamışlardı.”"],[KA('Sanki orada *hiç_oturmamışlardı.','Hûd Suresi, 68')]),
Y(R('yol',(.4,.72,2.0),(.58,.42,1.2),kay=(0,.07),der=('zemin',.36),nok=[(.45,.25,.14,.25,.5)],isik=(.75,.3,.8,2),gec=1),["Hz. Sâlih ve ona inananlar ise kurtarıldı."],[pil('KURTULUŞ','green',d=1.6,fs=60),pil('Hûd Suresi, 66','src',C,262,2)]),
Y([R('deve_yakin',(.4,.36,2.4),(.42,.4,2.0),odak=(.9,.9),isik=(.81,.47,.4,2),**DY),R('otlak',(.4,.7,2.4),(.42,.66,1.7),der=('zemin',.55),nok=[(.39,.77,.05,.07,.55)],kay=(.05,0),sis=.35)],["Düşün: Onlardan istenen zor değildi. Sadece emanete dokunmamaktı."],[pil('EMANET','gold',d=3.4,fs=60)]),
Y([R('ev',(.24,.66,2.4),(.3,.6,1.9),kay=(.05,0),odak=(.9,.6),isik=(.15,.48,.25,1),sis=0,**EV),R('ev',(.4,.72,2.2),(.5,.5,1.1),odak=(.8,.4),isik=(.15,.48,.25,1),sis=0,**EV)],["Bugün bize emanet edilen ne? Ailemiz, sağlığımız, vaktimiz."],[pil('AİLE','cream',560,170,2.2,56),pil('SAĞLIK','cream',C,170,3,56),pil('VAKİT','cream',1360,170,3.8,56)]),
Y(R('ev',(.32,.36,2.3),(.6,.45,1.5),kay=(-.06,0),sis=0,isik=(.15,.48,.2,1),**EV),["Sen en çok hangi emaneti korumakta zorlanıyorsun?","Yorumlara yaz."],[B('SENİN EMANETİN?',1.2,140,C,470)]),
Y(R('huzme',(.5,.72,1.75),(.5,.36,1.4),kay=(0,.05),isik=(.5,.06,.9,2),toz=1,**HZ),["Allah bizi emanete sahip çıkanlardan eylesin."],[B('ÂMİN',1.6,200,C,470)]),
Y([R('ates_bahce',(.5,.5,1.06),(.42,.52,1.45),kor=.8,isi=1),R('ates_bahce',(.35,.55,2.0),(.4,.52,1.6),kor=.8,isi=1)],["Sıradaki durağımız, ateşe atılan ama yanmayan bir peygamber:","Hz. İbrahim."],[pil('SIRADAKİ BÖLÜM','blue'),pil('HZ. İBRAHİM','gold',C,285,5.2,84)]),
Y(R('yol',(.68,.36,1.7),(.5,.5,1.06),der=('zemin',.36),kay=(.04,0),isik=(.75,.3,.6,2)),["Peygamberin İzinde kanalına abone ol, bu yolculuğu birlikte sürdürelim."],[B('PEYGAMBERİN İZİNDE',.2,125,C,420),pil('ABONE OL','red',C,610,1.4,64)]),
]
