"""Level 13-20 features brought in line with their rules texts (bg3_lint_rules findings, user-approved 2026-10-05).

Replaces our earlier stand-ins (none of them in the rules) with the source features - texts in the shared library
(D:\\Library\\DnD: PHB 2024 / SRD 5.2.1, excerpts/classes/Rogue.txt, text/important_FA_content.txt = Heroes of Faerun,
excerpts/classes/Artificer.txt = Eberron: Forge of the Artificer):
  Paladin 14   Cleansing Touch       -> Restoring Touch (Lay on Hands removes Blinded/Charmed/Frightened/Paralyzed/Stunned)
  Rogue 13/14  Subtle Strikes (+2)   -> nothing at 13; Devious Strikes at 14 (Daze, Knock Out, Obscure Cunning Strikes)
  Assassin 13  Infiltration Exp.     -> Envenom Weapons (Poison Cunning Strike: +2d6 Poison, ignores Resistance)
  Artificer 14 Magic Item Savant     -> Advanced Artifice (Refreshed Genius) + the table's 4th cantrip
  Banneret 18  Inspiring Surge (Imp.) -> Inspiring Commander (Bolstered Rally 60 ft, Unshakable Bravery)
  Scion 13/17  Unholy Infiltration / Murderous Intent (homebrew) -> Aura of Malevolence; Dread Incarnate (Cutthroat,
               Murderous Intent as written)
dnd55e entries we extend (Lay on Hands, the Sneak Attack spells/interrupts, the Poison Cunning Strike status) are read from
the dnd55e release at regen time, so its updates carry through. Lua: SubclassFeatures.lua (Aura of Malevolence).
Not modelled: Cunning Strike dice costs (dnd55e has none), Deafened (no such condition in BG3), attunement (Magic Item Savant).
Run: python3 Scripts/gen_rules_fixes.py
"""
import glob
import os
import re

from gen_common import DND, PUB, Gen, drop_entries, patch_progressions

G = Gen("rulesfixes", "RULES FIXES 2026-10-05")
EXISTING = {}


def dnd(entry, field):
    """A field of a dnd55e stats entry, as released (the extracted dependency pak)."""
    for f in glob.glob(os.path.join(DND, "Stats", "Generated", "Data", "*.txt")):
        s = open(f, encoding="utf-8", errors="replace").read()
        m = re.search(rf'new entry "{re.escape(entry)}"\r?\n(.*?)(?=\r?\nnew entry |\Z)', s, re.S)
        if m:
            v = re.search(rf'data "{re.escape(field)}" "([^"]*)"', m.group(1))
            if v:
                return v.group(1)
    # not set by dnd55e itself (Target_LayOnHands is the base game's): ask the bg3-data index, base + dnd55e resolved
    import json
    import subprocess
    mcp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "..", "bg3-data-mcp")
    code = ("import json,sys;from bg3data import server;s,a=server._testing_store(['dnd55e']);r=s.resolve(sys.argv[1],a);"
            "print(json.dumps((r or {}).get('fields',{}).get(sys.argv[2],[None])[0]))")
    out = subprocess.run(["uv", "run", "-q", "--project", mcp, "python", "-c", code, entry, field],
                         capture_output=True, text=True, env={**os.environ, "UV_PROJECT_ENVIRONMENT": os.environ.get(
                             "UV_PROJECT_ENVIRONMENT", os.path.expanduser("~/.cache/bg3-data-mcp/venv"))})
    try:
        v = json.loads(out.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        v = None
    if v:
        return v
    raise SystemExit(f"{entry}.{field} not found in dnd55e or the base game (gen_rules_fixes.py): {out.stderr[-300:]}")


def extend(entry, field, typ, add):
    """Override a dnd55e entry with itself plus our text appended to one field (dnd55e's own `using` pattern)."""
    G_list = {"SpellData": G.SP, "InterruptData": G.I, "StatusData": G.S}[typ]
    G_list.append(G.entry(entry, typ, {field: dnd(entry, field).rstrip(";") + ";" + add.strip(";")}, using=entry,
                          comment="extended by gen_rules_fixes.py (re-read from dnd55e at each regen)"))


# ---------------------------------------------------------------- Paladin 14 Restoring Touch (PHB 2024)
PALADIN_14 = "44444444-4444-4444-4444-444444444402"
CONDITIONS = [("Blinded", "SG_Blinded"), ("Charmed", "SG_Charmed"), ("Frightened", "SG_Frightened"),
              ("Paralyzed", "SG_Paralyzed"), ("Stunned", "SG_Stunned")]
for cond, grp in CONDITIONS:
    G.spell(f"Target_LayOnHands_Restore{cond}", f"Lay on Hands: Restore ({cond})",
            f"Restoring Touch: spend Lay on Hands to end the {cond} condition on a creature you touch.",
            {"SpellProperties": f"RemoveStatus({grp})", "SpellContainerID": "Target_LayOnHands",
             "RequirementConditions": "HasPassive('Paladin_14_RestoringTouch',context.Source)",
             "TargetConditions": f"Character() and not Dead() and HasAnyStatus({{'{grp}'}})"},
            using="Target_LayOnHands_Cure", icon="Action_Paladin_LayOnHands_Cure")
extend("Target_LayOnHands", "ContainerSpells", "SpellData", ";".join(f"Target_LayOnHands_Restore{c}" for c, _ in CONDITIONS))
G.passive("Paladin_14_RestoringTouch", "Restoring Touch",
          "When you use Lay on Hands on a creature, you can also remove the Blinded, Charmed, Frightened, Paralyzed or Stunned "
          "condition (one Lay on Hands use for each). (The rule also lists Deafened, which BG3 doesn't have.)",
          icon="Action_Paladin_LayOnHands_Cure")
EXISTING[PALADIN_14] = {"PassivesAdded": "Paladin_14_RestoringTouch"}

# ---------------------------------------------------------------- Rogue 13 (nothing) / 14 Devious Strikes (PHB 2024)
ROGUE_13, ROGUE_14 = "33333333-3333-3333-3333-333333333301", "33333333-3333-3333-3333-333333333302"
DEVIOUS = [("Daze", "Constitution", "APO_CUNNINGSTRIKE_DAZED", 1,
            "Daze: the target makes a Constitution saving throw or, on its next turn, can't take Bonus Actions or Reactions."),
           ("KnockOut", "Constitution", "APO_CUNNINGSTRIKE_KNOCKED_OUT", 10,
            "Knock Out: the target makes a Constitution saving throw or falls Unconscious for 1 minute or until it takes damage "
            "(it repeats the save at the end of each of its turns)."),
           ("Obscure", "Dexterity", "BLINDED", 1,
            "Obscure: the target makes a Dexterity saving throw or is Blinded until the end of its next turn.")]
for key, _ab, _st, _t, text in DEVIOUS:
    G.passive(f"CunningStrike_{key}", f"Cunning Strike: {text.split(':')[0]}", text + " (Devious Strikes.)",
              {"Properties": "IsToggled;ToggledDefaultAddToHotbar", "ToggleGroup": "Rogue_5_CunningStrike"},
              icon="PassiveFeature_Generic_Tactical")
G.status("APO_CUNNINGSTRIKE_DAZED", "Dazed", "Can't take Bonus Actions or Reactions this turn (Devious Strikes).",
         {"Boosts": "ActionResourceBlock(BonusActionPoint);ActionResourceBlock(ReactionActionPoint)", "TickType": "EndTurn",
          "StackId": "APO_CUNNINGSTRIKE_DAZED", "StatusGroups": "SG_Condition", "StatusPropertyFlags": "InitiateCombat"},
         icon="statIcons_Dazed")
G.status("APO_CUNNINGSTRIKE_KNOCKED_OUT", "Knocked Out",
         "Unconscious until it takes damage or succeeds on a Constitution saving throw at the end of its turn (Devious Strikes).",
         {"StackId": "APO_CUNNINGSTRIKE_KNOCKED_OUT", "TickType": "EndTurn", "RemoveEvents": "OnDamage;OnTurn",
          "RemoveConditions": "TotalDamageDoneGreaterThan(0) or SavingThrow(Ability.Constitution, ManeuverSaveDC())"},
         using="SLEEPING")
G.passive("Rogue_14_DeviousStrikes", "Devious Strikes",
          "New Cunning Strike options: Daze, Knock Out and Obscure. (Toggle one before your Sneak Attack, like the other "
          "Cunning Strike options; the dice costs aren't modelled, as in dnd55e's Cunning Strike.)",
          icon="PassiveFeature_Generic_Tactical")
SNEAK = [("Interrupt_SneakAttack", "Properties", "InterruptData"), ("Interrupt_SneakAttack_Critical", "Properties", "InterruptData"),
         ("Interrupt_SneakAttack_Rakish", "Properties", "InterruptData"), ("Interrupt_SneakAttack_Rakish_Critical", "Properties", "InterruptData"),
         ("Interrupt_SneakAttack_Poison", "Properties", "InterruptData"), ("Interrupt_SneakAttack_Poison_Critical", "Properties", "InterruptData"),
         ("Projectile_SneakAttack", "SpellSuccess", "SpellData"), ("Projectile_SneakAttack_Rakish", "SpellSuccess", "SpellData"),
         ("Projectile_SneakAttack_Poison", "SpellSuccess", "SpellData"), ("Target_SneakAttack", "SpellSuccess", "SpellData"),
         ("Target_SneakAttack_Rakish", "SpellSuccess", "SpellData"), ("Target_SneakAttack_Poison", "SpellSuccess", "SpellData")]
for entry, field, typ in SNEAK:
    terrify = re.search(r"IF\(\(?HasPassive\('CunningStrike_Terrify'[^;]*;?", dnd(entry, field))
    if not terrify:
        raise SystemExit(f"{entry}.{field}: dnd55e's Terrify clause moved - update gen_rules_fixes.py")
    clause = terrify.group(0).rstrip(";")
    # 4.13.10: the Terrify clause also tests ImprovedCunningStrike_Terrify; the Devious options have no Improved twin
    clause = re.sub(r"\(HasPassive\('CunningStrike_Terrify',context\.Source\) or HasPassive\('ImprovedCunningStrike_Terrify',context\.Source\)\)",
                    "HasPassive('CunningStrike_Terrify',context.Source)", clause)
    # match the status call by prefix: 4.14.3.5 appended the save to it (ApplyStatus(FRIGHTENED,100,10,,,,not SavingThrow(...)))
    adds = [clause.replace("CunningStrike_Terrify", f"CunningStrike_{key}").replace("Ability.Wisdom", f"Ability.{ab}")
            .replace("ApplyStatus(FRIGHTENED,100,10", f"ApplyStatus({st},100,{turns}") for key, ab, st, turns, _ in DEVIOUS]
    for add, (key, ab, st, _t, _x) in zip(adds, DEVIOUS):
        if "FRIGHTENED" in add or f"ApplyStatus({st}," not in add or f"Ability.{ab}" not in add:
            raise SystemExit(f"{entry}.{field}: Devious Strikes {key} clause not rewritten - dnd55e's Terrify clause changed shape")
    extend(entry, field, typ, ";".join(adds))
# Fighter 20 (#72): dnd55e's Slow strips its own extra-attack statuses on apply; ours (EXTRA_ATTACK_3_Q) must go too,
# or a Slowed Fighter 20 still steps down into EXTRA_ATTACK_3.
extend("SLOW", "OnApplyFunctors", "StatusData", "RemoveStatus(EXTRA_ATTACK_3_Q)")
EXISTING[ROGUE_13] = {}
EXISTING[ROGUE_14] = {"PassivesAdded": "Rogue_14_DeviousStrikes;" + ";".join(f"CunningStrike_{k}" for k, *_ in DEVIOUS)}

# ---------------------------------------------------------------- Assassin 13 Envenom Weapons (PHB 2024)
ASSASSIN_13 = "02020202-0202-0202-0202-020202020202"
G.passive("Assassin_13_EnvenomWeapons", "Envenom Weapons",
          "When you use the Poison option of your Cunning Strike, a target that fails the saving throw also takes 2d6 Poison "
          "damage, and again each time it fails the repeat save. Your Poison damage ignores Resistance.",
          {"Boosts": "IgnoreResistance(Poison,Resistant)"}, icon="Action_DivineStrike_Poison_Ranged")
ENVENOM = "IF(HasPassive('Assassin_13_EnvenomWeapons',context.Source)):DealDamage(2d6,Poison,Magical)"
G.S.append(G.entry("CUNNINGSTRIKE_POISON", "StatusData", {"OnApplyFunctors": ENVENOM, "TickFunctors": ENVENOM},
                   using="CUNNINGSTRIKE_POISON", comment="Envenom Weapons (gen_rules_fixes.py): damage on the failed save"))
EXISTING[ASSASSIN_13] = {"PassivesAdded": "Assassin_13_EnvenomWeapons"}

# ---------------------------------------------------------------- Artificer 14 Advanced Artifice (Eberron: Forge of the Artificer)
ARTIFICER_14 = "cccccccc-cccc-cccc-cccc-ccccccccc902"
ARTIFICER_CANTRIPS = "d5f17616-b3cf-47ff-b898-3e37c3961034"  # dnd55e's level 1 cantrip list
G.passive("Artificer_14_AdvancedArtifice", "Advanced Artifice",
          "Refreshed Genius: when you finish a Short Rest, you regain one expended use of Flash of Genius. (Magic Item Savant - "
          "attuning to five magic items - has no counterpart in BG3, which has no attunement.)",
          {"StatsFunctorContext": "OnShortRest", "StatsFunctors": "RestoreResource(FlashOfGenius,1,0)"}, icon="Apo_Feat_MagicItemSavant")
EXISTING[ARTIFICER_14] = {"PassivesAdded": "Artificer_14_AdvancedArtifice",
                          "Selectors": f"SelectSpells({ARTIFICER_CANTRIPS},1,0,,,,AlwaysPrepared)"}

# ---------------------------------------------------------------- Banneret 18 Inspiring Commander (Heroes of Faerun)
BANNERET_18 = "09090909-0909-0909-0909-090909090903"
RALLY = " or ".join(f"SpellId('{s}')" for b in ("Target_GroupRecovery", "Target_RallyingSurge")
                    for s in [b] + [f"{b}_{i}" for i in range(1, 7)])
G.passive("Banneret_18_InspiringCommander", "Inspiring Commander",
          "Bolstered Rally: Group Recovery and Rallying Surge reach allies in a 60-foot Emanation. Unshakable Bravery: you have "
          "Immunity to the Charmed and Frightened conditions.",
          {"Boosts": f"UnlockSpellVariant({RALLY},ModifyTargetRadius(Multiplicative,2.0));StatusImmunity(SG_Charmed);"
                     "StatusImmunity(SG_Frightened)"}, icon="Apo_Feat_ApotheosisInspiringSurge")
EXISTING[BANNERET_18] = {"PassivesAdded": "Banneret_18_InspiringCommander"}

# ---------------------------------------------------------------- Scion of the Three 13 / 17 (Heroes of Faerun)
SCION_11, SCION_13, SCION_17 = ("05050505-0505-0505-0505-050505050501", "05050505-0505-0505-0505-050505050502",
                                "05050505-0505-0505-0505-050505050503")
G.passive("DeadThree_13_AuraOfMalevolence", "Aura of Malevolence",
          "When you use Bloodthirst and teleport, each enemy within 10 feet of your destination takes damage equal to your "
          "Intelligence modifier, of your Dread Allegiance's type (Bane: Psychic, Bhaal: Poison, Myrkul: Necrotic).",
          icon="PassiveFeature_Generic_Threat")
G.passive("DeadThree_17_DreadIncarnate", "Dread Incarnate",
          "Cutthroat: you regain one expended use of Bloodthirst when you finish a Short Rest. Murderous Intent: when you roll "
          "damage for a weapon attack (your Sneak Attack included), a 1 or 2 on a die counts as a 3.",
          {"StatsFunctorContext": "OnShortRest", "StatsFunctors": "RestoreResource(Bloodthirst,1,0)",
           "Boosts": "IF(IsWeaponAttack()):MinimumRollResult(Damage,3)"}, icon="PassiveFeature_Generic_Threat")
EXISTING[SCION_11] = None      # removed a passive dnd55e no longer grants at 11 (our old Murderous Intent move)
EXISTING[SCION_13] = {"PassivesAdded": "DeadThree_13_AuraOfMalevolence"}
EXISTING[SCION_17] = {"PassivesAdded": "DeadThree_17_DreadIncarnate"}

# ---------------------------------------------------------------- Sorcerer Font of Magic cap (SRD 5.2.1, 2026-10-19)
# "You can't have more Sorcery Points than the number shown in the table for your level" (= Sorcerer level). dnd55e stops
# slot -> point conversion at a flat 14 points (`not HasActionResource('SorceryPoint', 15-n, ...)` for an n-level slot), which
# is above the table through 14 but below it from 15. We keep dnd55e's cap and raise it to the Sorcerer level from 15 on.
# The rule converts a slot of any level; dnd55e offers 1st-5th, so 6th-9th are added (new SORCERYPOINT_6-9 statuses).
SP_HAS = "HasActionResource('SorceryPoint',{},0,false,false,context.Source)"
caps = set()
for n in range(1, 6):
    req = dnd(f"Shout_CreateSorceryPoints_{n}", "RequirementConditions")
    m = re.fullmatch(r"\s*not HasActionResource\('SorceryPoint',\s*(\d+),\s*0,\s*false,\s*false,\s*context\.Source\)\s*;?\s*", req)
    if not m:
        raise SystemExit(f"Shout_CreateSorceryPoints_{n}.RequirementConditions changed in dnd55e ({req!r}) - update gen_rules_fixes.py")
    caps.add(int(m.group(1)) + n - 1)
if len(caps) != 1:
    raise SystemExit(f"dnd55e's Font of Magic ceilings differ by slot level ({caps}) - update gen_rules_fixes.py")
SP_CAP = caps.pop()                         # dnd55e's points ceiling (14)


def sp_req(n):
    """May convert an n-level slot: the points after it stay within dnd55e's ceiling, or within the Sorcerer level from 15."""
    raised = " or ".join(f"(ClassLevelHigherOrEqualThan({lvl},'Sorcerer',context.Source) and not {SP_HAS.format(lvl - n + 1)})"
                         for lvl in range(SP_CAP + 1, 21))
    return f"(not {SP_HAS.format(SP_CAP - n + 1)}) or {raised}"


for n in range(1, 6):
    entry = f"Shout_CreateSorceryPoints_{n}"
    G.SP.append(G.entry(entry, "SpellData", {"RequirementConditions": sp_req(n)},
                        using=entry, comment="Font of Magic cap = Sorcerer level from 15 (gen_rules_fixes.py)"))
ORD = {6: "6th", 7: "7th", 8: "8th", 9: "9th"}
for n in range(6, 10):
    G.S.append(G.entry(f"SORCERYPOINT_{n}", "StatusData", {"Boosts": f"ActionResource(SorceryPoint,{n},0)",
                                                           "DescriptionParams": str(n)}, using="SORCERYPOINT_1"))
    G.spell(f"Shout_CreateSorceryPoints_{n}", f"Create Sorcery Points: {n}",
            f"Expend {'an' if n == 8 else 'a'} {ORD[n]}-level spell slot to gain {n} Sorcery Points. (You can't have more Sorcery Points than your "
            "Sorcerer level.)",
            {"SpellProperties": f"ApplyStatus(SORCERYPOINT_{n},100,-1)", "UseCosts": f"SpellSlotsGroup:1:1:{n};",
             "PowerLevel": str(n), "DescriptionParams": None, "RequirementConditions": sp_req(n)},
            using="Shout_CreateSorceryPoints_5")
extend("Shout_CreateSorceryPoints", "ContainerSpells", "SpellData",
       ";".join(f"Shout_CreateSorceryPoints_{n}" for n in range(6, 10)))

# ================================================================ Player reports 2026-12 (#99-#104)
def dnd_override(entry, typ, fields, comment):
    {"SpellData": G.SP, "InterruptData": G.I, "StatusData": G.S, "PassiveData": G.P}[typ].append(
        G.entry(entry, typ, fields, using=entry, comment=comment))


# #100 Lifedrinker: the Honour ruleset blanks the passive's StatsFunctorContext, and dnd55e's version inherits it without
# setting it again, so in Honour the 1d6 never happened (reproduced in game 2026-12-28).
dnd_override("Lifedrinker", "PassiveData", {"StatsFunctorContext": "OnAttack"},
             "#100: blanked by the Honour ruleset, never set again by dnd55e")

# #103 Spirit Shroud: the upcast variants have no RootSpellID, so a character with only level 4+ slots (a Warlock) got the
# upcast container with the level 3 variants in it and none could be cast. 7-9 (gen_upcasts.py) inherit from these.
for dtype in ("Radiant", "Necrotic", "Cold"):
    for lvl in (4, 5, 6):
        dnd_override(f"Shout_SpiritShroud_{dtype}_{lvl}", "SpellData", {"SpellType": "Shout", "RootSpellID": f"Shout_SpiritShroud_{dtype}"},
                     "#103: dnd55e leaves the upcast variants without a root spell")


# #99 Restoration devices and the potion of Greater Rest: levels 7-9 slots and the resources this mod adds.
def own_rest_resources():
    s = open(glob.glob(os.path.join(PUB, "ActionResourceDefinitions", "*.lsx"))[0], encoding="utf-8").read()
    out = []
    for n in re.findall(r'<node id="ActionResourceDefinition">(.*?)</node>', s, re.S):
        name, rep = (re.search(rf'id="{k}"[^>]*value="([^"]*)"', n).group(1) for k in ("Name", "ReplenishType"))
        if name != "SpellSlot" and rep in ("Rest", "ShortRest"):
            out.append(name)
    return out


G.status("APO_GREATER_RESTORATION", "Restored", None, {
    "StatusPropertyFlags": "DisableOverhead;DisableCombatlog;DisablePortraitIndicator;ApplyToDead",
    "OnApplyFunctors": ";".join([f"RestoreResource(SpellSlot,100%,{n})" for n in (7, 8, 9)]
                                + [f"RestoreResource({r},100%,0)" for r in own_rest_resources()])})
extend("ALCH_POTION_REST_SLEEP_GREATER_RESTORATION", "OnApplyFunctors", "StatusData", "ApplyStatus(APO_GREATER_RESTORATION,100,0)")

# #104 Hurl Through Hell (SRD 5.2.1, Fiend Patron 14): offered on a hit; Charisma save or 8d10 Psychic (not a Fiend) and gone,
# Incapacitated, until the end of your next turn. Once per Long Rest, or again for a Pact Magic slot; once per turn.
HURL = ("Once per turn when you hit a creature with an attack roll, you can transport it through the Lower Planes. It makes a "
        "Charisma saving throw or disappears: it takes 8d10 Psychic damage if it isn't a Fiend and is Incapacitated until the end "
        "of your next turn, when it returns. Once per Long Rest, or again by expending a Pact Magic spell slot.")
HURL_ICON = "PassiveFeature_DarkOnesBlessing"
G.passive("Fiend_14_HurlThroughHell", "Hurl Through Hell", HURL,
          {"Boosts": "UnlockInterrupt(Interrupt_ApoHurlThroughHell);UnlockInterrupt(Interrupt_ApoHurlThroughHell_Slot)"}, icon=HURL_ICON)
G.status("APO_HURL_TURN", "Hurl Through Hell", None, {
    "TickType": "EndTurn", "StatusPropertyFlags": "DisableOverhead;DisableCombatlog;DisablePortraitIndicator"})
G.status("APO_HURL_SAVE", "Hurl Through Hell", None, {
    "OnApplyRoll": "not SavingThrow(Ability.Charisma, SourceSpellDC())",
    "OnApplySuccess": "IF(not Tagged('FIEND')):DealDamage(8d10,Psychic,Magical);IF(not Dead()):ApplyStatus(APO_HURLED_THROUGH_HELL,100,2)",
    "StatusPropertyFlags": "DisableOverhead;DisablePortraitIndicator"})
G.status("APO_HURLED_THROUGH_HELL", "Hurled Through Hell",
         "Hurtling through the Lower Planes: Incapacitated, and gone until the end of the Warlock's next turn.",
         {"StackId": "APO_HURLED_THROUGH_HELL", "TickType": "EndTurn", "StatusPropertyFlags": "OverheadOnTurn;DisableImmunityOverhead;TickingWithSource"},
         using="BANISHED", icon=HURL_ICON)
HURL_COND = ("not Self() and Self(context.Source,context.Observer) and HasDamageEffectFlag(DamageFlags.Hit) and IsAttack() and not AnyEntityIsItem() "
             "and not IsKillingBlow() and not HasStatus('APO_HURL_TURN',context.Observer)")
CHARGE = "HasActionResource('HurlThroughHellCharge',1,0,false,false,context.Observer)"
for suffix, cost, extra in (("", "HurlThroughHellCharge:1", CHARGE), ("_Slot", "WarlockSpellSlot:1:5", "not " + CHARGE)):
    G.interrupt("Interrupt_ApoHurlThroughHell" + suffix, "Hurl Through Hell" + (" (Pact Magic slot)" if suffix else ""),
                "Transport the creature you hit through the Lower Planes: Charisma saving throw or 8d10 Psychic damage and gone until the "
                "end of your next turn." + (" Expends a Pact Magic spell slot." if suffix else ""), {
                    "InterruptContext": "OnCastHit", "InterruptContextScope": "Self", "Container": "YesNoDecision",
                    "Conditions": f"{HURL_COND} and {extra}",
                    "Properties": "ApplyStatus(APO_HURL_SAVE,100,0);ApplyStatus(OBSERVER_OBSERVER,APO_HURL_TURN,100,1)",
                    "Cost": cost, "Stack": "ApoHurlThroughHell", "InterruptDefaultValue": "Ask;Enabled"}, icon=HURL_ICON)

# #101 Eldritch Knight 18 Improved War Magic (PHB 2024): in the Attack action, replace two of the attacks with a level 1 or 2
# spell that has a casting time of an action (its slot is still spent). It was the 2014-style bonus attack after a spell.
#   - with two or more attacks left (EXTRA_ATTACK_2 / _3) those spells cost no action; the cast uses up two attacks
#   - casting one with the action first counts as the Attack action: the attacks past the two replaced are left
#   - once per Attack action (APO_IWM_USED)
IWM = "EldritchKnight_ImprovedWarMagic"
IWM_SPELL = "IsSpell() and not ExtraAttackSpellCheck() and (SpellLevelEqualTo(1) or SpellLevelEqualTo(2)) and HasUseCosts('ActionPoint')"
IWM_VARIANT = IWM_SPELL.replace("SpellLevelEqualTo", "IsSpellLevel")   # UnlockSpellVariant has no hit to read SpellLevelEqualTo from: it never passed
IWM_BOOST = (f"IF(HasPassive('{IWM}',context.Source) and not HasStatus('APO_IWM_USED',context.Source)):UnlockSpellVariant({IWM_VARIANT},"
             "ModifyUseCosts(Replace,ActionPoint,0,0,ActionPoint),ModifyIconGlow(),ModifyTooltipDescription())")
EA2_BOOSTS = dnd("EXTRA_ATTACK_2", "Boosts").rstrip(";") + ";" + IWM_BOOST
for st in ("EXTRA_ATTACK_2", "EXTRA_ATTACK_3"):
    fields = {"Boosts": EA2_BOOSTS}
    if st == "EXTRA_ATTACK_3":       # #81's step-down, kept here because this file loads after Status_BOOST.txt
        fields["OnRemoveFunctors"] = ("IF(RemoveCause(StatusRemoveCause.Condition) and not Tagged('EXTRA_ATTACK_BLOCKED',context.Target)):"
                                      "ApplyStatus(EXTRA_ATTACK_2, 100, 1)")
    dnd_override(st, "StatusData", fields, "#101 Improved War Magic (re-read from dnd55e at each regen)")
G.status("APO_IWM_USED", "Improved War Magic", None, {
    "TickType": "StartTurn", "StatusPropertyFlags": "DisableOverhead;DisableCombatlog;DisablePortraitIndicator"})
ACT = "HasUseCosts('ActionPoint', true)"        # the action really spent, not only the spell's base cost
FTR20 = "HasPassive('ExtraAttack_3',context.Source)"
G.passive(IWM, "Improved War Magic",
          "When you take the Attack action on your turn, you can replace two of the attacks with a casting of one of your level 1 or "
          "level 2 Wizard spells that has a casting time of an action. (While you have two or more attacks left, those spells cost no "
          "action; if you cast one first, you keep the attacks past the two it replaces. The spell slot is spent as usual.)",
          {"StatsFunctorContext": "OnCast",
           "Conditions": f"TurnBased(context.Source) and not Tagged('EXTRA_ATTACK_BLOCKED',context.Source) and (({IWM_SPELL}) or (ExtraAttackSpellCheck() and {ACT}))",
           "StatsFunctors": ";".join([
               f"IF(ExtraAttackSpellCheck() and {ACT}):RemoveStatus(SELF,APO_IWM_USED)",
               f"IF(not ExtraAttackSpellCheck() and not {ACT} and HasStatus('EXTRA_ATTACK_2',context.Source)):RemoveStatus(SELF,EXTRA_ATTACK_2)",
               f"IF(not ExtraAttackSpellCheck() and not {ACT} and HasStatus('EXTRA_ATTACK_3',context.Source)):ApplyStatus(SELF,APO_IWM_STEP,100,1)",
               f"IF(not ExtraAttackSpellCheck() and {ACT} and not {FTR20}):ApplyStatus(SELF,EXTRA_ATTACK_Q,100,1)",
               f"IF(not ExtraAttackSpellCheck() and {ACT} and {FTR20}):ApplyStatus(SELF,EXTRA_ATTACK_2,100,1)",   # not the queue status: ExtraAttack_2, which turns it over, stands aside for ExtraAttack_3
               "IF(not ExtraAttackSpellCheck()):ApplyStatus(SELF,APO_IWM_USED,100,1)"])}, icon="Apo_Feat_ImprovedWarMagic")
# Three attacks left and two of them spent: the last one (EXTRA_ATTACK) can only be applied once EXTRA_ATTACK_3 is gone, and no functor
# runs late enough for that (tried in game 2026-12-28) - SubclassFeatures.lua does it.
G.status("APO_IWM_STEP", "Improved War Magic", None, {
    "OnApplyFunctors": "RemoveStatus(EXTRA_ATTACK_3)",
    "StatusPropertyFlags": "DisableOverhead;DisableCombatlog;DisablePortraitIndicator"})
# Eldritch Knight 20: dnd55e's War Magic version of Extra Attack (2) lacks #81's guard, so it ran beside Extra Attack (3).
dnd_override("ExtraAttack_Warmagic_2", "PassiveData", {
    "Conditions": f"not {FTR20} and ({dnd('ExtraAttack_Warmagic_2', 'Conditions').rstrip(';')})"},
    "stands aside for ExtraAttack_3, as ExtraAttack_2 does (#81)")

# ---------------------------------------------------------------- Nexus reports 2026-12 (v1.0.14.0)
# Aura Expansion (Paladin 18): Oath of Redemption's Aura of the Guardian is an interrupt with its 10 feet in the condition; the
# Watchers' aura is a toggle that has to take our 30-foot version away as well. The other oath auras: Passive.txt/Status_BOOST.txt.
NEAR = "not DistanceToEntityGreaterThan(3, context.ObserverPosition, context.Target)"
for lv in (5, 10, 15, 20, 25, 30):
    c = dnd(f"Interrupt_AuraOfTheGuardian_{lv}", "Conditions")
    assert c.count(NEAR) == 1, f"Interrupt_AuraOfTheGuardian_{lv}: dnd55e changed its range check"
    dnd_override(f"Interrupt_AuraOfTheGuardian_{lv}", "InterruptData", {"Conditions": c.replace(
        NEAR, f"({NEAR} or (HasPassive('Paladin_Aura30ft',context.Observer) and {NEAR.replace('(3,', '(9,')}))")},
        "30 feet with Aura Expansion (re-read from dnd55e at each regen)")
dnd_override("Watchers_7_AuraOfTheSentinel", "PassiveData", {
    "ToggleOffFunctors": dnd("Watchers_7_AuraOfTheSentinel", "ToggleOffFunctors").rstrip(";")
    + ";RemoveStatus(APOTHEOSIS_AURA_OF_THE_SENTINEL_30)"}, "the Aura Expansion version goes away with the toggle too")

# Spellcrux Amulet: its menu stopped at level 6 slots.
CRUX = "Shout_MAG_SpellSlotRestoration"
G.SP.append(G.entry(CRUX, "SpellData", {"ContainerSpells": ";".join(f"{CRUX}_{n}" for n in range(1, 10))}, using=CRUX,
                    comment="Spellcrux Amulet: level 7-9 slots"))
for n in (7, 8, 9):
    G.SP.append(G.entry(f"{CRUX}_{n}", "SpellData", {
        "SpellProperties": f"RestoreResource(SpellSlot,1,{n})", "DescriptionParams": str(n), "PowerLevel": str(n)}, using=f"{CRUX}_6"))

# Warrior of the Elements 17 Elemental Epitome (PHB 2024) replaces +3 Focus Points and +Wisdom spell damage, which are in no rules
# text. All of it needs Elemental Attunement. The resistance follows the element toggled on (it stays
# as it was while Empowered Strikes' Force is on instead). Destructive Stride is a 5-foot aura, so a creature already next to you is hit when you start, not when you next move.
# A level 17 Monk's Martial Arts die is always a d12.
EPI = "FourElements_17_ElementalEpitome"
ATT = "HasStatus('MONK_ELEMENTAL_ATTUNEMENT',context.Source)"
ELEMENTS = ("Acid", "Cold", "Fire", "Lightning", "Thunder")
hulk = dnd("HulkingFigure", "StatsFunctors")     # dnd55e's "the strike's own damage type" functor, there with a d4
assert hulk.count("DealDamage(1d4,") == 7, "HulkingFigure changed: check Empowered Strikes"
G.passive(EPI, "Elemental Epitome",
          "While your Elemental Attunement is active you gain these benefits. Damage Resistance: you have Resistance to the element "
          "(Acid, Cold, Fire, Lightning or Thunder) chosen for your Elemental Strikes; it follows that choice at the start of each of your turns. Destructive Stride: when you use Step of the Wind, "
          "your Speed increases by 20 feet until the end of the turn, and each enemy you come within 5 feet of takes 1d12 damage of that "
          "element, once per turn. Empowered Strikes: once per turn, when you hit with an Unarmed Strike, it deals an extra 1d12 damage of "
          "its type.",
          {"Properties": "Highlighted;OncePerTurn",
           "StatsFunctorContext": "OnAttack",
           "Conditions": f"{ATT} and IsMeleeUnarmedAttack() and HasDamageEffectFlag(DamageFlags.Hit)",
           "StatsFunctors": hulk.replace("DealDamage(1d4,", "DealDamage(1d12,")}, icon="Apo_Feat_17ElementalEpitome")
# The resistance is chosen when the attunement starts (Acid: dnd55e's default element) and again at the start of each turn, as the
# rule says: a status, because a Boost conditional on the toggle would follow every toggle at once, also mid-turn.
for e in ELEMENTS:
    G.status(f"APO_EPITOME_{e.upper()}", f"Elemental Epitome: {e}", f"Resistance to {e} damage. At the start of each of your turns it changes to the "
             "element chosen for your Elemental Strikes.", {"StackId": "APO_EPITOME_RESISTANCE", "StackType": "Overwrite",
                                                            "Boosts": f"Resistance({e},Resistant)", "StatusGroups": "SG_RemoveOnRespec"},
             icon=f"GenericIcon_DamageType_{e}")
dnd_override("MONK_ELEMENTAL_ATTUNEMENT", "StatusData", {
    "OnApplyFunctors": f"IF(HasPassive('{EPI}')):ApplyStatus(APO_EPITOME_ACID,100,-1)",
    "TickType": "StartTurn",
    "TickFunctors": ";".join(f"IF(HasPassive('{EPI}') and HasPassive('ElementalAttunement_{e}') and not HasStatus('APO_EPITOME_{e.upper()}')):"
                             f"ApplyStatus(APO_EPITOME_{e.upper()},100,-1)" for e in ELEMENTS),
    "OnRemoveFunctors": ";".join(f"RemoveStatus(APO_EPITOME_{e.upper()})" for e in ELEMENTS)}, "Elemental Epitome's resistance (Monk 17)")
HIDE = "DisableOverhead;DisableCombatlog;DisablePortraitIndicator"
G.status("APO_STRIDE_STRUCK", "Destructive Stride", None, {"StatusPropertyFlags": HIDE})
G.status("APO_STRIDE_NEAR", "Destructive Stride", None, {
    "StatusPropertyFlags": HIDE,
    "OnApplyFunctors": ";".join(
        [f"IF(not HasStatus('APO_STRIDE_STRUCK') and HasPassive('ElementalAttunement_{e}',context.Source)):DealDamage(1d12,{e})" for e in ELEMENTS]
        + ["ApplyStatus(APO_STRIDE_STRUCK,100,1)"])})
G.status("APO_DESTRUCTIVE_STRIDE", "Destructive Stride",
         "+20 feet Speed until the end of the turn. Each enemy you come within 5 feet of takes 1d12 damage of your chosen element, once per turn.", {
             "Boosts": "ActionResource(Movement,6,0)", "TickType": "EndTurn", "AuraRadius": "1.5",
             "AuraStatuses": "IF(Enemy() and not Dead()):ApplyStatus(APO_STRIDE_NEAR,100,0)"}, icon="Action_Monk_StepOfTheWind_Dash")
for sp in ("Shout_StepOfTheWind", "Shout_Dash_BonusAction_Monk"):   # with and without a Focus Point: both are Step of the Wind
    extend(sp, "SpellProperties", "SpellData",
           f"IF(HasPassive('{EPI}',context.Source) and {ATT}):ApplyStatus(SELF,APO_DESTRUCTIVE_STRIDE,100,1)")

RETIRED_PASSIVES = ["FourElements_17_ElementalEpitome", "Rogue_SubtleStrikes", "Paladin_CleansingTouch", "Assassin_InfiltrationExpertise", "Artificer_MagicItemSavant",
                    "Fiend_14_HurlThroughHell", "EldritchKnight_ImprovedWarMagic",
                    "Banneret_InspiringSurge_Improved", "DeadThree_UnholyInfiltration", "DeadThree_11_MurderousIntent"]
RETIRED_SPELLS = ["Shout_Apotheosis_CleansingTouch", "Shout_Apotheosis_InspiringSurge"]


# Monk 13 Deflect Energy (PHB 2024): Deflect Attacks works against attacks of any damage type. dnd55e's Deflect Attacks leaves
# out spell attacks; the passive (Passive.txt) is the marker that lets them in, for the reduction and for the redirection.
DEFLECT_ENERGY = "HasPassive('Monk_DeflectEnergy',context.Observer)"


def swap_condition(entry, old, new, comment):
    cond = dnd(entry, "Conditions")
    assert cond and cond.count(old) == 1, f"{entry}: dnd55e changed its Conditions, review: {cond}"
    dnd_override(entry, "InterruptData", {"Conditions": cond.replace(old, new)}, comment)


swap_condition("Interrupt_55_DeflectMissiles", "not IsSpellAttack()", f"(not IsSpellAttack() or {DEFLECT_ENERGY})", "Monk 13 Deflect Energy")
swap_condition("Interrupt_55_DeflectMissiles_Return", "IsAttackType(AttackType.RangedUnarmedAttack))",
               f"IsAttackType(AttackType.RangedUnarmedAttack) or (IsSpellAttack() and {DEFLECT_ENERGY}))", "Monk 13 Deflect Energy")

# Multiclass half casters round up (PHB 2024). dnd55e's MulticlassSpellSlotFix adds the slots the engine's rounding loses, up to
# caster level 12: continue it with the 13-20 table (Paladin 1 / Wizard 12 = caster level 13 had no level 7 slot, 2026-12-28).
from gen_multiclass_slots import SLOTS as MULTICLASS_SLOTS  # noqa: E402
dnd_override("MulticlassSpellSlotFix", "PassiveData", {
    "Boosts": dnd("MulticlassSpellSlotFix", "Boosts").rstrip(";") + ";"
              + ";".join(f"IF(HalfCasterSlotFix({n})):ActionResource(SpellSlot,1,{lv})" for n, lv in MULTICLASS_SLOTS.items())},
             "half-caster rounding for caster levels 13-20")


def write():
    drop_entries("Passive.txt", RETIRED_PASSIVES)
    drop_entries("Spell_Shout.txt", RETIRED_SPELLS)
    G.write_stats("RulesFixes", "gen_rules_fixes.py", "rules-check fixes 2026-10-05")
    G.patch_files()
    patch_progressions(EXISTING, [], G.marker)
    G.patch_loca()


if __name__ == "__main__":
    write()
    print(f"{len(G.P)} passives, {len(G.S)} statuses, {len(G.SP)} spells, {len(G.I)} interrupts; "
          f"{len(EXISTING)} nodes patched, {len(RETIRED_PASSIVES) + len(RETIRED_SPELLS)} retired entries")
