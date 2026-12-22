---
title: "How to Import a Crosshair Code in CS2 After the 2026 Update"
description: "Learn how to import a CS2 crosshair code after the September 2026 update: the new CS format, the Share or Import path and how to back up your current crosshair."
date: 2026-12-20
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["CS2", "Crosshair", "Settings"]
author: "867J"
cover: /images/screenshots/cs-shot-03.webp
coverAlt: "Counter-Strike 2 first-person view with rifle and ADS sight, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2026-12-18
platform: "PC (Windows, Linux)"
---

If you are looking for how to import a CS2 crosshair code in 2026, the first thing to know is that the system changed in September 2026. Crosshair settings moved to their own tab, sizes are now in pixels, and the share code format changed. Most older guides still describe the previous method. This page covers the current route, backed up by Valve's September 2026 update notes.

{{< figure src="/images/screenshots/cs-shot-03.webp" alt="First-person Counter-Strike 2 view showing a weapon sights in game" caption="A crosshair code stores your whole crosshair setup in one line — useful for backups and moving between PCs." >}}

## What changed in the 2026 crosshair update

Valve rebuilt the crosshair system across three September 2026 updates:

- **22 September** — a dedicated **Crosshair/Scopes** tab was added, crosshairs no longer scale with resolution, and Dynamic Quad became the new default style.
- **23 September** — length and thickness switched to **pixels**, with a new Static Square style and half-outline support.
- **30 September** — outline colour options, a Static Quadrant style, a grenade crosshair shown during freeze time, and a **new share code format**.

Because of this, crosshair codes from before the update no longer import. For the reasons and the fixes, see our [crosshair code not working guide](/guides/counter-strike-2/crosshair-code-not-working/).

## The new code format

Current codes:

- start with **CS**,
- contain **no hyphens**,
- are a single unbroken string of characters,
- and, since 30 September, also store your **scope dot size and colour**.

An old code starts with `CSGO-` and has dashes. If the code you were given has dashes, it is the old format and this client will not accept it. We do not host a "pro crosshair library" — use codes from friends, your own backup, or the official client.

## How to import, step by step

1. **Copy the code** — make sure it starts with `CS` and has no spaces or dashes.
2. **Back up your current crosshair first.** In the same menu, copy your own code and save it somewhere safe (a notes app on your phone is ideal). Importing **replaces** your current settings, and there is no undo button.
3. Open **Settings → Game → Crosshair/Scopes**. The exact path is shown in the client; the tab is new as of September 2026.
4. Click **Share or Import** in that tab.
5. **Paste** the code into the input box and confirm the import.

The crosshair updates immediately. You do not need a config file or a restart for this route.

## A note on the console command

Some third-party guides say you can paste a code into the console with `apply_crosshair_code`. Whether that command still works after the 2026 rebuild is not something we can confirm from the official notes, so we do not rely on it here. The **Share or Import** box in the settings tab is the documented, verifiable route. If you want to open the console yourself and see which commands exist, our [CS2 Console Commands](/guides/counter-strike-2/console-commands/) guide covers enabling it and the safe practice commands.

## Why the same code can look different

Since 22 September, crosshairs are resolution-independent: the code records the screen height it was made on, and the game rescales the crosshair for your display. That means a code can look slightly different on a different monitor even when the import succeeded. That is not a failed import — see the troubleshooting guide if you suspect a real error.

## Where to go next

If you want to build and export your own code, read [Create a CS2 Crosshair Code](/guides/counter-strike-2/create-crosshair-code/). For the broader game, start with [CS2 for Beginners](/guides/counter-strike-2/first-steps/) or the [Counter-Strike 2 hub](/games/counter-strike-2/).

## FAQ

**Where do I enter a CS2 crosshair code?**
Settings → Game → Crosshair/Scopes → Share or Import. Paste the code and confirm.

**Why will my old CSGO- code not import?**
The 30 September 2026 update changed the format. Current codes start with `CS` and have no dashes; old codes are rejected.

**Will importing erase my current crosshair?**
Yes. Copy your own code from Share or Import before you paste a new one.

**Can I use the same code on a different monitor?**
Yes, but it may look slightly different because the game rescales it to your screen height.

*Sources: Valve CS2 release notes for 22, 23 and 30 September 2026 and the in-game Settings → Crosshair/Scopes screen. Verified 18 December 2026; recheck button names after future updates.*
