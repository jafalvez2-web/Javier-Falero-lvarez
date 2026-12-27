# Dinámica molecular real de la ubiquitina (1UBQ) con OpenMM, disolvente implícito (OBC2, corte 1 nm, H pesados y paso de 4 fs para que vaya rápido en CPU), para las figuras del Tema 8.
# uso: python md_T08.py PDB OUTPREFIX TEMP_K NS
import sys
from openmm.app import *
from openmm import *
from openmm.unit import *
pdb_in, out, T, ns = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
pdb = PDBFile(pdb_in)
ff = ForceField('amber14-all.xml', 'implicit/obc2.xml')
mod = Modeller(pdb.topology, pdb.positions); mod.deleteWater(); mod.addHydrogens(ff, pH=7.0)
system = ff.createSystem(mod.topology, nonbondedMethod=CutoffNonPeriodic, nonbondedCutoff=1.0*nanometer, constraints=HBonds, hydrogenMass=3*amu)
integ = LangevinMiddleIntegrator(T*kelvin, 1/picosecond, 0.004*picoseconds)
sim = Simulation(mod.topology, system, integ, Platform.getPlatformByName('CPU'))
sim.context.setPositions(mod.positions)
e0 = sim.context.getState(getEnergy=True).getPotentialEnergy()
sim.minimizeEnergy(maxIterations=500)
e1 = sim.context.getState(getEnergy=True).getPotentialEnergy()
print('energía antes/después de minimizar', e0, e1, flush=True)
PDBFile.writeFile(mod.topology, sim.context.getState(getPositions=True).getPositions(), open(out + '_min.pdb', 'w'))
sim.context.setVelocitiesToTemperature(T*kelvin)
sim.reporters.append(DCDReporter(out + '.dcd', 1250))                       # un fotograma cada 5 ps
sim.reporters.append(StateDataReporter(out + '.log', 1250, step=True, time=True, potentialEnergy=True, kineticEnergy=True, temperature=True, speed=True))
sim.step(int(ns*250000))
print('fin', flush=True)
