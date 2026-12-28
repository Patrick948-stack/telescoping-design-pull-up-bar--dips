import r1,sys
src=open('r1.py').read().split("if __name__")[0]
import chk_low as Q
base=r1.model
for EA,sl in((5e4,0),(5e4,5),(3e4,0),(5e4,15)):
    ns={};exec(src.replace("f.feet[u],f.feet[v],2e5,t)","f.feet[u],f.feet[v],%g,t,slack=%g)"%(EA,sl)),ns)
    Q.show(f'loop strap, EA per side {EA}, slack per side {sl}',Q.low(ns['model']()))
