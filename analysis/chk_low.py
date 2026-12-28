from ends import *
import sys
def low(f,only=None,ex=()):
    C=cs(f);C.pop('up dip end');best={};mv=0
    for c,(l,fr) in C.items():
        if only and c not in only: continue
        o=f.solve(l,fr,geom=True);t=top(o);g=c[:2] if c[0] in'3' else ('2.5W' if c.startswith('2.5') else '2W')
        for k,v in t.items():
            if k in ex: continue
            sf=v[7]/v[1]
            if sf<best.get((g,'yield'),(99,))[0]: best[g,'yield']=(round(sf,2),k,c)
        if f.lam<best.get((g,'buckle'),(99,))[0]: best[g,'buckle']=(round(f.lam,1),c)
        ti=max(f.T.values() or [0])
        if ti>best.get((g,'sling'),(0,))[0]: best[g,'sling']=(ti,c)
        m=np.abs(f.u[:,:3]).max()
        if m>best.get((g,'move'),(0,))[0]: best[g,'move']=(round(m,1),c)
    return best
def show(n,b): print('##',n); [print('  ',k,v) for k,v in sorted(b.items())]
