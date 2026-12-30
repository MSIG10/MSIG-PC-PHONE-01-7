import sys; from case import *; from multiprocessing import Pool; import pickle
RUNS={'t16':(prof(16,te=18),18.4),'t14':(prof(14,te=16),17.0),'t12':(prof(12,te=14),15.2),'t10':(prof(10,te=12),13.2)}
def go(a):
    n,(t,te,q,kw)=a; os.environ['OMP_NUM_THREADS']='1'
    vn=kw.pop('vane',None); build(n,prof(t,te=te,**kw),q/3600,VE=kw.get('vend',140),vane=vn); run(n); r=res(n); pickle.dump({k:r[k] for k in('it','pin','V','H')}|{'q':q,'t':t},open(n+'.pkl','wb')); return n,r['it'],r['pin'],[round(float(np.interp(v,r['V'],r['H'])),1) for v in range(80,141,10)]
if __name__=='__main__':
    J=eval(sys.argv[1]); 
    with Pool(4) as p:
        for x in p.imap_unordered(go,J.items()): print(x,flush=True)
