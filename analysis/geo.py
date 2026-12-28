"""All sizes of the folding-table layout, in mm. x runs along the bar, front is -y, floor z=0. Leg axes: X inner face, Z down the leg."""
import numpy as np
from math import *
IN=25.4
ZB=2200.; h=113.; y0=31.6; nO=31.2; PX=330.; XF=YF=945.   # bar height; pivot below the bar in the leg plane; plane offset; lane half pitch; pivot x; foot spread
WALL=.110*IN; OD=[2*IN,1.75*IN,1.5*IN,1.25*IN,1.0*IN]
P=704.; ft=26.; gap=25.; zone=20.5; col=50.; top0=-20.; blk=56.   # packed pivot to sole; foot; finger gap; lock zone; arm collar; tube 1 above its pivot; hinge block below it
EPX=368.; EPT=4.; HB=EPX+EPT                                      # end plate's inner face and thickness
SBZ=54.; SBX=350.; BK=44.; SL=1250.; YT=335.; DX=300.                      # sling bolt below the bar, loop offset from the plate's middle, sling pin to pin, dip bar end, dip bar x
al=radians(21.5)
for _ in range(80):
    yp=y0+h*sin(al); zp=ZB-h*cos(al); al=atan((YF-yp)/zp)
f_=np.array([0,-sin(al),-cos(al)]); nn=np.array([0,-cos(al),sin(al)]); piv0=np.array([PX,-yp,zp])
D=zp/cos(al); th=atan((XF-PX)/D); L=hypot(XF-PX,D)
a=np.array([sin(th),0,0])+f_*cos(th); p=np.array([-cos(th),0,0])+f_*sin(th); q=np.cross(a,p)
m3=P-ft-gap; m2=m3-zone-gap; m1=m2-col-gap; m0=m1-zone-gap
st=[top0,blk+3,blk+6,blk+9,blk+12]; ends=[m0,m1,m2,m3,P-ft]
LEN=[e-s for e,s in zip(ends,st)]
OV=(ends[0]+sum(LEN[1:])+ft-L)/4
ST=[top0];E0=[ends[0]];trav=[0]
for i in range(1,5): ST.append(E0[-1]-OV); E0.append(ST[i]+LEN[i]); trav.append(ends[i-1]-OV-st[i])
DH=nO*tan(al)                      # outer lanes hang lower, so all four feet reach the floor together
YC=-(nO*cos(al)+DH*sin(al))
pivR=piv0+nn*nO+f_*DH                    # right front leg, outer lane
R2=lambda v:np.array([-v[0],-v[1],v[2]])
# rear plane on the right hub: inner lane
ar=a*[1,-1,1]; pr=p*[1,-1,1]; nr=nn*[1,-1,1]; pivRR=piv0*[1,-1,1]-nr*nO-f_*[1,-1,1]*DH; qr=np.cross(ar,pr)
sb=np.array([SBX,YC,ZB-SBZ])
LX=55.; LZ=27.                     # arm pivot: from the leg's axis, and above the third tube's mouth
def arm(pv,a_,p_,q_,sy):
    """peg = where the dip bar sits; B = sling bolt, BK back along the arm. The sling's length sets their height."""
    R=pv+a_*(E0[2]-LZ)+p_*LX; z=1000.
    for _ in range(80):
        T=np.array([DX,YC+sy*(YT-24),z]); v=T-R; ln=np.linalg.norm(v); u=v/ln; B=T-u*BK
        z+=sb[2]-sqrt(SL**2-(sb[0]-B[0])**2-(sb[1]-B[1])**2)-B[2]
    ul=np.array([u@p_,u@q_,u@a_]); return dict(R=R,T=T,B=B,len=ln,u=u,ul=ul,phi=degrees(atan2(ul[1],ul[0])),swing=degrees(acos(-ul[2])))
AF=arm(pivR,a,p,q,-1); AR=arm(pivRR,ar,pr,qr,1)
if __name__=='__main__':
    r=lambda v:np.round(v,1)
    print('alpha %.2f theta %.2f lean %.2f'%(degrees(al),degrees(th),degrees(acos(-a[2]))),'L %.1f OV %.1f'%(L,OV)); print('mouths',r([m0,m1,m2,m3]),'LEN',r(LEN)); print('ext',r(ST),r(E0),'travel',r(trav))
    print('pivots',r(pivR),r(pivRR),'feet',r(pivR+a*L),r(pivRR+ar*L),); print(AF); print('pack x',HB+P-PX, 'T mouths z',[round((pivR+a*e)[2]) for e in E0])
