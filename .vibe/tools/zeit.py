# Erzeugt den Block ZeitstrahlAnzeige (YAML) für ein Kapitel. Aufruf: zeit.py von bis "Name de" "Name en" "Satz de" "Satz en"
import sys, json
von, bis, nd, ne, sd, se = sys.argv[1:7]
def y(s): return json.dumps(s, ensure_ascii=False)
print(f'''      - type: vue-component
        component: ZeitstrahlAnzeige
        props:
          massstab: gross
          abschnitt: {{ von: {von}, bis: {bis}, name: {{ de: {y(nd)}, en: {y(ne)} }} }}
          frueher:
            - {{ name: {{ de: Rom, en: Rome }}, jahr: 476 }}
            - {{ name: {{ de: Frankenreich, en: Frankish Empire }}, jahr: 800 }}
            - {{ name: {{ de: Neue Welten, en: New worlds }}, jahr: 1492 }}
          texte:
            massstab: {{ de: "Maßstab: große Zeitleiste", en: "Scale: big timeline" }}
            kaestchen: {{ de: "", en: "" }}
            satz: {{ de: {y(sd)}, en: {y(se)} }}
            ur: {{ de: "Ur­ge­schich­te", en: "Pre­his­tory" }}
            antike: {{ de: "Antike", en: "Ancient times" }}
            mittelalter: {{ de: "Mittel­alter", en: "Middle Ages" }}
            neuzeit: {{ de: "Neuzeit", en: "Modern times" }}
            schrift: {{ de: "ca. 3000 v. Chr.", en: "about 3000 BC" }}
            christi: {{ de: "Christi Geburt", en: "Birth of Christ" }}
            heute: {{ de: "heute", en: "today" }}
            vChr: {{ de: "v. Chr.", en: "BC" }}
            ereignisse: {{ de: "Eingetragen:", en: "Marked:" }}
            davor: {{ de: "Davor schon eingetragen:", en: "Already marked before:" }}
        nojs:
          de: {y(sd)}
          en: {y(se)}''')
