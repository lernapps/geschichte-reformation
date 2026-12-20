# Erzeugt src/data/konfessionen-gebiete.yaml, krieg-gebiete.yaml und orte.yaml aus groben Polygonen in Länge/Breite.
# Projektion der Grundkarte Europa: x = (Länge + 11) * 19.6, y = (60 - Breite) * 29. Eigene grobe Zeichnung.
import math, json, sys, os
X = lambda lo: (lo + 11) * 19.6
Y = lambda la: (60 - la) * 29
def path(pts):
    return "M" + "L".join(f"{X(a):.1f} {Y(b):.1f}".replace(" ", " ") for a, b in pts) + "Z"
def centre(pts):
    return (sum(X(a) for a, b in pts) / len(pts), sum(Y(b) for a, b in pts) / len(pts))
def band(pts, w=0.28):
    left, right = [], []
    for i, (a, b) in enumerate(pts):
        a0, b0 = pts[max(i - 1, 0)]; a1, b1 = pts[min(i + 1, len(pts) - 1)]
        dx, dy = (a1 - a0), (b1 - b0); n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * w, dx / n * w
        left.append((a + nx, b + ny)); right.append((a - nx, b - ny))
    return left + right[::-1]
T = {
 "sachsen": [(9.9,50.6),(10.2,51.6),(12.0,51.9),(13.0,52.1),(14.7,51.8),(15.0,51.0),(13.8,50.8),(12.3,50.4),(10.8,50.2)],
 "brandenburg": [(11.2,52.2),(12.5,52.7),(14.0,53.5),(14.8,52.9),(14.8,52.1),(13.0,52.2)],
 "norddeutschland": [(7.8,52.9),(9.0,53.8),(10.6,53.7),(11.2,52.2),(10.2,51.7),(9.0,51.8)],
 "hessen": [(8.3,50.3),(8.3,51.6),(9.9,51.8),(10.0,50.6),(9.2,50.2)],
 "rheinland": [(6.0,49.6),(6.2,51.2),(7.8,51.4),(8.3,50.3),(8.4,49.9),(7.2,49.6)],
 "pfalz": [(8.0,49.1),(8.0,49.9),(8.9,49.9),(9.0,49.3),(8.5,49.0)],
 "wuerttemberg": [(8.4,48.3),(8.5,49.1),(9.9,49.4),(10.1,48.4),(9.4,48.0)],
 "bayern": [(10.3,47.6),(10.1,49.3),(11.0,50.2),(12.4,50.1),(13.2,48.6),(13.0,47.6),(11.5,47.4)],
 "oesterreich": [(9.6,47.0),(10.2,47.5),(13.0,47.6),(13.8,48.6),(16.5,48.7),(16.5,46.6),(13.5,46.5),(11.2,46.6)],
 "boehmen": [(12.5,50.3),(14.8,51.0),(16.7,50.6),(17.0,49.5),(15.0,48.8),(13.8,48.7),(12.7,49.3)],
 "schweiz": [(6.0,46.2),(6.9,47.4),(8.6,47.7),(9.7,47.4),(10.4,46.6),(8.6,46.0),(7.0,45.9)],
 "niederlande": [(3.4,51.3),(3.4,52.2),(4.8,53.3),(7.0,53.4),(7.1,52.2),(6.0,51.0)],
 "elsass": [(7.0,47.5),(7.2,48.9),(8.2,49.0),(7.6,47.6)],
 "vorpommern": [(12.6,53.9),(13.4,54.6),(14.3,54.0),(14.4,53.3),(13.2,53.2)],
 "mecklenburg": [(10.7,53.6),(11.5,54.2),(13.0,54.4),(13.2,53.3),(12.0,53.0),(11.0,53.1)],
}
N = {
 "sachsen": ("Sachsen und Thüringen", "Saxony and Thuringia", "Sa"),
 "brandenburg": ("Brandenburg", "Brandenburg", "Br"),
 "norddeutschland": ("Norddeutschland (Hansestädte und Teile)", "Northern Germany (Hanseatic cities and parts)", "No"),
 "hessen": ("Hessen", "Hesse", "He"),
 "rheinland": ("Kurköln, Kurmainz, Kurtrier", "Cologne, Mainz and Trier (church states)", "Rh"),
 "pfalz": ("Kurpfalz", "Electoral Palatinate", "Pf"),
 "wuerttemberg": ("Württemberg", "Württemberg", "Wü"),
 "bayern": ("Bayern", "Bavaria", "Ba"),
 "oesterreich": ("Österreich", "Austria", "Ös"),
 "boehmen": ("Böhmen", "Bohemia", "Bö"),
 "schweiz": ("Schweiz (vor allem Zürich, Bern, Basel)", "Switzerland (mainly Zurich, Bern, Basel)", "Sz"),
 "niederlande": ("Nordniederlande (Republik)", "Northern Netherlands (Republic)", "Nl"),
 "elsass": ("Elsass (französisch ab 1648)", "Alsace (French from 1648)", "El"),
 "vorpommern": ("Vorpommern (schwedisch ab 1648)", "Western Pomerania (Swedish from 1648)", "Vp"),
 "mecklenburg": ("Mecklenburg", "Mecklenburg", "Me"),
}
K = {"kath": (1, "katholisch", "Catholic"), "luth": (2, "lutherisch", "Lutheran"), "ref": (3, "reformiert", "Reformed"),
     "gem": (4, "gemischt", "mixed"), "schw": (5, "schwedisch", "Swedish"), "fr": (6, "französisch", "French")}
def entry(i, nm, k, pts, kz):
    m, kd, ke = K[k]
    de = f"{nm[0]} ({kd})"; en = f"{nm[1]} ({ke})"
    cx, cy = centre(pts)
    return f'''- id: "{i}-{k}"
  name: {{ "de": {json.dumps(de, ensure_ascii=False)}, "en": {json.dumps(en, ensure_ascii=False)} }}
  kuerzel: "{kz}"
  muster: {m}
  pfad: "{path(pts)}"
  x: {cx:.1f}
  y: {cy:.1f}
'''
out = "# Gebiete der Konfessionskarte (grob gezeichnet, eigene Zeichnung)\n# Grundkarte: europa-grundkarte.yaml (x = (Länge + 11) * 19.6, y = (60 - Breite) * 29). Gebiet = Landesherrschaft mit Konfession.\n# Nach Fachliteratur und frei lizenzierten Karten (Wikimedia Commons); keine Schulatlanten abgezeichnet. Grenzen sind stark vereinfacht.\n"
combos = {
 "sachsen": ["kath", "luth"], "brandenburg": ["kath", "luth"], "norddeutschland": ["kath", "luth"], "hessen": ["kath", "luth", "gem"],
 "rheinland": ["kath"], "pfalz": ["kath", "luth", "ref"], "wuerttemberg": ["kath", "luth"], "bayern": ["kath"], "oesterreich": ["kath"],
 "boehmen": ["kath", "gem"], "schweiz": ["ref"], "niederlande": ["ref"], "elsass": ["fr"], "vorpommern": ["schw"],
}
for i, ks in combos.items():
    for k in ks:
        out += entry(i, N[i], k, T[i], N[i][2])
os.makedirs("src/data", exist_ok=True)
open("src/data/konfessionen-gebiete.yaml", "w").write(out)
# Krieg
W = "# Gebiete der Kriegskarte (grob gezeichnet, eigene Zeichnung)\n# Zug der Schweden 1630 bis 1632 als Band; Gebiete mit besonders hohen Bevölkerungsverlusten.\n"
sw = [(14.0,54.0),(12.0,52.6),(11.6,52.1),(12.4,51.3),(10.0,49.8),(8.3,50.0),(10.9,48.4),(11.6,48.1)]
pts = band(sw)
cx, cy = centre(pts)
W += f'''- id: "schwedenzug"
  name: {{ "de": "Zug der Schweden 1630 bis 1632", "en": "Swedish march 1630 to 1632" }}
  kuerzel: "Sw"
  muster: 5
  pfad: "{path(pts)}"
  x: {X(12.6):.1f}
  y: {Y(51.0):.1f}
'''
for i, k in [("mecklenburg", "gem"), ("pfalz", "gem"), ("wuerttemberg", "gem"), ("sachsen", "gem"), ("brandenburg", "gem")]:
    nm = N[i]
    cx, cy = centre(T[i])
    W += f'''- id: "verlust-{i}"
  name: {{ "de": {json.dumps(nm[0] + " (hohe Verluste)", ensure_ascii=False)}, "en": {json.dumps(nm[1] + " (heavy losses)", ensure_ascii=False)} }}
  kuerzel: "{nm[2]}"
  muster: 6
  pfad: "{path(T[i])}"
  x: {cx:.1f}
  y: {cy:.1f}
'''
open("src/data/krieg-gebiete.yaml", "w").write(W)
O = {"wittenberg": ("Wittenberg","Wittenberg",12.65,51.87), "worms": ("Worms","Worms",8.36,49.63), "wartburg": ("Wartburg","Wartburg",10.31,50.97),
 "frankenhausen": ("Frankenhausen","Frankenhausen",11.1,51.37), "augsburg": ("Augsburg","Augsburg",10.9,48.37), "magdeburg": ("Magdeburg","Magdeburg",11.63,52.12),
 "prag": ("Prag","Prague",14.42,50.08), "muenster": ("Münster","Münster",7.63,51.96), "osnabrueck": ("Osnabrück","Osnabrück",8.05,52.28),
 "bamberg": ("Bamberg","Bamberg",10.89,49.89), "leipzig": ("Leipzig (Breitenfeld)","Leipzig (Breitenfeld)",12.37,51.34), "luetzen": ("Lützen","Lützen",12.15,51.25), "rom": ("Rom","Rome",12.5,41.9)}
S = "# Orte der Karten Reformation (Länge/Breite nach Grundkarte Europa)\n"
for i, (d, e, lo, la) in O.items():
    S += f'- id: "{i}"\n  name: {{ "de": "{d}", "en": "{e}" }}\n  x: {X(lo):.1f}\n  y: {Y(la):.1f}\n'
open("src/data/orte.yaml", "w").write(S)
print("ok")
