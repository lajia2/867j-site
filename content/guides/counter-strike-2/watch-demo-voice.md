---
title: "Counter-Strike 2: How to Watch a Demo With Voice Chat"
h1: "Counter-Strike 2: How to Watch a Demo With Voice Chat and Demo UI"
description: "Play a Counter-Strike 2 .dem file with playdemo, open the demo UI with demoui, tune playback speed and troubleshoot missing demo voice audio."
date: 2027-01-01
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["Counter-Strike 2", "Demos", "Voice Chat", "Console Commands"]
author: "867J"
cover: /images/screenshots/cs-shot-08.webp
coverAlt: "Counter-Strike 2 first-person view facing a sunlit alley wall covered in angular graffiti, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2027-01-01
lastmod: 2027-01-01
platform: "PC (Windows, Linux, Steam Deck)"
queryEvidence: "'cs2 watch demo with voice', 'cs2 watch demo controls', 'cs2 watch demo console command', 'cs2 cant watch demo' — Google Web Suggest (suggestqueries.google.com, hl=en), verified 2027-01-01"
uniqueInfo: "Separates CS2 built-in demo commands (playdemo, demoui, demo_timescale) from CS Demo Manager-only voice aliases, and lists documented playback-start failures (admin Steam, non-Latin demo paths, third-party anti-cheat) with community source attribution."
---

**How to watch CS2 demos with voice chat:** load the downloaded `.dem` file with `playdemo "path/to/match.dem"`, open the playback panel with `demoui` (or **Shift+F2** on default bindings), then check whether the demo actually contains recorded voice audio. Voice comms in a replay are only audible if the demo recorded them — no console command can restore audio that was never captured. Command names and failure fixes below come from community tool documentation and replay guides (CS Demo Manager, CSTV, Dignitas, Swap.gg), all checked **1 January 2027**; Valve does not publish a dedicated CS2 demo-playback manual.

{{< figure src="/images/screenshots/cs-shot-08.webp" alt="Counter-Strike 2 first-person view facing a sunlit alley wall covered in angular graffiti, official Steam screenshot" caption="Demo playback replays the match from the server recording; first-person POV and free camera are separate views. Screenshot via Steam." >}}

## Step 1: Start the demo with playdemo

1. Download the complete `.dem` file from your match provider. If it arrives archived, extract it — do not simply rename an archive to `.dem`.
2. Enable the **developer console** in CS2's game settings and open it.
3. Run the built-in command with a quoted path, using forward slashes where convenient: `playdemo "C:/Demos/match.dem"`. Quotes matter if the path contains spaces.
4. Wait for playback to start before jumping between rounds or switching POVs. Number keys **1–0** select players in spectator-style viewing; **Space** toggles perspective between first-person and free camera, per Dignitas's CS2 demo guide.

## Step 2: Controls with the demo UI

The replay panel is separate from the crosshair, radar and kill feed HUD:

| Command / binding | What it does (community-documented) |
|---|---|
| `demoui` or **Shift+F2** | Toggle the demo playback panel (pause, round skip, playback speed) |
| `demo_togglepause` | Pause or resume the replay; commonly bound to **Space** via `bind` |
| `demo_timescale 0.5` / `1` / `2` | Half, normal or double playback speed |
| `demo_gototick <tick>` | Jump to a specific tick |
| `tv_listen_voice -1` | Voice-listening mask command cited by community replay guides for hearing available voice slots |

Example binding from Dignitas: `bind "key" "demo_togglepause"` and `bind "key" "demo_timescale 0.5"`. CS Demo Manager's command list also shows `bind Space demo_togglepause` and `bind F2 demoui`. Avoid binding **F12** for replay controls because Steam captures a screenshot on F12 regardless of the game binding.

## Step 3: Hearing voice chat in a demo

CSTV's replay guide gives the key diagnostic: listen for **gunshots and footsteps** first. If game effects play but voices are silent, the problem is the **voice track**, not your whole audio system. A demo contains voice only when the match recorded it; unavailable source audio cannot be restored by any playback tool or paid plan.

Be careful with aliases from third-party tools. CS Demo Manager documents `voice_all`, `voice_ct`, `voice_t` and `voice_STEAMID64` as **aliases added by CS:DM when it starts CS2** — they are **not** built into vanilla CS2. CS Demo Manager also warns that its team aliases (`voice_ct`, `voice_t`) follow each player's **starting side**, not their current side in the demo. Similarly, `csdm_*` commands in its sample CFG only exist in a game launched from CS:DM. If you launched CS2 directly from Steam, stick to built-in commands such as `playdemo`, `demoui`, `demo_timescale` and `tv_listen_voice -1`.

{{< figure src="/images/screenshots/cs-shot-06.webp" alt="Counter-Strike 2 orange fireball explosion in a sunlit courtyard with a storefront sign, official Steam screenshot" caption="Effects and voice audio travel on separate tracks in a demo; audible explosions do not prove voice data was recorded. Screenshot via Steam." >}}

## When a demo will not start or crashes

CS Demo Manager's playback documentation lists concrete checks that match the `cs2 cant watch demo` query:

- **Steam must not be running with administrator rights.** Running Steam elevated can break demo launches.
- **Demo paths must contain only Basic Latin characters.** CS2 cannot play demos whose path includes non-Basic Latin characters; move the file to a simple ASCII path.
- **Close third-party anti-cheat clients** such as FACEIT or ESEA before launching a demo.
- **If official CS2 servers are down**, the first playback attempt may fail; click **Play** again.
- **Version mismatch:** older demos and old CS2 builds can be incompatible. CS:DM lets you pick a compatible plugin version, and the Steam `csgo_legacy` beta is the documented route for **CS:GO** demos — not for current CS2 match demos.

These are tool/community troubleshooting notes, not Valve bug bulletins. If playback fails in a clean Steam launch with an ASCII path, the demo file itself may be truncated or from an incompatible game build.

## FAQ

**How do I open CS2 demo controls?**
Type `demoui` in the console or press **Shift+F2** on default bindings. Use `demo_timescale 0.5` for slow motion and `demo_togglepause` to pause.

**Why can't I hear voice chat in my CS2 demo?**
Gunshots and footsteps are separate from voice data. If effects play but voices do not, the demo did not record voice audio (or you are using the wrong listening mask); missing source audio cannot be recreated during playback.

**Are `voice_all` and `voice_ct` built into CS2?**
No. CS Demo Manager documents them as aliases added when it launches CS2, so they only work in a CS:DM-started game.

*Sources: CS Demo Manager documentation (Console commands; Demo playback), CSTV "How to watch CS2 demos, hide the timeline, and check voice audio", Dignitas "How to Watch Demos in CS2", Swap.gg FACEIT demo guide — all community/tool references verified 1 January 2027. For enabling the in-game console and safe command use, see [CS2 Console Commands](/guides/counter-strike-2/console-commands/); more CS2 guides are on the [Counter-Strike 2 guides page](/games/counter-strike-2/).*
