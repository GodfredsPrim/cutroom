---
name: Cutroom
description: A graphite creator workspace with lime actions and lavender graphics.
colors:
  lime: "#d5f970"
  lime-hover: "#e0ff8b"
  lavender: "#c8c2f4"
  canvas: "#111215"
  panel: "#1b1c21"
  control: "#24252b"
  ink: "#f4f4f5"
  muted: "#a7a8b0"
  line: "#34353b"
  selected: "#30372a"
typography:
  display:
    fontFamily: "Archivo Variable, sans-serif"
    fontSize: "clamp(48px, 4.4vw, 68px)"
    fontWeight: 750
    lineHeight: 1.01
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Archivo Variable, sans-serif"
    fontSize: "31px"
    fontWeight: 650
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "15px"
    fontWeight: 650
  body:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    lineHeight: 1.7
  label:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "12px"
    fontWeight: 600
  button:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "12px"
    fontWeight: 750
rounded:
  control: "10px"
  graphic: "12px"
  panel: "20px"
  panel-mobile: "16px"
spacing:
  compact: "9px"
  related: "12px"
  section: "20px"
  panel: "24px"
components:
  button-primary:
    backgroundColor: "{colors.lime}"
    textColor: "#1e2512"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: "13px 22px"
  button-primary-hover:
    backgroundColor: "{colors.lime-hover}"
  button-primary-disabled:
    backgroundColor: "#32382b"
    textColor: "#8e9c73"
  button-secondary:
    backgroundColor: "#292d24"
    textColor: "{colors.lime}"
    rounded: "{rounded.control}"
    padding: "13px 22px"
  pacing-option:
    backgroundColor: "{colors.control}"
    rounded: "{rounded.control}"
    padding: "13px 12px"
  pacing-option-selected:
    backgroundColor: "{colors.selected}"
  panel:
    backgroundColor: "{colors.panel}"
    rounded: "{rounded.panel}"
    padding: "24px"
---

# Design System: Cutroom

## Overview

**Creative North Star: "Creator Programme"**

Cutroom pairs graphite working surfaces with lime actions and lavender graphic accents. Rounded panels and controls make the workspace approachable; heavy, tightly tracked Archivo headlines supply the expressive voice.

Manrope carries functional text. Tilted typographic posters add energy to the empty upload state, while real footage replaces the decoration during editing. This record describes the effective cascade of `src/style.css`, `src/studio.css`, and `src/motion.css` in that order, with fonts imported in `src/main.jsx`.

**Key Characteristics:**

- Graphite panels with quiet structural borders.
- Lime actions, selection, and progress.
- Lavender graphic accents and layered typography.
- Archivo display paired with Manrope controls.

## Colors

A bright action color and soft graphic accent sit against layered graphite neutrals. Frontmatter values are normative.

### Primary

- **Action Lime** (`lime`): primary actions, selected radio indicators, current workflow steps, links, and highlighted display text. The legacy CSS variable name `--blue` now resolves to this lime.
- **Hover Lime** (`lime-hover`): primary action hover.
- **Selection Graphite-green** (`selected`): selected pacing rows and success feedback.

### Secondary

- **Graphic Lavender** (`lavender`): typographic posters, the tilted introductory note, and a settings icon. It supplies personality rather than competing with action lime.

### Neutral

- **Deep Graphite** (`canvas`): page background.
- **Panel Graphite** (`panel`): preview and settings containers.
- **Control Graphite** (`control`): unselected option rows.
- **Soft White** (`ink`): principal interface text.
- **Cool Gray** (`muted`): supporting metadata.
- **Structural Graphite** (`line`): recurring panel borders.

**The Action Lime Rule.** Use lime for primary actions, selected controls, and current progress; retain labels and shapes alongside color.

## Typography

**Display Font:** Archivo Variable, sans-serif fallback.

**Body Font:** Manrope Variable, sans-serif fallback.

Both families are self-hosted through Fontsource package imports. There is no distinct mono role.

### Hierarchy

- **Display:** the display token; mobile uses (51px). The brand also uses Archivo.
- **Headline:** the headline token; upload headline reduces to (27px) below (1100px) and (25px) below (700px).
- **Title:** Manrope section headings, reducing to (14px) on mobile.
- **Body:** introductory supporting copy; mobile uses (12px) with line height (1.8).
- **Label:** field names and option titles. Primary actions use the heavier button token.

Poster typography is a graphic treatment, with exaggerated weight and tight line height; its small decorative caption is not a general reading-text role.

**The Two Voices Rule.** Use Archivo for expressive display text and Manrope for functional interface text.

## Layout

The main container is centered at a maximum width of (1500px), with (4%) horizontal padding on desktop and (5%) on mobile. The desktop header is (84px) tall; mobile is (72px). A flexible media panel sits beside a (340px) settings panel with a panel-scale gap. At (1100px) and below, settings narrow to (310px), the gap becomes (18px), and panels use section-scale padding. At (700px) and below, panels stack and retain an (18px) gap.

Media frames use (355px) height, growing to (380px) at (1500px) and above. Mobile video uses (280px). Empty upload artwork is an internal two-column composition, with a minimum mobile height of (330px). The collage is hidden between the (900px) and mobile breakpoints, restored in compact form on mobile, and hidden again at (360px) and below. The introductory note is already hidden by the inherited (950px) breakpoint.

Spacing follows functional groups rather than a strict modular grid. Panel spacing, related-item gaps, and compact option spacing are recurring values in the frontmatter.

## Elevation & Depth

Working surfaces are flat, separated by a subtle one-pixel border and graphite tonal steps. The poster collage alone uses soft shadows: cards use `0 12px 24px #00000030`; the circular film token uses `0 8px 16px #0002`. Tilted graphic planes overlap; form controls remain aligned and unrotated.

**The Working Surface Rule.** Keep working panels flat; reserve soft shadow and rotation for graphic collage elements.

## Shapes

Panels use the panel radius, reduced to the mobile panel radius on small screens. Buttons, option rows, and feedback surfaces share the control radius. Graphic cards and icon tiles use the graphic radius. The preview clips to a rounded frame (14px); the upload target uses (15px). Radio indicators and workflow counters remain circular; the captions switch retains a capsule track.

## Components

### Buttons

Primary actions are lime with dark green text, heavy Manrope labels, and rounded corners. Their desktop padding is the frontmatter value and minimum height is (45px). Hover lightens the fill over (180ms); pressing scales to (.975) over (160ms) with `cubic-bezier(.23,1,.32,1)`. Disabled primary actions use a muted green fill, text, and border rather than overall opacity.

Secondary downloads use a dark green surface, lime text, and a muted green border. Text actions are borderless lime. Keyboard focus on buttons and links uses a lime (3px) outline with (5px) offset.

### Cards / Containers

Media and settings panels share graphite fill, subtle border, panel radius, and panel padding. The upload target has a dashed border and lighter graphite interior. Dragging shifts it toward green and applies the action accent to the border. Graphic collage cards are separate from these functional containers.

### Inputs / Fields

Pacing options are full-width rounded rows with title, description, and a circular radio indicator. Selection uses green-tinted fill and border plus the lime radio. Mobile padding increases vertically to (16px). The captions switch uses a gray track, lime checked track, and moving circular thumb. The underlying file picker is native and opened by the upload button.

Pacing focus uses a lime outline matching the other keyboard states.

### Navigation

Compact Manrope navigation uses muted text, a lime current-page underline, and lime link hover. A pill-shaped local-status badge carries a lime dot on desktop. On mobile the current-page label and local badge are hidden while the repository link remains.

### Preview and Workflow

The same rounded video frame presents original and edited footage with `object-fit: contain`. A lime overlay tag identifies the current version. Three stable workflow positions use numbered circles; completed upload uses a check. Progress, success, and errors include text and inline SVG icons. Error feedback is muted rose with light rose text. The spinner turns over (1.4s) linearly; reduced-motion preference disables transitions and animation.

### Timeline

A graphite inset timeline beneath the preview uses a fine tick ruler, rounded clip bar, and lime playhead. The empty bar is dashed; loaded footage changes it to lavender with a solid border. Tabular time values show current position and duration from the video metadata. A native range input spans the track and seeks the real video in (0.05s) increments; the playhead follows playback time. This is a preview scrubber, not a multi-track editing control. The timeline uses (16px) padding and a (67px) track, reducing to (12px) padding and a (59px) track on mobile. Keyboard focus outlines the track in lime.

### Motion

Motion is an explicit part of this creator workspace. The title reveals with a clipped upward entrance over (600ms); preview and result reveals last (320ms) and (350ms). Main workspace and settings entrances last (650ms) and (800ms). These state and entrance motions share `cubic-bezier(.23,1,.32,1)`.

Decorative poster cards float in (7s) and (6s) loops; the circular token floats over (5s). The local-status dot pulses over (3s). Dragging quiets the collage through scale and opacity while the upload icon bounces. Processing shows an indeterminate lime sweep over (1.6s); this sweep communicates activity, not a measured completion percentage.

Fine-pointer hover shifts action icons, raises pacing rows by (1px), and rotates supporting icons. Reduced-motion preference disables all animation and transitions, including pseudo-elements, and removes press and row-hover transforms.

## Do's and Don'ts

### Do:

- **Do** use lime consistently for actionable and selected states.
- **Do** preserve visible keyboard focus and non-color state labels.
- **Do** keep footage contained without cropping its proportions.
- **Do** distinguish expressive Archivo from functional Manrope.
- **Do** retain rounded panels, circular radio indicators, and switch silhouettes.

### Don't:

- **Don't** inherit the superseded white-and-blue styling from the base stylesheet.
- **Don't** turn tiny decorative captions or metadata into a minimum type standard.
- **Don't** add collage shadows or rotation to ordinary form controls.
- **Don't** make the current page composition mandatory for every future surface.
