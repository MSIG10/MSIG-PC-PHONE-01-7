from parts import C
import collections
nets=collections.defaultdict(list)
for c in C:
    for p,n in c['pins'].items(): nets[n].append(c['ref']+'.'+p)
print(len(C),'elementów',len(nets),'sieci; pojedyncze:',[ (n,v) for n,v in nets.items() if len(v)<2])
print('dublety ref',[r for r,k in collections.Counter(c['ref'] for c in C).items() if k>1])
hit=[]
for i,a in enumerate(C):
    for b in C[i+1:]:
        if a['b']==b['b'] and a['s']==b['s']:
            dx=max(a['x0'],b['x0'])-min(a['x1'],b['x1']);dz=max(a['z0'],b['z0'])-min(a['z1'],b['z1']);g=max(dx,dz)
            if g<.19: hit.append((a['ref'],b['ref'],round(g,2)))
print('odstęp <0,2:',hit)
K=[(27.0,141.3,2.25,1.5),(24.3,101.1,2.25,1.5),(31.7,140.5,2.25,1.25),(-3.6,151.9,1.7,2.1)]
for c in C:
    if c['b']!='glowna': continue
    for x,z,rf,rr in K:
        r=rf if c['s']=='F' else rr
        d=max(c['x0']-x,x-c['x1'],0)**2+max(c['z0']-z,z-c['z1'],0)**2
        if d**.5<r+.15: print('słupek',c['ref'],x,z,round(d**.5-r,2))
    if c['s']=='F' and c['x0']<19 and c['x1']>-33 and c['z0']<143.4 and c['z1']>113.4 and c['h']>1.25 and c['ref']!='H9': print('pod modemem za wysoki',c['ref'],c['h'])
    if c['x1']>34.0 and c['z0']<0: print('klocek ramy',c['ref'])
    if c['x0']<-36.5+.4 and c['ref']not in('U1',) or c['x1']>36.5-.09: print('krawędź',c['ref'],c['x0'],c['x1'])
    for z in(120,):
        if c['z0']<z+2.65 and c['z1']>z-2.65 and (c['x1']>35.95 or c['x0']<-35.95): print('wcięcie',c['ref'],z)

if 1:
    for c in C:
        if c['b']=='glowna' and c['z1']>145.2-.15 and c['ref']!='U1' and not(c['z0']>=145.2 and c['x0']>=-5.3+.2 and c['x1']<=11.5-.2 and c['z1']<=160.1): print('poza obrysem',c['ref'])

# płytka dolna: odstęp od stopek mostka i podkładek ramy (2,6 x 3,2 mm), od górnej krawędzi
from parts import SRUBY
for c in C:
    if c['b']!='dolna': continue
    for x,z in SRUBY:
        g=max(c['x0']-x-1.3,x-1.3-c['x1'],c['z0']-13.45,10.1-c['z1'])
        if g<.14: print('stopka mostka',c['ref'],x,round(g,2))
    if c['z1']>12.95: print('górna krawędź dolnej płytki',c['ref'])
