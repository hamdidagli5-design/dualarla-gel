# altyazi parcalarini sesteki duraklamalara oturtur
import json,sys,re,numpy as np
from scipy.io import wavfile
fs,x=wavfile.read(sys.argv[1]);x=x/32768;D=json.load(open(sys.argv[2]))
h=int(.01*fs);r=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-6)
sp=r>-42;s=[];i=0
while i<len(sp):
    if not sp[i]:
        j=i
        while j<len(sp) and not sp[j]: j+=1
        if (j-i)>=14: s.append((i/100,j/100))
        i=j
    else: i+=1
bas=s[0][1] if s and s[0][0]<.05 else 0;son=s[-1][0] if s[-1][1]>=len(sp)/100-.05 else len(sp)/100
C=[(a,b) for a,b in s if a>bas and b<son]
cap=[(k,m,t[1]) for k,S in enumerate(D['sahneler']) for m,t in enumerate(S['alt'])]
def agir(t): 
    t=t.replace('Hz.','Hazreti');return len(re.sub(r'[^\w]','',t))+2.0*len(re.findall(r'[,;:]',t))+3*len(re.findall(r'[.?!…]\s',t))
W=np.array([agir(c[2]) for c in cap],float);top=sum(b-a for a,b in C)
hiz=(son-bas-.55*(len(cap)-1))/W.sum();E=W*hiz
P=[(bas,bas)]+C+[(son,son)];n=len(cap);m=len(P);INF=1e9
F=np.full((n+1,m),INF);G=np.zeros((n+1,m),int);F[0,0]=0
for c in range(1,n+1):
    for j in range(c,m):
        if c==n and j!=m-1: continue
        for i in range(c-1,j):
            if F[c-1,i]>=INF: continue
            d=P[j][0]-P[i][1];k=((d-E[c-1])/(.18*E[c-1]+.35))**2
            q=F[c-1,i]+k-(0 if j==m-1 else 5*min(P[j][1]-P[j][0],1))
            if q<F[c,j]: F[c,j]=q;G[c,j]=i
j=m-1;kes=[]
for c in range(n,0,-1): i=G[c,j];kes.append((P[i][1],P[j][0],P[j][1]));j=i
kes=kes[::-1]
for (k,mm,t),e,(a,b,g) in zip(cap,E,kes): print(f'{a:6.2f}-{b:6.2f} bekl {e:4.1f} gercek {b-a:4.1f} dur {g-b:.2f} | {t[:60]}')
json.dump([[k,mm,a,b,g] for (k,mm,t),(a,b,g) in zip(cap,kes)],open(sys.argv[3],'w'))
print(len(C),n,bas,son,len(x)/fs)

kotu=[t for (k,mm,t),e,(a,b,g) in zip(cap,E,kes) if not .5<(b-a)/e<1.7]
if kotu or len(C)<n-1: print('HIZALAMA SUPHELI:',kotu);sys.exit(3)
