---
title: "How to Set Counter-Strike 2 Launch Options Correctly"
h1: "How to Set Counter-Strike 2 Launch Options Without Breaking Trusted Mode"
description: "Set Counter-Strike 2 launch options from Steam's Library, use Valve's documented display flags, and see what -allow_third_party_software changes in Trusted Mode."
date: 2027-01-02
draft: false
games: ["Counter-Strike 2"]
categories: ["Guides"]
tags: ["Counter-Strike 2", "Launch Options", "Trusted Mode", "Settings"]
author: "867J"
cover: /images/screenshots/cs-shot-02.webp
coverAlt: "Counter-Strike 2 first-person view of two figures in a sunlit courtyard with pink and white buildings and a leaning tower, official Steam screenshot"
imageCredit: "Screenshot via Steam storefront (Counter-Strike 2, Valve)"
lastVerified: 2027-01-02
lastmod: 2027-01-02
platform: "PC (Windows, Linux)"
queryEvidence: "'cs2 launch options', 'cs2 launch options for fps', 'cs2 launch options allow third party', 'cs2 launch options that actually work' — Google Web Suggest (suggestqueries.google.com, hl=en), verified 2027-01-02"
uniqueInfo: "Separates Steam Support's official launch-option setup and display-recovery flags from Valve's official CS2 Trusted Mode rules for -allow_third_party_software, and explicitly states Valve has not published an official CS2 FPS-boost flag list — so no invented performance numbers or cheat-adjacent flags are presented."
---

**Counter-Strike 2 launch options** are space-separated flags entered in Steam's Library before the game starts. Steam Support documents the setup path and a set of display-recovery flags, while Valve's **CS2 - Trusted Mode** FAQ defines the one flag players search for most: **`-allow_third_party_software`**. There is **no official Valve list of "FPS boost" launch options for CS2**, so treat any guide promising a fixed framerate gain as community guesswork, not an official specification. All rules below were verified **2 January 2027**.

{{< figure src="/images/screenshots/cs-shot-02.webp" alt="Counter-Strike 2 first-person view of two figures in a sunlit courtyard with pink and white buildings and a leaning tower, official Steam screenshot" caption="Launch options are applied before CS2 starts, so display and launch behaviour are the areas Steam supports troubleshooting. Screenshot via Steam." >}}

## How to set launch options in Steam

From Steam Support's **Setting Game Launch Options**:

1. Open your **Steam Library**.
2. Right-click **Counter-Strike 2** and select **Properties**.
3. On the **General** tab, find the **Launch Options** field.
4. Enter the flags you want, **separated by spaces**, then close Properties and launch the game.

Steam notes that launch options change settings **before** the game runs and can **supersede internal settings**, which makes them useful for recovering from incompatible video settings or troubleshooting. Steam also notes that many console commands work as a launch option when prefixed with `+`, **but some do not**.

## Display flags Valve actually documents

Steam Support's common launch options list carries an important caveat: **those flags apply to GoldSrc and Source engine games, not to most third-party games**. They are useful reference points for Valve titles, but Valve has not published a CS2-specific "best FPS flags" table. The documented display and boot flags are:

| Flag | Documented effect |
|---|---|
| `-autoconfig` | Restores video and performance settings to hardware-detected defaults; ignores `.cfg` settings until removed |
| `-fullscreen` | Forces fullscreen startup |
| `-windowed` or `-sw` | Forces windowed startup |
| `-w [width]`, `-h [height]` | Forces startup resolution (`-h` is optional when `-w` is set; width determines height) |
| `-refresh [rate]` | Forces a specific refresh rate |
| `-novid` or `-novideo` | Skips the intro Valve video |
| `-console` | Starts with the developer console enabled |
| `-dxlevel [level]` | Forces a DirectX level for older hardware; **DirectX 7 is no longer supported**, and Valve says `-dxlevel 70` must be removed to avoid crashes |

The Valve Developer Community's community-maintained **Command line options (Source 2)** reference also lists `-allow_third_party_software`, `-w`, `-fullscreen`, `-windowed` and `-console` for Source 2 titles. Because that page is community documentation rather than a CS2 support guarantee, keep the flag set minimal and remove anything you cannot verify.

## What `-allow_third_party_software` really does

The search phrase **"cs2 launch options allow third party"** comes straight from Valve's **CS2 - Trusted Mode** support FAQ. Its official answers are unambiguous:

- There is **no whitelist of approved third-party software** allowed to inject into CS2. Even benign applications have been used as carriers for cheats, so **Trusted Mode blocks all external software**.
- To use software that Trusted Mode blocks, add **`-allow_third_party_software`** to launch options. This starts CS2 in **Untrusted Mode**.
- In normal (non-Trusted) mode, some injections are still blocked; DLLs must be **signed**. Injecting **unsigned DLLs** makes CS2 run in a **non-secure mode**, which prevents playing on **VAC-protected servers**.
- Playing in normal mode does **not automatically lower your Trust Factor** or separate you into a different player pool, but the Trust evaluation system incorporates all new information.
- Launching incompatible software *after* CS2 has started in Trusted Mode can disconnect you from a competitive match until you restart in Trusted Mode, and that cooldown cannot be removed from your account.

In short: `-allow_third_party_software` is an official compatibility switch, **not** a performance tweak or a way to bypass anti-cheat.

{{< figure src="/images/screenshots/cs-shot-09.webp" alt="Counter-Strike 2 shaded stone corridor with a colorful graffiti-covered archway, official Steam screenshot" caption="Keep launch flags minimal: display recovery and Trusted Mode compatibility are the documented use cases. Screenshot via Steam." >}}

## Flags that do not do what players expect

- **No launch option changes match tick rate.** Valve's CS2 sub-tick documentation describes the server-side 64-tick/sub-tick model; the community Source 2 command-line reference marks `-tickrate` as deprecated for CS2. See [CS2 Tick Rate Explained](/guides/counter-strike-2/tick-rate-explained/) for the official wording.
- **Older Source flags are not a proven CS2 FPS fix.** Commands copied from CS:GO or Left 4 Dead guides have no official CS2 performance table behind them.
- **Do not use third-party "launch option generators" or DLL injectors.** Unsigned injection can block VAC-protected matchmaking, as Valve's Trusted Mode FAQ warns.

If a flag causes CS2 not to launch or display incorrectly, clear the Launch Options field first, then add flags back one at a time. For controller problems on handhelds, see [CS2 Steam Deck Controls Not Working? Fix](/guides/counter-strike-2/cs2-steam-deck-controls-fix/); for console access, see [CS2 Console Commands](/guides/counter-strike-2/console-commands/). All Counter-Strike 2 coverage is listed on the [Counter-Strike 2 hub](/games/counter-strike-2/).

## FAQ

**How do I add Counter-Strike 2 launch options?**
Steam Library → right-click Counter-Strike 2 → Properties → General → Launch Options, separating each flag with a space.

**Is `-allow_third_party_software` safe?**
It is an official Valve switch that starts CS2 in Untrusted Mode for software blocked by Trusted Mode. Valve publishes no whitelist of safe injectors, and unsigned DLL injection can prevent play on VAC-protected servers.

**Do CS2 launch options increase FPS?**
Valve has published no official CS2 FPS-boost launch-option list. Documented flags mainly cover display recovery and Trusted Mode compatibility; treat third-party FPS claims as unverified.

*Sources: Steam Support "Setting Game Launch Options" and "CS2 - Trusted Mode" (official Valve help articles); Valve Developer Community "Command line options (Source 2)" (community reference). Verified 2 January 2027.*
