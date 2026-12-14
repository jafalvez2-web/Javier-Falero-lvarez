"""Química General · Tema 10 · Tipo B: tampones hechos (P10-10 a P10-22), todos resueltos uno a uno.
Fuente: tema10/Tema10_Planteamientos.pdf (= herramientas/fuentes_md/tema10_planteamientos/30_problemas_B.md). Todos los números salen de ahí."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
def B(t, **k): d = {"texto": t}; d.update(k); return d
def ov(id, x, y, t, c="naranja", **k):
    d = {"id": id, "tipo": "ovalo", "x": x, "y": y, "w": min(250, max(60, 10 * len(t) + 22)), "h": 34, "color": c, "texto": t, "tam": 13}; d.update(k); return d
def ion(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "ion", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def nota(id, x, y, t, c="gris", **k): d = {"id": id, "tipo": "nota", "x": x, "y": y, "texto": t, "color": c}; d.update(k); return d
def pz(titulo, lineas, beats, **k): d = {"tipo": "pizarra", "titulo": titulo, "lineas": lineas, "beats": beats}; d.update(k); return d
def R(t): return {"t": t, "tipo": "res"}
def P(t): return {"t": t, "tipo": "peq"}


def lab(pid, titulo, A, Bb, mez, extra=None, beats_txt=None, solo=False):
    """Laboratorio genérico: vaso A y vaso B (con su pH), se vierten en el vaso de la mezcla (pH-metro); opcional: bureta con HCl/NaOH."""
    act = [{"id": "vm", "tipo": "vaso", "x": 600, "y": 450, "w": 270, "h": 240, "nivel": 0.05 if not solo else .7, "liquido": "#fff0d9", "liquido2": mez.get("color2", "#fff0d9"),
            "nombre": mez["nombre"], "fijo": True, "lado_etq": "abajo"},
           {"id": "ph", "tipo": "phmetro", "x": 380, "y": 165, "ph": mez.get("ph0", 7.0), "nombre": "pH-metro", "fijo": True, "cable": 140, "sondaX": 170, "lado_etq": "izq"},
           ov("ma", 600, 470, mez["acido"], "naranja", o=0, tam=12), ov("mb", 600, 530, mez["base"], "verde", o=0, tam=12)]
    if not solo:
        act += [{"id": "va", "tipo": "vaso", "x": 170, "y": 360, "w": 170, "h": 190, "nivel": .7, "liquido": "#ffe4c7", "nombre": A["nombre"], "lado_etq": "abajo"},
                {"id": "vb", "tipo": "vaso", "x": 1030, "y": 360, "w": 170, "h": 190, "nivel": .7, "liquido": "#dff3e4", "nombre": Bb["nombre"], "lado_etq": "abajo"},
                nota("pa", 170, 230, A.get("ph", ""), "rojo", o=0, tam=24), nota("pb", 1030, 230, Bb.get("ph", ""), "azul", o=0, tam=24)]
    if extra:
        act += [{"id": "bu", "tipo": "bureta", "x": 820, "y": 160, "h": 240, "nivel": .9, "gota": 0, "caida": 210, "nombre": extra["nombre"], "fijo": True, "liquido": extra.get("color", "#cfe2ff"), "o": 0, "lado_etq": "der"},
                nota("ex", 960, 650, extra.get("nota", ""), "morado", o=0)]
    bt = beats_txt
    beats = []
    if not solo:
        beats += [B(bt[0], efecto=[{"en": "va", "radio": 60}], mueve={"pa": {"o": 1, "retraso": 1.5}}, camara={"x": 300, "y": 330, "z": 1.4}),
                  B(bt[1], efecto=[{"en": "vb", "radio": 60}], mueve={"pb": {"o": 1, "retraso": 1.5}}, camara={"x": 900, "y": 330, "z": 1.4}),
                  B(bt[2], mueve={"va": {"x": 430, "y": 270, "rot": 65, "dur": 1.2}, "vb": {"x": 770, "y": 270, "rot": -65, "dur": 1.2},
                                  "vm": {"nivel": .72, "dur": 2.4, "retraso": 1}, "ma": {"o": 1, "retraso": 2}, "mb": {"o": 1, "retraso": 2.3}, "ph": {"ph": mez["ph"], "dur": 2.5, "retraso": 2}},
                    camara={"x": 600, "y": 330, "z": 1.05})]
        beats.append(B(bt[3], mueve={"va": {"x": 170, "y": 360, "rot": 0, "o": .35}, "vb": {"x": 1030, "y": 360, "rot": 0, "o": .35}}))
    else:
        beats += [B(bt[0], mueve={"ma": {"o": 1, "retraso": .5}, "mb": {"o": 1, "retraso": .8}, "ph": {"ph": mez["ph"], "dur": 2.5, "retraso": 1}})]
    if extra:
        beats.append(B(bt[4 if not solo else 1], mueve={"bu": {"o": 1, "gota": 1, "dur": .5}, "ph": {"ph": extra["ph"], "dur": 4, "retraso": 1}, "bu@": {}, "vm": {"tinte": 1, "dur": 3}, "ex": {"o": 1, "retraso": 3}},
                       camara={"x": 700, "y": 350, "z": 1.25}))
        beats[-1]["mueve"].pop("bu@")
        beats.append(B(bt[5 if not solo else 2], mueve={"bu": {"gota": 0, "nivel": .6}}, camara={"x": 600, "y": 320, "z": 1}))
    return {"tipo": "mecanismo", "titulo": titulo, "apartado": pid, "membrana": None, "camara": {"x": 600, "y": 320, "z": 1}, "actores": act, "beats": beats}


# ---------- pizarra con operaciones ----------
def RX(t): return {"t": t, "tipo": "reac"}
def RES(t): return {"t": t, "tipo": "res"}
def PEQ(t): return {"t": t, "tipo": "peq"}
def PASO(t): return {"t": t, "tipo": "paso"}
def TAB(filas): return {"tabla": filas}
def ICE(esp, ini, cam, eq, cab="Inicio (M)"):
    return TAB([[""] + esp, [cab] + ini, ["Cambio"] + cam, ["Equilibrio"] + eq])
def board(titulo, pares, apartado=None):
    """pares: [(línea o None, texto hablado)]; cada línea aparece con su frase."""
    lineas, beats = [], []
    for ln, txt in pares:
        if ln is None: beats.append(B(txt)); continue
        lineas.append(ln if isinstance(ln, dict) else {"t": ln}); beats.append(B(txt, muestra=len(lineas) - 1))
    d = {"tipo": "pizarra", "titulo": titulo, "lineas": lineas, "beats": beats}
    if apartado: d["apartado"] = apartado
    return d
