# Imágenes 3D de proteínas para los apuntes de Estructura de Macromoléculas

Genera imágenes de proteínas reales del PDB con los colores de las diapositivas (rojo hélice, turquesa hebra, gris lazo).

1. Descargar las coordenadas: `curl -o pdb/XXXX.pdb https://files.rcsb.org/download/XXXX.pdb` (el entorno debe permitir files.rcsb.org).
2. `npm i 3dmol` en esta carpeta (o en la de trabajo) y Playwright con Chromium (ya instalados en la nube).
3. Orientar: `python prep.py jobs.json jobs_o.json`. Orientaciones: `pca`, `pca_v`, `barrel` (mirando por el eje del barril), `barrel_side`, `sheet` (lámina de frente), `propeller` (eje del propulsor), `helix_side`.
4. Renderizar: `node render.js jobs_o.json out/`. Modos: estructura secundaria (por defecto), `rainbow` (N azul → C rojo), `chain`, `domains`, `sticks` (péptidos, con etiqueta N-terminal).
5. `figs.py`: tabla de los 20 aminoácidos (RDKit), diagramas de Ramachandran calculados del PDB, dibujo β-α-β y diagramas topológicos.
6. `sheet.py "out/*.png" hoja.png`: hoja de contactos para revisar las imágenes.

Las rutas de `jobs_T01.json` son las de la carpeta de trabajo (`../pdb/`).
