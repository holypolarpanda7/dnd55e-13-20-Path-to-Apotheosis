"""Which classes get each level 7-9 spell, by the rules texts (2026-10-05) -> Scripts/data/rules_spell_classes.json.

Reads the "Level N School (Class, Class)" line under each spell name in the library (DND_LIBRARY): SRD 5.2.1, PHB 2024,
Arcana Unleashed, Grim Hollow (sangromancy). Only names, levels, schools and class tags are written (no book text), plus the mod's spell entries with
that display name, resolved through the bg3-data index. gen_rules_spell_lists.py puts each entry on its classes' lists.

Run (needs the bg3-data venv): UV_PROJECT_ENVIRONMENT=~/.cache/bg3-data-mcp/venv uv run --project ../bg3-data-mcp \
    python Scripts/extract_rules_spells.py
Also writes tests/bg3/rules/spells.json: each spell's saving throws, spell attack and damage dice (facts, no text) for the
spell rules lint (bg3_lint_spell_rules, 2026-11-29).
Rerun after a new level 7-9 spell is implemented (so its entry is picked up) or a new source is added.
"""
import collections
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARY = os.environ.get("DND_LIBRARY", "/mnt/d/Library/DnD")
OUT = os.path.join(REPO, "Scripts", "data", "rules_spell_classes.json")
RULES_OUT = os.path.join(REPO, "tests", "bg3", "rules", "spells.json")
# first source wins for a spell in several (the SRD is the 2024 text too)
SOURCES = [("SRD 5.2.1", "text/srd-cc-v5-2-1.txt"), ("PHB 2024", "text/d-d-5e-players-handbook-2024.txt"),
           ("Arcana Unleashed", "excerpts/subclasses/ArcanaUnleashed.txt"),
           ("Grim Hollow", "excerpts/spells/grim-hollow_sangromancy-spells.txt")]   # the 7th-9th level Sangromancy spells (2026-10-12)
SCHOOL = "Abjuration|Conjuration|Divination|Enchantment|Evocation|Illusion|Necromancy|Transmutation"
# rules name -> the mod's display name, where they differ
ALIASES = {"Arcane Sword": "Mordenkainen's Sword", "Magnificent Mansion": "Mordenkainen's Magnificent Mansion"}
# NPC, story and scroll copies that share a spell's display name
NOT_PLAYER = re.compile(r"Apostle|Scroll|_LOW_|DarkUrge|_NPC|_Monster", re.I)


def norm(x):
    return re.sub(r"[^a-z0-9]", "", x.lower().replace("’", "'"))


ABILITY = "Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma"
DMG = "Acid|Bludgeoning|Cold|Fire|Force|Lightning|Necrotic|Piercing|Poison|Psychic|Radiant|Slashing|Thunder"
ANY_HEADER = re.compile(rf"(Level \d ({SCHOOL})|({SCHOOL}) Cantrip) \(")


def _dice(tok):
    # OCR in the PHB text: "l0dl0" = 10d10, "Sdl0" = 5d10, "ld6" = 1d6
    return tok.translate(str.maketrans({"l": "1", "I": "1", "S": "5", "O": "0", "o": "0"}))


def mechanics(body):
    """Facts a stats lint can compare (2026-11-29, Nexus Befuddlement report): saving throw abilities in order, whether
    the spell makes a spell attack, and the damage dice with their types. No book text is kept."""
    t = re.sub(r"\u00ad\s*", "", body)                     # soft hyphens, also "Blud\u00ad geoning" across a line
    t = re.sub(r"(\w) ?[\u2010-]\s*\n\s*(\w)", r"\1\2", t)  # hyphenated line breaks ("Constitu -" / "tion" in the SRD)
    t = re.sub(r"\s+", " ", t)
    saves = list(dict.fromkeys(re.findall(rf"\b({ABILITY}) sav\s?ing throw", t)))
    attack = bool(re.search(r"(ranged|melee) spell attack", t, re.I))
    damage = []
    for d, typ in re.findall(rf"\b([0-9lISO]{{1,3}}d[0-9lISO]{{1,3}})\s*(?:\+\s*\S+\s*)?({DMG}) damage", t):
        x = f"{_dice(d)} {typ}"
        if x not in damage:
            damage.append(x)
    return {"saves": saves, "attack": attack, "damage": damage}


def rules_spells():
    out = {}
    for src, rel in SOURCES:
        lines = [l.strip() for l in open(os.path.join(LIBRARY, rel), encoding="utf-8", errors="replace")]
        heads = [i for i, l in enumerate(lines) if ANY_HEADER.match(l)]
        for i, l in enumerate(lines):
            m = re.match(rf"Level ([7-9]) ({SCHOOL}) \(([^)]+)\)$", l)
            if not m:
                continue
            nxt = next((h for h in heads if h > i), len(lines))
            body = "\n".join(lines[i + 1:max(i + 1, nxt - 1)])
            k = next((k for k in range(i - 1, max(0, i - 3), -1) if lines[k]), i)
            # Arcana Unleashed puts an art credit and caption between some names and their level line ("Illusory Dragon /
            # Julie Dillon / blank / Illusory dragons look terrifyingly real. / Level 8 ..."): the name is above the credit
            if src == "Arcana Unleashed" and lines[k].endswith("."):
                k = next((j for j in range(k - 1, max(0, k - 3), -1) if lines[j]), k) - 1
            name = lines[k] if k < i else ""
            name = re.sub(r"\s+", " ", name).strip().replace("’", "'")
            if name.isupper():  # some PHB headings are in capitals
                name = name.title().replace("'S ", "'s ")
            # the SRD's "Arcane Sword" is the PHB's "Mordenkainen's Sword": one spell
            if 2 < len(name) < 40 and norm(name) not in (norm(ALIASES.get(n, n)) for n in out):
                out[name] = {"level": int(m.group(1)), "school": m.group(2), "source": src,
                             "classes": [c.strip() for c in m.group(3).split(",")], **mechanics(body)}
    return out


def mod_entries(names):
    sys.path.insert(0, os.path.join(os.path.dirname(REPO), "bg3-data-mcp"))
    from bg3data import query
    s = query.Store(refresh=False)
    act = s.active(None)
    w, p = s._where(act)
    by_name = collections.defaultdict(list)
    for (n,) in s.db.execute(f"SELECT DISTINCT name FROM stats WHERE type='SpellData' AND {w}", p):
        r = s.resolve(n, act)
        if not r:
            continue
        f = {k: v for k, (v, _) in r["fields"].items()}
        if str(f.get("Level", "")) not in ("7", "8", "9") or f.get("SpellContainerID") or f.get("RootSpellID", n) not in ("", n):
            continue
        if NOT_PLAYER.search(n) or "IsSpell" not in (f.get("SpellFlags") or ""):
            continue
        by_name[norm(s.display_name(r["fields"], act))].append(n)
    return {nm: sorted(by_name.get(norm(ALIASES.get(nm, nm)), [])) for nm in names}


def main():
    rules = rules_spells()
    ent = mod_entries(rules)
    for nm, r in rules.items():
        r["entries"] = ent[nm]
    json.dump({"generated": "Scripts/extract_rules_spells.py", "spells": dict(sorted(rules.items()))},
              open(OUT, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    # mechanics facts for bg3-data-mcp's spell rules lint (bg3_lint_spell_rules, gate lint step)
    mech = {n: {k: r[k] for k in ("level", "source", "saves", "attack", "damage", "entries")} for n, r in sorted(rules.items())}
    json.dump({"generated": "Scripts/extract_rules_spells.py", "spells": mech},
              open(RULES_OUT, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    miss = [f"L{r['level']} {n} ({r['source']})" for n, r in sorted(rules.items(), key=lambda t: (t[1]["level"], t[0])) if not r["entries"]]
    multi = {n: r["entries"] for n, r in rules.items() if len(r["entries"]) > 1}
    print(f"{len(rules)} rules spells, {len(rules) - len(miss)} implemented; not implemented: {len(miss)}")
    print("  " + "\n  ".join(miss))
    if multi:
        print("several entries:", multi)


if __name__ == "__main__":
    main()
