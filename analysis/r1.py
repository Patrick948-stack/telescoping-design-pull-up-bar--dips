from fr import *
import geo as G
q_=lambda i:sq(G.OD[i],3.175 if i==4 else G.WALL)
def isec(b=20.,h=28.,w=6.,tf=7.):
    # x = pivot axis (b), y = up (h)
    Ix=(b*h**3-(b-w)*(h-2*tf)**3)/12;Iy=(2*tf*b**3+(h-2*tf)*w**3)/12
    return dict(A=2*tf*b+(h-2*tf)*w,Ix=Ix,Iy=Iy,J=2*b*tf**3/3+(h-2*tf)*w**3/3,cx=h/2,cy=b/2,E=69000.,rho=2.7e-6,t=w,b=b,r=0,fy=276.)
armS=dict(isec(20.,22.,20.,7.),J=28000.,t=5.6)
def model(slings=True,nosl=(),nost=(),arm=True,play=0,drop=0,bar=rd(38.1,2.413),dbar=rd(38.1,3.175,E=69000.,rho=2.7e-6,fy=240.)):
    f=F();xs=[0,100,200,G.EPX]
    for s in(1,-1):
        for x in xs: f.n(f'b{s*x:.0f}',(s*x,0,G.ZB))
        for u,v in zip(xs,xs[1:]): f.e(f'b{s*u:.0f}',f'b{s*v:.0f}',bar,'bar')
    hub=sq(50,6,E=205000.,rho=0,fy=435.)
    for sx in(1,-1):
        for sy in(-1,1):
            k=(sx,sy); o=(sx*sy<0)   # outer lane: right front, left rear
            pv,a,p,q=(G.pivR,G.a,G.p,G.q) if o else (G.pivRR,G.ar,G.pr,G.qr)
            A=G.AF if o else G.AR
            m=(lambda v:np.array(v)) if sx>0 else G.R2
            f.n(('h',k),m(pv));f.e(f'b{sx*G.EPX:.0f}',('h',k),hub,'hub')
            bk=[0]
            for i in range(4): bk+=[G.ST[i+1],G.E0[i]]
            bk+=[G.L]; ad=G.E0[2]-G.LZ
            pr=('h',k); seg=['t1','t1','t2','t2','t3','t3','t4','t4','t5']
            pts=[(b,None) for b in bk]
            for j in range(9):
                lo,hi=bk[j],bk[j+1]
                i=j//2; S=q_(i)
                if j%2: S2=q_(i+1); S=dict(S2)            # through a lap, only the thinner tube is counted
                stops=[hi] if not(lo<ad<hi) else [ad,hi]
                for b in stops:
                    f.n(('l',k,round(b)),m(pv+a*(b)));f.e(pr,('l',k,round(b)),S,f't{i+1+(j%2)}',n=2,ref=m(p)-0*p if sx>0 else (-p[0],-p[1],p[2]));pr=('l',k,round(b))
            f.feet.append(pr)
            if arm:
                f.n(('ar',k),m(A['R']));f.e(('l',k,round(ad)),('ar',k),sq(40,8),'collar');f.n(('a',k),m(A['T']));f.n(('bb',k),m(A['B']))
                wv=np.cross([0,0,-1],A['ul']);wv/=np.linalg.norm(wv);wv=m(wv[0]*p+wv[1]*q+wv[2]*a)
                f.e(('ar',k),('bb',k),armS,'arm',n=2,ref=wv,rel=('x',None));f.e(('bb',k),('a',k),armS,'arm',ref=wv)
                if slings and k not in nosl:
                    f.n(('s',sx),m(G.sb)) if ('s',sx) not in f.id else 0
                    f.cable(('s',sx),('bb',k),2*6e5,f'sling{sx}{sy}',slack=play)
        if arm and slings: f.e(f'b{sx*G.EPX:.0f}',('s',sx),hub,'hub')
        if arm:
            # dip bar on its two studs, pinned
            f.e(('a',(sx,-1)),('a',(sx,1)),dbar,'dipbar',n=4,rel=('xyz','xy'))
    a_=f.feet  # RF,RR,LF,LR -> ring
    f.feet=[a_[0],a_[1],a_[3],a_[2]]
    if not drop:
        for u,v,t in((0,1,'sR'),(1,2,'sB'),(2,3,'sL'),(3,0,'sF')):
          if t not in nost: f.cable(f.feet[u],f.feet[v],1e5,t)
    f.tip=[('a',(1,-1)),('a',(1,1)),('a',(-1,-1)),('a',(-1,1))]
    return f
def cs(f):
    c=cases(f.tip,('b0','b200'))
    c.pop('dip both 2.5W')
    c['2.5W dips both']=([(k,(0,0,-2.5*W/4)) for k in f.tip],())
    c['up dip end']=([(f.tip[0],(0,0,300))],())
    return c
def run(nm,f,verbose=1,only=None):
    print('##',nm,'modelled kg %.1f'%f.mass());env={};J={}
    for c,(l,fr) in cs(f).items():
        if only and c not in only: continue
        o=f.solve(l,fr,geom=True);t=top(o)
        g='3W' if c.startswith('3W') else '2.5W' if c.startswith('2.5') else '2W'
        for k,v in t.items():
            if v[7]/v[1]<env.get((g,k),(9e9,))[0]: env[g,k]=(v[7]/v[1],c,v)
        for r in o: J[g,r[0]]=np.maximum(J.get((g,r[0]),0),np.abs(r[2:7]))
        if verbose: print(f'{c:18s} buckling {f.lam:5.1f} moves {np.abs(f.u[:,:3]).max():5.1f} sling {max([v for k,v in f.T.items() if k[1]=="l"] or [0])} strap {max([v for k,v in f.T.items() if len(k)==2] or [0])} lifted {f.lifted}')
    for k,v in sorted(env.items()): print(k,'SF %.2f %s'%v[:2],'| N%.0f Mx%.0f My%.0f T%.0f V%.0f'%v[2][2:7],'| peaks',np.round(J[k]))
    return env
if __name__=='__main__':
    run('new frame',model())
