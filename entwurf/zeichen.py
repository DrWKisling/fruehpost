import random,sys,math,urllib.parse as U
sys.path.insert(0,'/tmp')
from tusche import strich,cat,bogen
L=lambda *p,w=2:('s',list(p),w)
def F(*p):return('f',list(p))      # gefüllt, eckig
def C(*p):return('c',list(p))      # gefüllt, weich
Z={}
# Geschichte: Stephansdom, Südturm und Zackendach
z=[L((13,1),(8.3,25),w=1.8),L((13,1),(17.7,25),w=1.8),L((8,25),(18.4,25),w=1.8),L((13,11),(13,25),w=1.3),L((10.6,17.5),(15.4,17.5),w=1.3),
 L((7.9,25),(7.4,45),w=1.8),L((18.1,25),(18.6,45),w=1.8),L((13,28.5),(13,36),w=2.4),L((13,39.5),(13,45),w=2.8),
 L((22.6,17.5),(40.4,17.5),w=1.7),L((40.4,17.5),(46,33.0),w=1.8),L((18.6,33.0),(46,33.0),w=1.8),L((22.6,17.5),(19.4,27.1),w=1.5),
 ('s',[(21.6,25.4),(24.6,20.7),(24.6,20.7),(28.4,25.4),(28.4,25.4),(32.2,20.7),(32.2,20.7),(36,25.4),(36,25.4),(39.4,20.7)],1.6),
 ('s',[(20.6,30.5),(24.6,25.7),(24.6,25.7),(28.4,30.5),(28.4,30.5),(32.2,25.7),(32.2,25.7),(36,30.5),(36,30.5),(39.8,25.7),(39.8,25.7),(43,30.5)],1.6),
 L((44.8,33),(44.8,45),w=1.8),L((25,37.5),(25,45),w=2.2),L((31.6,37.5),(31.6,45),w=2.2),L((38.2,37.5),(38.2,45),w=2.2),L((4,45.6),(47,45.6),w=1.8)]
Z['geschichte']=z
# Ökonomie: Maria-Theresien-Taler mit Schleier und Diadem
z=[('s',bogen(24,24,21.8,-95,268,21.8,24),1.7)]
for k in range(30):
    a=2*math.pi*k/30;x,y=24+18.4*math.cos(a),24+18.4*math.sin(a);z.append(C((x-.75,y),(x,y-.75),(x+.75,y),(x,y+.75)))
kopf=[(22,10.3),(26.5,10.8),(29.3,13.6),(29.8,17),(30.2,19),(32.3,22),(30.7,22.9),(30.9,24.6),(30,26),(30.2,28),(28,29.8),(25.6,29.8),(26.2,32),(31.5,34.6),(30.5,37),(23.5,38.6),(15.5,36.6),(11.6,32.6),(14.2,27),(15.2,20),(17,13.5),(22,10.3)]
z+=[('s',kopf,1.7),('s',[(26.8,12.5),(23.2,16),(22.4,21),(21,27),(17.2,33)],1.4),('s',[(24.6,30),(22.6,33),(24,36)],1.2),L((27,19.4),(28.4,19.2),w=1.3)]
Z['oekonomie']=z
# Politik: Parlament
z=[L((7.5,20),(24,9),w=2.2),L((24,9),(40.5,20),w=2.2),L((6.5,20.6),(41.5,20.6),w=2.4)]
z+=[L((x,24),(x,37),w=2.3) for x in (10,15.6,21.2,26.8,32.4,38)]
z+=[L((6,39.6),(42,39.6),w=2.1),L((2.5,43.8),(45.5,43.8),w=2.3),L((24,9),(24,3),w=1.8),F((24,2.5),(30,4.2),(24,6.4))]
Z['politik']=z
# Gesellschaft: Karlskirche
z=[('s',[(16.2,20.8),(16.2,15),(19,10),(24,7.8),(29,10),(31.8,15),(31.8,20.8)],1.8),L((15.4,20.8),(32.6,20.8),w=1.8),('s',[(24,8.5),(20.8,14),(20.4,20)],1.2),('s',[(24,8.5),(27.2,14),(27.6,20)],1.2),L((24,8),(24,1.5),w=2),L((22,3.6),(26,3.6),w=1.5),
 L((17,23.5),(17,30),w=2),L((31,23.5),(31,30),w=2),L((24,23.8),(24,28),w=2.2),
 L((15.5,34),(24,28.6),w=2),L((24,28.6),(32.5,34),w=2),L((15,34.6),(33,34.6),w=1.9)]
z+=[L((x,37),(x,44),w=2.1) for x in (17,21.7,26.3,31)]
for x in (8,40):z+=[L((x-1.9,17),(x-2.1,44),w=1.7),L((x+1.9,17),(x+2.1,44),w=1.7),L((x-4,16),(x+4,16),w=2),C((x,9.5),(x+2.6,13.8),(x,14.8),(x-2.6,13.8)),L((x-1.8,25),(x+1.8,22),w=1.4),L((x-1.8,31),(x+1.8,28),w=1.4),L((x-1.8,37),(x+1.8,34),w=1.4)]
z.append(L((3,45.4),(45,45.4),w=2.1));Z['gesellschaft']=z
# Kultur: Secession mit Blätterkuppel
z=[]
for ring,n,o in ((10.2,17,.1),(6.7,11,.5),(3.2,6,0)):
    for k in range(n):
        a=2*math.pi*k/n+o;x,y=24+ring*math.cos(a),13.2+ring*math.sin(a);b=a+.75;d=2.1;h=1.02
        u=(math.cos(b),math.sin(b));z.append(C((x-d*u[0],y-d*u[1]),(x-h*u[1],y+h*u[0]),(x+d*u[0],y+d*u[1]),(x+h*u[1],y-h*u[0])))
z+=[L((2.6,30),(14,30),w=1.9),L((34,30),(45.4,30),w=1.9),L((3.4,30),(3.4,45),w=1.8),L((44.6,30),(44.6,45),w=1.8),L((11,20.5),(11,45),w=1.7),L((15,20.5),(15,45),w=1.7),L((10.3,20.5),(15.7,20.5),w=1.7),L((33,20.5),(33,45),w=1.7),L((37,20.5),(37,45),w=1.7),L((32.3,20.5),(37.7,20.5),w=1.7),L((14.8,26.6),(33.2,26.6),w=1.9),L((20.4,33.5),(20.4,45),w=1.7),L((27.6,33.5),(27.6,45),w=1.7),L((20,33.5),(28,33.5),w=1.7),L((17.5,30),(30.5,30),w=1.4),L((1.5,45.6),(46.5,45.6),w=1.8)]
Z['kultur']=z
z=[]
for a,l,b in ((-90,27,5.4),(-138,24,4.9),(-42,24,4.9),(-182,17,3.8),(2,17,3.8)):
    q=math.radians(a);u=(math.cos(q),math.sin(q));v=(-u[1],u[0]);P=lambda s,o:(24+u[0]*l*s+v[0]*o,30+u[1]*l*s+v[1]*o)
    z+=[('s',[P(.06,0),P(.4,b*.62),P(.7,b),P(1,0)],1.8),('s',[P(.06,0),P(.4,-b*.62),P(.7,-b),P(1,0)],1.8),L(P(.34,0),P(.8,0),w=1.1)]
z.append(('s',[(24,30.5),(24.6,38),(27.5,46)],2));Z['natur']=z
import tusche
def fl(q):return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
def zug(q,neg=False):
    if (fl(q)<0)!=neg:q=q[::-1]
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'z'
def tinte(P,w,r,neg=False):
    P=list(P)
    if len(P)==2:   # gerade Striche leicht durchgebogen, wie freihändig
        (x,y),(u,v)=P;m=math.hypot(u-x,v-y);o=r.uniform(-.014,.014)*m;P=[(x,y),((x+u)/2-(v-y)/m*o,(y+v)/2+(u-x)/m*o),(u,v)]
    K=[P[0]]+[p for a,p in zip(P,P[1:]) if p!=a];ecken=len(K)<len(P)
    Q=[(a[0]+(b[0]-a[0])*t/4,a[1]+(b[1]-a[1])*t/4) for a,b in zip(K,K[1:]) for t in range(4)]+[K[-1]] if ecken else cat(P,6)
    A=[];B=[];n=len(Q)-1;p=r.uniform(0,6.28);l=0
    for i,(x,y) in enumerate(Q):
        a,b=Q[max(0,i-1)],Q[min(n,i+1)];m=math.dist(a,b) or 1;nx,ny=-(b[1]-a[1])/m,(b[0]-a[0])/m
        if i:l+=math.dist(Q[i-1],Q[i])
        h=w/2*(1+.13*math.sin(l*.35+p))*(.72 if i in(0,n) else 1)
        A.append((x+nx*h,y+ny*h));B.append((x-nx*h,y-ny*h))
    return zug(A+B[::-1],neg)
def pfad(k):
    r=random.Random('wien-'+k);d=''
    for t in Z[k]:
        if t[0] in 'sw':d+=tinte(t[1],t[2],r,t[0]=='w')
        elif t[0]=='f':d+=zug([(x+r.uniform(-.2,.2),y+r.uniform(-.2,.2)) for x,y in t[1]])
        else:d+=zug(cat(t[1]+[t[1][0]],5))
    return d
N=[('geschichte','Geschichte','Stephansdom'),('oekonomie','Ökonomie','Maria-Theresien-Taler'),('politik','Politik','Parlament'),('gesellschaft','Gesellschaft','Karlskirche'),('natur','Natur','Kastanienblatt'),('kultur','Kultur','Secession')]
for v in 'abc':
    p=f'/tmp/neu/{v}/ausgaben/zeichen.css';z=open(p).read();import re
    for k,_,_ in N:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="{pfad(k)}"/></svg>'
        z=re.sub(r'\.fz\.'+k+r'\{.*\}\n',lambda m:f'.fz.{k}{{--z:url("data:image/svg+xml,{U.quote(svg,safe=" =:/")}")}}\n',z)
    open(p,'w').write(z)
