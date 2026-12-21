<div align="center">

<img src="assets/hero.webp" alt="Fearful Symmetry Theme for Omarchy 4.6+ Hero Banner" width="100%" />

# Fearful Symmetry for Omarchy

**A moody obsidian-midnight, brushed-silver & starry slate-blue fine-art gallery theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-6e95c9?style=for-the-badge&labelColor=0f1117)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-e2e7f0?style=for-the-badge&labelColor=0f1117)](#color-palette--cool-silver--slate-blue-gallery)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-89b4e8?style=for-the-badge&labelColor=0f1117)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-9cc4d4?style=for-the-badge&labelColor=0f1117)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/License-MIT-7fa88e?style=for-the-badge&labelColor=0f1117)](LICENSE)
[![More Themes](https://img.shields.io/badge/Techaeris-Omarchy%20Themes-c8cdd8?style=for-the-badge&labelColor=0f1117)](https://techaeris.com/omarchy-themes-github/)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-fearful-symmetry
```

</div>

---

## Overview

**Fearful Symmetry** (`fearful-symmetry`) pairs a high-contrast obsidian-midnight and brushed-silver museum gallery aesthetic with a collection of 11 framed exhibition plates—bridging dramatic monochrome chiaroscuro and swirling post-impressionistic nightscapes for **Omarchy 4.6+**. Every surface and accent in [`colors.toml`](colors.toml) is tuned for quiet elegance and effortless legibility: **Obsidian Midnight** (`#0f1117`), **Gallery Shadow** (`#0b0d12`), **Selection Slate** (`#1f2633`), **Cool Slate** (`#2b313e`), **Brushed Silver** (`#c8cdd8`), **Moonlit Platinum** (`#e2e7f0`), **Muted Slate** (`#647084`), **Starry Slate-Blue** (`#6e95c9` / `#89b4e8`), **Cool Mist** (`#7aa8b8` / `#9cc4d4`), **Muted Crimson** (`#c97b84`), **Night Sage** (`#7fa88e`), **Soft Starlight Ochre** (`#c4a878`), and **Dusk Violet** (`#988bb8`)—contrast-validated via `omarchy agent look theme` (`problems: none`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Starry Slate-Blue → Brushed Silver → Slate-Blue`), inactive borders (`#2b313e`), **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, background picker, and lockscreen with Obsidian Midnight & Gallery Shadow surfaces, Selection Slate highlights, and Brushed Silver / Starry Slate-Blue focus hairlines.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Cool silver, slate-blue, and mist spectrum graphs for `btop`, matching Chromium/Helium browser chrome (`15,17,23`), and `Yaru-blue` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive Obsidian Midnight views, Gallery Shadow sidebars & headers, Selection Slate highlights, and Starry Slate-Blue accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **11 Native `2880x1800` Museum-Framed Gallery WebP Wallpapers (0% Distortion, Stripped Metadata):** 1 Hero Exhibition Plate (`00-fearful-symmetry.webp`) + 10 titled post-impressionistic exhibition plates (`01-a-sigh-for-you.webp`–`10-beautiful-one.webp`), framed in thin brushed-silver (`#c8cdd8`) and muted slate-blue (`#6e95c9`) double hairline borders, subtle gallery corner brackets, vertical side-margin branding, archival matting, and exact `#0f1117` outer 48px margins for seamless multi-monitor edge extension via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/Silver-Gallery/`](cursors/Silver-Gallery/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 symlinks/aliases) + native SVG Hyprcursor (`24` `.hlc` archives) featuring an obsidian-and-brushed-silver minimalist calligraphy blade/nib pointer (`#0f1117` / `#e2e7f0` / `#6e95c9`), plus an **8-frame rotating cool silver-and-slate celestial-ring wait spinner**.
- **Fastfetch Layout ([`fastfetch/`](fastfetch/)):** Minimalist fine-art crescent and starry-horizon ASCII emblem ([`fastfetch/fearful-symmetry.txt`](fastfetch/fearful-symmetry.txt)) and themed [`fastfetch/config.jsonc`](fastfetch/config.jsonc).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/FearfulSymmetryCenter.qml`](lock-designs/FearfulSymmetryCenter.qml) & [`lock-designs/FearfulSymmetrySide.qml`](lock-designs/FearfulSymmetrySide.qml)):** Centered `#e2e7f0` gallery-plaque clock framed by thin brushed-silver hairline rules on `#0f1117` (`FearfulSymmetryCenter.qml`) and asymmetric bottom-left plate-info HUD with `#89b4e8` & `#c8cdd8` accents (`FearfulSymmetrySide.qml`).
- **Custom ASCII Screensaver ([`screensaver/fearful-symmetry.txt`](screensaver/fearful-symmetry.txt)):** UTF-8 fine-line gallery frame, crescent moon & starry-horizon motif paired with a tracked-out `FEARFUL SYMMETRY` wordmark sized cleanly (`68×17`) so it never wraps in a fullscreen terminal or `tte`.

---

## Artwork Credits

- **Main Hero Artwork (*Fearful Symmetry* — [`00-fearful-symmetry.webp`](backgrounds/00-fearful-symmetry.webp)):**
  The main **Fearful Symmetry** artwork is from the **Daniel Amos** album *Fearful Symmetry*. Full credit and attribution belong to **Daniel Amos**:
  **[https://danielamos.com/da/fearfulsymmetry/](https://danielamos.com/da/fearfulsymmetry/)**
- **Plates 01–10 ([`01-a-sigh-for-you.webp`](backgrounds/01-a-sigh-for-you.webp) through [`10-beautiful-one.webp`](backgrounds/10-beautiful-one.webp)):**
  Plates 01 through 10 are **original post-impressionistic artwork** created for this gallery collection, titled after the tracks of *Fearful Symmetry*.

See [`CREDITS.md`](CREDITS.md) for the complete plate-by-plate attribution list.

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Fearful Symmetry Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Hero Exhibition Plate (<code>00-fearful-symmetry.webp</code> — Fearful Symmetry), themed Obsidian Midnight shell bar, Fearful Symmetry fastfetch layout, and Brushed Silver &amp; Slate-Blue UI chrome</em>
</div>

---

## Wallpaper Collection (`2880x1800` Museum-Framed Gallery WebP • Zero Distortion)

All **11 gallery wallpapers** in [`backgrounds/`](backgrounds/) are rendered at native `2880x1800` (16:10) as crisp WebP (`-quality 82`, stripped metadata) with strict aspect-ratio containment (zero cropping or stretching), thin brushed-silver (`#c8cdd8`) and muted slate-blue (`#6e95c9`) double hairline museum borders, subtle gallery corner brackets, vertical side-margin branding, museum plaque titling inside the bottom frame margin, and exact `#0f1117` outer 48px margins for seamless multi-monitor edge extension.

<div align="center">

#### Hero Plate — *Fearful Symmetry* ([Daniel Amos](https://danielamos.com/da/fearfulsymmetry/))

[![Fearful Symmetry Hero Plate](assets/preview-00-fearful-symmetry.webp)](backgrounds/00-fearful-symmetry.webp)

</div>

| `PLATE 01 // A Sigh For You` | `PLATE 02 // The Pool` |
| :---: | :---: |
| [![Plate 01 A Sigh For You](assets/preview-01-a-sigh-for-you.webp)](backgrounds/01-a-sigh-for-you.webp) | [![Plate 02 The Pool](assets/preview-02-the-pool.webp)](backgrounds/02-the-pool.webp) |

| `PLATE 03 // Sleep Silent Child` | `PLATE 04 // Neverland Ballroom` |
| :---: | :---: |
| [![Plate 03 Sleep Silent Child](assets/preview-03-sleep-silent-child.webp)](backgrounds/03-sleep-silent-child.webp) | [![Plate 04 Neverland Ballroom](assets/preview-04-neverland-ballroom.webp)](backgrounds/04-neverland-ballroom.webp) |

| `PLATE 05 // Strong Points Weak Points` | `PLATE 06 // Instruction Thru Film` |
| :---: | :---: |
| [![Plate 05 Strong Points Weak Points](assets/preview-05-strong-points-weak-points.webp)](backgrounds/05-strong-points-weak-points.webp) | [![Plate 06 Instruction Thru Film](assets/preview-06-instruction-thru-film.webp)](backgrounds/06-instruction-thru-film.webp) |

| `PLATE 07 // When Moonlight Sleeps` | `PLATE 08 // Sudden Heaven` |
| :---: | :---: |
| [![Plate 07 When Moonlight Sleeps](assets/preview-07-when-moonlight-sleeps.webp)](backgrounds/07-when-moonlight-sleeps.webp) | [![Plate 08 Sudden Heaven](assets/preview-08-sudden-heaven.webp)](backgrounds/08-sudden-heaven.webp) |

| `PLATE 09 // Shadow Catcher` | `PLATE 10 // Beautiful One` |
| :---: | :---: |
| [![Plate 09 Shadow Catcher](assets/preview-09-shadow-catcher.webp)](backgrounds/09-shadow-catcher.webp) | [![Plate 10 Beautiful One](assets/preview-10-beautiful-one.webp)](backgrounds/10-beautiful-one.webp) |

<details>
<summary><strong>Complete Index &amp; Attribution Table (All 11 Titled Exhibition Plates)</strong></summary>

| Plate | Framed Title | Wallpaper File | Artwork Credit |
| :---: | :--- | :--- | :--- |
| **Hero** | **Fearful Symmetry** | [`00-fearful-symmetry.webp`](backgrounds/00-fearful-symmetry.webp) | [Daniel Amos — *Fearful Symmetry*](https://danielamos.com/da/fearfulsymmetry/) |
| **01** | `PLATE 01 // A Sigh For You` | [`01-a-sigh-for-you.webp`](backgrounds/01-a-sigh-for-you.webp) | Original Post-Impressionistic Artwork |
| **02** | `PLATE 02 // The Pool` | [`02-the-pool.webp`](backgrounds/02-the-pool.webp) | Original Post-Impressionistic Artwork |
| **03** | `PLATE 03 // Sleep Silent Child` | [`03-sleep-silent-child.webp`](backgrounds/03-sleep-silent-child.webp) | Original Post-Impressionistic Artwork |
| **04** | `PLATE 04 // Neverland Ballroom` | [`04-neverland-ballroom.webp`](backgrounds/04-neverland-ballroom.webp) | Original Post-Impressionistic Artwork |
| **05** | `PLATE 05 // Strong Points Weak Points` | [`05-strong-points-weak-points.webp`](backgrounds/05-strong-points-weak-points.webp) | Original Post-Impressionistic Artwork |
| **06** | `PLATE 06 // Instruction Thru Film` | [`06-instruction-thru-film.webp`](backgrounds/06-instruction-thru-film.webp) | Original Post-Impressionistic Artwork |
| **07** | `PLATE 07 // When Moonlight Sleeps` | [`07-when-moonlight-sleeps.webp`](backgrounds/07-when-moonlight-sleeps.webp) | Original Post-Impressionistic Artwork |
| **08** | `PLATE 08 // Sudden Heaven` | [`08-sudden-heaven.webp`](backgrounds/08-sudden-heaven.webp) | Original Post-Impressionistic Artwork |
| **09** | `PLATE 09 // Shadow Catcher` | [`09-shadow-catcher.webp`](backgrounds/09-shadow-catcher.webp) | Original Post-Impressionistic Artwork |
| **10** | `PLATE 10 // Beautiful One` | [`10-beautiful-one.webp`](backgrounds/10-beautiful-one.webp) | Original Post-Impressionistic Artwork |

</details>

---

## Color Palette — Cool Silver & Slate-Blue Gallery

All foreground and semantic accent colors are contrast-validated on **Obsidian Midnight** (`#0f1117`) via `omarchy agent look theme` (`problems: none`). Every primary text color exceeds WCAG AAA (`> 11:1`), and every semantic accent exceeds WCAG AA (`>= 5.98:1`).

| Role | Name | Hex | Contrast on `#0f1117` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Obsidian Midnight | `#0f1117` | — |
| Dark / Secondary Surface | Gallery Shadow | `#0b0d12` | — |
| Selection Background | Selection Slate | `#1f2633` | `9.53:1` (fg on sel) |
| Raised Surface (`color8`) | Cool Slate | `#2b313e` | — |
| Foreground (`color7`) | Brushed Silver | `#c8cdd8` | `11.84:1` (AAA) |
| Bright Foreground (`color15`) | Moonlit Platinum | `#e2e7f0` | `15.21:1` (AAA) |
| Muted / Dark Foreground | Muted Slate | `#647084` | `3.77:1` (AA-Large) |
| Accent / Blue (`color4` / `color12`) | Starry Slate-Blue | `#6e95c9` / `#89b4e8` | `6.12:1` / `8.77:1` (AA+/AAA) |
| Cyan (`color6` / `color14`) | Cool Mist | `#7aa8b8` / `#9cc4d4` | `7.30:1` / `10.12:1` (AAA) |
| Red (`color1` / `color9`) | Muted Crimson | `#c97b84` | `5.98:1` (AA+) |
| Green (`color2` / `color10`) | Night Sage | `#7fa88e` | `7.09:1` (AAA) |
| Yellow (`color3` / `color11`) | Soft Starlight Ochre | `#c4a878` | `8.28:1` (AAA) |
| Magenta (`color5` / `color13`) | Dusk Violet | `#988bb8` | `6.04:1` (AA+) |

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-fearful-symmetry
```

### Option 2: Manual / Full Local Install (Includes Multi-Monitor Adapter, GTK Hook & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-fearful-symmetry.git
cd omarchy-theme-fearful-symmetry
./install.sh
omarchy-theme-set fearful-symmetry
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

### Bundled Companion Extras

#### 1. `Silver-Gallery` Custom Cursor Pack (XCursor + Hyprcursor)

<div align="center">
  <img src="assets/cursor-preview.png" alt="Silver-Gallery Custom Cursor Pack Preview — Obsidian & Brushed-Silver Nib Pointer, Frame Reticle & 8-Frame Rotating Celestial-Ring Wait Spinner" width="100%" />
  <br />
  <em>Dual multi-size XCursor (24/32/48px) &amp; native SVG Hyprcursor (<code>.hlc</code>) pack in Obsidian Midnight (<code>#0f1117</code>) accented with Moonlit Platinum (<code>#e2e7f0</code>), Brushed Silver (<code>#c8cdd8</code>), and Starry Slate-Blue (<code>#6e95c9</code>)</em>
</div>

<br />

```bash
mkdir -p ~/.local/share/icons
cp -a cursors/Silver-Gallery ~/.local/share/icons/
hyprctl setcursor Silver-Gallery 24
```

#### 2. Custom Fearful Symmetry Fastfetch Layout

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/fearful-symmetry.txt fastfetch/config.jsonc ~/.config/fastfetch/
```

#### 3. Lockscreen Explorer QML Presets (`FearfulSymmetryCenter.qml` & `FearfulSymmetrySide.qml`)

| Centered Gallery Plaque (`FearfulSymmetryCenter.qml`) | Asymmetric Plate-Info HUD (`FearfulSymmetrySide.qml`) |
| :---: | :---: |
| ![FearfulSymmetryCenter Lockscreen](assets/lockscreen-fearful-symmetry-center.webp) | ![FearfulSymmetrySide Lockscreen](assets/lockscreen-fearful-symmetry-side.webp) |

<div align="center">
  <em>Two optional Lockscreen Explorer presets: Centered <code>#e2e7f0</code> gallery-plaque clock framed by thin brushed-silver hairline rules on <code>#0f1117</code> over Hero Plate 00 (<code>FearfulSymmetryCenter.qml</code>) &amp; Asymmetric Bottom-Left Plate-Info HUD with <code>#89b4e8</code> &amp; <code>#c8cdd8</code> accents over Plate 03 (<code>FearfulSymmetrySide.qml</code>)</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/FearfulSymmetryCenter.qml lock-designs/FearfulSymmetrySide.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

#### 4. Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Fearful Symmetry Custom ASCII Screensaver Preview" width="100%" />
  <br />
  <em>Custom Omarchy 4.6+ UTF-8 fine-line screensaver (<code>screensaver/fearful-symmetry.txt</code>) featuring a framed crescent moon &amp; starry-sky horizon motif paired with a tracked-out <code>FEARFUL SYMMETRY</code> wordmark sized cleanly (<code>68×17</code>) so it never wraps</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/fearful-symmetry.txt ~/.config/omarchy/branding/screensaver.txt
omarchy-launch-screensaver force
```

#### 5. Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) is included at the repository root to match **Fearful Symmetry**'s obsidian-midnight surfaces and brushed-silver/slate-blue accents.

1. Drop [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` folder (for example `~/.config/vesktop/themes/`, `~/.config/Vencord/themes/`, or `~/.config/BetterDiscord/themes/`):
   ```bash
   # Example for Vesktop (adjust path for Vencord or BetterDiscord)
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/fearful-symmetry.theme.css
   ```
2. Open Discord/Vesktop → **Settings → Themes** (or **Vencord → Themes**) and enable **Fearful Symmetry**.

---

## License & Attribution

All theme configuration files, color palette definitions (`colors.toml`, `shell.toml`, `btop.theme`, `strata.toml`, `waybar.css`, `gtk.css`, `chromium.theme`, `icons.theme`), installation hooks (`hooks/`), wallpaper generator and multi-monitor adaptation scripts (`scripts/`), custom `Silver-Gallery` cursor builder and pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), `fastfetch` ASCII emblem and configuration (`fastfetch/`), custom ASCII screensaver (`screensaver/`), and fine-art museum framing overlays are released under the **[MIT License](LICENSE)**.

- **Main Hero Artwork (*Fearful Symmetry*):** Credited to **Daniel Amos** (*Fearful Symmetry*) — [https://danielamos.com/da/fearfulsymmetry/](https://danielamos.com/da/fearfulsymmetry/).
- **Plates 01–10:** Original post-impressionistic artwork. See [`CREDITS.md`](CREDITS.md) for full details.

---

<div align="center">
  <em>built by TECHAERIS • Explore more themes at <a href="https://techaeris.com/omarchy-themes-github/">techaeris.com/omarchy-themes-github</a></em>
</div>
