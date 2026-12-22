"""Sahne yapi taslari. Ekran 1920x1080; ana icerik y=480, ust baslik y=170, altyazi y>900 bos kalmali."""
C=960
def K(t,src): return dict(k='kart',t=t,src=src,x=C,y=480)   # ayet/hadis karti; *kelime ya da *iki_kelime sari vurgu
def pil(t,c,x=C,y=170,d=0,fs=None): return dict(k='pil',t=t,c=c,x=x,y=y,d=d,**({'fs':fs} if fs else {}))  # c: blue gold green red cream src
def B(t,d=0,fs=210,x=C,y=480): return dict(k='buyuk',t=t,x=x,y=y,d=d,fs=fs)   # buyuk altin yazi (210 icin en cok ~9 harf)
def cizim(svg,w=900,h=520,x=C,y=520,d=.2): return dict(k='svg',svg=svg,w=w,h=h,x=x,y=y,d=d)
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
