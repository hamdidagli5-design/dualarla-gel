from kit import *
ALT='fill="none" stroke-linecap="round" stroke-linejoin="round"'
govde='<path d="M120 250 Q160 400 300 410 H620 Q760 400 800 230 Q640 285 460 285 T120 250 Z" fill="#a8662c"/><path d="M140 300 Q460 340 778 288 M168 345 Q460 385 750 338" stroke="#7a4517" stroke-width="7" fill="none"/>'
ev='<path d="M300 270 V170 H620 V270 Z" fill="#c98a45"/><path d="M270 176 L460 96 L650 176 Z" fill="#7a4517"/>'+''.join(f'<rect x="{x}" y="196" width="44" height="42" rx="6" fill="#ffd968"/>' for x in (340,438,536))
def dalga(y,r,s): return f'<path data-ciz="{s}" d="M-60 {y} '+' '.join('q42 -46 85 0 t85 0' for _ in range(6))+f'" stroke="{r}" stroke-width="16" {ALT}/>'
gemi_suda=govde+ev+dalga(420,'#5fa8f0',2.2)+dalga(465,'#2f6be0',2.8)+dalga(510,'#7fc0ff',3.4)
kemik='<path data-ciz="2.4" d="M120 250 Q160 400 300 410 H620 Q760 400 800 230" stroke="#c98a45" stroke-width="18" '+ALT+'/>'+''.join(f'<path data-ciz="1.2" data-bas="{.7+i*.28:.2f}" d="M{x} 408 Q{x-14} 320 {x-6} {244+abs(3-i)*6}" stroke="#a8662c" stroke-width="13" {ALT}/>' for i,x in enumerate((230,310,390,470,550,630,710)))+'<path d="M20 450 H880" stroke="#e0b25c" stroke-width="12" stroke-linecap="round" stroke-dasharray="70 26"/>'
gunay='<circle cx="230" cy="250" r="105" fill="#f0ae36"/>'+''.join(f'<rect x="222" y="96" width="16" height="42" rx="8" fill="#f0ae36" transform="rotate({a} 230 250)"/>' for a in range(0,360,45))+'<path d="M720 140 A120 120 0 1 0 780 350 A95 95 0 1 1 720 140 Z" fill="#fff3d6"/><path d="M450 90 V420" stroke="#6f86c4" stroke-width="6" stroke-dasharray="14 16"/>'
ses=''.join(f'<path data-ciz="1" data-bas="{i*.45}" d="M{170+i*85} {250-60-i*28} Q{215+i*95} 250 {170+i*85} {310+i*28}" stroke="#f0ae36" stroke-width="16" {ALT}/>' for i in range(4))+'<circle cx="110" cy="250" r="34" fill="#fff3d6"/>'+''.join(f'<rect x="{620+(k%2)*20+j*92}" y="{70+k*62}" width="84" height="54" rx="6" fill="#e84a30"/>' for k in range(6) for j in range(2))
yagmur='<path d="M190 210 a80 80 0 0 1 40-150 a120 120 0 0 1 220-20 a95 95 0 0 1 150 40 a80 80 0 0 1 60 130 Z" fill="#8fa3cf"/>'+''.join(f'<path data-ciz=".7" data-bas="{(i*37%10)*.16:.2f}" d="M{215+i*46} 235 l-26 105" stroke="#7fc0ff" stroke-width="10" {ALT}/>' for i in range(10))+''.join(f'<path data-ciz=".9" data-bas="{1+i*.25:.2f}" d="M{250+i*130} 480 q-10-70 -44-86 M{250+i*130} 480 q10-70 44-86 M{250+i*130} 480 v-104" stroke="#2f6be0" stroke-width="12" {ALT}/>' for i in range(4))
cudi='<path d="M20 500 L330 150 L470 280 L590 190 L880 500 Z" fill="#5b4a6b"/><path d="M330 150 L250 240 L320 225 L370 262 L410 224 Z" fill="#fff3d6"/><g transform="translate(330,20) scale(.42)">'+govde+ev+'</g>'+dalga(505,'#5fa8f0',2)
ETIKET='HZ. NUH'
KAPAK=dict(ust='Hz. Nuh’un',alt='Hayatı',not_='950 yıl neden vazgeçmedi?')
S=[
V(["Herkes onunla alay ediyordu.","Çünkü ortada su yokken gemi yapıyordu."],[pil('SU YOK, GEMİ VAR','blue'),cizim(kemik)]),
V(["Kimdi bu peygamber?","Ve neden dokuz yüz elli yıl boyunca vazgeçmedi?"],[B('?',fs=400)]),
V(["Hz. Nuh aleyhisselam."],[B('HZ. NUH')],1),
V(["Kavmi putlara tapıyordu. O ise şöyle seslendi:","“Ey kavmim! Allah'a kulluk edin. Sizin için O'ndan başka ilah yoktur.”"],[pil('TEK BİR ÇAĞRI','blue'),K("Ey kavmim! Allah'a *kulluk_edin. Sizin için O'ndan başka ilah yoktur.","Mü'minûn Suresi, 23")]),
V(["Gündüz çağırdı. Gece çağırdı."],[pil('GÜNDÜZ','gold',540,170),pil('GECE','cream',1380,170,1.6),cizim(gunay)]),
V(["Rabbine halini şöyle anlattı:","“Rabbim! Doğrusu ben, milletimi gece gündüz çağırdım.”"],[pil('BİR PEYGAMBERİN HALİ','blue'),K('Rabbim! Doğrusu ben, milletimi *gece_gündüz çağırdım.','Nûh Suresi, 5')]),
V(["“Fakat benim çağırmam, sadece benden uzaklıklarını artırdı.”"],[K('Fakat benim çağırmam, sadece benden *uzaklıklarını artırdı.','Nûh Suresi, 6')]),
V(["Onu duymamak için parmaklarını kulaklarına tıkadılar."],[pil('DUYMAK İSTEMEDİLER','red'),cizim(ses),pil('Nûh Suresi, 7','src',C,810,1.2)]),
V(["Aralarında tam dokuz yüz elli yıl kaldı."],[B('950 YIL',fs=260,y=450),pil('Ankebût Suresi, 14','src',C,680,1)],1),
V(["Sen bir kapı kaç kez yüzüne kapanınca vazgeçersin?"],[pil('1','red',420,480,.3,90),pil('2','red',700,480,.8,90),pil('3','red',980,480,1.3,90),B('...',1.9,170,1230,440),pil('950 YIL','green',1530,480,2.5,80)]),
V(["Sonunda Rabbine sığındı:","“Ben yenildim, bana yardım et.”"],[pil('KISA BİR DUA','blue'),K('Ben yenildim, bana *yardım_et.','Kamer Suresi, 10')],1),
V(["Ve emir geldi: Bir gemi yap."],[pil('Hûd Suresi, 37','src'),B('GEMİYİ YAP',1.2,190)],1),
V(["Tefsirlere göre gemiyi suyun bulunmadığı bir yerde yapıyordu.","Kavminin ileri gelenleri yanından geçtikçe onunla alay ettiler."],[pil('Hûd Suresi, 38','src'),cizim(kemik),pil('ALAY','red',330,360,4.6,60),pil('ALAY','red',1590,360,5.3,60),pil('ALAY','red',1560,620,6,60)]),
V(["Ama o, alay edenlere değil, emri verene baktı."],[pil('<s>ALAY EDENLER</s>','red',600,480,.8,66),pil('EMRİ VEREN','green',1330,480,2.2,72)],0),
V(["Derken gökten yağmur boşaldı, yerden sular fışkırdı."],[pil('TUFAN','blue'),cizim(yagmur),pil('Kamer Suresi, 11-12','src',C,840,1.4)]),
V(["Gemi, dağlar gibi dalgaların arasında yol alıyordu."],[pil('DAĞLAR GİBİ DALGALAR','blue'),cizim(gemi_suda,y=500)]),
V(["Tam o sırada bir baba, uzakta duran oğluna seslendi:","“Haydi yavrum gel, sen de bizimle birlikte gemiye bin.”"],[pil('BABANIN SON ÇAĞRISI','gold'),K('Haydi *yavrum gel, sen de bizimle birlikte gemiye bin.','Hûd Suresi, 42')]),
V(["Oğlu ise başka bir yere güvendi:","“Beni sudan koruyacak bir dağa sığınacağım.”"],[pil('OĞLUNUN CEVABI','red'),K('Beni sudan koruyacak bir *dağa sığınacağım.','Hûd Suresi, 43')]),
V(["Aralarına bir dalga girdi.","Ve oğlu, boğulanlardan oldu."],[B('BİR DALGA',.2,190,C,400),cizim(dalga(120,'#5fa8f0',1.6)+dalga(180,'#2f6be0',2.2)+dalga(240,'#7fc0ff',2.8),900,300,C,740,.3)]),
V(["Demek ki peygamber oğlu olmak bile imanın yerini tutmuyor."],[pil('SOY','red',560,480,.6,90),B('≠',1.4,170,C,470),pil('İMAN','green',1360,480,2.1,90)]),
V(["Sonra yere ve göğe emir geldi:","“Ey toprak, suyunu yut! Ey gök, sen de tut!”"],[pil('TUFANIN SONU','blue'),K('Ey toprak, *suyunu_yut! Ey gök, *sen_de_tut!','Hûd Suresi, 44')],1),
V(["Sular çekildi ve gemi Cûdî'ye oturdu."],[pil('CÛDÎ','gold'),cizim(cudi,y=530)]),
V(["Rivayete göre gemide seksen kadar insan vardı.","Dokuz yüz elli yılın ardından, bir avuç insan."],[B('80',fs=300,y=430),pil('İNSAN · RİVAYETE GÖRE','blue',C,690,.7)]),
V(["Peki bu bir başarısızlık mıydı? Hayır.","Ondan istenen kalpleri değiştirmek değil, çağırmaktan vazgeçmemekti."],[pil('SONUÇ','cream',560,480,2.6,76),B('?',.2,170,C,470),pil('GAYRET','green',1360,480,5,90)]),
V(["Peki sen, kimse dinlemese de doğru bildiğin yolda yürüyebiliyor musun?","Yorumlara yaz."],[B('PEKİ SEN?',fs=200)]),
V(["Allah bizi sabırla yürüyen ve kurtuluşa erenlerden eylesin."],[B('ÂMİN',1.8)],1),
V(["Sıradaki durağımız, gücüne güvenen bir kavim ve onları uyaran bir peygamber:","Hz. Hûd."],[pil('SIRADAKİ BÖLÜM','blue'),B('ÂD KAVMİ',1.4,190,C,440),pil('HZ. HÛD','gold',C,670,5.6,64)]),
V(["Peygamberin İzinde kanalına abone ol, bu yolculuğu birlikte sürdürelim."],[B('PEYGAMBERİN İZİNDE',fs=130,y=430),pil('ABONE OL','red',C,640,1.2,64)],1),
]
