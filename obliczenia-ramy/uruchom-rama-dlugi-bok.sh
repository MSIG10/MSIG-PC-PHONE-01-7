# krótkie podsumowanie
. ./geo.sh
./r.sh $1 "$2" ${3:-0.9} >/dev/null
python3 - $1 <<'P'
import re,sys
t=open(f'o_{sys.argv[1]}.txt').read();F={};C={}
for l in t.splitlines():
    m=re.match(r'f17\w* \| (.*?): sztywność (\d+) N/mm, siła przy 1 m = (\d+)',l)
    if m: F[m.group(1)]=float(m.group(3))
    m=re.match(r'f17\w* \| (.*?) na 1 kN: aluminium: vM (\d+).*?tworzywo dół vM ([\d.]+) @(\[.*?\]) ; tworzywo góra vM ([\d.]+) @(\[.*?\])',l)
    if m: C[m.group(1)]=(float(m.group(3)),m.group(4),float(m.group(5)),m.group(6))
al=re.findall(r'(\w+ bok razem) przy.*?503 MPa: ([\d.]+) mm3.*?max (\d+)',t)
k=(.371/.4)**.5
print(sys.argv[1],'| goły: '+', '.join(f"{n} {F[n]*k/1000:.1f} kN {max(C[n][0],C[n][2])*F[n]*k/1000:.0f} MPa" for n in('róg dolny','róg dolny lewy','róg górny')),'| w etui na kN: róg %.1f, dół %.1f, bok P %.1f/%.1f L %.1f/%.1f, środek %.1f/%.1f'%(max(C['róg dolny przez etui'][::2]),C['dolna krawędź przez pełne etui'][0],C['prawy bok razem'][0],C['prawy bok razem'][2],C['lewy bok razem'][0],C['lewy bok razem'][2],C['bok przez etui, sam środek'][0],C['bok przez etui, sam środek'][2]),'| al>503',al)
P
