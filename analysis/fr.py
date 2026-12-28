"""3D beam frame, numpy only. mm, N, MPa. Tension-only cables, one-way feet, pinned member ends by soft releases."""
import numpy as np
from math import *
def sq(b,t,E=69000.,rho=2.7e-6,h=None,fy=240.):
    h=h or b;bi,hi=b-2*t,h-2*t;A=b*h-bi*hi
    return dict(A=A,Ix=(b*h**3-bi*hi**3)/12,Iy=(h*b**3-hi*bi**3)/12,J=2*t*(b-t)**2*(h-t)**2/(b+h-2*t),cx=h/2,cy=b/2,E=E,rho=rho,t=t,b=b,r=0,fy=fy)
def rd(d,t,E=205000.,rho=7.85e-6,fy=435.):
    di=d-2*t;I=pi*(d**4-di**4)/64
    return dict(A=pi*(d*d-di*di)/4,Ix=I,Iy=I,J=2*I,cx=d/2,cy=d/2,E=E,rho=rho,t=t,b=d,r=1,fy=fy)
class F:
    def __init__(s): s.X=[];s.id={};s.el=[];s.cb=[];s.feet=[];s.kref={}
    def n(s,k,p=None):
        if k not in s.id: s.id[k]=len(s.X);s.X.append(np.array(p,float))
        return s.id[k]
    def e(s,a,b,S,tag,n=1,ref=None,rel=None):
        a,b=s.id[a],s.id[b];A,B=s.X[a],s.X[b];p=a
        for i in range(n):
            q=b if i==n-1 else len(s.X)
            if q!=b: s.X.append(A+(B-A)*(i+1)/n)
            s.el.append((p,q,S,tag,ref,rel if n==1 else (rel[0] if rel and i==0 else 0,rel[1] if rel and i==n-1 else 0) if rel else None));p=q
    def cable(s,a,b,EA,tag,slack=0.): s.cb.append([s.id[a],s.id[b],EA,tag,slack])
    def solve(s,loads,free=(),geom=False,grav=True,off=()):
        X=np.array(s.X);n=len(X);up=();act=[c for c in range(len(s.cb)) if s.cb[c][3] not in off]
        cbs=set(act)
        for it in range(14):
            K=np.zeros((6*n,6*n));P=np.zeros(6*n);M=[]
            for (a,b,S,tag,ref,rel) in s.el:
                v=X[b]-X[a];L=np.linalg.norm(v);z=v/L;x=np.array(ref if ref is not None else ([1.,0,0] if abs(z[0])<.9 else [0,1.,0]),float)
                x=x-z*(x@z);x/=np.linalg.norm(x);y=np.cross(z,x);R=np.array([x,y,z]);E=S['E'];G=E/2.6;k=np.zeros((12,12));A=S['A']
                k[2,2]=k[8,8]=E*A/L;k[2,8]=k[8,2]=-E*A/L;J=S['J'];k[5,5]=k[11,11]=G*J/L;k[5,11]=k[11,5]=-G*J/L
                for (u,r,I,g) in((0,4,S['Iy'],1),(1,3,S['Ix'],-1)):
                    c=E*I/L**3;ix=[u,r,u+6,r+6];k[np.ix_(ix,ix)]+=c*np.array([[12,6*L*g,-12,6*L*g],[6*L*g,4*L*L,-6*L*g,2*L*L],[-12,-6*L*g,12,-6*L*g],[6*L*g,2*L*L,-6*L*g,4*L*L]])
                if rel:   # static condensation of released end rotations
                    rr=[]
                    for w,o in((rel[0],0),(rel[1],6)):
                        if w=='xyz': rr+=[o+3,o+4,o+5]
                        elif w: rr+=[o+3+'xyz'.index(c) for c in w]
                    if rr:
                        kk=np.setdiff1d(range(12),rr);k2=k[np.ix_(kk,kk)]-k[np.ix_(kk,rr)]@np.linalg.pinv(k[np.ix_(rr,rr)])@k[np.ix_(rr,kk)];k=np.zeros((12,12));k[np.ix_(kk,kk)]=k2
                T=np.kron(np.eye(4),R);ix=np.r_[6*a:6*a+6,6*b:6*b+6];K[np.ix_(ix,ix)]+=T.T@k@T;M.append((k,T,L,ix))
                if grav:
                    w=A*S['rho']*L*9.81/2;P[6*a+2]-=w;P[6*b+2]-=w
            for c in cbs:
                a,b,EA,tag,sl=s.cb[c];v=X[b]-X[a];L=np.linalg.norm(v);z=v/L;ks=EA/L*np.outer(z,z)
                for i,j,g in((a,a,1),(b,b,1),(a,b,-1),(b,a,-1)):K[6*i:6*i+3,6*j:6*j+3]+=g*ks
                f=EA/L*sl*z;P[6*a:6*a+3]-=f;P[6*b:6*b+3]+=f
            for k_,f in loads:
                f=np.array(f,float);i=s.id[k_];P[6*i:6*i+len(f)]+=f
            fix=[]
            for i,f in enumerate(s.feet):
                f=s.id[f]
                if i in up: continue
                fix+=[6*f+2] if i in free else [6*f,6*f+1,6*f+2]
            K+=np.eye(6*n)*1e-3
            fr=np.setdiff1d(np.arange(6*n),fix);u=np.zeros(6*n);u[fr]=np.linalg.solve(K[np.ix_(fr,fr)],P[fr]);R=K@u-P
            T_={c:(s.cb[c][2]/np.linalg.norm(X[s.cb[c][1]]-X[s.cb[c][0]])*(((u[6*s.cb[c][1]:6*s.cb[c][1]+3]-u[6*s.cb[c][0]:6*s.cb[c][0]+3])@((X[s.cb[c][1]]-X[s.cb[c][0]])/np.linalg.norm(X[s.cb[c][1]]-X[s.cb[c][0]])))-s.cb[c][4])) for c in act}
            nb={c for c in act if T_[c]>0};ru={i:R[6*s.id[f]+2] for i,f in enumerate(s.feet) if i not in up}
            neg=[i for i in ru if ru[i]<-1]
            if nb==cbs and not neg: break
            cbs=nb
            if neg: up+=(min(neg,key=lambda i:ru[i]),)
        s.u=u.reshape(-1,6);s.R=[R[6*s.id[f]:6*s.id[f]+3] for f in s.feet];s.T={s.cb[c][3]:round(T_[c]) for c in cbs};s.lifted=up
        out=[];s.Q=[]
        for (a,b,S,tag,ref,rel),(k,T,L,ix) in zip(s.el,M):
            q=k@T@u[ix];s.Q.append((a,b,tag,T[:3,:3],q))
            for o,nd in((0,a),(6,b)):
                fx,fy,fz,mx,my,mz=q[o:o+6]
                sb=hypot(mx,my)*S['cx']/S['Ix'] if S['r'] else abs(mx)*S['cx']/S['Ix']+abs(my)*S['cy']/S['Iy']
                tq=abs(mz)*S['cx']/S['J'] if S['r'] else abs(mz)/(2*S['t']*(S['b']-S['t'])**2)
                out.append((tag,sqrt((abs(fz)/S['A']+sb)**2+3*(tq+2*hypot(fx,fy)/S['A'])**2),(-fz if o==0 else fz),mx/1e3,my/1e3,mz/1e3,hypot(fx,fy),S['fy'],nd))
        lam=None
        if geom:
            Kg=np.zeros_like(K)
            for (a,b,S,tag,ref,rel),(k,T,L,ix) in zip(s.el,M):
                p=(k@T@u[ix])[2];g=np.zeros((12,12))
                for(uu,r,sg)in((0,4,1),(1,3,-1)):
                    i4=[uu,r,uu+6,r+6];l=L;g[np.ix_(i4,i4)]+=np.array([[36,3*l*sg,-36,3*l*sg],[3*l*sg,4*l*l,-3*l*sg,-l*l],[-36,-3*l*sg,36,-3*l*sg],[3*l*sg,-l*l,-3*l*sg,4*l*l]])/(30*l)
                Kg[np.ix_(ix,ix)]+=T.T@(g*p)@T
            ev=np.linalg.eigvals(np.linalg.solve(K[np.ix_(fr,fr)],Kg[np.ix_(fr,fr)])).real;lam=1/max(ev.max(),1e-9)
        s.lam=lam;return out
    def mass(s): return sum(S['A']*S['rho']*np.linalg.norm(np.array(s.X[a])-s.X[b]) for a,b,S,*_ in s.el)
def top(o):
    d={}
    for r in o:
        if r[1]>d.get(r[0],(0,0))[1]: d[r[0]]=r
    return d
W=1275.
def cases(tip,bar=('b0','b200')):
    A,B=bar
    c={'2W mid':([(A,(0,0,-2*W))],()),'2W off':([(B,(0,0,-2*W))],()),'2W mid 1slip':([(A,(0,0,-2*W))],(0,)),'2W off 1slip':([(B,(0,0,-2*W))],(0,)),
     'fore':([(A,(0,510,-W))],()),'side':([(A,(510,0,-W))],()),'side slip2':([(A,(510,0,-W))],(2,3)),
     '2.5W off':([(B,(0,0,-2.5*W))],()),'3W mid':([(A,(0,0,-3*W))],()),'3W off 1slip':([(B,(0,0,-3*W))],(0,))}
    f,r,f2,r2=tip
    for g,n in((-1,'in'),(1,'out')):
        c['dip mid '+n]=([(f,(g*100,0,-850)),(r,(g*100,0,-850))],());c['dip end '+n]=([(f,(g*200,0,-1700))],())
    c['dip end in 1slip']=([(f,(-200,0,-1700))],(0,))
    c['dip both 2.5W']=([(k,(0,0,-2.5*W/4)) for k in tip],())
    return c
