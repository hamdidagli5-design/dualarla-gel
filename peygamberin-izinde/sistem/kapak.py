"""Kapak: arka/NN.jpg sahnesi + parsomen + yazi.  Tek basina: python3 sistem/kapak.py NN "Hz. X’in" "Hayatı" "Merak sorusu" CIKTI.jpg"""
import sys,pathlib
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).parent
def yap(k,nn,cikti):
    a=H/'arka'/f'{nn}.jpg'
    if not a.exists(): a=H/'arka'/'genel.jpg';print('UYARI: bu bolumun kapak sahnesi yok, genel sahne kullanildi')
    k=dict(k,arka=a.as_uri())
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1080});g.goto((H/'kapak.html').as_uri());g.evaluate('k=>doldur(k)',k);g.wait_for_timeout(300)
        g.screenshot(path=str(cikti),type='jpeg',quality=90);b.close()
if __name__=='__main__': yap(dict(ust=sys.argv[2],alt=sys.argv[3],not_=sys.argv[4]),sys.argv[1],sys.argv[5])
