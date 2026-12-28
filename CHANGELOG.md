# Changelog

## v1.0.14.0 - 2026-12-28

- Spellcrux 7-9 and Aura of the Guardian cases (pass in game 2026-12-28); mod pages: DnD 5.5e 4.16.0.0 (2026-12-28)
- College of Fools 14 Last Laugh; Deflect Energy per PHB 2024 (2026-12-28)
- Multiclass half casters: continue dnd55e's slot rounding fix for caster levels 13-20 (2026-12-28)
- Fix the Nexus reports of December 2026 (2026-12-28)
- Spell Mastery: keep the stats' block instead of reapplying it (for #95) (2026-12-28)
- Spell Mastery's selection closes from the stats, without Script Extender (for #95) (2026-12-28)
- Build on dnd55e 4.16.0.0; fix the reports #96 and #98-#104; Redemption, Arcana and Oathbreaker 13-20 (2026-12-28)
- nexus/page.toml: version 1.0.13.0 (#93) (2026-11-29)

## v1.0.14.0 - unreleased

- Needs DnD 5.5e All-in-One BEYOND 4.16.0.0 or later (was 4.14.10.1). PTA's 7th- to 9th-level upcasts are regenerated on the new version.
- Added: Oath of Redemption Paladin levels 13 to 20: oath spells at 13 and 17, Protective Spirit (15) and Emissary of Redemption (20).
- Added: Arcana Domain Cleric level 17, Magical Mastery: choose one Wizard spell each of levels 6, 7, 8 and 9. They are always prepared.
- Added: College of Fools Bard level 14, Last Laugh.
- Added: a Paladin who chooses Oathbreaker on the level-up screen now gets its features and spells of levels 13 to 20.
- Fixed: Meteor Swarm hit the same creature once for every meteor. A creature in more than one area is now hit once: 20d6 Fire and 20d6 Bludgeoning damage, half on a success (#98). Thanks to the players who reported it.
- Fixed: Greater Restoration potions and the restoration shrines didn't bring back spell slots of levels 7 to 9 or PTA's own resources (#99). Thanks to the player who reported it.
- Fixed: Lifedrinker (Warlock) dealt no extra damage (#100). Thanks to the player who reported it.
- Fixed: Eldritch Knight Improved War Magic (18) now follows the PHB 2024. In the Attack action you can replace two attacks with a level 1 or 2 spell that takes an action. After an attack, that spell costs no action; if you cast it first, you keep your other attacks (#101). Thanks to the player who reported it.
- Fixed: Way of Mercy Hand of Ultimate Mercy (17), Resurrection, True Resurrection and Wish's revive couldn't bring back a dead companion (#102). They now work like Revivify: choose the companion, then the place where they rise. Thanks to the player who reported it.
- Fixed: Spirit Shroud couldn't be cast with a higher-level slot (#103). Thanks to the player who reported it.
- Fixed: Fiend Warlock Hurl Through Hell (14) now follows the PHB 2024. When you hit a creature with an attack roll, you are asked whether to use it. On a failed Charisma save the target takes 8d10 Psychic damage (unless it is a Fiend) and is gone until the end of your next turn. Once per Long Rest, or again for a Pact Magic slot (#104). Thanks to the player who reported it.
- Changed: the Spell Mastery (Wizard 18) selection now closes by itself after one level 1 and one level 2 pick, even if Script Extender isn't running (#95). Thanks to the player who reported it.
- Fixed: a companion who left the party and came back could gain Experience again when the XP multiplier was above 1 (#96). Thanks to the player who reported it.
- Changed: Deflect Energy (Monk 13) now follows the PHB 2024: Deflect Attacks also works against spell attacks of any damage type. It no longer gives Resistance to five damage types.
- Fixed: a multiclass character with Paladin or Ranger levels could miss spell slots at caster levels 13 to 20, because half-caster levels were rounded down instead of up.
- Fixed: Raise Dead and Resurrection never gave the -4 penalty to D20 Tests that drops by 1 after each Long Rest.
- Fixed: characters made on an older DnD 5.5e could crash the game when they leveled up or respecced, because DnD 5.5e 4.15 removed some choice lists (Human Skillful, Elf Keen Senses, Barbarian Primal Knowledge and others). PTA now supplies those lists. Thanks to the player who reported it.
- Fixed: Aura Expansion (Paladin 18) only widened Aura of Protection and Aura of Courage. It now also covers Aura of the Guardian and the auras of Devotion, Warding, Conquest and the Sentinel. Thanks to the player who reported it.
- Fixed: Elemental Epitome (Way of the Four Elements 17) now follows the PHB 2024: resistance to the element of your Elemental Strikes, Destructive Stride and Empowered Strikes. It replaces the earlier homebrew version. Thanks to the player who reported it.
- Fixed: spells chosen with the Magic School Mastery boon couldn't be cast with a higher-level slot. Thanks to the player who reported it.
- Fixed: the Spellcrux Amulet couldn't restore spell slots of levels 7 to 9. Thanks to the player who reported it.
- Fixed: Boon of Truesight added another copy of its status every time it was refreshed. Extra copies on existing characters are removed. Thanks to the player who reported it.
- Fixed: the Epic Boon choice could stay locked at level 19 when the game's level-up screen didn't tell PTA which character was leveling. Thanks to the player who reported it.

## v1.0.13.0 - 2026-11-29

- Built against DnD 5.5e All-in-One BEYOND 4.14.10.1 (was 4.14.4.4). PTA's 7th- to 9th-level upcasts are regenerated, including the new Serpent Sting.
- Added: Samurai Fighter levels 15 and 18, for the Samurai subclass that DnD 5.5e added (it runs to level 10).
  - Rapid Strike (15): once per turn, when you make a weapon attack with Advantage, you can give up the Advantage to make an additional weapon attack against the same target.
  - Strength Before Death (18): when you drop to 0 Hit Points and aren't killed outright, you can use your Reaction to stay up until the end of your next turn. You then fall if you still have 1 Hit Point or fewer. Once per Long Rest.
- Fixed: Boon of Irresistible Offense's Overwhelming Strike always dealt Bludgeoning damage. It now deals the damage type of the hit that scored the critical (#90). Thanks to the player who reported it.
- Fixed: Befuddlement (the 2024 Feeblemind) used a spell attack for 4d6 Psychic damage and gave the target +1 Intelligence and Charisma. It now follows the PHB 2024: the target makes an Intelligence save and takes 10d12 Psychic damage on a failure (half on a success). On a failure it also can't cast spells until Greater Restoration or Heal ends the effect. Thanks to the player who reported it on Nexus.
- Fixed: Gate did nothing when cast. It now opens a portal at a point you can see, and a deva or a cambion (your choice) steps through. It fights on your side by its own judgement (you don't control it) while you keep Concentration.
- Fixed: Prismatic Wall did nothing when cast. It is now a globe of seven-coloured light around you for 10 minutes. You and your allies are unharmed. Any other creature that enters it or starts its turn in it makes a Dexterity save against each of the seven layers (Prismatic Spray's effects). Creatures within 6 m of the globe make a Constitution save or are Blinded.
- Fixed: Storm of Vengeance, Control Weather and Conjure Celestial changed after the first turn. They made the target roll a Wisdom save against 3d8 Radiant damage and halved its movement, both carried over from Spirit Guardians. Every turn now uses the spell's own save and damage.
- Changed to the PHB 2024 rules:
  - Symbol: choose the glyph (Death, Discord, Fear, Pain, Sleep or Stunning), each with its own save and effect. Before, it was only a Stunning burst with an Intelligence save and extra damage.
  - Tsunami: Strength save (was Constitution).
  - Conjure Celestial: Searing Light makes enemies roll a Dexterity save against 6d12 Radiant damage. Healing Light heals allies 4d12 + your spellcasting modifier (they were Blessed before).
  - Weird: 10d10 Psychic damage, and the target stays Frightened. At the end of each of its turns it repeats the Wisdom save: on a failure it takes 5d10 Psychic damage, on a success the effect ends.
  - Holy Aura: allies have Advantage on saving throws, and attack rolls against them have Disadvantage (they were Blessed before). It lasts 10 turns.
  - Earthquake: failing the Dexterity save knocks the creature Prone and breaks its Concentration. The collapse damage is 12d6 Bludgeoning (half on a success).

## v1.0.12.0 - 2026-11-19

- Fixed: a Fighter 20 could get an extra free attack. After an opportunity attack, your next turn started with Extra Attack (2) already up, and Extra Attack (2) also ran its own chain beside Extra Attack (3). One Attack action now gives exactly four attacks, and an opportunity attack leaves nothing behind for your turn (#81). Thanks to the player who reported it.
- Fixed: Boon of Magic School Mastery's Rote Casting and Signature Arcanum copies of Searing, Thunderous, Blinding and Wrathful Smite still spent a spell slot when they hit (#82).
- Added: Boon of Magic School Mastery now offers spells that open a menu of options, such as Chromatic Orb, Glyph of Warding, Daylight, Spirit Guardians, Bestow Curse and Dragon's Breath. The free copy opens a menu of free options. Enlarge/Reduce is still left out, because each of its options is a menu of its own (#82). Thanks to the player who reported it.
- Fixed: the Psychic Missiles amulet's extra dart didn't apply to Magic Missile cast through Spell Mastery, Magic School Mastery or Boon of Siberys (#83). Thanks to the player who reported it.
- Fixed: the Boon of Bountiful Health watcher (Augmented Health) did slow work several times a second for every party member, which filled the Script Extender console with "Dispatching event Tick ... took" warnings on some PCs. It now does a fraction of that work (#84). Thanks to the player who reported it.
- Added: translation support. Every GitHub release now has PTA's English text file and a list of the strings added or changed since the previous version; docs/TRANSLATING.md explains how to make a translation mod, or how to send a translation to include in PTA (#85). Thanks to the player who asked.

## v1.0.11.0 - 2026-11-11

- Fixed: Conjure Minor Elementals cast with a 7th- to 9th-level slot added no elemental damage to your hits. It now adds 5d8, 6d8 or 7d8 (one more d8 per slot level, as in the rules). Thanks to the player who reported it.
- Fixed: Sanguine Poppet's Detonate did nothing for a poppet made with a 7th- to 9th-level slot. It now explodes with the damage of that level.
- Fixed: Moonbeam cast with a 7th- to 9th-level slot could be cast again while the first was still up.
- Changed: PTA's 7th- to 9th-level upcasts now also update DnD 5.5e effects that check a spell's 6th-level version by name, so the same gap can't come back for other spells.

## v1.0.10.0 - 2026-11-11

- Built against DnD 5.5e All-in-One BEYOND 4.14.4.4 (was 4.14.3.5). DnD 5.5e rebuilt Magic Weapon (one effect scaled by the spell slot) and lets a College of Spirits Bard hold several channeled spirits at once; PTA's 7th- to 9th-level upcasts are regenerated on the new versions.
- Fixed: the game could crash during a fight when a party member had a level-up waiting (the Epic Boon level check searched the whole interface several times a second). It now looks only at the open screens, only when it matters, and never in combat (#76). Thanks to the players who reported it.
- Fixed: College of Spirits Mystical Connection (14): taking the second spirit removed every spirit you had channeled. It now replaces only the spirit you just rolled (#77).
- Added: College of Spirits rows 11 and 12 of the Spirits from Beyond table, now that the Bardic Inspiration die is a d12 at Bard 15: the Brute (each creature of your choice within 9 m of the target makes a Strength save or takes Thunder damage equal to three Bardic Inspiration dice and falls Prone; half damage and no Prone on a success) and the Priest (the target regains Hit Points equal to two Bardic Inspiration dice, and one of Blinded, Charmed, Paralyzed, Poisoned or Stunned on it ends, picked at random). Both can be chosen with Controlled Channeling, and Mystical Connection can offer them. They have their own icons (#77). Thanks to the player who reported it.
- Fixed: choosing a spirit with Controlled Channeling no longer offers a Mystical Connection switch.
- Fixed: Conquest Paladin Scornful Rebuke (15) hurt allies who healed the Paladin and the Paladin's own auras. It now only answers a creature that hits you with an attack roll.
- Fixed: White Hat Gunslinger Stunned Surrender (14) kept a creature Stunned for 10 turns whatever its saves. It now repeats the Wisdom save at the end of each of its turns and ends when it takes damage.
- Fixed: Boon of Exquisite Radiance and Boon of the Bright Sun stacked their effects (Powerful Radiance after loads and rests, Fortifying Light's Temporary Hit Points every turn), and Daylight Presence stayed on after a respec. Epic Boon effects no longer stack and end when a respec removes the boon.
- Fixed: Prismatic Spray's violet ray left a banished creature in the fight forever, so combat could never end. An enemy sent to another plane is now defeated; a party member is back when the fight ends or after a Long Rest.
- Fixed: Magic Weapon cast with a 7th- to 9th-level slot gave +4 to +6. The bonus stops at +3 (6th-level slot or higher), as in the rules.
- Changed: Epic Boon ability increases state their maximum of 30 explicitly.

## v1.0.9.0 - 2026-11-04

- Built against DnD 5.5e All-in-One BEYOND 4.14.3.5 (was 4.14.0.2). DnD 5.5e reworked Sneak Attack (thrown weapons now qualify and use their own damage type, and Cunning Strike effects are applied through the save itself); PTA's Sneak Attack overrides, including Devious Strikes (Rogue 14), are rebuilt on the new version.
- Added: Path of the Muscle Wizard now has its level 14 feature, "I Cast Fist" (Valda's Spire of Secrets: Player Pack, the book DnD 5.5e's Muscle Wizard comes from). While you Rage, replace one of your attacks with an Unarmed Strike made with Advantage: on a hit it deals 6d6 plus your Strength modifier Bludgeoning damage and knocks a Huge or smaller target Prone. Once per Rage. It has its own icon (#63).
- Fixed: creatures summoned with a 7th-level or higher spell slot (Summon Dragon, Conjure Elemental, Summon Fey and the other Summon spells) had lost their abilities: a dragon had no breath weapon or Slam, only a bare unarmed attack. They now have the same abilities as the lower-level version (#66). Thanks to the player who reported it.
- Fixed: the White Hat Gunslinger's Gold Star Hero aura (14) applied a new Steely-Eyed buff to allies on every aura tick, piling up dozens of them and slowing the game down. It now applies once (#69). Thanks to the player who reported it.
- Fixed: with the optional XP multiplier (Mod Configuration Menu) set above or below 1, a companion who joined the party was given the multiplied catch-up XP, so the party ended up at different levels. Catch-up XP is no longer scaled (#70). Thanks to the player who reported it.
- Fixed: a Slowed level 20 Fighter could still get its fourth attack back from Extra Attack (3). Slow now removes it (#72).

## v1.0.8.0 - 2026-10-31

- Fixed: Wizards levelling 13-20 were never offered the Arcana Unleashed 7th- to 9th-level spells (Detonate, Invulnerability, Vision of Elapsing Eons, Wail of the Banshee, Aura of Evasion, Fractured Awareness, Power Word Pain, Reweave Fate, Transfix, Entrancing Mirrors, Iron Body, Lightning Ring, Moment of Prescience), nor Project Image, Power Word Stun or the Wizard spells DnD 5.5e added after September (Mental Prison, Viscous Sheath, Alter Self, the Sangromancy spells and others). The Wizard's two free spellbook spells per level now come from the full Wizard spell list, up to the highest spell level you can cast. Sorcerers, Warlocks and Bards already had them. Thanks to the player who reported it.
- Changed: the 13 Arcana Unleashed 7th- to 9th-level spells have their own icons. They used to borrow base-game icons (Detonate looked like Fireball, Wail of the Banshee like Power Word Kill), so they were easy to miss on the level-up screen.

## v1.0.7.0 - 2026-10-29

- Fixed: hotbar toggles that a mod update adds to a level your character already has never got a button, so you couldn't switch them. Barbarians who reached level 13 or 17 before 1.0.5.0 had no Improved Brutal Strike toggles (Staggering, Sundering and the two-effect blows), so Brutal Strike had no effect to choose. The same happened to DnD 5.5e's own Forceful Blow, Hamstring Blow and Improved Cunning Strike toggles after DnD 5.5e updates. When you load a save, any toggle your party has without a button is now put on the Passives tab of the hotbar (keyboard and controller), once. If you remove one on purpose, it stays removed.

## v1.0.6.0 - 2026-10-29

- Changed: Evoker Overchannel (14) now asks you each time you cast a damaging spell of levels 1-5: choose Overchannel in the reaction prompt to deal maximum damage, or Do Not React to cast normally. It doesn't use your reaction. You can set it to always or never in the Reactions panel, like other reactions. This replaces the 1.0.5.0 hotbar toggle, which characters who already had Overchannel before updating never got on their hotbar, so it stayed on and they took the Necrotic damage on every spell. Reported after #59.

## v1.0.5.0 - 2026-10-28

- Built against DnD 5.5e All-in-One BEYOND 4.14.0.2 (was 4.13.10.5). DnD 5.5e reworked Reckless Attack, Brutal Strike, Frenzy and the Rune Knight's runes to follow the rules more closely; PTA's 13-20 features for them are rebuilt on the new versions:
  - Barbarian: Reckless Attack is now the reaction on your first attack, and Brutal Strike effects are hotbar toggles. Improved Brutal Strike (13) adds Staggering Blow and Sundering Blow toggles; at 17 Brutal Strike deals 2d10 and adds a toggle for each pair of two effects. The old Reckless Attack spells are gone (DnD 5.5e removed them).
  - Berserker Frenzy now uses your Rage Damage in d6s, so it reaches 4d6 at Barbarian 16 (#57).
  - Rune Knight: your fifth rune is a rune pick at 15 (runes have their own uses now). Master of Runes (15) now does what the rules say (each rune you know can be invoked twice per rest) instead of a +2 AC / saving throw bonus. Runic Juggernaut (18) makes Giant's Might's extra damage 1d10 instead of adding another 1d10. Giant's Might uses keep growing with your Proficiency Bonus (5 at 13, 6 at 17); Runic Shield now uses your Constitution modifier (DnD 5.5e), so PTA no longer adds uses to it.
- Fixed: Monk Body and Mind (20) raised Dexterity and Wisdom by 6 instead of 4 (a leftover +2 on the level 20 node), and its maximum is 25 as in the rules. Barbarian Primal Champion's maximum is 25 too (was 24). Reported as #58.
- Fixed: Spell Mastery's free spells (Wizard 18) lost their spell properties: Hold Person, Web, Invisibility and others didn't need Concentration, harmful spells weren't marked as attacks, and Magic Missile, Burning Hands and Blindness were wrongly set up as spell menus. They now keep the real spell's properties. Reported as #60.
- Changed: Evoker Overchannel (14) is a hotbar toggle (on by default). Toggle it off to cast normally and avoid the Necrotic damage. Requested in #59.
- Removed eight unused feature entries that had no effect and were never granted (#57).
- Fixed: Epic Boons at level 19 could stay locked ("Strength needs to be higher than 99") when the character being levelled wasn't the one the game treats as controlled. The level gate now checks the character shown on the open level-up screen or character sheet, and writes a line to the Script Extender log whenever it locks or unlocks (#54).
- Fixed: Overchannel's Necrotic damage is now charged per level of the spell slot you cast with (it used the spell's base level), and it can't be reduced by Necrotic resistance, as the rules say (#57).
- Fixed: Holy Aura, Divine Word, Storm of Vengeance, Control Weather, Antimagic Field and Conjure Celestial (and the Boon of Siberys copy of Control Weather) showed as an empty spell menu on the hotbar and couldn't be cast. Same cause as the Spell Mastery bug in #60.

## v1.0.4.0 - 2026-10-23

- Fixed: Evoker Overchannel (level 14) added your Intelligence modifier to damage instead of what the rules say. It now maximizes the damage dice of your 1st- to 5th-level damaging spells. The first use after a Long Rest is free; each further use deals 2d12 Necrotic damage per spell level to you, +1d12 per level for every earlier use since that rest. Reported as #48.
- Fixed: Barbarian Reckless Attack (the normal melee one and its Brutal Strike blows) lost Frenzy's extra damage and its own advantage on the attack after DnD 5.5e started recognising Reckless Attack by spell name; our Brutal Strike versions are now recognised too. The thrown and unarmed versions were not affected. Reported as #55.
- Built against DnD 5.5e All-in-One BEYOND 4.13.10.5 (was 4.13.9.0). Theft of Vitae and Moonlight Step were restructured upstream; their 7th- to 9th-level versions are rebuilt on the new layout, and the Sneak Attack rules fixes and upcast copies follow the other 4.13.10 changes (#50, #51).

## v1.0.3.0 - 2026-10-20

- Fixed: multiclassed spellcasters never got 7th-, 8th- or 9th-level spell slots (e.g. Bard 16 / Fighter 1 stopped at 6th-level slots). The game's multiclass spell slot table stopped at caster level 12; it now continues to 20 like the full casters' (7th at 13, 8th at 15, 9th at 17, then a 5th, 6th and 7th at 18-20). Reported on Nexus, #37.
- Fixed: at Bard 13-16 the Replace Spell screen listed Magical Secrets spells above your highest spell slot (8th and 9th level at 13), and picking one silently did nothing. Bard 13-14 now learns and replaces from Magical Secrets up to 7th level, 15-16 up to 8th, 17-20 the full list. (Spells another mod adds to Magical Secrets show from 17.) #37.
- Fixed: Font of Magic stopped turning spell slots into Sorcery Points at 14 points, so from Sorcerer level 15 you could never convert back up to your maximum. The ceiling is now your Sorcerer level from 15 on (20 at level 20), as the rules say ("You can't have more Sorcery Points than the number shown in the table for your level"). Font of Magic can now also convert 6th- to 9th-level slots (6 to 9 points), which the rules allow. Reported on Nexus.

## v1.0.2.0 - 2026-10-17

- Built against DnD 5.5e All-in-One BEYOND 4.13.9.0 (tested through the Bard 1-20 build; the Bard level 7-12 spell picks that DnD 5.5e moved to the class progression sit under the 13-20 picks as before).
- Sanguine Thief (Grim Hollow rogue, new in DnD 5.5e 4.13.9.0): levels 13-20. Third-caster slots as the Arcane Trickster (3rd-level at 13 and 16, 4th-level at 19) with picks from new Sanguine Thief 3rd and 4th level spell lists (Wizard lists plus Sangromancy), Sangromancy Dice grow with the Sneak Attack dice (7 / 8 / 9 / 10), Bloodstitch at 13 (Magic action, 3 dice, 30 ft emanation, Dexterity save, 3d8 Necrotic; a creature it drops gives a die back) and Bloody Exit at 17 (Reaction, 5 dice: the attack misses, you strike back for +5d8 Necrotic if the attacker is within 3 m, and may teleport 30 ft without an action on your next turn).
- Dark Sacrament and Viscous Sheath (new Sangromancy spells in DnD 5.5e 4.13.8.0) upcast to 7th-9th level with their Hit Point Dice costs, and work with Sanguine Vigor.

## v1.0.1.0 - 2026-10-13

- New spell effects for 7th- to 9th-level spells, built from the base game's own effects (layered, recoloured, enlarged; no other mod's assets). 9th- and 8th-level spells get the largest: e.g. Meteor Swarm's meteors are the Netherbrain's Orb of Obliteration, Wail of the Banshee layers a necrotic destructive wave with a 52 m soul burst, Wish uses Divine Intervention in arcane colours, Gate opens two planar portals.
- Spells that had no effects now have them (Meteor Swarm, Time Stop, Gate, Mass Heal, Foresight, Prismatic Wall, Wish, True Resurrection, Resurrection, Project Image, Feeblemind, Glibness, Power Word Stun) and spells that borrowed a mismatched look get a fitting one (Fire Storm and Earthquake no longer look radiant; the Illusory Dragon's necrotic breath no longer looks like fire).
- Fixed: Meteor Swarm did no damage. It now drops four meteors, each a 12 m (40 ft) blast: Dexterity save, 20d6 Fire + 20d6 Bludgeoning, half on a success.
- Fixed: the Wild Magic Darkness Shroud and Frozen Vortex statuses showed no visual (their effects didn't exist).
- Sangromancer (Grim Hollow wizard, new in DnD 5.5e 4.13.7): levels 13-20 - Red Renewal at 14 (your first Short Rest after a Long Rest restores Hit Point Dice and Full-Blooded dice equal to half your Wizard level), the Full-Blooded pool keeps growing to 1 + Wizard level, and Sangromancy Savant picks at 13, 15 and 17.
- Grim Hollow Sangromancy spells, 7th-9th level: Burst Forth, Sanguine Fusillade, Creeping Death, Red Rain, Steal Immortality - Hit Point Dice cost (a d6/d8/d10/d12 variant each, the d12 spends Full-Blooded) like DnD 5.5e's 1st-4th level ones, on the class lists their book tags give them, and offered by the Sangromancer's Savant picks at 13, 15 and 17. Sanguine Vigor works with them.
- Fixed: Hit Point Dice stopped at 12 for every base class; you now gain one per level through 20 (PHB 2024), which also gives short rests and Hit Point Dice costs their full range.
- Fixed: Barbarians and Clerics reaching level 12 got no Hit Point Die for that level.
- Fixed: Ranger Favored Enemy uses stopped at 4 (now 5 at level 13 and 6 at 17) and Wizard Arcane Recovery stopped at 6 (now 7, 8, 9, 10 at levels 13, 15, 17, 19), as in the PHB 2024.
- Fixed (found by a sweep of class resources against the PHB 2024): pools and uses that dnd55e stops growing at level 12 now keep growing - Celestial Healing Light (1 + level d6s), Circle of Dreams Balm (Druid level, with 7-10 dice spend options), Abjuration Arcane Ward (2 x level), Circle of the Land Natural Recovery (half the level), Zealot Warrior of the Gods (7 dice at 17), Alchemist elixirs (5 at 15), Artificer Magic Items (5 at 14, 6 at 18), Rune Knight runes and Runic Shield, Psi Warrior and Soulknife Psionic Energy Dice (10 at 13, 12 at 17), Swarmkeeper Writhing Tide, and the Proficiency Bonus uses of Dragonborn, Eladrin, Goliath, Shadar-kai and 13 feats (Lucky, Healer, Poisoner, the Giant feats ...).
- Fixed: Monk Unarmored Movement now reaches +25 ft at 14 and +30 ft at 18; Fighters get their sixth Weapon Mastery at 16.
- Fixed: Cleric Divine Spark now follows the PHB 2024 dice (1d8, 2d8 at 7, 3d8 at 13, 4d8 at 18; dnd55e used the cantrip steps); Life-Giving Force rolls 4d6 at 16; Venomous Strike keeps up with Sneak Attack's dice.
- Fixed: Beast Master companions and the Steel Defender grow after level 11 (+10 hit points at 13, 15, 17 and 19, and your Proficiency Bonus) instead of staying at their level 11 strength.
- New: the level 14 Artificer Replicate Magic Item plans - Armor +2 (the +1 armor becomes +2), Flame Tongue (+2d6 Fire), Arrow-Catching Shield and Ring of the Ram (three charges, 2d10 Force and a push each). Sun Soul Monks' Searing Arc Strike reaches spell levels 6-9 at Monk 14-20.
- New: Experimental Elixir at Artificer 15 offers five more in-game potions: Elixir of Cloud Giant Strength, Battlemage's Power, Viciousness, Guileful Movement and Barkskin.
- New: Circle of the Moon Wild Shape forms at the rules' Challenge Rating tiers (Druid level / 3): Elephant at 12 (CR 4), Triceratops at 15 (CR 5), Mammoth at 18 (CR 6), with Gore and Stomp attacks (re-skinned models).
- Fixed: Illusionist Phantasmal Creatures keeps pace with your spell slots - the Illusion Summon Beast and Summon Fey summon level 7, 8 and 9 creatures at Wizard 13, 15 and 17 (dnd55e stopped at level 6).
- Fixed: the Way of the Four Elements disciplines (Burning Hands, Fist of Unbroken Air, Shatter, Thunderwave, Water Whip, Ray of Frost, Shocking Grasp, Scorching Ray, Hold Person) get their ki steps at Monk 13 and 17.
- Requires DnD 5.5e All-in-One BEYOND 4.13.7.2 (was 4.13.7.1). Our upcast copies of smites, Armor of Agathys and Hail of Thorns and the Sneak Attack rules fixes carry its Hex fix: damage riders such as Hex no longer repeat on extra damage.

## v1.0.0 - 2026-10-11

First public release.

- Levels 13-20 for every class and subclass DnD 5.5e All-in-One BEYOND ships (including Artificer, Gunslinger, Illrigger and Monster Hunter), with each feature at its PHB 2024 level.
- 7th- to 9th-level spells and spell slots on each class's rules spell list, and upcasts of existing spells to 9th level.
- Epic Boons at level 19: the 12 PHB 2024 boons plus boons from Heroes of Faerun and Arcana Unleashed.
- Features that DnD 5.5e compresses below level 13 are moved back to their 2024 levels; levels 1-12 otherwise play as DnD 5.5e alone.
- Experience curve to level 20, with an optional multiplier (Mod Configuration Menu).
- Portal Jumper (Arcana Unleashed origin feat) in the Human origin feat pick; can be switched off in Mod Configuration Menu.
- Optional Mod Configuration Menu settings: XP gain multiplier and scope, Epic Boon level gate, Portal Jumper, debug logging.
- Built against DnD 5.5e All-in-One BEYOND 4.13.1.0.
