import json,sys,subprocess,pathlib,time
from playwright.sync_api import sync_playwright
src,out=sys.argv[1:3];A=sys.argv[3:];par=A[0]=='par' if A else False;stills=[] if par else [float(x) for x in A]
D=json.load(open(src));b=0
for s in D['sahneler']: s['b']=b;b+=s['s']
D['sure']=b;FPS=30;here=pathlib.Path(__file__).parent
with sync_playwright() as p:
    R='cek' in D['sahneler'][0];br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);pg=br.new_page(viewport={'width':1920,'height':1080});pg.goto((here/('sahne.html' if R else 'sahne_duz.html')).as_uri())
    pg.evaluate('d=>init(d)',D);pg.evaluate("Promise.all([document.fonts.load('40px P','ğş'),document.fonts.load('40px I','ğş')])")
    if stills:
        for i,t in enumerate(stills): pg.evaluate('t=>draw(t)',t);pg.screenshot(path=f'{out}{i:02d}.png')
    else:
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','23' if R else '18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        n=int(b*FPS);N=int(A[2]) if len(A)>2 else 2;aralik=range(n) if not par else (range(n*int(A[1])//N,n*(int(A[1])+1)//N))
        for f in aralik: pg.evaluate('t=>draw(t)',f/FPS);ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close();ff.wait()
    br.close()
print('sure',b)
