# Szuka błon: miejsc, gdzie dwie przeciwne ściany STL leżą bliżej niż 0,1 mm (ścianka, której nie widać w przekroju, a która zasłania otwór)
import trimesh,numpy as np,sys,collections
def find(f,tol=.1,h=.6):
    m=trimesh.load(f,process=True); N=m.face_normals; A=m.area_faces; c=m.triangles_center; k=A>1e-4
    G=collections.defaultdict(list)
    for i in np.where(k)[0]: G[tuple(np.round(N[i],2)+0.)].append(i)
    out=[]
    for n,ii in G.items():
        o=tuple(-np.array(n)+0.); jj=G.get(o)
        if not jj or n<o: continue
        n=np.array(N[ii[0]]); ii=np.array(ii); jj=np.array(jj); di=c[ii]@n; dj=c[jj]@n
        u=np.cross(n,[1,0,0] if abs(n[0])<.9 else [0,1,0]); u/=np.linalg.norm(u); v=np.cross(n,u)
        for d in np.unique(np.round(di,1)):
            a=ii[abs(di-d)<.06]; b=jj[abs(dj-d)<.06+tol]
            if not len(a) or not len(b) or min(A[a].sum(),A[b].sum())<1: continue
            P=np.concatenate([m.triangles[a],m.triangles[b]]).reshape(-1,3); q=np.stack([P@u,P@v],1); lo=q.min(0); sz=((q.max(0)-lo)/h).astype(int)+2
            if sz.prod()>4e6: continue
            def ras(t):
                I=np.full(sz,np.nan)
                for s in t:
                    T=m.triangles[s]; p=(np.stack([T@u,T@v],1)-lo)/h; a0=np.floor(p.min(0)).astype(int); b0=np.ceil(p.max(0)).astype(int)+1
                    X,Y=np.meshgrid(np.arange(a0[0],b0[0])+.5,np.arange(a0[1],b0[1])+.5,indexing='ij'); w=[(p[(r+1)%3,0]-p[r,0])*(Y-p[r,1])-(p[(r+1)%3,1]-p[r,1])*(X-p[r,0]) for r in range(3)]
                    k=((w[0]>=0)&(w[1]>=0)&(w[2]>=0))|((w[0]<=0)&(w[1]<=0)&(w[2]<=0)); S=I[a0[0]:b0[0],a0[1]:b0[1]]; S[k[:S.shape[0],:S.shape[1]]]=T[0]@n
                return I
            Ia,Ib=ras(a),ras(b); z=abs(Ia-Ib)<tol; ar=z.sum()*h*h
            if ar>3: xy=np.argwhere(z).mean(0)*h+lo; out.append((round(ar),(u*xy[0]+v*xy[1]+n*d).round(1).tolist(),n.round(2).tolist()))
    return sorted(out,reverse=True)
if __name__=='__main__':
    for f in sys.argv[1:]: r=find(f); print(f.split('/')[-1],'błony:',r[:6] if r else 'brak',flush=True)
