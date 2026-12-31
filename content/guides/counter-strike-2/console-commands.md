---
title: "CS2 Console Commands: How to Enable & Use Them Safely"
h1: "CS2 Console Commands: Enabling the Console and Safe Practice Commands"
description: "CS2 console commands: how to enable the developer console and use safe practice commands, plus which ones need sv_cheats and why competitive servers block them."
date: 2026-12-22
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["CS2", "Console Commands", "Practice"]
author: "867J"
cover: /images/screenshots/cs-shot-04.webp
coverAlt: "CS2 console commands guide: first-person view firing an AK down a wooden-barrel alley, official screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2027-01-02
lastmod: 2027-01-02
platform: "PC (Windows, Linux)"
---

CS2 console commands are typed into Valve's built-in developer console, and they are useful for private practice and server setup — not for gaining an edge in matchmaking. This guide shows how to enable the console in three steps, separates the commands that are safe to use on community servers from the ones that require cheats to be switched on, and gives the offline workflow for practising grenades. It lists only commands documented on the Valve Developer Community wiki or clearly labelled community-tool conventions. We do not cover any third-party software; using outside programs to see through walls or alter the game is a route to a VAC ban.

{{< figure src="/images/screenshots/cs-shot-04.webp" alt="CS2 console commands guide: first-person view firing an AK down a wooden-barrel alley, official screenshot" caption="Console commands are for practice and private servers. Screenshot via Steam." >}}

## How to enable the developer console

1. In CS2, open **Settings → Game**.
2. Set **Enable Developer Console (~)** to **Yes**.
3. Return to the game and press the **~** key (the tilde/backtick key, usually under Esc) to open the console.

Type a command and press Enter to run it. Press ~ again to close the console. If the key does not open it, check your keyboard layout — on some layouts the tilde key needs a different physical button.

## Commands safe on community and private servers

These affect server match settings and are generally usable without cheats on a server you control. The Valve Developer Community wiki documents them with default values, shown here for reference:

| Command | What it changes | Wiki default |
|---|---|---|
| `mp_buytime` | Buy time in seconds at round start | 20 |
| `mp_startmoney` | Starting money | 800 |
| `mp_freezetime` | Freeze time at round start (seconds) | 6 |
| `mp_roundtime` | Round length in minutes | 1.92 |
| `mp_buy_anywhere` | Allow buying away from the buy zone | 0 |

Because these change standard match rules, they belong on private or community servers — not on competitive matchmaking, where the server controls them.

## Commands that require sv_cheats 1

The following need `sv_cheats 1` set first, and only work on a local or private server with cheats enabled. They are disabled in official matchmaking by design:

- `noclip` — fly through the map.
- `god` — invulnerability.
- `sv_infinite_ammo` — unlimited ammunition.
- `sv_showimpacts` — show bullet impact points.

To use them, load an offline map, open the console, type `sv_cheats 1`, then enter the command. Do not expect these to function in a Premier or competitive match.

## Offline grenade practice workflow

A typical private-practice setup looks like this:

1. Start a map on a local server with `sv_cheats 1`.
2. Use `mp_warmup_end` to skip the warmup.
3. Use `mp_restartgame 1` to restart the round cleanly.
4. Add `sv_infinite_ammo 1` and `sv_showimpacts 1` if you want to study trajectories and impacts.

For a visual aid, some players use grenade trajectory preview commands. Note that the old CS:GO command `sv_grenade_trajectory` was removed in CS2; the current variants are `sv_grenade_trajectory_prac_pipreview` and `sv_grenade_trajectory_prac_trailtime` (**community tool-site convention** — verify against the current Valve wiki before relying on exact names). This is a common reason a remembered CS:GO command "stops working" in CS2.

## Making commands persistent with autoexec.cfg

Commands reset when the game closes unless you save them. The standard method is an `autoexec.cfg` file in your CS2 configuration folder:

- Place the file alongside your other config files (in the `csgo/cfg` folder of the game's user data directory).
- Add the commands you want to run on launch, one per line.
- Type `host_writeconfig` in the console to save the current configuration to disk.

Keep `sv_cheats`-dependent lines out of autoexec if you also play matchmaking — leave cheat commands for a dedicated practice config you load only offline.

## The VAC red line — what not to do

Everything above is a built-in console command. **Do not use third-party cheat software** — wallhacks, aimbots or any program that reads or alters game memory. Valve's VAC anti-cheat bans accounts for this, and no console command or config file can make it safe. This guide deliberately lists only commands you can find in Valve's own documentation.

If your interest is visual setup rather than console commands, our [CS2 Crosshair Codes](/guides/counter-strike-2/crosshair-codes/) page covers crosshair imports. For general setup, start with [CS2 for Beginners](/guides/counter-strike-2/first-steps/) and the [Counter-Strike 2 hub](/games/counter-strike-2/).

## FAQ

**How do I open the console in CS2?**
Settings → Game → Enable Developer Console (~) → Yes, then press the ~ key in game.

**Can I use these commands in competitive matchmaking?**
Server-control commands like `mp_buytime` and cheat commands like `god` do not apply in official matchmaking. Use them on private or community servers.

**Why did my old CS:GO grenade command stop working?**
Some commands changed between CS:GO and CS2. For example, `sv_grenade_trajectory` was replaced; check the current Valve wiki for the exact names.

**Will a console command get me banned?**
Built-in commands will not. Third-party cheat software can trigger a VAC ban — avoid it entirely. For reaching community servers where practice commands work, see [CS2 Server Browser: How to Find Community Servers](/guides/counter-strike-2/server-browser/).

*Sources: Valve Developer Community wiki, "Counter-Strike 2 / Console commands" (command list and defaults); community tool-site conventions are labelled as such in the text. Verified 22 December 2026; command names and defaults may change with updates — check the wiki if a command fails.*

**Related:** [Counter-Strike 2 Steam Deck Controls Not Working? Fix](/guides/counter-strike-2/cs2-steam-deck-controls-fix/)

**Related (1 January 2027):** [Counter-Strike 2: How to Watch a Demo With Voice Chat](/guides/counter-strike-2/watch-demo-voice/)

**Related (2 January 2027):** [How to Set Counter-Strike 2 Launch Options Correctly](/guides/counter-strike-2/launch-options/)
