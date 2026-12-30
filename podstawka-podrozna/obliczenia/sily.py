# Siły w zawiasie i rozpórce podstawki: nacisk F na górną krawędź telefonu prostopadle do ekranu, statyka 2D
import math,sys,json
def run(HZ,E,PY,PZ,L,FZ,th,F,W=4.2,case=16.6,vtop=78):
    s,c=math.sin(math.radians(th)),math.cos(math.radians(th))
    # układ: u=(s,c) wzdłuż oparcia, n=(c,-s) w tył (prostopadle)
    P=(PY*s-(PZ-HZ)*c,HZ+PY*c+(PZ-HZ)*s); dz=P[1]-FZ; dy=math.sqrt(L*L-dz*dz)
    d=(dy/L,-dz/L)                       # kierunek rozpórki od kołka do stopki
    # siły na oparcie+telefon: F w kierunku n na vtop, ciężar W w połowie; rozpórka pcha w -d z siłą N
    q=(vtop*s-E*c,HZ+vtop*c+E*s); g=(41*s-(E+8)*c,HZ+41*c+(E+8)*s)
    M=(q[0]*(-F*s)-(q[1]-HZ)*(F*c))+(g[0]*(-W))       # moment wokół osi zawiasu (y,z): y*Fz-(z-HZ)*Fy
    # N*(y*(-dz_)-(z-HZ)*(-dy_)) 
    m=P[0]*(-d[1])-(P[1]-HZ)*(-d[0]); N=-M/m
    R=(-(F*c-N*d[0]),-(-F*s-W-N*d[1]))    # reakcja kołka zawiasu na oparcie (telefon opiera się tylko o oparcie)
    # składowe w układzie oparcia
    loc=lambda v:(v[0]*s+v[1]*c, v[0]*c-v[1]*s)
    return dict(N=round(N,1),hinge=[round(x,1) for x in R],hinge_loc=[round(x,1) for x in loc(R)],prop_loc=[round(x,1) for x in loc((-N*d[0],-N*d[1]))])
if __name__=='__main__':
    for th in(20,35,50): print(th,run(5.7,5.6,30,7.8,32,5.1,th,30))
