"""Cuñas y rayitas correctas con RDKit: dada una molécula dibujada en el plano (coordenadas del SVG),
elige para cada estereocentro si su sustituyente va en cuña (delante) o en rayitas (detrás)
para que salga la configuración R/S pedida. También comprueba un dibujo ya hecho."""
import itertools
from rdkit import Chem
from rdkit.Chem import rdCIPLabeler


def _molblock(atoms, bonds, dirs):
    """atoms: [(id, elem, x, y)] (y del SVG, hacia abajo); bonds: [(a, b, orden)]; dirs: {(a, b): 1 cuña | 6 rayitas}"""
    idx = {a[0]: i + 1 for i, a in enumerate(atoms)}
    L = ['', '  estereo', '', f'{len(atoms):3d}{len(bonds):3d}  0  0  0  0  0  0  0  0999 V2000']
    for _, el, x, y in atoms:
        L.append(f'{x / 40:10.4f}{-y / 40:10.4f}{0:10.4f} {el:<3} 0  0  0  0  0  0  0  0  0  0  0  0')
    for a, b, o in bonds:
        L.append(f'{idx[a]:3d}{idx[b]:3d}{o:3d}{dirs.get((a, b), 0):3d}')
    L.append('M  END')
    return '\n'.join(L)


def cip(atoms, bonds, dirs):
    m = Chem.MolFromMolBlock(_molblock(atoms, bonds, dirs))
    Chem.AssignChiralTypesFromBondDirs(m); Chem.AssignStereochemistry(m, cleanIt=True, force=True)
    rdCIPLabeler.AssignCIPLabels(m)
    return {atoms[a.GetIdx()][0]: a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode')}


def wedges(atoms, bonds, target, show):
    """target: {centro: 'R'|'S'}; show: {centro: vecino cuyo enlace se dibuja en cuña o rayitas}.
    Devuelve {centro: 'wedge'|'hash'} que da exactamente target."""
    cs = list(target)
    for combo in itertools.product((1, 6), repeat=len(cs)):
        dirs = {(c, show[c]): d for c, d in zip(cs, combo)}
        if cip(atoms, bonds, dirs) == target:
            return {c: ('wedge' if d == 1 else 'hash') for c, d in zip(cs, combo)}
    raise ValueError('no hay combinación que dé ' + str(target))
