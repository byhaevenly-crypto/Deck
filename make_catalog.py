"""Regénère catalog.json à partir des fichiers widgets/*.deckwidget.

À lancer après chaque ajout ou modification d'un widget :  python make_catalog.py
Le deck vérifie chaque fichier téléchargé avec son empreinte sha256 : un fichier
modifié sans relancer ce script sera refusé.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ("id", "name", "author", "version", "icon", "hint")

widgets = []
for f in sorted(os.listdir(os.path.join(HERE, "widgets"))):
    if not f.endswith(".deckwidget"):
        continue
    if not re.fullmatch(r"[a-z0-9-]+\.deckwidget", f):
        raise SystemExit(f"Nom refusé (minuscules, chiffres, tirets) : {f}")
    with open(os.path.join(HERE, "widgets", f), "rb") as fh:
        raw = fh.read()
    w = json.loads(raw.decode("utf-8-sig"))
    entry = {k: w[k] for k in KEYS if k in w}
    entry["permissions"] = w.get("permissions", [])
    entry["file"] = "widgets/" + f
    entry["sha256"] = hashlib.sha256(raw).hexdigest()
    widgets.append(entry)

with open(os.path.join(HERE, "catalog.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"format": 1, "widgets": widgets}, fh, ensure_ascii=False, indent=1)
    fh.write("\n")
print(f"catalog.json : {len(widgets)} widget(s)")
