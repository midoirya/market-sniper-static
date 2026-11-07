#!/usr/bin/env python3
"""Builds the compact offline seed of ByMykel CSGO-API data (public/api/en) for Market Sniper.
Usage: build-static-seed.py <path-to-csgo-api/public/api/en> <out-dir>
Writes static-skins.json (per base name: float range, rarity, paint index -> phase) and static-stickers.json
(id -> [name, effect, rarity, tournament]). The id of "sticker-N" equals CSFloat's stickerId (verified 2026-11-07)."""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
WEAR = re.compile(r"\s*\((Factory New|Minimal Wear|Field-Tested|Well-Worn|Battle-Scarred)\)$")
def base(name):
    n = WEAR.sub("", name)
    n = n.replace("StatTrak™ ", "").replace("Souvenir ", "")
    return n
skins = {}
for s in json.load(open(f"{src}/skins_not_grouped.json")):
    if s.get("min_float") is None:
        continue
    b = base(s["name"])
    e = skins.setdefault(b, {"min": s["min_float"], "max": s["max_float"], "rarity": (s.get("rarity") or {}).get("name"), "st": False, "sv": False, "paints": {}})
    e["min"] = min(e["min"], s["min_float"]); e["max"] = max(e["max"], s["max_float"])
    e["st"] = e["st"] or bool(s.get("stattrak")); e["sv"] = e["sv"] or bool(s.get("souvenir"))
    if s.get("paint_index") is not None:
        e["paints"][str(s["paint_index"])] = s.get("phase")
for e in skins.values():
    if all(v is None for v in e["paints"].values()) and len(e["paints"]) <= 1:
        e.pop("paints")
    else:
        e["paints"] = {k: v for k, v in e["paints"].items() if v}
        if not e["paints"]:
            e.pop("paints")
stickers = {}
for s in json.load(open(f"{src}/stickers.json")):
    stickers[s["id"].split("-")[1]] = [s["name"], s.get("effect"), (s.get("rarity") or {}).get("name"), (s.get("tournament") or {}).get("name")]
json.dump({"source": "ByMykel/CSGO-API", "skins": skins}, open(f"{out}/static-skins.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump({"source": "ByMykel/CSGO-API", "stickers": stickers}, open(f"{out}/static-stickers.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(skins), "skins,", len(stickers), "stickers")
