# Hilfen zum Erzeugen des Abschnitts `uebung` einer Seite (YAML). Nur Werkzeug für Autoren.
import json
def q(s): return json.dumps(s, ensure_ascii=False)
def T(de, en, ind): return f"{{ de: {q(de)}, en: {q(en)} }}"
def mat_quote(de, en, author, work_de, work_en, year, src_de, src_en):
    return f"""        material:
          - type: quote
            text: {T(de,en,0)}
            origin:
              author: {q(author)}
              work: {T(work_de,work_en,0)}
              year: {year}
            source: {T(src_de,src_en,0)}
            licence: CC0-1.0
"""
def choice(kind, id, qde, qen, opts, ede, een, material=""):
    s = f"      - type: {kind}\n        id: {id}\n        text: {T(qde,qen,0)}\n{material}        options:\n"
    for de,en,ok,ide,ien in opts:
        s += f"          - text: {T(de,en,0)}\n            correct: {'true' if ok else 'false'}\n            info: {T(ide,ien,0)}\n"
    s += f"        explanation: {T(ede,een,0)}\n"
    return s
def order(id, qde, qen, items, ede, een):
    s = f"      - type: ordering\n        id: {id}\n        text: {T(qde,qen,0)}\n        items:\n"
    for de,en in items: s += f"          - {T(de,en,0)}\n"
    return s + f"        explanation: {T(ede,een,0)}\n"
def match(id, qde, qen, pairs, ede, een, distract=None):
    s = f"      - type: matching\n        id: {id}\n        text: {T(qde,qen,0)}\n        pairs:\n"
    for (a,b),(c,d) in pairs: s += f"          - left: {T(a,b,0)}\n            right: {T(c,d,0)}\n"
    if distract:
        s += "        distractors:\n" + "".join(f"          - {T(a,b,0)}\n" for a,b in distract)
    return s + f"        explanation: {T(ede,een,0)}\n"
def section(blocks):
    return "  - type: section\n    id: uebung\n    title:\n      de: Übung\n      en: Practice\n    blocks:\n" + "".join(blocks)
def replace(path, new):
    t = open(path).read()
    i = t.index("  - type: section\n    id: uebung\n")
    j = t.find("\n  - type: section\n", i + 10)
    j = len(t) if j < 0 else j + 1
    open(path, "w").write(t[:i] + new + t[j:])
