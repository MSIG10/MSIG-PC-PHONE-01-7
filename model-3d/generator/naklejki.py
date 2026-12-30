# Arkusz naklejek z kodami QR w skali 1:1 (A4, wektorowo). Rozmiary jak w modelach.
# Wymaga: pip install segno reportlab. Zapisuje naklejki-qr.pdf w bieżącym katalogu.
import segno,lab,re,sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor as H
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans'
pdfmetrics.registerFont(TTFont('S',F+'.ttf')); pdfmetrics.registerFont(TTFont('B',F+'-Bold.ttf'))
TEL='MSIG PC-PHONE 01 naprawa: 1 wylacz telefon 2 odkrec 18 srub M1,2 3 podwaz klapke u dolu 4 odlacz baterie'      # ta sama instrukcja co na klapce (gen25.py)
L=[('Podstawka podróżna',24,lab.URL,'l'),('Ładowarka Qi2',22,lab.URL,'l'),('Dok',26,lab.URL,'l'),('Dok z eGPU',26,lab.URL,'l'),('Gamepad',15,lab.URL,'l'),('Etui',20,lab.URL,'l'),('Telefon (instrukcja naprawy)',22,TEL,'m')]
c=canvas.Canvas('naklejki-qr.pdf',pagesize=(210*mm,297*mm)); c.setTitle('Naklejki QR do akcesoriów MSIG'); c.setAuthor('')
INK,LG=H(lab.INK),H(lab.LIGHT)
c.setFont('B',14); c.drawString(15*mm,278*mm,'Naklejki z kodem QR, skala 1:1')
c.setFont('S',8.5); c.drawString(15*mm,272*mm,'Drukuj w skali 100%, bez dopasowania do strony. Linijka na dole ma mieć 50 mm. Tnij po zewnętrznej krawędzi ramki.')
def one(cx,cy,S,txt,err):
    M=[list(r) for r in segno.make(txt,error=err,micro=False,boost_error=False).matrix_iter(border=4)]; n=len(M); fr=.03*S; p=(S-2*fr)/n
    c.setFillColor(INK); c.rect((cx-S/2)*mm,(cy-S/2)*mm,S*mm,S*mm,0,1)
    c.setFillColor(LG); c.rect((cx-S/2+fr)*mm,(cy-S/2+fr)*mm,(S-2*fr)*mm,(S-2*fr)*mm,0,1)
    c.setFillColor(INK); P=c.beginPath()
    for i,r in enumerate(M):
        j=0
        while j<n:
            if r[j]:
                k=j
                while k<n and r[k]: k+=1
                P.rect((cx-S/2+fr+j*p)*mm,(cy+S/2-fr-(i+1)*p)*mm,(k-j)*p*mm,p*mm); j=k
            else: j+=1
    c.drawPath(P,0,1); return p
y=252
for n,S,t,e in L:
    c.setFillColor(INK)
    for k in range(3): p=one(80+k*36,y,S,t,e)
    c.setFillColor(INK); c.setFont('B',10); c.drawString(15*mm,(y+1)*mm,n if len(n)<22 else 'Telefon'); c.setFont('S',8.5); c.drawString(15*mm,(y-4)*mm,f'{S} x {S} mm'+(', instrukcja naprawy' if 'Tel' in n else '')); print(n,S,round(p,2)); y-=34
c.setStrokeColor(INK); c.setLineWidth(.6); c.line(15*mm,20*mm,65*mm,20*mm)
for x in range(0,51,10): c.line((15+x)*mm,20*mm,(15+x)*mm,22*mm)
c.setFont('S',8.5); c.drawString(68*mm,19*mm,'50 mm'); c.showPage(); c.save()
