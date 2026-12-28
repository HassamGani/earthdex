#!/usr/bin/env python3
"""
Rebuild scripts/subject_terms.json from NASA's GCMD Science Keywords.

  python3 scripts/build_subject_terms.py

Then copy the new file to lib/subjectTerms.json in earthdex-web. The keywords are from NASA, CC0.
"""
from __future__ import annotations

import collections
import csv
import datetime
import io
import json
import pathlib
import re
import ssl
import sys
import urllib.request

OUT = pathlib.Path(__file__).resolve().with_name("subject_terms.json")
CSV = "https://cmr.earthdata.nasa.gov/kms/concepts/concept_scheme/sciencekeywords?format=csv"

# NASA writes the keywords in capitals. These words keep theirs, or are spelled in a special way.
SPECIAL = {w.upper(): w for w in """
AA AE AIT AM ASV BOD BRDF CAR CCI CFC CO2 CaCO3 DEM DNA DORIS DSM DST EMS ENSO EOF EVI FAPAR GNSS GPP HCFC KI Kp LAI
LI LWET MARI NDII NDSI NDVI NDWI NEE NO2 OTU PAI pH PM PNA PRI QBO RNA RO SAV SE SI SLR SOC SSHA SST SW TCI TOA TT
UV VLBI X Z N E K U V
African American Antarctic Antarctica Arctic Asia Asian Atlantic Australia Australian Bowen Caribbean Doppler Earth
Fiji Fujita Helmholtz Indian Julian Kaplan Karman Lyapunov Madden Mie Nino Pacific Palmer Rayleigh Roche Rongowai
Kelvin Russia Rossby Saffir Sahel Samoa Secchi Showalter Simpson Sun Tuvalu
""".split()}
PHRASES = {"cac03": "CaCO3", "el Nino": "El Nino", "north American": "North American", "north Atlantic": "North Atlantic",
           "south Atlantic": "South Atlantic", "north Pacific": "North Pacific"}


def tidy(raw: str) -> str:
    """LAND SUBSIDENCE becomes Land subsidence. Names that are not in capitals are left alone."""
    raw = raw.strip()
    before = raw.split("(")[0]
    if before != before.upper():
        return raw

    def word(m: re.Match[str]) -> str:
        w = m.group()
        return SPECIAL.get(w, w.lower() if w == w.upper() else w)

    text = re.sub(r"[A-Za-z][A-Za-z0-9']*", word, raw)
    for a, b in PHRASES.items():
        text = re.sub(rf"\b{a}\b", b, text)
    return text if text.startswith("pH") else re.sub(r"[A-Za-z]", lambda m: m.group().upper(), text, count=1)


def main() -> int:
    try:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        context = ssl.create_default_context()
    req = urllib.request.Request(CSV, headers={"User-Agent": "subject-terms-builder"})
    with urllib.request.urlopen(req, timeout=60, context=context) as res:
        rows = list(csv.reader(io.StringIO(res.read().decode("utf-8"))))
    version = re.search(r"Keyword Version: ?([\d.]+)", " ".join(rows[0]))
    paths: dict[tuple[str, ...], str] = {}
    for row in rows[2:]:
        path = tuple(p.strip() for p in row[1:-1] if p.strip())
        if row[0] == "EARTH SCIENCE" and path:
            paths[path] = row[-1]

    # Many names are used in more than one place, so those show where they belong. Use the shortest form that works.
    def forms(path: tuple[str, ...]) -> list[str]:
        name, top, up = tidy(path[-1]), tidy(path[0]), [tidy(p) for p in reversed(path[:-1])]
        return [name, *(f"{name} ({', '.join(f)})" for f in (up[:1], [top], [*up[:1], top], [*up[:2], top], up) if f)]

    groups = collections.defaultdict(list)
    for p in paths:
        groups[tidy(p[-1]).casefold()].append(p)
    shown = {}
    for group in groups.values():
        options = {p: forms(p) for p in group}
        for p in group:
            others = {f.casefold() for q in group if q != p for f in options[q]}
            shown[p] = next((f for f in options[p] if f.casefold() not in others), options[p][-1])
    clash = [n for n, c in collections.Counter(n.casefold() for n in shown.values()).items() if c > 1]
    lost = [p for p in paths if len(p) > 1 and p[:-1] not in paths]
    if len(paths) < 3000 or clash or lost or not version:
        print(f"Refusing to write: {len(paths)} terms, repeated names {clash[:5]}, no broader term {lost[:5]}", file=sys.stderr)
        return 1

    terms = {}
    for path, uuid in sorted(paths.items()):
        full = " > ".join(tidy(p) for p in path)
        terms[uuid] = [shown[path], [paths[path[:-1]]] if len(path) > 1 else [], *([[full]] if len(path) > 1 else [])]
    lines = ",\n".join(f"{json.dumps(k)}:{json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in terms.items())
    meta = {
        "title": "GCMD Science Keywords, Earth Science",
        "source": "https://www.earthdata.nasa.gov/data/tools/gcmd-keyword-viewer",
        "license": "CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/",
        "credit": "Global Change Master Directory (GCMD) Keywords, NASA Goddard Space Flight Center",
        "changes": "Changed from capitals to sentence case. Names used more than once show the broader term in brackets.",
        "version": version.group(1),
        "retrieved": datetime.date.today().isoformat(),
    }
    OUT.write_text(json.dumps(meta, indent=1, ensure_ascii=False)[:-2] + ',\n "terms": {\n' + lines + "\n}}\n", encoding="utf-8")
    json.loads(OUT.read_text(encoding="utf-8"))
    print(f"{len(terms)} terms, version {version.group(1)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
