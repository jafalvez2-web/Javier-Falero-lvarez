import numpy as np
from pyscf import gto, scf
from pyscf.tools import cubegen
L=[l.split() for l in open('nma.xyz').read().split('\n')[2:] if l.strip()]
S=[l[0] for l in L]; X=np.array([[float(v) for v in l[1:]] for l in L])
C,O,N=X[1],X[2],X[3]
e1=(O-C)/np.linalg.norm(O-C)          # eje x: C=O... luego giramos
nrm=np.cross(O-C,N-C); nrm/=np.linalg.norm(nrm)
e2=np.cross(nrm,e1)
R=np.array([e2,-e1,nrm])  # C=O apunta hacia abajo (-y) en pantalla, plano = xy
Y=(X-C)@R.T
# centrar en el centro de la cadena pesada
Y-=Y[[0,1,2,3,4]].mean(0)
a=np.radians(-38); Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
b=np.radians(10); Ry=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]])
Y=Y@Rx.T@Ry.T
atoms=list(zip(S,map(tuple,Y)))
open('nma_o.xyz','w').write(f"{len(S)}\nNMA\n"+''.join(f"{s} {x:.4f} {y:.4f} {z:.4f}\n" for s,(x,y,z) in atoms))
mol=gto.M(atom=atoms,basis='6-31g*'); mf=scf.RHF(mol).run()
nocc=mol.nelectron//2
nv=Rx@Ry@np.array([0,0,1.0])  # no usado
for k in (nocc-2,nocc-1,nocc):
    cubegen.orbital(mol,f'o{k}.cube',mf.mo_coeff[:,k],nx=80,ny=80,nz=80,margin=4.0)
print(nocc, [round(e*27.2114,2) for e in mf.mo_energy[nocc-3:nocc+2]])
