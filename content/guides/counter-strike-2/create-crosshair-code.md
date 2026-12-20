---
title: "Create a CS2 Crosshair Code: Pixels, Format and Sharing"
description: "Create a CS2 crosshair code by tuning your crosshair in game and copying it from Share or Import. Learn the new CS format, pixel values and Dot Only."
date: 2026-12-20
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["CS2", "Crosshair", "Settings"]
author: "867J"
cover: /images/screenshots/cs-shot-09.webp
coverAlt: "Counter-Strike 2 graffiti-covered tunnel in a match, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2026-12-18
platform: "PC (Windows, Linux)"
---

To create a CS2 crosshair code you do not need a third-party generator. The game itself writes a share code from whatever crosshair you have configured. This guide explains how to build one in-game, what the new format stores, how to make a single-dot crosshair, and when a share code is better than console commands.

{{< figure src="/images/screenshots/cs-shot-09.webp" alt="Counter-Strike 2 map tunnel with graffiti seen in first person" caption="Tune the crosshair in the settings tab, then copy the code it generates — no external tool required." >}}

## Export your code from the game

1. Open **Settings → Game → Crosshair/Scopes**.
2. Adjust every value you want: style, length, thickness, gap, colour and outline.
3. Click **Share or Import** in that tab and **copy** the code shown.

That string is your crosshair code. It reflects the settings exactly as the client stores them, which is why it is more reliable than a code from a site that guesses at values.

## What the new format stores

Since the September 2026 updates, a code:

- starts with **CS** and contains **no dashes**,
- uses **pixels** for length, thickness and gap (not the old abstract units),
- can include an **outline colour** and a half-outline,
- records the **screen height** it was made on so the game can rescale it,
- and, from 30 September, stores the **scope dot size and colour**.

Parameter names also changed in the rebuild — for example the length, gap and thickness settings are pixel values now. If you are coming from an old config, do not assume the old numbers carry over; a classic crosshair that used to be described as 1 / 1 / -4 maps to a different pixel setup now. Use the in-game sliders and read the values the client shows.

## Making a single-dot crosshair

The "one dot" look is a built-in style after the 2026 update, not a hack. In the Crosshair/Scopes tab, choose the **Dot Only** style (part of the new set of shapes that includes circle, square and quad options), then set the centre dot's size and colour with the sliders. Copy the resulting code from Share or Import and you have a portable single-dot crosshair you can paste on any PC.

Because the code also stores scope dot settings, the dot behaviour when you aim down sights travels with it.

## Share code vs console commands

These are two different tools for two jobs:

- **A share code** is one line that sets everything at once. Use it to back up your setup, move to another computer, or send a crosshair to a friend. It is read by the Share or Import box.
- **Console commands / a config** set individual values and are useful if you maintain an `autoexec.cfg`. Note that old `cl_crosshair*` lines can overwrite an imported code — see the [troubleshooting guide](/guides/counter-strike-2/crosshair-code-not-working/) if that happens.

You do not need a share code to change your crosshair; the sliders work on their own. The code is simply a way to save and move the whole setup.

## Back it up

Save your code somewhere you can reach from another device — a notes app on your phone works well. If you reinstall the game or play at a friend's house, pasting that one line restores your crosshair in seconds. Importing a new code **overwrites** the current one, so keep your backup before experimenting.

## Where to go next

If you have a code but do not know how to use it, start with [How to Import a Crosshair Code in CS2](/guides/counter-strike-2/crosshair-codes/). For the wider game, see [CS2 for Beginners](/guides/counter-strike-2/first-steps/) and the [Counter-Strike 2 hub](/games/counter-strike-2/).

## FAQ

**Do I need a crosshair generator website?**
No. The in-game Share or Import box writes a code from your current settings.

**Can I make a crosshair that is just one dot?**
Yes. Select the Dot Only style in Crosshair/Scopes and set the centre dot size and colour.

**Will my old CSGO- code still work?**
No. Current codes start with `CS` and have no dashes; rebuild the crosshair in-game to get a new-format code.

**Does the code include my scope settings?**
Yes. Since 30 September 2026 it also stores the scope dot size and colour.

*Sources: Valve CS2 release notes for 22, 23 and 30 September 2026 and the in-game Crosshair/Scopes screen. Verified 18 December 2026; recheck style names and slider labels after future updates.*
