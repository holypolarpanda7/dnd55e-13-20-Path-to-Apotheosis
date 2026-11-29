-- Feature effects stats can't express (VISION principle 4: Script Extender when stats can't).
--   WildMagic_SurgeOfUndeath_Passive  when a creature with this passive dies, a zombie rises where it fell
--                                     (stats have no death context; the passive's old OnDeath never fired)
--   FEEBLEMIND (Befuddlement)          Greater Restoration / Heal end it
local Log = Apotheosis and Apotheosis.Log or { Info = print, Warn = print, Error = print }
local FR = {}

local ZOMBIE = "c2a2c269-ede8-4887-99f1-e0c044cc0c75"

function FR.OnDied(character)
    if Osi.HasPassive(character, "WildMagic_SurgeOfUndeath_Passive") ~= 1 then return end
    local x, y, z = Osi.GetPosition(character)
    local g = Osi.CreateAt(ZOMBIE, x, y, z, 0, 1, "")
    Log.Info("Surge of Undeath: a zombie rises from " .. tostring(character) .. " (" .. tostring(g) .. ")")
end

Ext.Osiris.RegisterListener("Died", 1, "after", function(character)
    local ok, err = pcall(FR.OnDied, character)
    if not ok then Log.Error("FeatureRiders Died: " .. tostring(err)) end
end)

-- Befuddlement (PHB 2024): "The effect can also be ended by the Greater Restoration, Heal, or Wish spell." Stats can't tie a status
-- to particular spells (a StatusGroup would let every SG_Cursed remover end it too), so any spell whose `using` chain reaches one
-- of these ends FEEBLEMIND on its target - upcasts, Spell Mastery copies and Wish's duplicates included (2026-11-29).
local CURES_BEFUDDLEMENT = { Target_GreaterRestoration = true, Target_Heal = true }

local function curesBefuddlement(spell)
    local name, n = spell, 0
    while name and name ~= "" and n < 10 do
        if CURES_BEFUDDLEMENT[name] then return true end
        local st = Ext.Stats.Get(name)
        name, n = st and st.Using, n + 1
    end
    return false
end

function FR.OnUsingSpellOnTarget(caster, target, spell)
    if Osi.HasActiveStatus(target, "FEEBLEMIND") ~= 1 or not curesBefuddlement(spell) then return end
    Osi.RemoveStatus(target, "FEEBLEMIND", caster)
    Log.Info("Befuddlement ended on " .. tostring(target) .. " by " .. tostring(spell))
end

Ext.Osiris.RegisterListener("UsingSpellOnTarget", 6, "after", function(caster, target, spell)
    local ok, err = pcall(FR.OnUsingSpellOnTarget, caster, target, spell)
    if not ok then Log.Error("FeatureRiders UsingSpellOnTarget: " .. tostring(err)) end
end)

Apotheosis = Apotheosis or {}
Apotheosis.FeatureRiders = FR
return FR
