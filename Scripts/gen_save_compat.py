"""Older saves on a newer dnd55e: put back the passive lists dnd55e removed (2026-12-28).

dnd55e 4.15.0.3 (upstream 3c5880356, 2026-12-19) replaced seven skill picks made with SelectPassives by SelectSkills and deleted
their PassiveLists. A character created before that still has the old pick stored in the save, and the game crashes when its
level-up or respec opens and the list isn't there: Humans, Elves, Barbarians, Samurai... (Nexus bug "Game crashes" 2026-12-23,
upstream discussion #1911; upstream won't restore them). The lists keep dnd55e's UUIDs, names and contents as of 4.14.18.2; no
progression refers to them, so new characters never see them.

Run: python3 Scripts/gen_save_compat.py
"""
import glob
import os

from gen_common import DND, Gen

G = Gen("savecompat", "SAVE COMPAT 2026-12-28")
SKILLS = ("Acrobatics,AnimalHandling,Arcana,Athletics,Deception,History,Insight,Intimidation,Investigation,Medicine,Nature,"
          "Perception,Performance,Persuasion,Religion,SleightOfHand,Stealth,Survival")
LISTS = (
    ("8738b757-88a6-424b-bec4-7807c7af8f70", "Elf Keen Sense List", "Insight,Perception,Survival"),
    ("e9c5cb8f-1dc5-4118-be31-ff2ce2569917", "All Skill List", SKILLS),
    ("4f027368-7aa6-4a3a-a1ce-d5195ba2ba27", "Barbarlian Skill List",
     "AnimalHandling,Athletics,Intimidation,Nature,Perception,Survival,Barbarian_3_PrimalKnowledge_NoSelection"),
    ("28657ca3-eab0-44d5-b1ac-1fae260dd486", "Fractured Mask of Civility List",
     "Arcana,History,Investigation,Medicine,Nature,Persuasion,Religion,Fractured_3_MaskOfCivility_NoSelection"),
    ("ba723f53-ea12-40aa-ba54-f11698e9a18a", "Enchanter Enchanting Conversationalist", "Deception,Intimidation,Persuasion,NoSkillProficiency_1"),
    ("ea1680f2-2030-40cb-9d3c-ce0d7a82ed76", "Samurai Skill List", "History,Insight,Performance,Persuasion,Samurai_3_BonusProficiency_NoSelection"),
    ("8729409e-c60b-4f81-a0a0-a359819e5258", "Pride Skill List", "Deception,Intimidation,Performance,Persuasion,Pride_3_TallTales_NoSelection"),
)
upstream = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(DND, "Lists", "PassiveLists.lsx")))
kept = [x for x in LISTS if x[0] not in upstream]      # dnd55e wins if it ever brings one back
stubs = sorted({p for _, _, ps in kept for p in ps.split(",") if "No" in p and p.split("_")[-1] in ("NoSelection", "1")})
for n in stubs:
    G.P.append(G.entry(n, "PassiveData", {}, using="NoSkillProficiency"))
for u, name, ps in kept:
    G.lists.append(f"""                <node id="PassiveList">
                    <attribute id="Name" type="FixedString" value="{name}"/>
                    <attribute id="Passives" type="LSString" value="{ps}"/>
                    <attribute id="UUID" type="guid" value="{u}"/>
                </node>
""")

if __name__ == "__main__":
    G.write_stats("SaveCompat", "gen_save_compat.py", "passive lists of older saves")
    G.patch_files()
    print(f"{len(kept)} lists, {len(stubs)} passives: {', '.join(stubs)}")
