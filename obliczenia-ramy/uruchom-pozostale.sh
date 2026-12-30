# r.sh nazwa json [lf]
export KR=1 MASS=.4 ZL=${ZL:-9} PL=12000,.37,210; EX="$2" python3 f.py ${V:-f17LW} ${3:-0.9} > o_$1.txt 2>&1
python3 - $1 <<'P'
import re,sys
t=open(f'o_{sys.argv[1]}.txt').read(); r=[]
for l in t.splitlines():
    m=re.match(r'f17\w* \| (.*?) na 1 kN: aluminium: vM (\d+) \(max (\d+)\).*? @(\[.*?\]) ; tworzywo dół vM ([\d.]+) @(\[.*?\]) ; tworzywo góra vM ([\d.]+) @(\[.*?\])',l)
    if m and m.group(1) in('róg dolny','róg górny','dolna krawędź przez pełne etui','bok przez nowe etui','bok przez etui, sam środek','bok przez etui, same końce','lewy bok przez etui, sam środek','prawy bok razem','lewy bok razem'):
        r.append(f"  {m.group(1)[:32]:32s} al {m.group(2)} dół {m.group(5)} {m.group(6)} góra {m.group(7)} {m.group(8)}")
r+=[l[:420] for l in t.splitlines() if 'powyżej' in l]
print(sys.argv[1]); print('\n'.join(r) if r else t[-1500:])
P
