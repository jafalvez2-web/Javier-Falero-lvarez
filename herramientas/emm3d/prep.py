"""Orient PDB files for rendering. Usage: python prep.py jobs_in.json jobs_out.json
Job keys: name, pdb, chains (list), res ([a,b] or list of [a,b]), orient: pca|pca_v|barrel|barrel_side|sheet|helix_side|none, rot: [[axis,deg],...]
"""
import json, sys, os, numpy as np

def parse(path, chains, res, nohet=False):
    atoms, helix, sheet = [], [], []
    def keep(ch, rn):
        if chains and ch not in chains: return False
        if res:
            rr = res if isinstance(res[0], list) else [res]
            return any(a <= rn <= b for a, b in rr)
        return True
    for l in open(path):
        r = l[:6]
        if r == 'ENDMDL': break
        if r in ('ATOM  ', 'HETATM'):
            ch = l[21]; rn = int(l[22:26])
            if r == 'HETATM' and (l[17:20] == 'HOH' or nohet): continue
            if l[76:78].strip() in ('H', 'D'): continue
            if r == 'HETATM' and chains and ch not in chains: continue
            if r == 'ATOM  ' and not keep(ch, rn): continue
            if l[16] not in ' A': continue
            atoms.append(l.rstrip('\n'))
        elif r == 'HELIX ':
            helix.append(l.rstrip('\n'))
        elif r == 'SHEET ':
            sheet.append(l.rstrip('\n'))
    return atoms, helix, sheet

def xyz(l): return np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])

def strand_vecs(atoms, sheet, chains):
    ca = {(l[21], int(l[22:26])): xyz(l) for l in atoms if l[12:16] == ' CA '}
    vs = []
    for s in sheet:
        try:
            c1, a = s[21], int(s[22:26]); c2, b = s[32], int(s[33:37])
        except ValueError:
            continue
        if (c1, a) in ca and (c2, b) in ca and b - a >= 3:
            vs.append((ca[(c1, a)], ca[(c2, b)]))
    return vs

def helix_vecs(atoms, helix):
    ca = {(l[21], int(l[22:26])): xyz(l) for l in atoms if l[12:16] == ' CA '}
    vs = []
    for h in helix:
        try:
            c1, a = h[19], int(h[21:25]); c2, b = h[31], int(h[33:37])
        except ValueError:
            continue
        if (c1, a) in ca and (c2, b) in ca and b - a >= 7:
            vs.append((ca[(c1, a)], ca[(c2, b)]))
    return vs

def mean_axis(vs):
    d = [ (e - s) / np.linalg.norm(e - s) for s, e in vs ]
    ref = d[0]; acc = np.zeros(3)
    for v in d:
        acc += v if np.dot(v, ref) >= 0 else -v
    return acc / np.linalg.norm(acc)

def frame(z, hint):
    z = z / np.linalg.norm(z)
    x = hint - np.dot(hint, z) * z
    if np.linalg.norm(x) < 1e-3:
        x = np.cross(z, [1, 0, 0])
    x /= np.linalg.norm(x); y = np.cross(z, x)
    return np.array([x, y, z])

def rotmat(ax, deg):
    t = np.radians(deg); c, s = np.cos(t), np.sin(t)
    return {'x': np.array([[1,0,0],[0,c,-s],[0,s,c]]), 'y': np.array([[c,0,s],[0,1,0],[-s,0,c]]), 'z': np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax]

def run(job):
    atoms, helix, sheet = parse(job['pdb'], job.get('chains'), job.get('res'), job.get('mode') == 'sticks')
    P = np.array([xyz(l) for l in atoms if l.startswith('ATOM') and l[12:16] == ' CA '])
    cen = P.mean(0); Q = P - cen
    w, V = np.linalg.eigh(np.cov(Q.T))  # ascending
    big, mid, small = V[:, 2], V[:, 1], V[:, 0]
    o = job.get('orient', 'pca')
    if o == 'pca':
        R = np.array([big, mid, small])
    elif o == 'pca_v':
        R = np.array([mid, big, small])
    elif o in ('barrel', 'barrel_side', 'sheet'):
        vs = strand_vecs(atoms, sheet, job.get('chains'))
        ax = mean_axis(vs)
        if o == 'barrel':
            R = frame(ax, big)
        elif o == 'barrel_side':
            F = frame(ax, big)  # z=axis
            R = np.array([F[1], F[2], F[0]])  # axis -> y
        else:
            pts = np.array([p for s, e in vs for p in (s, e)]) - cen
            n = np.linalg.eigh(np.cov(pts.T))[1][:, 0]
            n = n - np.dot(n, ax) * ax; n /= np.linalg.norm(n)
            R = np.array([np.cross(ax, n), ax, n])
    elif o == 'propeller':
        ca = {(l[21], int(l[22:26])): xyz(l) for l in atoms if l[12:16] == ' CA '}
        blades = {}
        for sh in sheet:
            try:
                c1, a, b = sh[21], int(sh[22:26]), int(sh[33:37])
            except ValueError:
                continue
            pts = [ca[(c1, r)] for r in range(a, b + 1) if (c1, r) in ca]
            blades.setdefault(sh[11:14], []).extend(pts)
        C = np.array([np.mean(p, 0) for p in blades.values() if len(p) > 8]) - cen
        axis = np.linalg.eigh(np.cov(C.T))[1][:, 0]
        R = frame(axis, big)
    elif o == 'helix_side':
        ax = mean_axis(helix_vecs(atoms, helix))
        F = frame(ax, big)
        R = np.array([F[1], F[2], F[0]])
    else:
        R = np.eye(3)
    for ax_, deg in job.get('rot', []):
        R = rotmat(ax_, deg) @ R
    out = []
    for l in atoms:
        p = R @ (xyz(l) - cen)
        out.append(l[:30] + '%8.3f%8.3f%8.3f' % tuple(p) + l[54:])
    path = os.path.join('oriented', job['name'] + '.pdb')
    open(path, 'w').write('\n'.join(helix + sheet + out) + '\nEND\n')
    j = dict(job); j['pdb'] = path; j.pop('res', None); j['sel'] = j.get('sel', {})
    return j

if __name__ == '__main__':
    os.makedirs('oriented', exist_ok=True)
    jobs = json.load(open(sys.argv[1]))
    json.dump([run(j) for j in jobs], open(sys.argv[2], 'w'), indent=1)
