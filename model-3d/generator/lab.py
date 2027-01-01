# Napisy i kod QR na akcesoriach: układ jak na zdjęciu MSIG (QR w ramce po lewej, obok MSIG i nazwa pod spodem)
# Wymaga: pip install segno
import segno
URL='HTTPS://GITHUB.COM/MSIG10/MSIG-PC-PHONE-01-7'      # publiczne repozytorium projektu, zmiana adresu tylko tutaj
W10={'MSIG':35.5,'PC-PHØNE 01':91.5,'Wireless Charging':131.4,'Dock':34.8,'eGPU Dock':77.6,'Travel Stand':89.3,'Gamepad':72.4,'Case':36.4}  # szerokość przy wysokości 10 mm
LIGHT,INK='#f4ead8','#22292d'
g=lambda v:f'{round(v,3):g} mm'
def runs(txt,S,cx=0,cy=0,dark=True,err='l',q=4,fr=.03):
    """Prostokąty kodu QR w kwadracie S; ramka fr*S przy krawędzi; dark: pola ciemne, inaczej jasne tło z ramką"""
    M=[list(r) for r in segno.make(txt,error=err,micro=False,boost_error=err=='l' and False).matrix_iter(border=q)]; n=len(M); F=fr*S; p=(S-2*F)/n; o=[]
    for i,r in enumerate(M):
        j=0
        while j<n:
            if bool(r[j])==dark:
                k=j
                while k<n and bool(r[k])==dark: k+=1
                o.append(f'rect({g((k-j)*p+.02)}, {g(p+.02)}, center: [{g(cx+((j+k)/2-n/2)*p)}, {g(cy+(n/2-i-.5)*p)}])'); j=k
            else: j+=1
    frame=f'(rect({g(S)}, {g(S)}, center: [{g(cx)}, {g(cy)}]) - rect({g(S-2*F)}, {g(S-2*F)}, center: [{g(cx)}, {g(cy)}]))'
    return o,frame,p
def sticker(path,S):
    o,fr,p=runs(URL,S)
    t=f'partdown 3\npart "Naklejka z kodem QR" {{\n  material "Vinyl film" (density: 1300 kg/m3)\n  color "{LIGHT}"\n  bought\n  // rough: naklejka {S} x {S} mm, pole kodu {p:.2f} mm, kod prowadzi do repozytorium projektu\n'
    t+=f'  sketch plan on xy {{ a = rect({g(S)}, {g(S)}) }}\n  film = extrude(plan, 0.15 mm)\n  sketch qr_plan on xy(0.15 mm) {{ f = {fr}\n    '+'\n    '.join(f'q{i} = {e}' for i,e in enumerate(o))+f' }}\n  qr = cut(qr_plan, depth: 0.04 mm)\n  color qr.floor "{INK}"\n  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}}\n'
    open(path,'w').write(t)
def words(S,name,cx,cy,h1=None,gap=None):
    """Napis obok kodu: zwraca kształty tekstu i środek kodu; cały blok ma środek w cx, cy"""
    h1=h1 or .42*S; w1=W10['MSIG']*h1/10; h2=min(.55*h1,w1*10/W10[name]); gp=.12*S; H=h1+gp+h2; GP=S*.2 if gap is None else gap; T=S+GP+w1; x0=cx-T/2
    tx=x0+S+GP-.088*h1
    return [f'text("MSIG", height: {g(h1)}, font: bold, at: [{g(tx)}, {g(cy+H/2-h1)}], align: left)',f'text("{name}", height: {g(h2)}, font: sans, at: [{g(x0+S+GP-.1*h2)}, {g(cy-H/2)}], align: left)'],(x0+S/2,cy),T,h2
def block(plane,S,name,cx,cy,ink,org,z,x,y,depth=.4,tag='mark',gap=None):
    """Kieszeń na naklejkę i napis na płaszczyźnie; org: punkt 3D odpowiadający [0,0] szkicu, osie z (na zewnątrz), x, y w 3D"""
    t,(qx,qy),T,h2=words(S,name,cx,cy,gap=gap)
    c=[org[i]+qx*x[i]+qy*y[i]-.2*z[i] for i in range(3)]
    s=f'  // Nazwa i kod QR, jak na wzorze MSIG\n  sketch {tag}_plan on {plane} {{ '+'\n    '.join(f'w{i} = {e}' for i,e in enumerate(t))+f' }}\n  {tag} = cut({tag}_plan, depth: {g(depth)})\n  color {tag}.floor "{ink}"\n'
    s+=f'  sketch {tag}_qr_plan on {plane} {{ a = rect({g(S+.4)}, {g(S+.4)}, center: [{g(qx)}, {g(qy)}]) }}\n  {tag}_qr = cut({tag}_qr_plan, depth: 0.2 mm)\n'
    s+=f'  frame qr_seat = place(origin: [{g(c[0])}, {g(c[1])}, {g(c[2])}], z: [{", ".join(map(str,z))}], x: [{", ".join(map(str,x))}])\n'
    return s
def front(plane,name,h,cx,base,ink,depth=.4,tag='front_name'):
    return f'  // Sam napis z przodu\n  sketch {tag}_plan on {plane} {{ a = text("MSIG {name}", height: {g(h)}, font: bold, at: [{g(cx)}, {g(base)}], align: center) }}\n  {tag} = cut({tag}_plan, depth: {g(depth)})\n  color {tag}.floor "{ink}"\n'
def logo(plane,name,x0,base,ink,h=3,depth=.4,tag='front_name'):
    """Subtelne logo jak na ramce MSIG PC-TV (tam 4 mm na 34 cale, 5 mm na większych): ten sam krój, ciemne, wgłębione 0,4 mm, lewy dolny róg. Akcesoria 3 mm, skrzynka eGPU 4 mm"""
    return f'  // Logo jak na ramce MSIG PC-TV: małe, w lewym dolnym rogu\n  sketch {tag}_plan on {plane} {{ a = text("MSIG {name}", height: {g(h)}, font: bold, at: [{g(x0)}, {g(base)}], align: left) }}\n  {tag} = cut({tag}_plan, depth: {g(depth)})\n  color {tag}.floor "{ink}"\n'
# Subtelne oznaczenie telefonu i etui: pionowe logo przy lewej krawędzi plecków, kolor w kolorze tła, pod nim mały kod QR bez ramki
PHONE_TXT='NAPRAWA PC-PHONE 01: 1 WYLACZ 2 ODKREC 18 SRUB 3 PODWAZ OD DOLU 4 ODLACZ BATERIE'
def tall(name,Y,ink,x=33,z=25.5,h=2.6,depth=.05,tag='name'):
    """Pionowe logo czytane od dołu do góry. Y: położenie plecków, x: lewa krawędź liter od osi telefonu, z: początek napisu"""
    return f'  // Subtelne logo pionowo przy krawędzi, w kolorze zbliżonym do tła\n  frame {tag}_face = place(origin: [0, {g(Y)}, 0], z: [0, 1, 0], x: [0, 0, 1])\n  sketch {tag}_plan on {tag}_face {{ a = text("MSIG {name}", height: {g(h)}, font: bold, at: [{g(z)}, {g(x-h)}], align: left) }}\n  {tag} = cut({tag}_plan, depth: {g(depth)})\n  color {tag}.floor "{ink}"\n'
def small_qr(txt,plane,S,ink,field,err,x=33,z=10,tag='qr'):
    """field: jasne pole kodu na ciemnym tle (z marginesem w środku), inaczej same ciemne moduły na jasnym tle"""
    o,_,p=runs(txt,S,-x+S/2,z+S/2,dark=not field,err=err,q=4 if field else 0,fr=0)
    return f'  // Mały kod QR, moduł {p:.2f} mm\n  sketch {tag}_plan on {plane} {{ '+'\n    '.join(f'q{i} = {e}' for i,e in enumerate(o))+f' }}\n  {tag} = cut({tag}_plan, depth: 0.05 mm)\n  color {tag}.floor "{ink}"\n'
def bez_napisu(t):
    """Etui bez nazwy i kodu: w złożeniach napis jest tylko w modelu etui"""
    return t[:t.index('  frame back_face')]+t[t.index('  frame home'):]
