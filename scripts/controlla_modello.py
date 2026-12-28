# -*- coding: utf-8 -*-
"""Controlla un modello scaricato da Aimia (3MF o STL) prima della stampa.

Uso:  python -I controlla_modello.py "C:\\percorso\\modello.3mf"
Solo libreria standard. Legge il file, non lo modifica.

Riporta: misure in mm, triangoli, corpi separati, bordi aperti, volume, colori.
Esce con 0 se non trova problemi, 1 se c'e' qualcosa da guardare, 2 se non legge il file.
"""
import re
import struct
import sys
import zipfile
from collections import Counter

UNITA = {"micron": 0.001, "millimeter": 1.0, "centimeter": 10.0,
         "inch": 25.4, "foot": 304.8, "meter": 1000.0}
IDENTITA = (1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)


def attributo(tag, nome):
    m = re.search(r'(?<![\w:])(?:\w+:)?' + nome + r'\s*=\s*"([^"]*)"', tag)
    return m.group(1) if m else None


def matrice(testo):
    return tuple(float(x) for x in testo.split()) if testo else IDENTITA


def applica(m, p):
    x, y, z = p
    return (x * m[0] + y * m[3] + z * m[6] + m[9],
            x * m[1] + y * m[4] + z * m[7] + m[10],
            x * m[2] + y * m[5] + z * m[8] + m[11])


def leggi_3mf(percorso):
    """Restituisce (lista di mesh, colori). Una mesh e' (nome, vertici, triangoli)."""
    oggetti, costruzione, colori = {}, [], []
    with zipfile.ZipFile(percorso) as z:
        nomi = z.namelist()
        for nome in (n for n in nomi if n.lower().endswith(".model")):
            testo = z.read(nome).decode("utf-8", "replace")
            chiave = "/" + nome.lstrip("/")
            testa = re.search(r"<model\b[^>]*>", testo)
            scala = UNITA.get((attributo(testa.group(0), "unit") if testa else None)
                              or "millimeter", 1.0)
            for m in re.finditer(r"<object\b([^>]*)>(.*?)</object>", testo, re.S):
                corpo = m.group(2)
                vertici = [tuple(float(v) * scala for v in t) for t in re.findall(
                    r'<vertex\s+x="([^"]+)"\s+y="([^"]+)"\s+z="([^"]+)"', corpo)]
                triangoli = [tuple(int(v) for v in t) for t in re.findall(
                    r'<triangle\s+v1="(\d+)"\s+v2="(\d+)"\s+v3="(\d+)"', corpo)]
                parti = [(attributo(c, "path") or chiave, attributo(c, "objectid"),
                          matrice(attributo(c, "transform")))
                         for c in re.findall(r"<component\b[^>]*>", corpo)]
                oggetti[(chiave, attributo(m.group(1), "id"))] = (vertici, triangoli, parti)
            for tag in re.findall(r"<item\b[^>]*>", testo):
                costruzione.append((attributo(tag, "path") or chiave,
                                    attributo(tag, "objectid"),
                                    matrice(attributo(tag, "transform"))))
        for nome in nomi:
            if nome.endswith("project_settings.config"):
                m = re.search(r'"filament_colou?r"\s*:\s*\[(.*?)\]',
                              z.read(nome).decode("utf-8", "replace"), re.S)
                if m:
                    colori = re.findall(r'"([^"]+)"', m.group(1))

    mesh = []

    def espandi(chiave, matrici, livello=0):
        if livello > 20 or chiave not in oggetti:
            return
        vertici, triangoli, parti = oggetti[chiave]
        if triangoli:
            for m in matrici:
                vertici = [applica(m, p) for p in vertici]
            mesh.append((f"oggetto {chiave[1]}", vertici, triangoli))
        for percorso_parte, oid, m in parti:
            espandi((percorso_parte, oid), [m] + matrici, livello + 1)

    for percorso_item, oid, m in costruzione:
        espandi((percorso_item, oid), [m])
    return mesh, colori


def leggi_stl(percorso):
    dati = open(percorso, "rb").read()
    n = struct.unpack_from("<I", dati, 80)[0] if len(dati) >= 84 else -1
    if n >= 0 and len(dati) == 84 + 50 * n:
        punti = []
        for r in struct.iter_unpack("<12fH", dati[84:]):
            punti += [r[3:6], r[6:9], r[9:12]]
    else:
        punti = [tuple(float(v) for v in t) for t in re.findall(
            r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", dati.decode("ascii", "replace"))]
    return [("STL", punti, [(i, i + 1, i + 2) for i in range(0, len(punti) - 2, 3)])], []


def analizza(vertici, triangoli):
    # I vertici nella stessa posizione contano come uno solo: molti file li ripetono.
    unici, mappa = {}, []
    for p in vertici:
        mappa.append(unici.setdefault((round(p[0], 5), round(p[1], 5), round(p[2], 5)), len(unici)))
    padre = list(range(len(unici)))

    def radice(a):
        while padre[a] != a:
            padre[a] = padre[padre[a]]
            a = padre[a]
        return a

    spigoli, volume, degeneri, validi = Counter(), 0.0, 0, []
    for a, b, c in triangoli:
        p, q, r = vertici[a], vertici[b], vertici[c]
        a, b, c = mappa[a], mappa[b], mappa[c]
        if a == b or b == c or a == c:
            degeneri += 1
            continue
        validi.append(a)
        for u, v in ((a, b), (b, c), (c, a)):
            spigoli[(u, v) if u < v else (v, u)] += 1
        padre[radice(a)] = radice(b)
        padre[radice(b)] = radice(c)
        volume += (p[0] * (q[1] * r[2] - q[2] * r[1]) - p[1] * (q[0] * r[2] - q[2] * r[0])
                   + p[2] * (q[0] * r[1] - q[1] * r[0])) / 6.0
    corpi = Counter(radice(a) for a in validi)
    usati = [vertici[i] for t in triangoli for i in t]
    minimi = [min(p[k] for p in usati) for k in range(3)]
    massimi = [max(p[k] for p in usati) for k in range(3)]
    return dict(minimi=minimi, massimi=massimi, triangoli=len(triangoli), degeneri=degeneri,
                aperti=sum(1 for n in spigoli.values() if n == 1),
                multipli=sum(1 for n in spigoli.values() if n > 2),
                corpi=sorted(corpi.values(), reverse=True), volume=abs(volume) / 1000.0)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    percorso = sys.argv[1]
    try:
        mesh, colori = (leggi_3mf if percorso.lower().endswith(".3mf") else leggi_stl)(percorso)
    except (OSError, ValueError, zipfile.BadZipFile, struct.error) as e:
        print("NON LEGGIBILE:", e)
        return 2
    mesh = [m for m in mesh if m[2]]
    if not mesh:
        print("NON LEGGIBILE: nessuna geometria trovata nel file")
        return 2

    avvisi, minimi, massimi = [], [1e18] * 3, [-1e18] * 3
    print("File:", percorso)
    for nome, vertici, triangoli in mesh:
        r = analizza(vertici, triangoli)
        minimi = [min(a, b) for a, b in zip(minimi, r["minimi"])]
        massimi = [max(a, b) for a, b in zip(massimi, r["massimi"])]
        lati = [b - a for a, b in zip(r["minimi"], r["massimi"])]
        print(f"- {nome}: {lati[0]:.1f} x {lati[1]:.1f} x {lati[2]:.1f} mm, "
              f"{r['triangoli']} triangoli, {r['volume']:.1f} cm3, {len(r['corpi'])} corpi, "
              f"bordi aperti {r['aperti']}, spigoli multipli {r['multipli']}, "
              f"degeneri {r['degeneri']}")
        if r["aperti"]:
            avvisi.append(f"{nome}: {r['aperti']} bordi aperti (mesh non chiusa)")
        if r["multipli"]:
            avvisi.append(f"{nome}: {r['multipli']} spigoli condivisi da piu' di 2 triangoli")
        if len(r["corpi"]) > 1:
            avvisi.append(f"{nome}: {len(r['corpi'])} corpi separati, triangoli per corpo "
                          f"{r['corpi'][:8]}: controllare che non ci siano pezzi sospesi")
    lati = [b - a for a, b in zip(minimi, massimi)]
    print(f"Ingombro totale: {lati[0]:.1f} x {lati[1]:.1f} x {lati[2]:.1f} mm")
    if colori:
        print("Filamenti nel progetto:", ", ".join(colori))
    if max(lati) < 10 or max(lati) > 250:
        avvisi.append("ingombro insolito: controllare la scala")
    for a in avvisi:
        print("DA GUARDARE:", a)
    print("Esito:", "da guardare" if avvisi else "nessun problema trovato")
    return 1 if avvisi else 0


if __name__ == "__main__":
    sys.exit(main())
