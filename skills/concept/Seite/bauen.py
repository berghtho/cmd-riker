"""Baut die Vergleichsseite eines Arbeitsordners aus seite.json und Runde-*/<Künstler>/angaben.json."""
import json
import re
import sys
from pathlib import Path

from PIL import Image

HIER = Path(__file__).resolve().parent
PFLICHT = ("id", "motiv", "datei", "name", "modell", "idee", "schwaeche")


def bauen(ordner):
    seite = json.loads((ordner / "seite.json").read_text(encoding="utf-8"))
    motive = {m["id"]: {**m, "entwuerfe": []} for m in seite["motive"]}
    fehler, gesehen = [], set(motive)
    for kennung in motive:
        if not re.fullmatch(r"[a-z0-9-]+", kennung):
            fehler.append(f"Motiv {kennung}: nur Kleinbuchstaben, Ziffern und Bindestriche")
    ziel = ordner / "Seite"
    (ziel / "img").mkdir(parents=True, exist_ok=True)
    fertig = set()
    runden = sorted(ordner.glob("Runde-*/*/angaben.json"), key=lambda p: (int(p.parts[-3].split("-")[1]), p.parts[-2]))
    for datei in runden:
        runde = int(datei.parts[-3].split("-")[1])
        for e in json.loads(datei.read_text(encoding="utf-8")):
            wo = f"{datei.parent.relative_to(ordner)}: {e.get('id', e.get('datei'))}"
            if e.get("weglassen"):
                print("weggelassen", wo, "-", e["weglassen"])
                continue
            fehlt = [k for k in PFLICHT if not e.get(k)]
            bild = datei.parent / str(e.get("datei"))
            if fehlt:
                fehler.append(f"{wo}: es fehlt {', '.join(fehlt)}")
            elif not re.fullmatch(r"[a-z0-9-]+", e["id"]):
                fehler.append(f"{wo}: Kennung nur aus Kleinbuchstaben, Ziffern und Bindestrichen")
            elif e["id"] in gesehen:
                fehler.append(f"{wo}: Kennung doppelt")
            elif e["motiv"] not in motive:
                fehler.append(f"{wo}: Motiv {e['motiv']} steht nicht in seite.json")
            elif not bild.is_file():
                fehler.append(f"{wo}: Bild {bild.name} fehlt")
            else:
                gesehen.add(e["id"])
                motiv = motive[e["motiv"]]
                verkleinern(bild, motiv.get("format", "3:2"), ziel / "img" / e["id"], wo)
                fertig |= {f"{e['id']}.jpg", f"{e['id']}-s.jpg"}
                motiv["entwuerfe"].append({**{k: e[k] for k in PFLICHT if k not in ("motiv", "datei")}, "runde": runde})
    for m in motive.values():
        empfehlung = m.get("empfehlung")
        if empfehlung and empfehlung not in {e["id"] for e in m["entwuerfe"]}:
            fehler.append(f"Motiv {m['id']}: Empfehlung {empfehlung} ist nicht auf der Seite")
    if fehler:
        sys.exit("\n".join(fehler))
    for alt in (ziel / "img").iterdir():
        if alt.name not in fertig:
            alt.unlink()
    daten = {"titel": seite["titel"], "frage": seite["frage"], "motive": list(motive.values())}
    vorlage = (HIER / "vorlage.html").read_text(encoding="utf-8")
    assert vorlage.count("/*DATEN*/") == 1 and vorlage.count("<!--TITEL-->") == 1
    titel = seite["titel"].replace("&", "&amp;").replace("<", "&lt;")
    html = vorlage.replace("<!--TITEL-->", titel).replace("/*DATEN*/", json.dumps(daten, ensure_ascii=False).replace("<", "\\u003c"))
    (ziel / "index.html").write_text(html, encoding="utf-8")
    liste = [{"as": "index.html", "path": (ziel / "index.html").as_posix()}]
    liste += [{"as": f"img/{n}", "path": (ziel / "img" / n).as_posix()} for n in sorted(fertig)]
    (ziel / "dateien.json").write_text(json.dumps(liste, indent=1), encoding="utf-8")
    for m in motive.values():
        print(f"{m['titel']}: {len(m['entwuerfe'])} Entwürfe")
    print(ziel / "index.html")


def verkleinern(bild, format_, ziel, wo):
    breit, hoch = map(int, format_.split(":"))
    with Image.open(bild) as roh:
        im = roh.convert("RGB")
    w, h = im.size
    cw, ch = min(w, round(h * breit / hoch)), min(h, round(w * hoch / breit))
    if cw * ch < .97 * w * h:
        print(f"beschnitten auf {format_}: {wo} ({w}x{h})")
    im = im.crop(((w - cw) // 2, (h - ch) // 2, (w + cw) // 2, (h + ch) // 2))
    for kante, anhang, guete in ((1536, "", 88), (900, "-s", 82)):
        faktor = min(1, kante / max(im.size))
        im.resize((round(im.width * faktor), round(im.height * faktor)), Image.LANCZOS).save(f"{ziel}{anhang}.jpg", quality=guete)


if __name__ == "__main__":
    bauen(Path(sys.argv[1]).resolve())
