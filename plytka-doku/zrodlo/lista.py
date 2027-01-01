import csv
from parts import *
v=lambda q:f'{q:.2f}'.replace('.',',')
o=[['Oznaczenie','Do czego służy','Typ lub wartość','Arkusz','x (mm)','y (mm)','Wymiary (mm)','Wysokość (mm)','Liczba sygnałów','Źródło','Uwagi']]
for c in P: o.append([c['ref'],c['name'],c['kind'],[Z,U,A,E].index(c['sh'])+1,v(c['x']),v(c['y']),f"{c['w']:g} x {c['h']:g}".replace('.',','),v(c['z']),len(c['pins']),c['src'],c['note']])
o.append(['-','Pozostałe oporniki i kondensatory odsprzęgające','ok. 150 szt., 0201 do 0603','','','','','','','','dobiera się przy rysowaniu prawdziwych nóżek układów'])
csv.writer(open('out/lista-czesci.csv','w',encoding='utf-8-sig',newline=''),delimiter=';').writerows(o);print(len(o)-2,'części')
