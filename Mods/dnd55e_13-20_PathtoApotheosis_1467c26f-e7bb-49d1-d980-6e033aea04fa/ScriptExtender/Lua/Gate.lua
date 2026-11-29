-- Gate (PHB 2024), with Stats/Generated/Data/Spell_HighLevel.txt (Target_Gate_Celestial / _Fiend) and APO_GATE_OPEN. 2026-11-29.
-- The portal opens at the cast point and a deva or a cambion (the base game's Planar Ally creatures) steps through. "You gain no
-- special power over the creature": it joins as a party follower (same faction, its own AI - not a summon you control) while
-- APO_GATE_OPEN lasts on the caster (Concentration, 10 turns); when that ends the portal takes it back.
-- Before 2026-11-29 Gate had no effect field at all (bg3_lint_spell_rules NOEFFECT).
local Log = Apotheosis and Apotheosis.Log or { Info = print, Warn = print, Error = print }
local GT = {}

local GUEST = {
    Target_Gate_Celestial = "2337e270-3c93-4088-8439-7c7450b99179",  -- Deva_Male_PlanarAlly
    Target_Gate_Fiend = "6708ae4b-8dcf-4812-bdba-fd5fe1c343f6",      -- Cambion_Male_PlanarAlly
}
local OPEN = "APO_GATE_OPEN"

Ext.Vars.RegisterUserVariable("ApoGateGuest", { Server = true, Persistent = true })  -- on the caster: guest guid

local function short(g) return g and string.sub(g, -36) or nil end
local pending = {}  -- caster -> {template, x, y, z}

local function root(spell)  -- Spell Mastery / Signature copies use the variant as their parent
    local name, n = spell, 0
    while name and name ~= "" and n < 8 do
        if GUEST[name] then return name end
        local st = Ext.Stats.Get(name)
        name, n = st and st.Using, n + 1
    end
end

function GT.OnUsingSpellAtPosition(caster, x, y, z, spell)
    local r = root(spell)
    if r then pending[short(caster)] = { template = GUEST[r], x = x, y = y, z = z } end
end

-- Off stage = gone (invisible, inert). Done from a timer and retried: called straight from the StatusRemoved event the guest
-- stayed on stage (in game 2026-11-29); Osi.Die would leave a corpse, RequestDelete alone did nothing to a CreateAt creature.
local function sendBack(guest, caster, tries)
    pcall(Osi.RemovePartyFollower, guest, caster)
    pcall(Osi.SetOnStage, guest, 0)
    if Osi.IsOnStage(guest) == 1 and tries < 20 then
        Ext.Timer.WaitFor(500, function() sendBack(guest, caster, tries + 1) end)
        return
    end
    pcall(Osi.RequestDeleteTemporary, guest)
    Log.Info("Gate: the portal takes " .. guest .. " back" .. (Osi.IsOnStage(guest) == 1 and " (still on stage!)" or ""))
end

function GT.Dismiss(caster)
    local e = Ext.Entity.Get(caster)
    local guest = e and e.Vars.ApoGateGuest
    if not guest then return end
    e.Vars.ApoGateGuest = nil
    Ext.Timer.WaitFor(200, function() sendBack(guest, caster, 0) end)
end

function GT.OnOpened(caster)
    caster = short(caster)
    local p = pending[caster]
    pending[caster] = nil
    if not p then return end
    GT.Dismiss(caster)  -- one guest per caster
    local guest = Osi.CreateAt(p.template, p.x, p.y, p.z, 0, 1, "")
    if not guest then Log.Warn("Gate: CreateAt failed for " .. p.template) return end
    guest = short(guest)
    pcall(Osi.SetFaction, guest, Osi.GetFaction(caster))
    pcall(Osi.AddPartyFollower, guest, caster)
    Ext.Entity.Get(caster).Vars.ApoGateGuest = guest
    Log.Info("Gate: " .. guest .. " steps through the portal for " .. caster)
end

local function guard(name, fn)
    return function(...)
        local ok, err = pcall(fn, ...)
        if not ok then Log.Error("Gate " .. name .. ": " .. tostring(err)) end
    end
end

Ext.Osiris.RegisterListener("UsingSpellAtPosition", 8, "after", guard("UsingSpellAtPosition", function(caster, x, y, z, spell)
    GT.OnUsingSpellAtPosition(caster, x, y, z, spell)
end))
Ext.Osiris.RegisterListener("StatusApplied", 4, "after", guard("StatusApplied", function(target, status)
    if status == OPEN then GT.OnOpened(target) end
end))
Ext.Osiris.RegisterListener("StatusRemoved", 4, "after", guard("StatusRemoved", function(target, status)
    if status == OPEN then GT.Dismiss(short(target)) end
end))
Ext.Osiris.RegisterListener("Died", 1, "after", guard("Died", function(character)
    local e = Ext.Entity.Get(character)
    if e and e.Vars.ApoGateGuest then Osi.RemoveStatus(character, OPEN) end
end))

Apotheosis = Apotheosis or {}
Apotheosis.Gate = GT
return GT
