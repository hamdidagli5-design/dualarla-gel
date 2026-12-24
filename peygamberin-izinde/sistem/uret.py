"""Kullanim:
  uret.py metin  BOLUM.py                 -> seslendirme metni ve karakter sayisi
  uret.py kare   BOLUM.py CIKTI           -> her sahneden kontrol karesi (CIKTI/kontrol.jpg)
  uret.py video  BOLUM.py SES CIKTI AD [KELIME.json] -> CIKTI/AD.mp4 ve CIKTI/AD.jpg (kapak)"""
import sys,json,subprocess as sp,pathlib,importlib.util,numpy as np
H=pathlib.Path(__file__).parent;sys.path.insert(0,str(H));import kit
def calis(*a): sp.run([str(x) for x in a],check=True)
m=importlib.util.spec_from_file_location('bolum',sys.argv[2]);M=importlib.util.module_from_spec(m);m.loader.exec_module(M)
D=dict(etiket=M.ETIKET,sahneler=M.S);is_=sys.argv[1]
def kareler(j,O):
    J=json.load(open(j));b=0;T=[]
    for s in J['sahneler']:                      # her kamera cekiminden bir kare
        n=len(s.get('cek',[1]));A=s['alt'];B=[0]+([a[0] for a in A[:-1]] if n==len(A) else [s['s']*i/n for i in range(1,n)])+[s['s']]
        T+=[round(b+B[i+1]-.5,2) for i in range(n)];b+=s['s']
    for f in O.glob('k_*.png'): f.unlink()
    calis('python3',H/'ciz.py',j,O/'k_',*T)
    calis('ffmpeg','-v','error','-y','-i',O/'k_%02d.png','-vf',f'scale=480:-1,tile=4x{-(-len(T)//4)}:padding=5','-frames:v','1',O/'kontrol.jpg')
if is_=='metin': t=kit.okunus(M.S);print(t);print('KARAKTER:',len(t),file=sys.stderr);sys.exit()
O=pathlib.Path(sys.argv[3] if is_=='kare' else sys.argv[4]);O.mkdir(parents=True,exist_ok=True);j=O/'ham.json';json.dump(D,open(j,'w'),ensure_ascii=False)
if is_=='kare': kareler(j,O);sys.exit()
SES,AD=sys.argv[3],sys.argv[5]
calis('ffmpeg','-v','error','-y','-i',SES,'-ac','1','-ar','24000','-c:a','pcm_s16le',O/'ham.wav')
if len(sys.argv)>6:   # ElevenLabs: kelime saatleri verildi
    calis('python3',H/'nefes.py',O/'ham.wav',sys.argv[6],j,O/'nefes.wav',O/'kesim.json');(O/'nefes.wav').replace(O/'ham.wav')
else: calis('python3',H/'hizala.py',O/'ham.wav',j,O/'kesim.json')
from scipy.io import wavfile
from scipy.signal import fftconvolve,butter,sosfilt
fs,x=wavfile.read(O/'ham.wav');tam=round(len(x)/fs+2.5,2)
g={}
for k,mm,a,b,c in json.load(open(O/'kesim.json')): g.setdefault(k,[]).append((a,b))
n=len(D['sahneler']);bas=[0 if k==0 else g[k][0][0]-.25 for k in range(n)]+[tam]
for k,S in enumerate(D['sahneler']):
    s0=bas[k];ns=bas[k+1]-s0;o=ns/S['s'];c=g[k];S['s']=ns
    S['alt']=[[(c[i+1][0]-.12-s0) if i+1<len(c) else 999,t[1]] for i,t in enumerate(S['alt'])]
    for e in S['el']:
        e['d']=round(e.get('d',0)*o,2)
        if e['k']=='kart':
            a,b=c[-1];e['d']=max(0,a-s0-.7) if len(c)>1 else .1
            e['kb']=(a-s0-e['d']) if len(c)>1 else .3;e['ka']=(b-a)*.85/len(e['t'].split())
j2=O/'son.json';json.dump(D,open(j2,'w'),ensure_ascii=False)
calis('ffmpeg','-v','error','-y','-i',O/'ham.wav','-af',f'aresample=48000,highpass=f=65,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=0.9:g=1.5,acompressor=threshold=-24dB:ratio=2:attack=12:release=180:knee=6,aformat=channel_layouts=stereo,apad=whole_dur={tam}','-c:a','pcm_f32le',O/'e1.wav')
fs,x=wavfile.read(O/'e1.wav');rng=np.random.default_rng(3);N=int(.9*fs);t=np.arange(N)/fs;sos=butter(2,[250,5000],'band',fs=fs,output='sos');w=np.zeros_like(x)
for c in (0,1):
    ir=sosfilt(sos,rng.standard_normal(N)*np.exp(-t*6.9/.8));ir[:int(.018*fs)]=0;ir/=np.sqrt((ir**2).sum());w[:,c]=fftconvolve(x[:,c],ir)[:len(x)]
wavfile.write(O/'e2.wav',fs,(x+w*10**(-23/20)).astype(np.float32))
q=sp.run(['ffmpeg','-hide_banner','-i',O/'e2.wav','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
I=float(q.split('"input_i" : "')[1].split('"')[0])
calis('ffmpeg','-v','error','-y','-i',O/'e2.wav','-af',f'volume={-14-I}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000',O/'son.wav')
kareler(j2,O)
import hashlib,time
N=8;iz=hashlib.md5(j2.read_bytes()+(H/'sahne.html').read_bytes()).hexdigest()   # biten parcalar atlanir: kesilirse ayni komut kaldigi yerden surer
is_l=[i for i in range(N) if not ((O/f'p{i}.ok').exists() and (O/f'p{i}.ok').read_text()==iz)];kosan={}
while is_l or kosan:
    while is_l and len(kosan)<2: i=is_l.pop(0);kosan[i]=sp.Popen(['python3',H/'ciz.py',j2,O/f'p{i}.mp4','par',str(i),str(N)])
    for i,p in list(kosan.items()):
        if p.poll() is not None: assert p.returncode==0;(O/f'p{i}.ok').write_text(iz);kosan.pop(i)
    time.sleep(1)
(O/'l.txt').write_text(''.join(f'file p{i}.mp4\n' for i in range(N)))
calis('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O/'l.txt','-i',O/'son.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O/f'{AD}.mp4')
import kapak;kapak.yap(M.KAPAK,AD[:2],O/f'{AD}.jpg')
calis('ffprobe','-v','error','-show_entries','format=duration,size','-of','csv',O/f'{AD}.mp4')
