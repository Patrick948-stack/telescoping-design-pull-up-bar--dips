from fr import *
import geo as G
def portal(up=0,wallk=1.,arm=0.4):
    f=F(); od=[x+up for x in G.OD]; S=[sq(o,G.WALL*wallk) for o in od]; big=S[0]
    for s in(1,-1):
        X=s*368.
        f.n(('b',s),(X,0,2200)); f.n(('c',s),(X,0,60))
        # widest tube at the bottom; five equal stages; only the thinner tube counted in each lap
        z=[60,490,920,1065,1350,1780,2200]; tubes=[0,1,2,2,3,4]
        for i,(u,v) in enumerate(zip(z,z[1:])):
            for zz in(u,v): f.n(('p',s,zz),(X,0,zz))
            f.e(('p',s,u) if u!=60 else ('c',s),('p',s,v) if v!=2200 else ('b',s),S[tubes[i]],f'p{tubes[i]+1}',n=3)
        for k,(x,y) in enumerate(((X,-945),(X,945),(s*945.,0))):
            f.n(('f',s,k),(x,y,0)); f.e(('c',s),('f',s,k),big,'foot',n=2); f.feet.append(('f',s,k))
        # plug-in dip handle standing off the post, hands 200 and 400 mm out
        for r in(.5,1.): f.n(('d',s,r),(s*300.,-arm*1000*r,1065))
        f.e(('p',s,1065),('d',s,.5),sq(38.1,3.2,E=205000.,rho=7.85e-6,fy=435.),'dip'); f.e(('d',s,.5),('d',s,1.),sq(38.1,3.2,E=205000.,rho=7.85e-6,fy=435.),'dip')
    f.n('b0',(0,0,2200));f.n('b200',(200,0,2200))
    bar=rd(38.1,2.413)
    for u,v in((('b',-1),'b0'),('b0','b200'),('b200',('b',1))): f.e(u,v,bar,'bar')
    f.e(('c',1),('c',-1),big,'tie',n=2)
    return f
for up,w in((0,1),(12.7,1),(25.4,1.15),(38.1,1.5),(50.8,1.7)):
    f=portal(up,w);best={}
    C={'2W off':([('b200',(0,0,-2*W))],()),'fore':([('b0',(0,510,-W))],()),'side':([('b0',(510,0,-W))],()),'dip end out':([(('d',1,1.),(200,0,-1700))],()),'dip both':([(('d',s,1.),(0,0,-W)) for s in(1,-1)],()),'3W mid':([('b0',(0,0,-3*W))],())}
    r=[]
    for c,(l,fr) in C.items():
        o=f.solve(l,fr,geom=True);t=top(o);k=min(t,key=lambda q:t[q][7]/t[q][1]);r.append(f"{c}: yield {t[k][7]/t[k][1]:.2f} ({k}) buckle {f.lam:.1f} moves {np.abs(f.u[:,:3]).max():.0f}{' LIFTS' if f.lifted else ''}")
    print(f'portal, tubes +{up} mm, wall x{w}: tubes and bar {f.mass():.1f} kg');print('   '+' | '.join(r))
