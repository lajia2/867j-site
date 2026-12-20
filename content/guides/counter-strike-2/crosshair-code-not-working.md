---
title: "CS2 Crosshair Code Not Working? Fix Invalid Codes"
description: "CS2 crosshair code not working? Work through the likely causes in order: old format, stray spaces, cfg overrides and resolution differences."
date: 2026-12-20
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["CS2", "Crosshair", "Troubleshooting"]
author: "867J"
cover: /images/screenshots/cs-shot-05.webp
coverAlt: "Counter-Strike 2 in-game scene with a rifle raised near a wall, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2026-12-18
platform: "PC (Windows, Linux)"
---

CS2 crosshair code not working? Since the September 2026 crosshair rebuild, the most common cause is simply that the code is from the old format. This guide gives a fix order that starts with the most likely problem. If you have not imported a code before, read the [crosshair import guide](/guides/counter-strike-2/crosshair-codes/) first for the exact steps.

{{< figure src="/images/screenshots/cs-shot-05.webp" alt="Counter-Strike 2 gameplay view with a rifle aimed near a wall" caption="Work through these checks in order — format first, then the small copy-and-paste mistakes." >}}

## Check 1: is it an old CSGO- code?

A current CS2 crosshair code starts with **CS** and has **no dashes**. A code that starts with `CSGO-` and contains dashes is from before the 30 September 2026 update and the client will not import it. Community documentation reports the client rejecting these as an invalid or old code. Valve shipped no official converter, so there is no one-click migration.

What to do: ask the source for a new-format code, or rebuild the crosshair using the in-game sliders and copy the fresh code from Share or Import. Do not trust a site that claims to convert it perfectly — the old code had less information, so any conversion is an approximation.

## Check 2: hidden spaces at the ends

Copying a code from chat, a forum or a document often picks up a leading or trailing space, or a line break. The import box will treat that as part of the code. Paste into a plain text editor first, trim the ends, then copy again. Make sure it is one continuous string beginning with `CS`.

## Check 3: an old config is overwriting it

If you use an `autoexec.cfg` or other config file with legacy `cl_crosshair*` commands, those commands can run when you load in and **overwrite** what you just imported in the menu. The September 2026 update also renamed several crosshair parameters (for example length, gap and thickness are now pixel-based). Old cvars in a config are a common reason a code "works in the menu but not in game".

The fix: find and remove or update the old crosshair lines in your config, then re-import the code. This is a config-behaviour issue; we do not publish an unofficial command list, so check the official update notes for current parameter names.

## Check 4: resolution is not the same failure

Since 22 September, crosshairs are resolution-independent and store the screen height they were created on. The same code can therefore look a little different on a different monitor without any import error. If the code imported and the crosshair simply looks a different size or thickness, this is rescaling, not a failed code. Compare at the same resolution before concluding something is broken.

## Check 5: are you pasting into the console?

Share codes are read by the **Share or Import** box in Settings → Game → Crosshair/Scopes. Community documentation says pasting a code into the console does nothing in the current client. If you are trying the console route, switch to the settings tab instead. We do not claim the console command works after the 2026 rebuild because the official notes do not confirm it.

## Before you try again

Importing overwrites your current crosshair. Copy your existing code from the same Share or Import box and save it before each attempt, so a failed experiment never costs you your old setup.

Once it works, you can save and share your own setup — see [Create a CS2 Crosshair Code](/guides/counter-strike-2/create-crosshair-code/). For the full list of steps, see the [crosshair codes guide](/guides/counter-strike-2/crosshair-codes/), and for the rest of the game the [Counter-Strike 2 hub](/games/counter-strike-2/).

## FAQ

**Why is my CS2 code rejected as invalid?**
Most often it is an old `CSGO-` format code from before 30 September 2026. Current codes start with `CS` and have no dashes.

**Does Valve offer a code converter?**
No official converter was shipped with the update. Rebuilding in-game is the reliable route.

**My code imported but looks different on my other PC — is that a failure?**
No. Crosshairs now store the screen height they were made on and rescale to your display.

**Can I paste the code in the console?**
Use the Share or Import box in Settings → Crosshair/Scopes; that is the route confirmed in the client.

*Sources: Valve CS2 release notes for September 2026, the in-game crosshair menu, and community documentation of client error behaviour. Verified 18 December 2026.*
