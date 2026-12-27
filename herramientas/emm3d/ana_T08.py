# Análisis de las trayectorias reales de md_T08.py (ubiquitina a 300 K y 450 K): RMSD, Rg, RMSF, S² de los N–H, PCA,
# estructura secundaria (DSSP), puente salino K27–D52; escribe ana_T08.npz y PDB con RMSF/modo PCA para los dibujos 3D.
# uso: python ana_T08.py MDDIR OUTDIR PDB_CRISTAL(1UBQ)
import sys, numpy as np, mdtraj as md
D, O, X = sys.argv[1], sys.argv[2], sys.argv[3]
R = {}
for T in ('300', '450'):
    t = md.load(f'{D}/r{T}.dcd', top=f'{D}/r{T}_min.pdb'); top = t.topology
    ca = top.select('name CA'); bb = top.select('backbone')
    ref = md.load(f'{D}/r{T}_min.pdb')
    R[f't{T}'] = (np.arange(t.n_frames) + 1)*5.0                                    # ps (un fotograma cada 5 ps)
    R[f'rmsd{T}'] = md.rmsd(t, ref, atom_indices=ca)*10                             # Å
    R[f'rg{T}'] = md.compute_rg(t.atom_slice(top.select('protein and not type H')))*10
    tc = t.atom_slice(ca); tc.superpose(tc, 0, atom_indices=np.arange(0, 70)); avg = tc.xyz.mean(0)
    R[f'rmsf{T}'] = np.sqrt(((tc.xyz - avg)**2).sum(2).mean(0))*10
    ss = md.compute_dssp(t, simplified=False); R[f'dssp{T}'] = ss
    d = md.compute_contacts(t, [[26, 51]], scheme='closest-heavy')[0][:, 0]*10; R[f'sb{T}'] = d   # K27–D52 (índices 0)
    R[f'nhb{T}'] = np.array([len(h) for h in md.wernet_nilsson(t)]) if T == '300' else np.array([len(h) for h in md.wernet_nilsson(t)])
    if T == '300':
        # S² de los N–H (vectores unitarios, tras superponer): S² = 3/2 Σ<μiμj>² − 1/2
        t.superpose(t, 0, atom_indices=ca[:70]); s2 = []; res = []
        for r in top.residues:
            try: n = r.atom('N').index; h = r.atom('H').index
            except KeyError: continue
            v = t.xyz[:, h] - t.xyz[:, n]; v /= np.linalg.norm(v, axis=1)[:, None]
            M = np.einsum('ti,tj->ij', v, v)/len(v); s2.append(1.5*(M**2).sum() - 0.5); res.append(r.resSeq)
        R['s2'] = np.array(s2); R['s2res'] = np.array(res)
        # PCA de los Cα (sin la cola 71–76, que solo añade ruido)
        sel = ca[:70]; t2 = t.atom_slice(sel); t2.superpose(t2, 0); Y = t2.xyz.reshape(t2.n_frames, -1)*10; Y = Y - Y.mean(0)
        C = Y.T @ Y/len(Y); w, V = np.linalg.eigh(C); w, V = w[::-1], V[:, ::-1]
        R['pca_w'] = w[:20]; R['pca_p'] = Y @ V[:, :2]; pc1 = V[:, 0].reshape(-1, 3)
        # matriz de correlación cruzada dinámica (DCCM)
        dX = (t.atom_slice(ca).xyz*10); dX = dX - dX.mean(0); cov = np.einsum('tia,tja->ij', dX, dX)/len(dX); dg = np.sqrt(np.diag(cov)); R['dccm'] = cov/np.outer(dg, dg)
        mn = md.load(f'{D}/r300_min.pdb')
        # PDB con RMSF en la columna B y la dirección del PC1 para las flechas
        lines = []; rmsf = R['rmsf300']; k = 0
        for a in mn.topology.atoms:
            if a.name != 'CA': continue
            x, y, z = mn.xyz[0, a.index]*10; lines.append('ATOM  %5d  CA  %3s A%4d    %8.3f%8.3f%8.3f  1.00%6.2f           C\n' % (a.index+1, a.residue.name, a.residue.resSeq, x, y, z, rmsf[k])); k += 1
        open(f'{O}/ubq_rmsf_ca.pdb', 'w').write(''.join(lines) + 'END\n')
        np.save(f'{O}/pc1.npy', pc1)
    t[-1].save_pdb(f'{O}/ubq_{T}_fin.pdb'); t[0].save_pdb(f'{O}/ubq_{T}_ini.pdb')
# B del cristal (Cα) → RMSF equivalente: <u²> = 3B/(8π²)
B = [float(l[60:66]) for l in open(X) if l.startswith('ATOM') and l[12:16].strip() == 'CA']; R['bcryst'] = np.array(B); R['rmsf_b'] = np.sqrt(3*np.array(B)/(8*np.pi**2))
np.savez(f'{O}/ana_T08.npz', **R)
for k, v in R.items(): print(k, np.shape(v), np.round(np.mean(v), 3) if np.issubdtype(np.asarray(v).dtype, np.number) else '')
