---
title: "CS2 Tick Rate Explained: Does 64 vs 128 Still Matter?"
h1: "CS2 Tick Rate: What Valve's Sub-Tick Update Actually Changed"
description: "CS2 tick rate no longer controls moving, shooting or throwing. Here is Valve's official sub-tick explanation, what it does not say, and what to check instead."
date: 2026-12-25
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["CS2", "Tick Rate", "Sub-Tick"]
author: "867J"
cover: /images/screenshots/cs-shot-01.webp
coverAlt: "CS2 tick rate guide: Counter-Strike 2 agents aiming rifles in a lined-up team pose, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2027-01-02
lastmod: 2027-01-02
platform: "PC (Windows, Linux)"
---

**CS2 tick rate** is one of the most persistent arguments in Counter-Strike, and Valve's official answer is more direct than most forum threads suggest: **"Tick rate no longer matters for moving, shooting, or throwing."** On Valve's official Counter-Strike 2 feature page, the reason given is the **sub-tick update architecture**. This guide quotes what Valve actually says, separates it from what the company has *not* published, and points you to the checks that matter before you blame a server number for a missed shot. It is a mechanism explainer, not a server-speed ranking.

{{< figure src="/images/screenshots/cs-shot-01.webp" alt="CS2 tick rate guide: Counter-Strike 2 agents aiming rifles in a lined-up team pose, official Steam screenshot" caption="Valve says sub-tick updates know the exact instant motion starts, a shot is fired, or a grenade is thrown." >}}

## The official sub-tick explanation

Valve's Counter-Strike 2 page introduces the feature under the heading *"What you see is what you get"*. Three sentences carry the whole argument:

> "Tick rate no longer matters for moving, shooting, or throwing."

> "Sub-tick updates are the heart of Counter-Strike 2. Previously, the server only evaluated the world in discrete time intervals (called ticks). Thanks to Counter-Strike 2's sub-tick update architecture, servers know the exact instant that motion starts, a shot is fired, or a 'nade is thrown."

> "As a result, regardless of tick rate, your moving and shooting will be equally responsive and your grenades will always land the same way."

Read that carefully: the claim is about **when an action is timestamped**, not about eliminating ticks from the server entirely. In CS:GO, the server knew only that an action happened during a discrete interval; in CS2, Valve says the server knows the exact instant. That is the entire official technical claim on this page.

## What CS2 tick rate still means — and what it does not

| Question | Official answer on Valve's CS2 page |
|---|---|
| Does a 64-tick server make my shots register later than a 128-tick server? | No. Valve states moving, shooting and throwing are equally responsive regardless of tick rate. |
| Do grenades land differently at different tick rates? | No. Valve states grenades "will always land the same way" under sub-tick. |
| Are servers still running on ticks at all? | Yes — the page describes sub-tick updates as an architecture layered on top of discrete ticks, but does not publish a server tick-rate number. |
| Does Valve publish a 64 vs 128 tick table for official matchmaking? | No. No such table appears on the CS2 feature page. |

Anything more specific than the rows above — a fixed matchmaking tick number, a claimed "64-tick input delay" in milliseconds, or a list of community servers by tick — is **not** stated in the official material we checked on 25 December 2026. We are not quoting those numbers as fact. If a guide gives you an exact tick figure, check whether it is citing Valve or estimating from a third-party tool.

{{< figure src="/images/screenshots/cs-shot-05.webp" alt="Counter-Strike 2 first-person rifle view in a courtyard with a painted wall advertisement" caption="First-person aiming and movement are precisely the actions Valve says sub-tick timestamps at the exact instant they occur." >}}

## Why the 64 vs 128 argument keeps coming back

There are three reasons the old vocabulary survives, none of which contradicts Valve's statement:

1. **Habit carried over from CS:GO.** In CS:GO, tick intervals were a real and visible limit on action timing, so players learned to check server tick before trusting a duel. That mental model is still the first thing people reach for when something feels off in CS2.
2. **"Tick" and "frame rate" get mixed up.** A higher monitor refresh rate can make motion look smoother and reduce perceived input latency, while a server tick number describes server evaluation. They are different measurements; Valve's sub-tick claim addresses the server-side timestamp of actions, not your monitor's refresh rate.
3. **Network conditions get mislabelled as tick rate.** Packet loss, jitter, high ping and a crowded Wi-Fi connection all produce delayed or inconsistent feedback. None of those is fixed by arguing about 64 vs 128, and none is ruled out by sub-tick.

For the wider list of Source 2 changes that arrived with CS2 — dynamic volumetric smoke, rebuilt maps and the inventory carry-over — see [What Changed From CS:GO to Counter-Strike 2](/guides/counter-strike-2/what-changed-from-csgo/).

## What to check before you change a setting

If a shot feels late, work through the variables Valve does document rather than chasing a tick number:

- **Confirm your hardware clears the published spec.** CS2's minimum on Steam is Windows 10, a 4-thread Intel Core i5 750 or higher, 8 GB RAM, a 1 GB DirectX 11 / Shader Model 5.0 GPU and 85 GB of storage. The full Windows and Linux breakdown is in [CS2 System Requirements](/guides/counter-strike-2/system-requirements/).
- **Check the connection first.** A wired connection and a stable frame rate remove the most common causes of inconsistent feel before you touch server selection or console variables.
- **Use the practice tools to separate aim from timing.** Our [CS2 for Beginners](/guides/counter-strike-2/first-steps/) guide covers where to practise, and [CS2 Console Commands](/guides/counter-strike-2/console-commands/) explains safe practice commands and the `sv_cheats` boundary — without recommending scripts or third-party cheating tools.
- **Know which mode you are queueing.** Premier's rating and map veto work differently from casual; see [CS2 Premier Mode Explained](/guides/counter-strike-2/premier-mode-explained/).

## FAQ

**What is CS2's tick rate?**
Valve's official CS2 feature page does not give a single 64 or 128 tick number for matchmaking. It states that tick rate "no longer matters for moving, shooting, or throwing" because of sub-tick updates.

**Does sub-tick mean there are no ticks in Counter-Strike 2?**
No. Valve describes the old model as evaluating the world in discrete intervals called ticks, and says sub-tick updates let servers know the exact instant an action occurs. Ticks still exist; action timing no longer waits for the next one.

**Is 128 tick better than 64 tick in CS2?**
Not for moving, shooting or throwing, according to Valve's published statement: "regardless of tick rate, your moving and shooting will be equally responsive and your grenades will always land the same way."

**Why does my game still feel inconsistent sometimes?**
Valve's sub-tick claim is about server-side action timestamps, not about frame rate, display latency, packet loss or jitter. Check your connection and hardware against the official specs first, and see [CS2 Server Browser: How to Find Community Servers](/guides/counter-strike-2/server-browser/) for the difference between matchmaking servers and community-hosted servers.

*Source: Valve's official Counter-Strike 2 feature page (`counter-strike.net/cs2`, "What you see is what you get" / sub-tick section) and the Steam storefront listing for app 730. Verified 25 December 2026; Valve has not published a matchmaking tick-rate table on those pages.*

**Related (2 January 2027):** [How to Set Counter-Strike 2 Launch Options Correctly](/guides/counter-strike-2/launch-options/)
