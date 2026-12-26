import numpy as np
def load(fn, chains=None, het=False):
    X=[]
    for l in open(fn):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') or (het and l.startswith('HETATM') and l[17:20]!='HOH'):
            if chains and l[21] not in chains: continue
            if l[12:16].strip()=='CA' or (het and l.startswith('HETATM')):
                X.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return np.array(X)
def rg(X): return np.sqrt(((X-X.mean(0))**2).sum(1).mean())
def dists(X):
    d=np.sqrt(((X[:,None,:]-X[None,:,:])**2).sum(-1)); return d[np.triu_indices(len(X),1)]
def pr(X, rmax=None, n=200):
    d=dists(X); rmax=rmax or d.max()*1.05; h,e=np.histogram(d,bins=n,range=(0,rmax)); r=(e[1:]+e[:-1])/2
    return r,h/h.max()
def iq(X, q, sig=3.0):
    d=dists(X); h,e=np.histogram(d,bins=600,range=(0,d.max()+1)); r=(e[1:]+e[:-1])/2
    N=len(X); I=[]
    for qq in q:
        s=np.sinc(qq*r/np.pi)
        I.append(N+2*(h*s).sum())
    I=np.array(I)*np.exp(-(q*sig)**2/3)  # factor de forma de cada residuo
    return I
def chain(n, b=3.8, seed=0, excl=4.0):
    rng=np.random.default_rng(seed); X=[np.zeros(3)]
    while len(X)<n:
        v=rng.normal(size=3); v/=np.linalg.norm(v); p=X[-1]+b*v
        if len(X)>2 and np.min(np.linalg.norm(np.array(X[:-2])-p,axis=1))<excl: continue
        X.append(p)
    return np.array(X)
