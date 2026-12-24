import numpy as np
from scipy.special import logsumexp
x=np.array([105,82,115,104,111,97,112,83,84,139,86])
# Prior log(k) ~ N(log(1.5),0.9^2); log(lambda) ~ N(log(105),0.8^2)
a=np.linspace(np.log(.2),np.log(12),550);b=np.linspace(np.log(20),np.log(600),550)
K=np.exp(a[:,None]);L=np.exp(b[None,:]);
def H(t):return (t/L)**K
# discrete probability interval x: exp(-H(x-1))-exp(-H(x))
ll=np.zeros((len(a),len(b)))
for t in x:
 z=H(t)-H(t-1)
 ll+=-H(t-1)+np.log(-np.expm1(-z))
ll-=H(142)
prior=-.5*((a[:,None]-np.log(1.5))/.9)**2-.5*((b[None,:]-np.log(105))/.8)**2
lw=ll+prior;w=np.exp(lw-logsumexp(lw));
print('posterior mean k',np.sum(w*K),'median k',np.exp(a[np.searchsorted(np.cumsum(w.sum(axis=1)),.5)]),'P(k>1)',w[K[:,0]>1,:].sum())
print('mean lambda',np.sum(w*L))
for n in [1,5,8,10,15,20,50,100]:
 pred=np.sum(w*(1-np.exp(-(H(142+n)-H(142)))))
 print(n,round(pred*100,2))
# Posterior predictive next interval mode over next 200
surv=np.array([np.sum(w*np.exp(-(H(142+n)-H(142)))) for n in range(201)])
p=surv[:-1]-surv[1:]
print('mode next wait',np.argmax(p)+1,'mode counter',143+np.argmax(p))
for q in [.25,.5,.75,.9]:
 idx=np.where(1-surv>=q)[0]
 print('quantile',q,idx[0] if len(idx) else '>200')
