"""ElevenLabs sesi icin: kelime saatleriyle hizalar, cumle ve sahne aralarina nefes ekler, hafif yavaslatir.
nefes.py SES.wav KELIME.json HAM.json CIKTI.wav KESIM.json   (KELIME: transcripts[0].words)"""
import sys,json,re,subprocess as sp,numpy as np,pathlib,difflib
sys.path.insert(0,str(pathlib.Path(__file__).parent));import kit
from scipy.io import wavfile
ses,kel,ham,cik,kes=sys.argv[1:6];YAVAS=.94;AYNI,SAHNE=.62,1.05   # hedef bosluklar (sn)
W=[w for w in json.load(open(kel)) if w['type']=='word'];D=json.load(open(ham))
sade=lambda s:re.sub(r'[^\w]','',s.replace('İ','i').replace('I','ı').lower())
cap=[];S=[]
for k,s in enumerate(D['sahneler']):
    for m,a in enumerate(s['alt']):
        w=[sade(x) for x in kit.okunus([dict(alt=[[0,a[1]]])]).split()];cap.append((k,m,len(S),len(S)+len(w)-1,a[1]));S+=w
T=[sade(w['text']) for w in W];sm=difflib.SequenceMatcher(None,S,T,autojunk=False);es={}
for b in sm.get_matching_blocks():
    for i in range(b.size): es[b.a+i]=b.b+i
oran=len(es)/max(len(S),len(T));print('metin uyumu',round(oran,3))
if oran<.95 or any(c[2] not in es or c[3] not in es for c in cap): print('HIZALAMA SUPHELI');sys.exit(3)
tmp=cik+'.y.wav';sp.run(['ffmpeg','-v','error','-y','-i',ses,'-af',f'atempo={YAVAS}','-ac','1','-ar','24000','-c:a','pcm_s16le',tmp],check=True)
fs,x=wavfile.read(tmp);h=fs//100;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h).astype(float)**2).mean(1))
def sessiz(a,b):  # iki kelime arasindaki en sessiz an
    i,j=max(0,int((a-.12)*100)),min(len(r),int((b+.12)*100)+1);q=np.convolve(r[i:j],np.ones(5)/5,'same');return (i+int(q.argmin()))/100
b=[(W[es[c[2]]]['start']/YAVAS,W[es[c[3]]]['end']/YAVAS) for c in cap]
kesit=[0]+[sessiz(b[i][1],b[i+1][0]) for i in range(len(cap)-1)]+[len(x)/fs]
out=[];t=0;R=[];f=int(.012*fs);ram=np.linspace(0,1,f);es_=max(120,.02*r.max())
for i,c in enumerate(cap):
    p=x[int(kesit[i]*fs):int(kesit[i+1]*fs)].astype(float);e=np.where(np.sqrt((p[:len(p)//h*h].reshape(-1,h)**2).mean(1))>es_)[0]
    p=p[max(0,(e[0]-6)*h):min(len(p),(e[-1]+16)*h)];p[:f]*=ram;p[-f:]*=ram[::-1]
    a=t;out.append(p);t+=len(p)/fs;bosluk=0 if i==len(cap)-1 else (AYNI if cap[i+1][0]==c[0] else SAHNE)-.2
    out.append(np.zeros(int(bosluk*fs)));t+=int(bosluk*fs)/fs;R.append([c[0],c[1],round(a+.05,3),round(a+len(p)/fs-.14,3),round(t+.05,3)]);print(f'{R[-1][2]:6.2f}-{R[-1][3]:6.2f} {c[4][:60]}')
wavfile.write(cik,fs,np.concatenate(out).astype(np.int16));json.dump(R,open(kes,'w'));pathlib.Path(tmp).unlink();print('sure',round(t,1))
