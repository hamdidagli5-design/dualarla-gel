"""Sahne yapi taslari. Ekran 1920x1080; ana icerik y=480, ust baslik y=170, altyazi y>900 bos kalmali."""
C=960
def K(t,src): return dict(k='kart',t=t,src=src,x=C,y=480)   # ayet/hadis karti; *kelime ya da *iki_kelime sari vurgu
def pil(t,c,x=C,y=170,d=0,fs=None): return dict(k='pil',t=t,c=c,x=x,y=y,d=d,**({'fs':fs} if fs else {}))  # c: blue gold green red cream src
def B(t,d=0,fs=210,x=C,y=480): return dict(k='buyuk',t=t,x=x,y=y,d=d,fs=fs)   # buyuk altin yazi (210 icin en cok ~9 harf)
def cizim(svg,w=900,h=520,x=C,y=520,d=.2): return dict(k='svg',svg=svg,w=w,h=h,x=x,y=y,d=d)
import pathlib
SAHNE=pathlib.Path(__file__).parent/'resim'
def R(ad,a,b,der=('zemin',.55),nok=(),gir=(0,.10),kay=(.03,0),isik=None,su=None,sis=.25,toz=.5,kor=0,**x):
    """Bir kamera cekimi. ad: sistem/resim/AD.jpg
    a,b: baslangic ve bitis kamerasi (merkez x, merkez y, yakinlik 1.05-2.4, egim radyan). x,y 0-1; y asagi artar.
    der: ('zemin',ufuk_y) | ('tunel',kacis_x,kacis_y,yaricap) | ('duvar',uzak_x,yakin_x). nok: [(x,y,rx,ry,deger)] nesne derinligi (0 uzak 1 yakin), en cok 4.
    gir: yakinin fazladan buyumesi (iceri girme) bastan sona. kay: yakinin fazladan kaymasi (yan yuruyus, yukselis), en cok ~.06.
    isik: (x,y,guc,titresim) huzme. su: (x,y,rx,ry) dalgalanan su. sis,toz,kor 0-1. Ekler: sars, sarsbas, simsek=[oran..], odak=(bas,son) netlik kaydirma,
    renk=(r,g,b,miktar), renk2, soguk=1 mavi sis, isi sicak hava, cerc=1/-1 onde kaya kenari (sol/sag), ayna=1, gec=gecis suresi"""
    d=dict(zemin=lambda u:(0,0,u,0),tunel=lambda X,Y,r:(1,X,Y,r),duvar=lambda u,y:(2,u,y,0))[der[0]](*der[1:])
    return dict(r=(SAHNE/f'{ad}.jpg').as_uri(),a=a,b=b,der=d,nok=list(nok),gir=gir,kay=kay,isik=isik or (0,0,0,0),su=su or (0,0,0,0),sis=sis,toz=toz,kor=kor,**x)
def Y(cek,alt,el=()):
    """Resimli sahne: cek = R(...) ya da [R(...),R(...)] (cekim sayisi altyazi sayisina esitse her cumlede kamera degisir)."""
    r=V(alt,list(el));r['cek']=cek if isinstance(cek,list) else [cek];return r
def V(alt,el,isin=0):
    """alt: altyazi cumleleri (sesle ayni sirada). el: ekrandaki ogeler. isin=1 arkada isik huzmesi."""
    T=0;o=[]
    for a in alt: T+=max(2.2,len(a)/13.5+.5);o.append([round(T,2),a])
    r=dict(s=round(max(T+.3,3.6),2),alt=o,el=el)
    if isin: r['isin']=[C,480]
    return r
def okunus(S):
    t='\n\n'.join(' '.join(a[1] for a in s['alt']) for s in S)
    for a,b in (('Hz. ','Hazreti '),('“',''),('”',''),('(s.a.v.)','sallallahu aleyhi ve sellem'),('(a.s.)','aleyhisselam')): t=t.replace(a,b)
    return t
