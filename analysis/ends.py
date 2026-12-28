"""Section forces in each leg's own axes (x=p toward the middle, y=q, z=a down the leg), force on the LOWER side of each cut from the upper side."""
from r1 import *
def cuts(f,k):
    ids=f.id; r=[]
    keys=[('h',k)]+[x for x in ids if isinstance(x,tuple) and x[0]=='l' and x[1]==k]
    chain=sorted(((0 if x[0]=='h' else x[2]),ids[x]) for x in keys)
    nodes={n:z for z,n in chain}
    X=f.X;o=X[ids[('h',k)]];end=X[chain[-1][1]];a=(end-o)/np.linalg.norm(end-o)
    for a_,b_,tag,R,q in f.Q:
        if tag[0]!='t' or not tag[1:].isdigit(): continue
        for n,off,sg in((a_,0,1),(b_,6,-1)):
            v=X[n]-o;z=v@a
            if np.linalg.norm(v-a*z)<1e-3 and z>-1:
                # q at end a = force ON the member at a, from above
                r.append((round(z,1),tag,sg*q[off:off+3],sg*q[off+3:off+6]/1e3))
    return sorted(r,key=lambda x:x[0])
if __name__=='__main__':
    f=model(); C=cs(f); best={}
    for c,(l,fr) in C.items():
        if c=='up dip end': continue
        f.solve(l,fr)
        for k in((1,-1),(1,1),(-1,-1),(-1,1)):
            for z,tag,F,M in cuts(f,k):
                key=(z,tag); w=2 if '3W' not in c and '2.5' not in c else 0
                if not w: continue
                m=abs(M[0])+abs(M[1])
                if m>best.get(key,(0,))[0]: best[key]=(m,c,k,F.round(),M.round(1))
    for k,v in sorted(best.items()): print(k,v[1:])
