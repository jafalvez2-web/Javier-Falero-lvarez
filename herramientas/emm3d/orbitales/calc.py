from rdkit import Chem
from rdkit.Chem import AllChem
import numpy as np
from pyscf import gto, scf
from pyscf.tools import cubegen
# N-metilacetamida trans (modelo del enlace peptídico)
m=Chem.AddHs(Chem.MolFromSmiles('CC(=O)NC')); AllChem.EmbedMolecule(m,randomSeed=7); AllChem.MMFFOptimizeMolecule(m)
conf=m.GetConformer()
atoms=[(a.GetSymbol(),tuple(conf.GetAtomPosition(a.GetIdx()))) for a in m.GetAtoms()]
# comprobar trans: diedro O=C-N-H
open('nma.xyz','w').write(f"{len(atoms)}\nNMA\n"+''.join(f"{s} {x:.4f} {y:.4f} {z:.4f}\n" for s,(x,y,z) in atoms))
mol=gto.M(atom=atoms,basis='6-31g*'); mf=scf.RHF(mol).run()
nocc=mol.nelectron//2
O=[i for i,(s,_) in enumerate(atoms) if s=='O'][0]
from pyscf import lo
ao_lab=mol.ao_labels()
for k in range(nocc-4,nocc+3):
    c=mf.mo_coeff[:,k]
    # peso en O 2p y carácter pi (componente perpendicular al plano)
    wO=sum(c[i]**2 for i,l in enumerate(ao_lab) if l.split()[0]==str(O))
    print(k,'HOMO' if k==nocc-1 else ('LUMO' if k==nocc else ''),round(mf.mo_energy[k]*27.2114,2),'eV  pesoO',round(wO,2))
np.save('info.npy',np.array([nocc]))
for k in range(nocc-4,nocc+2):
    cubegen.orbital(mol,f'mo{k}.cube',mf.mo_coeff[:,k],nx=60,ny=60,nz=60)
