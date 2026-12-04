
from glob import*
p=glob('../*/*/*/*')[0]
x,w=zip(*[i for i in zip(*eval(open(p).read()).values())if i[1]>.2]);q=len(w)//4
f,g,h=map(sum,[w[q:2*q],w[2*q:3*q],w[3*q:]])
l='insufficient_data'if q<8 else'spike_recovery'if h<.85*g else'sustained_rise'if h>1.4*g else'step_stable'if h>1.2*f else'no_change'
open(p.replace('in','out'),'w').write('{"label":"%s","onset_time":%s}'%(l,'null'if l<'s'else x[sum(y<1.2*f/q for y in w)-1]))
