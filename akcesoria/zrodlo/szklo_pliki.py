# Pliki szkła: obrócenie wydruków na płasko i obrys DXF dla dostawcy szkła
# Potrzebuje ramka-do-szkla.stl i szklo-probne.stl wyeksportowanych z model-3d, w bieżącym katalogu
import numpy as np, struct, ezdxf
def rd(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[80:84])[0]
    return np.frombuffer(b[84:],dtype=np.dtype([('v','<f4',(4,3)),('a','<u2')]),count=n)['v'].copy()
def wr(f,v,h):
    a=np.zeros(len(v),dtype=np.dtype([('v','<f4',(4,3)),('a','<u2')])); a['v']=v
    open(f,'wb').write(h.encode().ljust(80,b' ')+struct.pack('<I',len(v))+a.tobytes())
for f in('ramka-do-szkla','szklo-probne'):
    v=rd(f'{f}.stl'); w=np.stack([v[...,0],-v[...,2],v[...,1]],-1)
    p=w[:,1:]; lo=p.reshape(-1,3).min(0); hi=p.reshape(-1,3).max(0); c=(lo+hi)/2; c[2]=lo[2]; w[:,1:]-=c
    e=np.cross(w[:,2]-w[:,1],w[:,3]-w[:,1]); print(f,(hi-lo).round(3),'obj cm3',round(float((w[:,1]*e).sum())/6000,3))
    wr(f'{f}-plasko.stl',w.astype('<f4'),f)
W,H,R=76.0,163.0,6.0
d=ezdxf.new('R2000'); d.units=ezdxf.units.MM; m=d.modelspace()
for n,c in(('CIECIE',7),('OBRAZ_EKRANU_TYLKO_PODGLAD',5),('APARAT_TYLKO_PODGLAD',1),('OPIS',3)): d.layers.add(n,color=c)
def rr(w,h,r,layer):
    x,y=w/2,h/2; b=np.tan(np.pi/8)
    pts=[(-x+r,-y,0),(x-r,-y,b),(x,-y+r,0),(x,y-r,b),(x-r,y,0),(-x+r,y,b),(-x,y-r,0),(-x,-y+r,b)]
    m.add_lwpolyline(pts,format='xyb',close=True,dxfattribs={'layer':layer})
rr(W,H,R,'CIECIE'); rr(74.4,161.4,5.2,'OBRAZ_EKRANU_TYLKO_PODGLAD')
m.add_circle((0,157-83.5),2.1,dxfattribs={'layer':'APARAT_TYLKO_PODGLAD'})
for i,t in enumerate(['SZKLO HARTOWANE 76.0 x 163.0 mm, ROGI R6.0, TOLERANCJA +0 / -0.2 mm','GRUBOSC 0.33 mm, KLEJ DO 0.25 mm NA CALEJ POWIERZCHNI','KRAWEDZ 2.5D, BEZ OTWOROW, BEZ NADRUKU','CIAC TYLKO WARSTWE CIECIE']):
    m.add_text(t,height=3,dxfattribs={'layer':'OPIS'}).set_placement((48,60-6*i))
d.saveas('szklo-hartowane.dxf')
q=ezdxf.readfile('szklo-hartowane.dxf'); print('błędy DXF',len(q.audit().errors)); from ezdxf import bbox,path
p=[e for e in q.modelspace() if e.dxf.layer=='CIECIE'][0]; bb=bbox.extents([p]); print(p.closed,bb.size)
pl=np.array([(v.x,v.y) for v in path.make_path(p).flattening(.005)]); print('pole mm2',abs((pl[:-1,0]*pl[1:,1]-pl[1:,0]*pl[:-1,1]).sum())/2,'oczekiwane',W*H-(4-np.pi)*R*R)
