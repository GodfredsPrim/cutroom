---
name: Cutroom
description: A cinematic teal editing studio with translucent glass and soft mint controls.
colors:
  accent: "#d6fff3"
  action: "#e7f6ef"
  action-ink: "#163d36"
  focus: "#bce8d8"
  canvas: "#061d23"
  ink: "#f6fbfa"
  muted: "#b8cece"
  line: "#ffffff24"
  glass: "#ffffff08"
  control: "#ffffff08"
  selected: "#c4e4d51c"
typography:
  display:
    fontFamily: "Archivo Variable, sans-serif"
    fontSize: "clamp(45px, 4.7vw, 66px)"
    fontWeight: 550
    lineHeight: 1.04
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Archivo Variable, sans-serif"
    fontSize: "30px"
    fontWeight: 500
    lineHeight: 1.08
    letterSpacing: "-0.04em"
  title:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    fontWeight: 550
  body:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "13px"
    lineHeight: 1.8
  label:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "12px"
    fontWeight: 500
  button:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "11px"
    fontWeight: 650
rounded:
  control: "16px"
  media: "22px"
  panel: "28px"
  panel-mobile: "25px"
spacing:
  compact: "9px"
  related: "12px"
  section: "20px"
  panel: "22px"
components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.action-ink}"
    typography: "{typography.button}"
    rounded: "30px"
    padding: "13px 19px"
  button-primary-hover:
    backgroundColor: "#ffffff"
  button-primary-disabled:
    backgroundColor: "#dae9e3"
    textColor: "#385a50"
  button-secondary:
    backgroundColor: "#ffffff10"
    textColor: "#d9f3e8"
    rounded: "30px"
    padding: "13px 22px"
  pacing-option:
    backgroundColor: "{colors.control}"
    rounded: "{rounded.control}"
    padding: "14px 12px"
  pacing-option-selected:
    backgroundColor: "{colors.selected}"
  panel:
    backgroundColor: "{colors.glass}"
    rounded: "{rounded.panel}"
    padding: "22px"
---

# Design System: Cutroom

## Overview

**Creative North Star: "Cinematic Glass Studio"**

Cutroom uses a cinematic dark teal environment with translucent glass panels, pale mint actions, and restrained white typography. The user-supplied local screenshot is the primary visual authority for this revision. Soft edges, fine luminous borders, and low-saturation media replace the previous campaign-like graphics.

Archivo Variable supplies the lighter, tightly tracked display voice; Manrope Variable carries functional text. The final cascade is `src/style.css`, `src/studio.css`, `src/motion.css`, then `src/cinematic.css`. A licensed sample portrait supplies atmosphere until actual footage takes its place; it is labeled as a sample, not customer work.

**Key Characteristics:**

- Dark teal environment and translucent glass regions.
- Pale mint pill actions and luminous fine borders.
- Muted portrait media with real footage replacement.
- Self-hosted Archivo display and Manrope interface.

## Colors

The palette is dark teal with pale mint emphasis. Frontmatter owns normative values.

### Primary

- **Soft Mint** (`accent`): links and interface accents; the legacy `--blue` variable now resolves to mint.
- **Frosted Mint** (`action`): pill action fill, paired with **Deep Green Ink** (`action-ink`). Hover moves to white.
- **Focus Mint** (`focus`): keyboard outlines and timeline playhead.
- **Selected Glass** (`selected`): pacing selection wash.

### Neutral

- **Deep Teal** (`canvas`): page environment.
- **Soft White** (`ink`): principal text.
- **Mist Gray** (`muted`): supporting text.
- **Luminous Rule** (`line`): repeated glass boundaries.
- **Clear Glass** (`glass`, `control`): low-opacity surface fills.

**The Soft Mint Rule.** Use pale mint for actions, focus, playhead, and current progress, supported by labels and control shapes.

## Typography

**Display Font:** Archivo Variable, sans-serif fallback.

**Body Font:** Manrope Variable, sans-serif fallback.

Both are self-hosted through Fontsource imports. Display is tightly tracked and uses the frontmatter role, becoming (69px) on wide screens and (48px) on mobile. Upload headline uses a lighter (500) weight and becomes (27px) at compact desktop, (30px) below (900px), then (25px) on mobile. Section headings use the title role and reduce to (13px) on mobile. Labels use medium weight rather than the former heavy campaign setting.

**The Two Voices Rule.** Use Archivo for display and Manrope for functional text; preserve the lighter cinematic weights.

## Layout

The main container is centered at (1430px) maximum with (5%) gutters. Desktop header height is (80px), mobile (70px). The flexible media column sits beside (330px) settings with a (22px) gap. At (1100px), settings narrow to (300px), gap becomes (18px), and panels use (20px) padding. At (700px), panels stack with a (17px) gap; media padding is (16px), settings (23px).

The upload/preview frame is (385px) tall, growing to (410px) at (1500px) and above. Mobile uses (320px). Empty upload is split between portrait and controls at (1.2fr 1fr), becoming equal columns at compact desktop. Below (900px), the portrait sits behind centered controls at reduced opacity. Mobile restores equal portrait/control columns. At (370px), columns shift to (.85fr 1.15fr). The introductory note is hidden by the inherited (950px) rule.

## Elevation & Depth

The page uses a blurred portrait backdrop with dark teal gradients. Working surfaces use luminous one-pixel borders and translucent fills: media panel blur is (26px), settings (30px), header (24px). The settings fill is a subtle transparent gradient. Primary actions have no shadow. Reduced-transparency preference replaces shell glass with solid dark teal and disables its backdrop blur.

**The Glass Boundary Rule.** Separate working regions with translucent fill, fine luminous borders, and backdrop blur rather than hard shadows.

## Shapes

Panels use the panel radius, reducing to the mobile panel radius. Upload and preview use the media radius. Pacing rows use the control radius; primary and secondary actions are pills (30px). Status and icon indicators remain circular. Preview labels and sample tags are capsules. Timeline uses (15px) outer and (7px) clip radii.

## Components

### Buttons

Pale mint pill actions use deep green text, medium-heavy Manrope, and the frontmatter padding. Minimum height is (44px), reducing to (42px) on mobile. Hover turns white; press scales to (.975). Disabled actions use muted mint and green ink. Secondary downloads are transparent white with a luminous border. Text actions use soft mint. Keyboard focus is a mint (3px) outline with (5px) offset.

### Cards / Containers

Media and settings regions are glass with thin luminous boundaries and rounded corners. The upload frame contains graded portrait media beside a dark teal gradient control area. Dragging adds a mint outline and shifts the background toward green. The introductory note is an unrotated glass panel with its former settling animation disabled.

### Inputs / Fields

Pacing rows use clear glass, light text, and mint selection boundaries. Radio rings turn mint. Mobile padding is (16px 13px). The captions switch uses a pale mint checked track and dark green thumb. Native file selection opens from the visible upload action. The hosted-preview state disables upload and displays an explanatory glass notice.

### Navigation

Dark translucent navigation uses pale text. The current page is a soft glass pill rather than an underline. The local-state badge has a fine border and blur. Mobile retains the repository link while hiding the current-page label and local badge.

### Media and Timeline

The sample portrait is cropped with `object-fit: cover`, desaturated, contrast-adjusted, and blended into teal. It is illustrative sample content, identified by a visible tag. Attribution lives in `public/images/ATTRIBUTION.md`: Warren Wong via Unsplash, photograph `mEZ3PoFGs_k`. The portrait also supplies the blurred background. It is not AI-generated.

Real footage replaces this sample composition and uses `object-fit: contain`. A glass version tag distinguishes original and edited video. The inset timeline uses a dashed empty clip, solid green loaded clip, fine ruler, and mint playhead. A native range input seeks real video in (0.05s) steps, reading duration and current position from the video. It is a preview scrubber, not a multi-track editor.

### Motion

The display reveals over (600ms); media and settings entrances last (650ms) and (800ms). Video and success reveals last (320ms) and (350ms), sharing `cubic-bezier(.23,1,.32,1)`. Primary interactions retain (180ms) state and (160ms) press transitions. Fine-pointer hover moves icons and raises pacing rows by (1px). The local dot pulses over (3s).

Processing uses a (1.4s) rotating SVG and an indeterminate mint sweep over (1.6s). The former poster/token float animations have no matching elements in the cinematic build and are not part of this system. Reduced-motion preference disables animation and transitions, including pseudo-elements, and removes press and row-hover transforms.

## Do's and Don'ts

### Do:

- **Do** keep the dark teal and pale mint contrast consistent.
- **Do** retain visible focus and non-color state labels.
- **Do** preserve real footage proportions in preview.
- **Do** identify illustrative media as sample content.
- **Do** respect reduced-motion and reduced-transparency preferences.

### Don't:

- **Don't** inherit superseded bright blue, lime, lavender, or white campaign styles.
- **Don't** treat small metadata sizes as a general legibility standard.
- **Don't** present the portrait as customer footage or AI-generated artwork.
- **Don't** interpret the activity sweep as measured completion progress.
