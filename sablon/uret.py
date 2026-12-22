import json,subprocess,os,sys,numpy as np,cv2,wave
from playwright.sync_api import sync_playwright
H='''<html lang=tr><meta charset=utf8><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:radial-gradient(ellipse 75%% 55%% at 50%% 42%%,#f8f6e9 0,#e9e7d2 45%%,#cfceab 80%%,#b3b287 100%%);text-align:center;color:#0d0d0b}
svg{position:absolute;inset:0}.t{position:absolute;left:0;right:0;top:215px;z-index:2;font:900 64px/1.2 'Archivo Black';letter-spacing:-1px}.t b{color:#d92f2a;font-weight:900}
.m{position:absolute;left:85px;right:85px;top:540px;height:850px;display:flex;flex-direction:column;justify-content:center;gap:44px}
.d{font:700 %dpx/1.42 'Liberation Sans'}.d i{font-size:.8em;color:#6d5a1c}.r{width:300px;height:3px;margin:0 auto;background:linear-gradient(90deg,transparent,#a8872f,transparent)}
.a{font:italic 400 41px/1.4 'Liberation Sans';color:#26261d}.s{font:700 32px 'Liberation Sans';color:#7a6114}
.h{position:absolute;top:1400px;left:0;right:0;font:700 44px 'Liberation Sans';display:flex;justify-content:center;align-items:center;gap:30px}.h span{font:92px 'Noto Color Emoji'}
.f{position:absolute;top:1535px;left:0;right:0;font:700 32px 'Liberation Sans'}</style><svg id=s width=1080 height=1920><defs><linearGradient id=g x2=1 y2=1><stop stop-color=#8d6f22 /><stop offset=.35 stop-color=#e3c878 /><stop offset=.6 stop-color=#9c7b28 /><stop offset=1 stop-color=#d9bb66 /></linearGradient><linearGradient id=l x2=1 y2=1><stop stop-color=#e6e5c4 /><stop offset=1 stop-color=#7f8455 /></linearGradient></defs></svg>
<div class=t><b>%s</b><br>%s</div><div class=m><div class=d>%s</div><div class=r></div><div class=a>%s</div><div class=s>%s</div></div><div class=h><span>🤲🏻</span>ÂMİN<span>🤲🏻</span></div><div class=f>ABONE OL, DUA ZİNCİRİNE KATIL</div>
<script>const N='http://www.w3.org/2000/svg',S=document.getElementById('s');const P=(d,o,p=S)=>{const e=document.createElementNS(N,'path');e.setAttribute('d',d);for(const k in o)e.setAttribute(k,o[k]);p.append(e);return e};
const fr=(a,w)=>{const c=60,x=a,y=a+20,X=1080-a,Y=1920-a-20;P(`M${x+c} ${y}H${X-c}V${y+c/2}H${X-c/2}V${y+c}H${X}V${Y-c}H${X-c/2}V${Y-c/2}H${X-c}V${Y}H${x+c}V${Y-c/2}H${x+c/2}V${Y-c}H${x}V${y+c}H${x+c/2}V${y+c/2}H${x+c}Z`,{fill:'none',stroke:'url(#g)','stroke-width':w})};fr(38,5);fr(54,2);
let sd=7;const R=()=>(sd=(sd*16807)%%2147483647)/2147483647;
const br=(x,y,ang,L,n)=>{const g=document.createElementNS(N,'g');g.setAttribute('transform',`translate(${x} ${y}) rotate(${ang})`);S.append(g);const cy=t=>-Math.sin(t*2.2)*L*.11;let d='M0 0';for(let i=1;i<=20;i++)d+=`L${L*i/20} ${cy(i/20)}`;P(d,{fill:'none',stroke:'#77713f','stroke-width':4},g);for(let i=1;i<=n;i++){const t=i/n,s=i%%2?1:-1,l=(120-45*t)*(.85+R()*.3),w=l*.17,a=(i==n?-14:s*(38+R()*16)-8);P(`M0 0C${l*.3} ${-w} ${l*.75} ${-w} ${l} 0C${l*.7} ${w*.8} ${l*.3} ${w} 0 0Z`,{fill:'url(#l)',stroke:'#70743f','stroke-width':1.2,transform:`translate(${L*t} ${cy(t)}) rotate(${a})`},g);P(`M4 0L${l*.9} 0`,{stroke:'#fbf8dc','stroke-width':1.3,opacity:.6,transform:`translate(${L*t} ${cy(t)}) rotate(${a})`},g)}};
br(1095,-20,150,330,12);br(1100,60,112,330,11);br(-10,1935,-56,380,13);br(-20,1700,-76,330,11);br(110,1940,-22,300,9);</script>'''
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Fon sesleri: Pixabay parçaları, yayınlanmış videoların ses kanalından alınır (sırayla döner)
SESLER=['20261222_2_Uyku_Duasi_ney','20261223_1_Agri_Duasi_sufi','20261223_2_Hz_Yunus_Duasi_flut','20261224_2_Gece_Uyaninca_ney','20261224_1_Hz_Musa_Duasi_sufi']
# Kullanım: python3 sablon/uret.py kartlar/2026-12-24.json CIKTI_KLASORU
D=json.load(open(sys.argv[1]));C=D['videolar'];os.makedirs(sys.argv[2],exist_ok=True);os.chdir(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch()
    for c in C:
        g=b.new_page(viewport={'width':1080,'height':1920})
        g.set_content(H%(c['ds'],c['red'],c['black'],c['dua'],c['mean'],c['src']));g.wait_for_timeout(400);g.screenshot(path=c['id']+'.png')
        print(c['id'],g.evaluate("[...document.querySelectorAll('.t,.d,.a,.s')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)})"))
    b.close()

# ses: özgün, telifsiz yumuşak fon (10 sn, dikişsiz döngü)
sr=44100;T=10;n=sr*T;t=np.arange(n)/sr;L=np.zeros(n);Rr=np.zeros(n)
def q(f):return round(f*T)/T
for f,a in[(73.42,.5),(110,.38),(146.83,.42),(174.61,.26),(220,.24),(293.66,.13),(349.23,.07),(440,.05)]:
    for k,(d,ph) in enumerate([(0,0),(.1,1.3),(-.1,2.6)]):
        e=.7+.3*np.sin(2*np.pi*(1+k)*t/T+ph+f);w=a*e*np.sin(2*np.pi*(q(f)+d)*t+ph)
        L+=w*(1-.25*k);Rr+=w*(.5+.25*k)
def bell(f,at,a):
    global L,Rr
    e=np.zeros(n);m=n;x=np.arange(m)/sr;y=a*np.exp(-x*1.1)*(1-np.exp(-x*25))*(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x)*np.exp(-x*2))
    y*=np.clip((T-x)/1,0,1);y=np.roll(y,int(at*sr));L+=y*.8;Rr+=np.roll(y,900)
for f,at in[(293.66,.4),(349.23,1.9),(440,3.4),(392,4.9),(349.23,6.2),(329.63,7.4),(293.66,8.6)]:bell(f,at,.42)
st=np.stack([L,Rr],1);st=st/np.abs(st).max()*.6
w=wave.open('fon.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
# görüntü: sabit kart + süzülen altın ışık zerreleri, döngü
rng=np.random.default_rng(4);K=46;px=rng.uniform(0,1080,K);py=rng.uniform(0,2000,K);r=rng.integers(4,13,K);ph=rng.uniform(0,6.28,K);sw=rng.uniform(10,40,K)
sp=[]
for i in range(K):
    R=int(r[i])*3;yy,xx=np.mgrid[-R:R+1,-R:R+1];g=np.exp(-(xx**2+yy**2)/(2*(r[i]/1.7)**2));sp.append((g[...,None]*np.array([60,190,250])[None,None]).astype(np.float32))
for c in C:
    im=cv2.imread(c['id']+'.png');mask=np.ones((1920,1080),np.float32);mask[200:480]=.25;mask[600:1340,90:990]=.25
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','fon.wav','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',c['id']+'_tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(300):
        u=f/300;o=im.copy()
        for i in range(K):
            x=int(px[i]+sw[i]*np.sin(2*np.pi*u+ph[i]));y=int((py[i]-2000*u*(1 if i%5==0 else 0)-60*np.sin(2*np.pi*u+ph[i]))%2000)-40
            R=sp[i].shape[0]//2
            if x-R<0 or y-R<0 or x+R>=1080 or y+R>=1920:continue
            al=(.35+.35*np.sin(2*np.pi*2*u+ph[i]*3))*mask[y,x]
            reg=o[y-R:y+R+1,x-R:x+R+1];a=sp[i][...,2:3]/250*al
            reg[:]=(reg*(1-a)+np.array([120,225,255])*a).astype(np.uint8)
        p.stdin.write(o.tobytes())
    p.stdin.close()
    assert p.wait()==0;os.replace(c['id']+'_tmp.mp4',c['id']+'.mp4')
# fon sesini yerleştir (10,8 sn)
import datetime
gun=datetime.date.fromisoformat(D['tarih']).toordinal() if D.get('tarih') else 0
for k,c in enumerate(C):
    ses=c.get('ses') or SESLER[(gun*2+k)%len(SESLER)]
    g=c['id']+'.mp4';y=c['id']+'_s.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','1','-i',g,'-i',f'{KOK}/videolar/{ses}.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','-t','10.8','-movflags','+faststart',y],check=True)
    os.replace(y,g);print(c['id'],'ses:',ses)
