"""CPU replay from anonymous candidate scores and counts. Python 3.10+, NumPy."""
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent
assert __debug__, "Run without -O to enable the integrity checks."

def load(key):
    with np.load(P / (key+'.npz'), allow_pickle=False) as f:
        return dict(f)

def top(z,ids):
    order=np.argsort(ids)
    return order[z[...,order].argmax(-1)]

def core(key,d):
    z,g,ids=d['scores'],d['labels'],d['ids']
    assert z.shape==(2,192,2,4,4,4) and np.isfinite(z).all()
    t=top(z,ids)
    state=g[...,None]
    cache=g[...,None,:]
    diag=(np.diagonal(t,axis1=-2,axis2=-1)==g).all(axis=(0,3))
    sw=(t[0]==state).all((-1,-2)) & (t[1]==cache).all((-1,-2))
    assert not (sw & ~diag).any()
    hit=(t[0]==state)&(t[1]==cache)&(state!=cache)
    eligible=hit.any(-1)
    fixed=(t[1]==t[1,...,:1]).all(-1)&(t[0]==state).all(-1)&eligible
    ntrack=(t[1]==cache).all(-1).sum()
    print(key,'switch',sw.sum(),'/384, stable correct',diag.sum(),
          'initial hit rows',eligible.sum(),'same change',fixed.sum())
    if key=='gemma_item_first':
        assert (eligible.sum(),fixed.sum(),hit.sum(),ntrack)==(561,512,1083,1)
    if key=='4b_train_second':
        assert (sw.sum(),diag.sum())==(238,272)
        u=np.where(g==g[...,:1],1,-1)
        gap=(z*(np.eye(4)[g[...,0]]-np.eye(4)[g[...,3]])[None,:,:,None,None,:]).sum(-1)
        C=(gap*u[...,None]).mean((-1,-2))
        H=(gap*u[...,None,:]).mean((-1,-2))
        decline=sw&(H[1]<H[0])
        untied=((z==z.max(-1,keepdims=True)).sum(-1)==1).all((0,3,4))
        assert (decline.sum(),decline.any(1).sum(),untied[sw].sum(),untied[decline].sum())==(41,32,232,39)
        sel=np.argwhere(decline)[np.argsort((H[0]-H[1])[decline],kind='stable')[20]]
        i,j=sel
        print('  C, H (means)',C.mean((1,2)),H.mean((1,2)))
        print('  C, H (median decline)',C[:,i,j],H[:,i,j])
        print('  switches with decreasing H:',decline.sum())
        print('  opening example, unedited and edited:\n',np.array(list('ABCD'))[t[:,0,0]])
    return int(sw.sum())

def cases(z,g,ids):
    t=top(z,ids)
    rows=[]
    for b,l,i,j in np.ndindex(192,2,4,4):
        labels=g[b,l]; a,y=labels[i],labels[j]
        if a==y or t[0,b,l,i,j]!=a or t[1,b,l,i,j]!=y: continue
        back=j^(2 if l==0 else 1)
        repeat=j^(1 if l==0 else 2)
        hold=j^3
        assert labels[back]==labels[hold]==a and labels[repeat]==y
        def view(k):
            scores=z[:,b,l,i,k].astype(float)
            features=[]
            for s in scores:
                features.extend([s[a]-s[y],*sorted(np.delete(s,[a,y])-s[y])])
            return features
        rows.append([b,t[1,b,l,i,hold]==a,hold==i,*view(j),*view(repeat),*view(back)])
    return np.array(rows,dtype=float)

def classify(cal,test,cols):
    tr=cal[:,cols]; q=test[:,cols]
    y=cal[:,1].astype(bool)
    mean=tr.mean(0);sd=tr.std(0);sd[sd<1e-10]=1
    x=(tr-mean)/sd
    m=np.stack([x[~y].mean(0),x[y].mean(0)])
    r=x-m[y.astype(int)]
    w=np.linalg.solve(r.T@r/len(y)+.05*np.eye(len(cols)),m[1]-m[0])
    s,inv=np.unique(x@w,return_inverse=True)
    pos=np.bincount(inv,weights=y);neg=np.bincount(inv)-pos
    benefit=np.r_[0,np.cumsum(neg*y.sum()-pos*(~y).sum())]
    threshold=np.r_[s,np.nextafter(s[-1],np.inf)][benefit.argmax()]
    return ((q-mean)/sd)@w>=threshold

def compare(d,boot):
    cal=cases(d['cal_scores'],d['cal_labels'],d['ids'])
    test=cases(d['scores'],d['labels'],d['ids'])
    y=test[:,1]
    columns=[y,1-y]
    for start in (9,15):
        pred=classify(cal,test,list(range(2,9))+list(range(start,start+6)))
        columns.extend((pred*y,pred*(1-y)))
    counts=np.zeros((192,6))
    np.add.at(counts,test[:,0].astype(int),np.stack(columns,axis=1))
    M=np.vstack((counts.sum(0),boot@counts))
    p,n,a,b,c,e=M[(M[:,:2]>0).all(1)].T
    repeat=.5*(a/p+1-b/n);back=.5*(c/p+1-e/n)
    g=back-repeat
    result=np.round(100*np.r_[repeat[0],back[0],g[0],np.quantile(g[1:],[.025,.975])],2)
    print('  repeat, swap-back, difference, interval:',result)
    return result

def confirm(domain):
    m=np.loadtxt(P/(domain+'_counts.csv'),skiprows=1,delimiter=',')
    rng=np.random.default_rng(2201222)
    draws=[m.sum(0,keepdims=True)]
    for i in range(0,20000,128):
        w=rng.multinomial(len(m),np.full(len(m),1/len(m)),min(128,20000-i))
        draws.append(w@m)
    t=np.vstack(draws); t=t[(t[:,:2]>0).all(1)]
    a=(t[:,2::2]/t[:,0:1]+t[:,3::2]/t[:,1:2])/2
    print(domain,'positive / eligible',int(t[0,0]),int(t[0,:2].sum()),
          'single, repeat, swap-back:',np.round(a[0]*100,2))
    diff=(a[:,2:3]-a[:,:2])*100
    print('  differences vs single, repeat with lower and upper limits:\n',
          np.round(np.vstack([diff[0],np.quantile(diff[1:],[.025,.975],axis=0)]),2))
    assert np.round(diff[0,1],2)=={'train':4.53,'item':-.71}[domain]

if __name__=='__main__':
    boot=np.random.default_rng(122207).multinomial(192,np.full(192,1/192),20000)
    expected={'4b_train_second':(238,3.29),'4b_item_second':(28,4.14),
              '8b_train_second':(280,5.30),'8b_item_second':(220,6.69),
              'gemma_train_second':(33,9.27),'gemma_item_second':(42,6.08),
              'gemma_train_first':(0,7.12),'gemma_item_first':(0,-1.79)}
    for key,target in expected.items():
        d=load(key)
        assert (core(key,d),compare(d,boot)[2])==target
    for domain in ('train','item'):confirm(domain)
    print('All replay checks passed.')
