from fr import *
# a: rigid arms on splayed 4-tube legs with knees ; b: slings, folding-table legs ; c: legs steep in front view, outriggers, dip bars near the legs
def legs(f,XH,HP,ZP,XF,YF,secs,arm=None,DX=300,DY=None,ad=None,sling=0,bar=rd(38.1,3.05),zb=2200,hub=sq(40,8,E=205000.,rho=0,fy=435.)):
    xs=[0,100,200,XH]
    for sx in(1,-1):
        for a in xs: f.n(f'b{sx*a}',(sx*a,0,zb))
        for a,b in zip(xs,xs[1:]): f.e(f'b{sx*a}',f'b{sx*b}',bar,'bar')
        for sy in(-1,1):
            h=(sx,sy);f.n(('h',h),(sx*XH,sy*HP,ZP));f.e(f'b{sx*XH}',('h',h),hub,'hub')
            t=np.array((sx*XH,sy*HP,ZP));q=np.array((sx*XF,sy*YF,0.));L=np.linalg.norm(q-t)
            brk=sorted(set([0]+[b for b,_ in secs]+([ad] if ad else [])+[L]));brk=[b for b in brk if b<=L]
            for b in brk[1:]: f.n(('l',h,round(b)),t+(q-t)*b/L)
            p=('h',h)
            for a,b in zip(brk,brk[1:]):
                S=[S for e,S in secs if e>=b-1e-6][0] if b<L else secs[-1][1]
                f.e(p,('l',h,round(b)),S,f'leg{secs.index([x for x in secs if x[1] is S][0])}',n=2,ref=(1,0,0));p=('l',h,round(b))
            f.feet.append(p)
            if ad:
                k=('l',h,round(ad));r=f.X[f.id[k]];y=DY or abs(r[1]);f.n(('a',h),(sx*DX,sy*y,r[2]))
                f.e(k,('a',h),arm,'arm',rel=('xy','') if sling else None)
                if sling: f.cable(('h',h),('a',h),sling,f'sling{sx}{sy}')
        # dip bar: axial coupling only
        f.e(('a',(sx,-1)),('a',(sx,1)),rd(38.1,3.175,E=69000.,rho=2.7e-6,fy=240.),'dipbar',n=4,rel=('xyz','xy')) if ad else None
    F_=f.feet;f.feet=[F_[1],F_[0],F_[2],F_[3]]
    for a,b,t in((0,1,'sR'),(1,2,'sF'),(2,3,'sL'),(3,0,'sB')): f.cable(f.feet[a],f.feet[b],2e5,t)
    f.tip=[('a',(1,-1)),('a',(1,1)),('a',(-1,-1)),('a',(-1,1))]
    return f
def rep(nm,f,extra=0):
    print('##',nm,'frame kg %.1f'%f.mass(),'L leg %.0f'%np.linalg.norm(f.X[f.id[f.feet[0]]]-f.X[f.id[('h',(1,1))]]));wr={}
    for c,(l,fr) in cases(f.tip).items():
        o=f.solve(l,fr,geom=True);t=top(o);mu=max(np.abs(f.u[:,:3]).max(),0)
        print(f'{c:18s} lam {f.lam:5.1f} d {mu:5.1f} minR {min(r[2] for r in f.R):5.0f} T {max(f.T.values() or [0])} '+' '.join(f'{k}:{v[1]:.0f}({v[7]/v[1]:.1f})' for k,v in t.items() if k!='hub'))
        for k in t:
            if k.startswith('leg0') and c in('side','2W off','dip end in'):
                r=max([r for r in o if r[0]==k],key=lambda r:hypot(r[3],r[4]));print('      hub end N %.0f Mx %.0f My %.0f T %.0f'%r[2:6])
if __name__=='__main__':
    q=lambda b:sq(b*25.4,2.794)
    A=legs(F(),400,90,2200,926,926,[(630,q(1.75)),(1230,q(2)),(1840,q(2)),(9e9,q(1.75))],arm=sq(31.75,3.175),ad=1290)
    rep('a rigid arms',A)
    B=legs(F(),355,90,2150,926,926,[(441,q(2)),(818,q(1.75)),(1256,q(1.5)),(1755,q(1.25)),(9e9,q(1.0))],arm=q(1.0),ad=1225,DY=340,sling=2*7e5)
    rep('b slings, 5-stage',B)
    C=legs(F(),400,90,2200,440,926,[(630,q(1.75)),(1230,q(2)),(1840,q(2)),(9e9,q(1.75))],arm=sq(31.75,3.175),ad=1290)
    rep('c steep legs (outriggers not counted)',C)
