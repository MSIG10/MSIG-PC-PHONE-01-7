# przybliżenie: końce z żeberkami (ułamek f, wysokość h) w szeregu z litą warstwą, środek z ulgą 0,5 mm; materiał jednorodnie ściskany
import numpy as np
mu=10;B=12.6
def lay(t):
    d=np.linspace(0,t*.7,400);l=1-d/t;return d,B*mu*(l**-3-l)
def end(t,f,h):
    if f>=1: return lay(t)
    d1,F1=lay(h);d2,F2=lay(t-h);F=np.linspace(0,min(F1[-1]*f,F2[-1]),400);return np.interp(F,F1*f,d1)+np.interp(F,F2,d2),F
for t in(1.6,1.9):
  for f,h in((1,0),(.5,.75),(.35,.75),(.25,.75)):
    dE,FE=end(t,f,h);dm,Fm=lay(t-.55);dr,Fr=lay(t)
    d=np.linspace(0,1.05,800);e=np.interp(d,dE,FE)*28;m=np.interp(d-.5,dm,Fm)*105*(d>.5)+np.interp(d,dr,Fr)*105*.1;F=e+m
    E=np.cumsum(np.r_[0,(F[1:]+F[:-1])/2*np.diff(d)])/1000+F**2/2/20000/1000
    x=np.interp(4.02,E,d);print(t,f,'d %.2f F %.0f końce %.0f środek %.0f  tworzywo ok. %.0f MPa'%(x,np.interp(x,d,F),np.interp(x,d,e),np.interp(x,d,m),np.interp(x,d,e)/1000*28+np.interp(x,d,m)/1000*42))
