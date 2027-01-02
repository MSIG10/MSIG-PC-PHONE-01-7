# Upadek na dół telefonu z gniazdami uszczelek. Argument: lista JSON wybrań w tworzywie
cd "$(dirname "$0")/../obliczenia-ramy"
. ./geometria-rama-dlugi-bok.sh
E2=$(python3 -c "
import json,sys;d=json.loads('''$FIN''');d['al']+=[[4,11,-4,-1.6,4.2,7.9,'b'],[10.1,12.7,-4,-1.7,10.3,13.5,'b'],[-1.3,1.3,-4,-1.7,10.3,13.5,'r']];print(json.dumps(d))")
export GP=.7 KR=1 MASS=.4 ZL=9 PL=12000,.37,210 OMP_NUM_THREADS=2
(ULGA="$1" PORTY=1 EX="$E2" timeout 560 python3 f.py f17LW 0.9 > u3.txt 2>&1) &
wait
for v in u3; do echo $v; grep -h "1 kN" $v.txt | grep "róg dolny\|krawędź przez pe" | sed 's/aluminium.*; tworzywo dół/dół/; s/; tworzywo góra.*//' ; done
