================================================================================
                       ROVAN'S MARKET STALL (RMS)
          A Portable, Persistent Merchant Business Simulation
                      For Skyrim Special Edition / AE
================================================================================
Version: 1.4.0
Author: Rovan
Target: Skyrim SE / AE (v1.6.x+)
================================================================================

--------------------------------------------------------------------------------
1. OVERVIEW
--------------------------------------------------------------------------------
Rovan's Market Stall gives the player a fully functional, portable, and 
persistent market stall system. Pitch your stall in any outdoor town plaza, 
roadside clearing, or wilderness crossroads, stock your merchandise chest, 
and watch local Skyrim citizens naturally approach your counter, browse your 
wares, and purchase items at fair retail profit.

--------------------------------------------------------------------------------
2. SYSTEM REQUIREMENTS
--------------------------------------------------------------------------------
- Skyrim Special Edition or Skyrim Anniversary Edition
- Skyrim Script Extender (SKSE64)
- powerofthree's Papyrus Extender (po3_PapyrusExtender)

--------------------------------------------------------------------------------
3. INSTALLATION & UNINSTALLATION
--------------------------------------------------------------------------------
INSTALLATION:
Install using Mod Organizer 2, Vortex, or extract the contents of this archive 
directly into your Skyrim "Data/" directory.

UNINSTALLATION:
1. In-game, pack up your stall via the ledger menu.
2. Collect any remaining merchandise and gold from your inventory.
3. Save your game.
4. Disable and remove the mod in your mod manager.

--------------------------------------------------------------------------------
4. HOW TO PLAY (GAMEPLAY GUIDE)
--------------------------------------------------------------------------------
1. DEPLOYING YOUR STALL:
   - Go to any forge with 4 firewood, 2 iron ingots, 2 leather strips
   - After crafting it, go to an empty space and drop the item from your inventory and press e to confirm placement

2. STOCKING MERCHANDISE:
   - Open the Merchandise Chest located directly behind the stall.
   - Deposit weapons, armor, potions, or clutter you wish to sell.
   - Quest items and raw gold coins are safely protected from being sold.

3. CUSTOMER SALES:
   - Nearby citizens will naturally walk up to your counter slots, pause to 
     browse, and purchase items.
   - Sales automatically deduct items from the chest, calculate retail value 
     scaled by your Speechcraft skill, and deposit real gold coins directly 
     into the Strongbox.

4. MANAGING THE LEDGER:
   - Activate the Business Ledger on the left counter to view:
     * Sales: Lifetime items sold and total revenue.
     * Statistics: Transaction history and customer visits.
     * Inventory: Live count of unique items and total stock units.
     * Cash: Current uncollected gold inside the strongbox.
     * Pack Up Stall: Disassembles the stall when you are ready to move.

5. COLLECTING PROFITS:
   - Open the Strongbox directly or collect cash via the ledger.

6. PACKING UP & MOVING:
   - Empty the chest and cash box, then choose "Pack Up Stall" in the ledger.
   - You can immediately redeploy in a new town, hold, or roadside.

Changelog v1.4.0:
- Replaced legacy deployment powers with a craftable misc item deployment kit.
- Added support for deploying up to 5 simultaneous market stalls across Skyrim.
- Added Master Enterprise Vault for centralized revenue collection across all stalls.
- Overhauled pricing engine to calculate true value for player-crafted enchantments and tempered items.
- Added 2-tier inspection menu for remote emergency stall recall.
- Added automated legacy power cleanup routine for existing saves.
- Fixed customer dialogue leak in conversation menus.
- Hardened customer visit routines against Papyrus thread race conditions.
--------------------------------------------------------------------------------
5. COMPATIBILITY
--------------------------------------------------------------------------------
Rovan's Market Stall does not edit any vanilla world cells, NPC records, 
perk trees, or barter factions. It is 100% compatible with:
- City and town overhauls (JK's Skyrim, Dawn of Skyrim, Cities of the North)
- Economy and barter overhauls (Trade & Barter, Scarcity, Economy Overhaul)
- Perk overhauls (Ordinator, Vokrii, Adamant)
- Survival and needs mods (SunHelm, Frostfall, iNeed, Last Seed)

--------------------------------------------------------------------------------
6. PERMISSIONS & COPYRIGHT (ALL RIGHTS RESERVED)
--------------------------------------------------------------------------------
Copyright (c) 2026 Rovan. All rights reserved.

- REDISTRIBUTION: You may NOT re-upload, mirror, or redistribute this mod or 
  any of its files on any website, platform, or service without explicit, 
  written permission from the author.
- ASSET REUSE: You may NOT unpack, decompile, reverse-engineer, modify, or 
  use any scripts, meshes, or assets from this mod in other projects without 
  prior written consent.
- TRANSLATIONS: Language translations of the plugin (.esp) text strings are 
  permitted, provided the translation upload contains ONLY the translated 
  .esp and requires this original mod for all scripts and assets.
- COMPATIBILITY PATCHES: Third-party compatibility patches that require 
  RovanMarketStall.esp as a master are permitted.
- COMMERCIAL USE: Commercial use, monetization, paywalling, or selling this 
  mod or any derived content is strictly prohibited under Bethesda Softworks' 
  EULA and modding guidelines.

--------------------------------------------------------------------------------
7. CREDITS & THANKS
--------------------------------------------------------------------------------
- Bethesda Game Studios for Skyrim and the Creation Kit.
- The SKSE Team for the Skyrim Script Extender.
- powerofthree for po3_PapyrusExtender.
================================================================================