# UI, Screens and Design System — Music Workshop: The Symphony of a Silent World

Owner of screen map, navigation, popups, UI tokens, layout, components and the Unity UI plan. 2.5D depth rules for UI are defined here as they apply to 2D interface art; art direction and 3D/2D asset contracts live in `art-assets.md`; motion lives in `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`.

## 1. Screen map and flow

| ID | Screen / overlay | Type | Purpose |
|---|---|---|---|
| `SCR-BOOT-01` | Boot & Loading | System | Publisher/logo card, load check, first save or menu. |
| `SCR-MENU-01` | Main Menu | Screen | Continue, New Game, Save Slots, Extras, Settings, Credits, Quit. |
| `SCR-MENU-02` | Save Select | Screen | Three local slots: Continue, New Game, Load, Delete with confirmation. |
| `SCR-INTRO-01` | Opening Story | Skittable sequence | 45 s wordless/2-line-beat intro establishing Melody, the silence and the workshop. |
| `SCR-MENU-04` | Credits | Screen | Scrolling credits with voice/cast names and licence notices. |
| `SCR-MENU-05` | Extras | Screen | Instrument Gallery, Story Replay, How to Play, Tutorial replay. |
| `SCR-HUB-01` | Workshop Hub | Hub screen | Walk a small side-view workshop: interact with Bench, Satchel, Vault, Cosmetics, Map, Journal. |
| `SCR-HUB-02` | Crafting Bench | Hub popup | Assemble Body + Core + Material + Accent + Tuning; live preview, Test Phrase, save. |
| `SCR-HUB-03` | Satchel & Loadout | Hub popup | Assign 3 Melody slots + 1 Coda slot; save/recall 4 presets; suggested loadout. |
| `SCR-HUB-04` | Instrument Vault | Hub popup | Browse up to 24 designs; rename, preview, assign, Dismantle with refund. |
| `SCR-HUB-05` | Workshop Cosmetics | Hub popup | Six pure-cosmetic restorations bought with Echo Dust; restore states. |
| `SCR-MAP-01` | World Map | Screen | Four regions, 14 story nodes, 6 study nodes, progress, next goal, Workshop return. |
| `SCR-PRE-01` | Pre-Stage Briefing | Popup | Goal, required Verb/Affinity signatures, suggested loadout, Mote slots, first-clear reward, Start/Workshop. |
| `SCR-PLAY-01` | Gameplay HUD | In-stage overlay | Breath, three Melody cards, Coda card/perch status, seals, chain badge, hint/rewind/reset prompts, subtitles. |
| `SCR-PLAY-02` | Pause Menu | Modal | Resume, Rewind 5 s, Reset Room, Hint, Journal, Settings, Return to Workshop, Quit. |
| `SCR-PLAY-04` | Hint Panel (Coda's Nudge) | Modal | Three-tier free hint with highlight; pauses domain tick. |
| `SCR-PLAY-05` | Journal Overlay | Modal overlay | Echo Letters, Living Voices, Story Replay, controls; pauses tick. |
| `SCR-STORY-01` | Dialogue Overlay | In-stage overlay | Two-line skippable story beat with portrait, speaker and Continue. |
| `SCR-COMPLETE-01` | Movement Complete | Results screen | Honest summary: time, Motes, first-clear dust, seals, buttons Continue/Map/Replay. |
| `SCR-COMPLETE-02` | Region Chord Restored | Milestone overlay | Region restoration tableau, Living Voice card where applicable, Continue to workshop. |
| `SCR-FINALE-01` | The Last Score Choice | Choice screen | Two equal ending cards: The Maestro's Cadence / The Open Symphony; confirm; no timer. |
| `SCR-END-01` | Ending & Credits | Ending screen | Ending sequence, ending card, Back to Workshop, See the Other Ending. |
| `SCR-SETTINGS-01` | Settings | Screen / modal | Audio, Video, Gameplay, Accessibility, Controls, Language tabs. |
| `SCR-CONTROLS-01` | Controls & Remapping | Subscreen | Keyboard/gamepad bindings, hold-free toggle, aim-assist level, reset defaults. |
| `SCR-JOURNAL-01` | Journal | Screen | Full-screen Echo Letters, Living Voices, Story Replay, How to Play, instrument stats. |
| `SCR-ERROR-01` | Save Error / Recovery | Modal | Retry, Load Backup, Start New Game; plain language; never raw exception text. |
| `SCR-CONFIRM-01` | Quit / Leave Confirm | Modal | Confirms leaving with unsaved work, quitting, overwriting a slot or deleting a save. |
| `SCR-PLAY-03` | Reset / Rewind Confirm | N/A | No modal: Reset uses a hold-to-confirm ring (`CTRL-09`), Rewind is immediate; a non-blocking toast confirms. |

**Conditional screens — N/A:** Splash is inside Boot; Shop, Purchase/Restore, Ad Offer, Consent/Privacy, Consent Management, Parent Gate, Notification Settings, Daily Reward, Daily Puzzle, Rate Prompt, Analytics settings, Deep-link entry and Offline/Error popup are **N/A — premium offline game with no ads, IAP, accounts, analytics, notifications, external links or daily loop** (`DEC-004`, `DEC-017`, `ASM-022`). Loading is covered by `SCR-BOOT-01` and the stage curtain (`ANM-SCR-007/008`).

**Flow diagram:**

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01] --> MENU[SCR-MENU-01]
  MENU -->|Continue| HUB[SCR-HUB-01]
  MENU -->|New Game| SAVE[SCR-MENU-02]
  MENU -->|Save Slots| SAVE
  MENU -->|Extras| EXTRAS[SCR-MENU-05]
  MENU -->|Settings| SET[SCR-SETTINGS-01]
  MENU -->|Credits| CRED[SCR-MENU-04]
  MENU -->|Quit| QUIT[Quit application]
  SAVE -->|empty slot: New Game| INTRO[SCR-INTRO-01]
  SAVE -->|existing slot: Load| HUB
  SAVE -->|Delete| CONFIRM[SCR-CONFIRM-01]
  INTRO --> HUB
  HUB <--> BENCH[SCR-HUB-02]
  HUB <--> SATCHEL[SCR-HUB-03]
  HUB <--> VAULT[SCR-HUB-04]
  HUB <--> COSM[SCR-HUB-05]
  HUB <--> JOURNAL[SCR-JOURNAL-01]
  HUB --> MAP[SCR-MAP-01]
  MAP --> PRE[SCR-PRE-01]
  PRE -->|Start| LOAD[Loading curtain]
  PRE -->|Workshop| HUB
  LOAD --> PLAY[SCR-PLAY-01]
  PLAY <--> PAUSE[SCR-PLAY-02]
  PLAY <--> STORY[SCR-STORY-01]
  PLAY --> HINT[SCR-PLAY-04]
  PAUSE --> HINT
  PAUSE --> JOVER[SCR-PLAY-05]
  PAUSE --> SET
  PAUSE -->|Return to Workshop| HUB
  PLAY -->|Win predicate| COMP[SCR-COMPLETE-01]
  COMP --> RESULT[SCR-COMPLETE-02 if finale]
  COMP -->|Continue| HUB
  COMP -->|Map| MAP
  COMP -->|Replay| LOAD
  RESULT --> HUB
  PLAY -->|Crown at LVL-04-02| CHOICE[SCR-FINALE-01]
  CHOICE -->|Confirm A/B| LOAD
  PLAY -->|Finale complete| END[SCR-END-01]
  END -->|Back to Workshop| HUB
  END -->|See Other Ending| PRE
  SET --> CTRL[SCR-CONTROLS-01]
  HUB -->|Quit| MENU
  PAUSE -->|Quit| CONFIRM
```

**Back / Escape behavior:** Escape/B closes the top popup first, then moves to its parent screen; in gameplay Escape/Start opens Pause and never discards progress immediately. On a save slot with existing progress, Delete or New Game opens `SCR-CONFIRM-01`. Quit from Pause autosaves first; Quit from the menu goes to `SCR-MENU-01`; Quit to desktop from the main menu uses `SCR-CONFIRM-01`. There are no Android back, browser, purchase, consent, parent-gate, notification or deep-link paths at launch (`N/A — PC/Steam Deck offline`). **Window focus loss** auto-opens `SCR-PLAY-02` (Pause), stops the domain tick, ducks audio and resumes cleanly on focus regain.

## 2. System UI rules

- **Main menu:** four primary actions maximum in the lower half: **Continue** (largest), **New Game**, **Save Slots**, **Extras**; secondary row: Settings, Credits, Quit. A visible progress card shows the current region, next stage and Motes; no daily reward, timer, badge pressure or purchase surface.
- **Back / navigation:** stack-based (`SYS-008`); Back closes the top modal first; gameplay Back opens Pause; no modal can trap focus; focus returns to the element that opened the popup.
- **Rapid taps:** all navigation and confirm buttons debounce for **300 ms** after activation; reward claims and stage-complete Continue are idempotent; double-click on Assemble cannot create two instruments; double-click on Purchase/Cosmetic cannot double-spend.
- **Lifecycle:** focus loss pauses the domain tick and audio, with state preserved; app kill resumes from the last Chord Seal checkpoint; no timed content advances while paused or unfocused. Steam Deck suspend/resume is tested.
- **Popups:** one modal at a time; toasts never block input and auto-dismiss after 3.0 s (static in reduced motion), with an accessible announcement. Offline/error: `SCR-ERROR-01` uses plain language with Retry, Load Backup and Start New Game, never raw codes.
- **No rate prompt, ad offers, consent, purchase or parent gate** exist (N/A by design). A static support/credits line in Credits has no external link that opens a browser without an explicit click, and no such link exists at launch.

## 3. Visual identity and the 2.5D UI look

**Five reference adjectives:** handcrafted, tactile, warm, clockwork, storybook. **Mood board in six word-pictures:** (1) a brass-and-teal music box open on a workbench, keys catching a top-left lamp; (2) a pop-up book village of cream paper, mint foliage and tiny brass hinges; (3) a starry observatory with an aurora spilling through a round skylight; (4) a warm forge with blue-grey iron and orange sparks seen through a magnifying lens; (5) a violet misty gorge crossed by two glowing tuning-fork towers; (6) a child's hand-drawn kite soaring over a paper hill, red thread trailing. Shape language: round-bodied characters, chamfered brass corners, leaf/spiral/petal/gear motifs; 4 px outer contour on UI, 2 px inner highlight line; never flat unshaded rectangles in final UI.

**Scope of the 2.5D look system:** gameplay uses real 3D meshes on a plane (see `art-assets.md`); **all UI, cards, buttons, panels, icons, HUD, popups and map nodes are 2D art designed to read as soft, physical, touchable depth** using the exact rules below. Background layers are painted 2D cards placed at depth in the 3D world and share the same palette and lighting direction.

| Rule | Exact specification |
|---|---|
| Faux lighting | One fixed light direction: **top-left at 45°**. Every button, panel, card, chip and icon has a lit top-left highlight (`#FFF6DF` at 55% for parchment; `#7FE3D4` at 28% for dark surfaces) and a shaded bottom-right edge (`#7A5A32` at 35% for parchment; `#050B10` at 45% for dark). |
| Bevels and extrusion | Elevation 0 (HUD chips, small icons): 4 px bevel. Elevation 1 (buttons, list cards, tabs): 8 px bevel. Elevation 2 (panels, popups, results): 12 px bevel. Elevation 3 (toasts, tooltips): 6 px bevel with a thin rim. Top highlight 2 px; bottom lip 3 px darker. |
| Layered depth | Every UI sprite is built from 3–4 layers: (1) soft drop shadow, (2) body gradient, (3) top-left highlight/inner detail, (4) optional rim light. |
| Soft drop shadows | Elevation 0: `0 4px 8px rgba(19,32,43,.25)`; Elevation 1: `0 8px 16px rgba(19,32,43,.30)`; Elevation 2: `0 16px 32px rgba(19,32,43,.38)`; Elevation 3: `0 6px 18px rgba(19,32,43,.35)`. Light from top-left, so shadows offset down-right. |
| Gradients and gloss | 3-stop vertical gradient: parchment `#FBF1DC → #F4E6CC → #E7D2AE`; dark ink `#243947 → #1D2E3A → #13202B`; brass button `#F0C36A → #D9A441 → #B77A22`; teal button `#3FA99D → #2A8C82 → #1F6F67`. Soft specular strip on top 30%; inner glow on focused/selected elements only. |
| Ink and outline | Outer contour 4 px `#13202B` with rounded joins on cards/buttons/panels; inner contour 2 px `#FFF6DF` at 35% on top-left; icons use 3 px `#13202B` contour and a light inner symbol. |
| Perspective cues | Cards and popup headers have a subtle 3/4 top face: top face 9% taller than the bottom lip; pressed buttons tilt 2° toward the press and travel down by the bevel height. Level-map nodes are squashed 6% vertically like game tokens. |
| Texture and material | Parchment gets 4% paper grain; brass gets a 2-stop glossy highlight and tiny rivet at corners; teal enamel gets a soft inner glow; dark panels get faint blueprint grid lines at 5% opacity. No flat solid fills on large surfaces. |
| Parallax and atmosphere | Workshop and region backdrops have at least 3 depth layers (far, mid, near) plus a foreground layer; UI itself does not parallax except the map's decorative backdrop at 0.15× pointer offset (0 in reduced motion). |
| Pressed / raised feel | Button press: 70 ms down by exact bevel height (8 px for elevation 1), shadow shrinks by 50%, highlight dims 30%; release: 160 ms spring-back with 1.03 overshoot (overshoot removed in reduced motion). |
| UI depth stack | Elevation 0 HUD; Elevation 1 in-screen cards/buttons; Elevation 2 panels/modals/popups; Elevation 3 toasts/tooltips above all. No popup below a panel; no toast blocks input. |
| Consistency guard | Every UI asset prompt repeats: top-left 45° light, 4 px ink outline, bevel height, 3-stop palette gradient, soft shadow, parchment/ink palette, no baked text, 2D art (not a 3D render). |
| Accessibility guard | High Contrast mode removes gradients/gloss/texture, uses 3 px outlines, white/black/yellow/cyan tokens and flat focus rings; reduced motion removes shimmer/bounce/overshoot and replaces with static outline/colour; no text is baked into images. |

## 4. Colour tokens

| Token | Hex | Use | Contrast on its intended pair |
|---|---|---|---|
| `bg-ink` | `#13202B` | Stage/room dark backdrop, modal scrim base | With `text-on-dark` **13.42:1** |
| `bg-deep` | `#0B141B` | Deep gradient stop, letterbox | With `text-on-dark` 16.3:1 (computed from luminance) |
| `surface` | `#F4E6CC` | Parchment cards, panels | With `text-primary` **11.88:1** |
| `surface-raised` | `#FBF1DC` | Raised card top, inputs | With `text-primary` **13.05:1** |
| `surface-dark` | `#1D2E3A` | Dark HUD chips, popup header | With `text-on-dark` 11.9:1 |
| `text-primary` | `#1E2A33` | Body text on parchment | On `surface` **11.88:1**; on raised **13.05:1** |
| `text-secondary` | `#4B5A63` | Secondary text on parchment | On `surface` **5.79:1** |
| `text-on-dark` | `#F4E6CC` | Body text on ink/dark | On `bg-ink` **13.42:1** |
| `text-on-dark-muted` | `#B8C4C9` | Captions on dark | On `bg-ink` **9.28:1** |
| `accent-teal` | `#2A8C82` | Primary teal fill, focus/selected fill (not body text) | On `surface` 3.29:1 (essential UI ≥3:1 pass; use `accent-teal-text` for text) |
| `accent-teal-text` | `#1F6F67` | Teal text, links, labels on parchment | On `surface` **4.83:1** |
| `accent-brass-bright` | `#E0A63C` | Brass accent on dark, highlights | On `bg-ink` **7.63:1** |
| `accent-brass-text` | `#8A5A14` | Brass text/icons on parchment | On `surface` **4.79:1**; on raised **5.27:1** |
| `accent-coral` | `#C9553D` | Coral fill, Pulse icons, selected ending accents | On `surface` 3.7:1 (icon/large UI only; use `text-error` for text) |
| `accent-plum` | `#6B4A8C` | Resonance icons, endings card B | On `surface` **5.71:1** |
| `success` | `#2E6B3A` | Success text/labels | On `surface` **5.19:1** |
| `warning` | `#8A4F0C` | Warning text/labels | On `surface` **5.32:1** |
| `error` | `#B03A2E` | Error text/labels | On `surface` **4.88:1** |
| `disabled` | `#8C8C84` | Disabled fills | Exempt from text contrast; paired with `text-secondary` "Disabled" label |
| `focus-ring` | `#FFD166` | Outer focus ring 3 px, always paired with 3 px `#13202B` inner outline | On `bg-ink` **11.48:1**; on `surface-dark` **9.68:1**; ink inner outline keeps it visible on parchment |
| `selected` | `#2A8C82` + `#FFE08A` border | Selected card/tab | Border + check icon + "Selected" label, never colour alone |
| `pressed` | `#1F6F67` (teal) / `#B77A22` (brass) | Pressed button body | Bevel travel + sound |
| `verb-gust` | `#2F7C98` | Gust ribbons/icons | Icon has 3 px ink contour + spiral shape; non-text ≥3:1 |
| `verb-resonance` | `#6B4A8C` | Resonance rings/icons | Tuning-fork shape + inner light symbol |
| `verb-pulse` | `#B84F3A` | Pulse rings/icons | Concentric-circles shape |
| `verb-bloom` | `#4F7A3A` | Bloom petals/icons | Five-petal flower shape |
| `aff-verdant` | `#4F7A3A` | Verdant leaf | Leaf icon + dot pattern |
| `aff-clockwork` | `#8A5A14` | Clockwork gear | Gear icon + chevron pattern |
| `aff-memory` | `#2F6F9E` | Memory quartz | Diamond icon + diamond pattern |
| `aff-heart` | `#B84F3A` | Heart knot | Knot icon + wave pattern |
| Reward combo | `#2A8C82`, `#D9A441`, `#E07A5F`, `#FFC857` | Reserved for `DM` reward hits only | See `reward-map.md` §1; never resting UI |

**Colourblind-safe variant:** a toggle (`Colourblind-safe palette`, default Off, with live preview) shifts Verb/Affinity fills to the Okabe-Ito-safe set `#0072B2` (Gust), `#CC79A7` (Resonance), `#D55E00` (Pulse), `#009E73` (Bloom), plus high-contrast luminance differences; **every** Verb and Affinity also carries its unique shape, icon and line pattern so colour is never the only signal. The High Contrast mode swaps surfaces to `#000000` / `#FFFFFF`, text to `#000000` / `#FFFFFF`, accents to `#FFD400`, `#00E5FF`, `#FF6B6B` (ratios 14.67:1, 13.65:1, 7.57:1 on black), removes gradients, gloss and paper grain, and thickens outlines to 3 px.

## 5. Typography

| Role | Family | Licence | Fallback | Size / line height at 1080p (100%) | 150% behaviour |
|---|---|---|---|---|---|
| Display / titles | **Fraunces** (variable, softened axis) | SIL Open Font License 1.1 (Google Fonts) | Georgia, "Times New Roman", serif | 56 px / 64 px; H1 40/48; H2 28/36 | Scales to 84 px; title wraps to two lines; container grows |
| Body / UI | **Atkinson Hyperlegible** | SIL Open Font License 1.1 (Braille Institute) | Verdana, Tahoma, sans-serif | Body 22/32; Caption 18/26 (minimum); Button 22/28; Number 28/34 | Body to 33/48; Caption to 27/38; rows wrap and scroll; no action hidden |
| Handwritten note accent | N/A — use Fraunces italic | Same as Display | Georgia italic | Note 20/30 | Scales with body |

No text is baked into images; every label, button, plaque, dialogue and sign is a localisation key rendered by TextMeshPro. Fonts cover Latin Extended for future European languages; English launch requires Basic Latin + punctuation; fallback chain covers missing glyphs. Body text is never below 18 px at 100%; 150% is a layout-tested mode, not a scale transform. Letter spacing 0–+2%; digits use tabular figures for counts; plural rules use ICU-style plural strings (Unity Localization smart strings). No RTL languages at launch; mirroring readiness is deferred (no RTL language in `OQ-007` default).

## 6. Layout and resolution

- **Reference resolution:** 1920×1080 landscape, CanvasScaler Scale With Screen Size, reference 1920×1080, match 0.5; 16:9, 16:10 and 21:9 supported; 4:3 and narrower letterboxed (not a launch target). Minimum 1280×720; Steam Deck 1280×800.
- **Safe areas:** 48 px side margin at 1080p (3% of width), 32 px top/bottom; HUD corners keep 64 px from edges; interactive content stays within the central 92% safe frame; ultrawide adds backdrop, not extra HUD reach.
- **Grid and spacing:** 8 px base; tokens 4, 8, 12, 16, 24, 32, 48, 64 px. Cards use 16 px padding; panel 24 px padding; button height 64 px (72 px primary), icon 28 px, touch/click target ≥ 48×48 px and ≥ 48 px spacing; gamepad focus ring 3 px + 3 px gap.
- **Layout test matrix:** 1920×1080 (16:9 reference), 2560×1440 (16:9), 1280×720 (16:9 minimum), 1280×800 (16:10 Steam Deck), 2560×1080 (21:9 ultrawide), 3440×1440 (21:9), each at 100% and 150% text; plus pseudo-localisation at 140% string length and long player-renamed instrument names (24 characters).
- **Screen zones:** HUD top-left = three instrument cards + Coda card; top-center = seals and chain; top-right = pause/hint/rewind/reset; bottom-center = subtitles and time-window notice; bottom-right = contextual Interact prompt. Modal dim is `rgba(11,20,27,.62)` behind Elevation 2; toasts top-center below the seal strip.

## 7. Components

| Component | Size / anatomy | States and exact behavior | ANM IDs | SFX IDs |
|---|---|---|---|---|
| Primary button | 360×72 px, bevel 8, radius 14, label centred | Default (brass/teal gradient), Focused (ring + 1.02), Pressed (70 ms down 8 px), Released (160 ms spring 1.03), Disabled (flat muted + label), Loading (spinner + "Working") | `ANM-UI-001`–`005` | `SFX-UI-001` confirm, `SFX-UI-002` back, `SFX-UI-003` focus, `SFX-UI-004` disabled |
| Secondary button | 280×64 px, bevel 8, parchment | Same states as primary, lower fill | `ANM-UI-001`–`005` | `SFX-UI-001`/`003` |
| Icon button | 56×56 px, bevel 4 | Default, Focused, Pressed, Disabled, Tooltip on focus | `ANM-UI-001`–`005`, `ANM-UI-012` | `SFX-UI-003` |
| Toggle | 84×40 px track, 32 px knob | Off/On, Focused, Pressed, Disabled; knob slides 120 ms, label "On/Off" | `ANM-UI-007` | `SFX-UI-005` toggle |
| Slider | 360×24 px track, 28 px thumb | Default, Dragging, Focused, Disabled; steps announced ("Vol 70%") | `ANM-UI-013` | `SFX-UI-003` |
| Tab | 200×56 px, underline | Default, Selected (teal underline + check), Focused, Disabled | `ANM-UI-008` | `SFX-UI-006` tab |
| Card (instrument / stage / ending) | 320×420 px, bevel 8, radius 18 | Default, Hover/Focused lift 4 px, Selected (border + check + "Selected"), Locked (silhouette + reason), Empty (dashed socket + "Empty") | `ANM-UI-009`, `ANM-UI-006` | `SFX-UI-007` select |
| Modal / panel | 960×720 typical, bevel 12, radius 22 | Open, Closing, Scrollable, Disabled content, Error banner | `ANM-UI-010`/`011`, `ANM-SCR-005`/`006` | `SFX-UI-008` open, `SFX-UI-002` close |
| Toast | 520×64 px, bevel 6 | Info, Success, Hint; auto-dismiss 3.0 s; pauses on focus; never blocks input | `ANM-UI-012` | `SFX-UI-009` toast |
| Progress bar | 320×16 px, bevel 2 | Determinate only; text "2/3" always present; no fake fill | `ANM-UI-014` | `SFX-UI-006` |
| Star / Mote row | 3 icons 32 px | Empty, Filled, Newly filled; label "Echo Motes 2/3" | `ANM-UI-015` | `SFX-RWD-003` |
| Echo Dust chip | 160×44 px, bevel 4 | Default, Gaining (count up), Spending (count down), Insufficient (red text + "Need 20 more") | `ANM-UI-015`, `ANM-UI-016` | `SFX-UI-012` gain, `SFX-UI-012` spend |
| Seal chip | 44×44 px, bevel 4 | Dormant, Active (ring), Latched (filled + check); tooltip names links | `ANM-UI-016`? No — use `ANM-FX-005` | `SFX-RWD-008` |
| Level node (map) | 96×96 px token | Locked, Available, Current (pulse ring), Complete (chord ribbon), Study (diamond) | `ANM-UI-018`? Use `ANM-UI-009`/`ANM-UI-006` and `ANM-FX-007` for restoration | `SFX-UI-007` |
| List item | 640×64 px | Default, Focused, Selected, Disabled, Locked | `ANM-UI-009` | `SFX-UI-003` |
| Confirmation dialog | 640×320 px modal | Confirm/Cancel; default focus Cancel for destructive actions; Enter confirms focused button | `ANM-SCR-005`/`006` | `SFX-UI-008` |
| Socket (bench) | 128×128 px | Empty (dashed), Filled, Hover valid (teal ring), Hover invalid (coral ring + reason), Locked | `ANM-UI-019` | `SFX-UI-019` snap |
| Instrument preview | 480×480 px viewport | Idle turntable (slow 20 s turn, can pause), Test Phrase pulse, New part highlight | `ANM-UI-018`, `ANM-UI-020` | `SFX-INS-*` |
| Hint tier dots | 3 dots 16 px | Filled by tier, Focused; text label "Nudge / Point / Plan" | `ANM-UI-008` | `SFX-UI-006` |
| Loading spinner | 48 px brass gear | Loop 1.2 s; static gear + "Loading" in reduced motion | `ANM-UI-014`? Use `ANM-UI-001` for ambient; spinner source-only | `N/A — silent` |

No purchase, consent, parent-gate, ad or currency-purchase components exist.

## 8. Icon and asset inventory (UI subset)

Full asset contracts, sizes, prompts and acceptance checks live in `art-assets.md`, `data/asset-register.csv` and `asset-engine.md`. This table lists UI families and their IDs; all icons are vector-source PNG atlases with 3 px ink contour and 2.5D look rules.

| Asset ID | Name | Type | Size (px) / format | States / variants | Atlas | Notes |
|---|---|---|---|---|---|---|
| `AST-UI-001` | Primary button (parchment/brass) | UI 9-slice | 512×256 PNG, alpha, 9-slice 96 px | default, focused, pressed, disabled | `UI_Atlas_01` | Bevel 8, outline 4; text separate |
| `AST-UI-002` | Secondary button (parchment) | UI 9-slice | 512×256 PNG, alpha | default, focused, pressed, disabled | `UI_Atlas_01` | Bevel 8 |
| `AST-UI-003` | Icon button frame | UI 9-slice | 128×128 PNG | default, focused, pressed, disabled | `UI_Atlas_01` | Bevel 4 |
| `AST-UI-004` | Toggle track + knob | UI sprite | 256×128 PNG | off, on, focused, disabled | `UI_Atlas_01` | Knob separate `AST-UI-004-knob` |
| `AST-UI-005` | Slider track + thumb | UI sprite | 512×96 PNG | default, focused, disabled | `UI_Atlas_01` | Thumb separate |
| `AST-UI-006` | Tab | UI 9-slice | 512×128 PNG | default, selected, focused, disabled | `UI_Atlas_01` | |
| `AST-UI-007` | Parchment card frame | UI 9-slice | 512×640 PNG | default, selected, locked, empty | `UI_Atlas_02` | 4 px outline, elevation 1 |
| `AST-UI-008` | Dark HUD chip | UI 9-slice | 256×128 PNG | default, warning, success | `UI_Atlas_02` | Elevation 0 |
| `AST-UI-009` | Modal panel (parchment) | UI 9-slice | 768×768 PNG | default, dark header, error | `UI_Atlas_02` | Elevation 2 |
| `AST-UI-010` | Modal panel (dark ink) | UI 9-slice | 768×768 PNG | default, selected | `UI_Atlas_02` | For pause/hint |
| `AST-UI-011` | Toast frame | UI 9-slice | 512×128 PNG | info, success, hint | `UI_Atlas_02` | Elevation 3 |
| `AST-UI-012` | Seal chip | UI sprite | 128×128 PNG | dormant, active, latched | `UI_Atlas_03` | 3 states |
| `AST-UI-013` | Mote icon | UI sprite | 96×96 PNG ×3 | empty, filled, new | `UI_Atlas_03` | |
| `AST-UI-014` | Echo Dust chip | UI 9-slice | 256×96 PNG + dust icon | default, gain, spend, insufficient | `UI_Atlas_03` | |
| `AST-UI-015` | Verb icons | UI icon set | 128×128 PNG ×4 | Gust, Resonance, Pulse, Bloom | `UI_Icons_01` | Distinct silhouettes + patterns |
| `AST-UI-016` | Affinity icons | UI icon set | 128×128 PNG ×4 | Verdant, Clockwork, Memory, Heart | `UI_Icons_01` | Distinct silhouettes + patterns |
| `AST-UI-017` | Breath pip | UI sprite | 64×64 PNG ×3 | full, empty, refilling | `UI_Icons_01` | Musical-note shape |
| `AST-UI-018` | Part icons | UI icon set | 128×128 PNG ×24 | 4 bodies, 12 cores, 4 materials, 4 accents | `UI_Icons_02` | One per part family |
| `AST-UI-019` | Menu / HUD icons | UI icon set | 96×96 PNG ×16 | play, settings, journal, map, hint, rewind, reset, pause, lock, check, arrow, info, credits, back, music, accessibility | `UI_Icons_02` | 3 px contour |
| `AST-UI-020` | Level-map node | UI token | 192×192 PNG ×4 | locked, available, current, complete; study diamond variants | `UI_Map_01` | Token with top-light bevel |
| `AST-UI-021` | Chord ribbon | UI progress sprite | 1024×256 PNG | dormant, restored | `UI_Map_01` | Map region ribbon |
| `AST-UI-022` | Instrument Gallery cards | UI card set | 384×512 PNG ×8 | 4 bodies × 2 variants | `UI_Atlas_02` | Generic silhouettes only |
| `AST-UI-023` | Dialogue box + portrait frame | UI 9-slice | 1024×320 PNG | default, skip-hover | `UI_Atlas_02` | Portrait in separate `AST-UI-024` |
| `AST-UI-024` | Portrait frame | UI 9-slice | 256×256 PNG | default, speaking | `UI_Atlas_02` | |
| `AST-UI-025` | Ending cards | UI card set | 640×800 PNG ×2 | Cadence (amber), Open (teal-gold) | `UI_Atlas_03` | Text separate |
| `AST-UI-026` | Focus ring | UI sprite | 128×128 PNG 9-slice | default | `UI_Atlas_01` | 3 px `#FFD166` + ink outline |
| `AST-UI-027` | Pointer / cursor | UI sprite | 48×48 PNG | default, interact, play | `UI_Atlas_01` | Ink + parchment |
| `AST-UI-028` | Logo & title lockup | UI / store | 1600×900 PNG + 512×512 icon | light, dark, transparent | `UI_Brand` | Title lettering visual only; localised title text can overlay |
| `AST-UI-029` | Loading gear spinner | UI sprite sheet | 8 frames × 128×128 | loop | `UI_Atlas_01` | Source-only / procedural option |
| `AST-UI-030` | Map backdrop (parchment valley) | UI backdrop | 2560×1440 PNG | one | `UI_Map_01` | 2.5D paper diorama, no text |

Fonts (`AST-FONT-001` Fraunces, `AST-FONT-002` Atkinson Hyperlegible) are source-only licensed assets and appear in the source-only table of `asset-engine.md`.

**Naming convention:** `ui_<family>_<element>_<variant>` for files, asset IDs `AST-UI-<NNN>` with state suffixes in `asset-engine.md`. **Atlas plan:** UI atlases max 2048×2048, 8 px padding, BC7/compressed on PC, mipmaps off for UI, no alpha bleeding; icons in 1024×1024 atlases per family. **Placeholder policy:** prototype uses `TEMP-ASSET-001`–`012`; any `TEMP-ASSET` in a build is a release defect. **Source/import:** SVG/Figma or layered PSD source kept for every 9-slice; import as Sprite (Single) with 9-slice borders recorded in `art-assets.md`, sRGB, crisp, bilinear, no mipmaps.

## 9. Unity scene and prefab plan

**Scenes:** `Boot` (SYS-001/007/008 bootstrap, splash, load check), `MainMenu` (menu, save select, intro, extras, credits, settings), `Workshop` (3D hub + all bench/Satchel/Vault/cosmetics UI), `WorldMap` (map + briefing + Journal full-screen), `Stage_REG01`–`Stage_REG04` (one environment scene per region, stage data loaded per `LVL-*`), `Persistent` (loaded fully first: systems, audio, UI canvas). Loading is additive: unload previous stage, load region scene + stage data, keep Persistent/UI. No addressable remote content; Addressables groups by region, UI, audio, VFX and characters, unloaded with the stage.

**Prefabs:** `PF_UI_Canvas` (screen-space overlay, CanvasScaler 1920×1080 match 0.5, safe-area root), `PF_UI_ButtonPrimary`, `PF_UI_ButtonSecondary`, `PF_UI_IconButton`, `PF_UI_Toggle`, `PF_UI_Slider`, `PF_UI_Tab`, `PF_UI_Card`, `PF_UI_Modal`, `PF_UI_Toast`, `PF_UI_Tooltip`, `PF_UI_Socket`, `PF_UI_InstrumentPreview`, `PF_HUD_Root`, `PF_HUD_InstrumentCard` (×3), `PF_HUD_CodaCard`, `PF_HUD_SealRow`, `PF_STAGE_Panel` (ground/walls/ladders), `PF_STAGE_Object` (per object type, 29 prefabs), `PF_STAGE_PlayPad`, `PF_STAGE_Crown`, `PF_CH_Melody`, `PF_CH_Coda`, `PF_CH_NPC_*`, `PF_CAM_StageFollow`, `PF_AUDIO_SourcePool`, `PF_VFX_*`.

**Canvas structure:** one Canvas per scene (Screen Space – Overlay), sorting order per scene; modal scrim and modals are children of the same Canvas with explicit sort order: HUD 10, panels 20, modals 30, toasts 50, tooltips 60. Pause/hint modals block input via a full-screen transparent raycast target; toasts do not. UI navigation stack in `SYS-008` maps to prefab groups; back pops the top modal; focus is restored to the opener.

**Layer hierarchy:** backdrops at Z = +20 (far, parallax 0.15), +12 (mid, 0.40), +6 (near, 0.80); gameplay plane Z = 0; foreground cards at Z = −3.5 (parallax 1.20); 3D URP camera at Z ≈ −12.0. Sorting in 3D is by depth; painted cards use transparent/alpha-tested materials. Particles are in a pooled world-space layer; UI particles are in a Canvas overlay layer. Pause stops all ambient motion updates; modals dim the world by 62% and pause world animation.

**Folder structure:** `Assets/Scripts/Domain`, `Application`, `Presentation`, `Infrastructure`, `Content`, `Editor`, `Tests/EditMode`, `Tests/PlayMode`; `Assets/Art/{UI,Characters,Instruments,Environments,Objects,VFX}`; `Assets/Audio/{Music,SFX,InstrumentLayers,Ambience}`; `Assets/Data/{Parts,Stages,Regions,Letters}`; `Assets/Scenes`; `Assets/Prefabs`; `Assets/Localization`; `Assets/Addressables`; `Assets/ThirdParty` (licence-logged only). Addressable groups: `ui-core`, `ui-map`, `region-01`–`region-04`, `workshop`, `characters`, `audio-music`, `audio-sfx`; unload per stage except `ui-core`, `audio-music` bases and Persistent.

## 10. Screen specifications

Format: each screen is a compact field table. "Analytics" is **N/A — no runtime analytics** on every screen (`ASM-022`, DEC-017); it is still listed per screen for completeness. Sounds reference `animation-audio.md`; animations reference `ANM-UI-*` / `ANM-SCR-*` shared IDs. Visual text is a localisation key; the "Elements" column names the screen's interactive and read-only elements with their asset IDs.

### 10.1 `SCR-BOOT-01` — Boot & Loading

| Field | Content |
|---|---|
| Purpose | Show a brief studio/engine card, verify save integrity, load Persistent systems, route to menu or first-run save select. |
| Requirement IDs | `REQ-015`, `REQ-019`, `REQ-020` |
| Preconditions | Application start. |
| Layout | Full-screen `bg-ink`; centred logo `AST-UI-028`; 48 px brass gear spinner below; bottom strip "Checking save…" / "Loading…"; no skip needed (≤2.5 s typical). |
| Elements | Logo, spinner, status text (`ui/boot.loading`, `ui/boot.checking`), version/build text (hidden in non-dev), Error route to `SCR-ERROR-01`. |
| States | Checking, Loading, FirstRun, Ready, Error, SlowLoad (>5 s shows "Still loading — almost there"). |
| Actions | None during load; Retry in Error. |
| Animations | In `ANM-SCR-001`; spinner `ANM-UI-001`; out curtain. |
| Sounds | `SFX-UI-017` soft boot chime; no music until Ready. |
| Back behaviour | Esc/Alt+F4 quits application with a plain confirm if a save write is in progress. |
| Edge cases | Corrupt save → `SCR-ERROR-01`; no save directory → create atomically; storage read-only → Error with Retry/Continue without saving? No — require a writable save location for progress, show plain message and Retry. |
| Accessibility | Static gear + status text with reduced motion; status announced to screen reader; no flashing; 150% text wrap. |
| Analytics | N/A — no runtime analytics. |

### 10.2 `SCR-MENU-01` — Main Menu

| Field | Content |
|---|---|
| Purpose | Continue the current save, start/choose a save, access extras/settings/credits, or quit. |
| Requirement IDs | `REQ-015`, `REQ-017`, `REQ-018`, `REQ-020` |
| Preconditions | Boot ready. |
| Layout | 16:9 diorama: workshop window with warm lamp and moving gears as the backdrop (`AST-ENV-WKS`), title lockup top-left; progress card lower-left; 4 primary buttons stacked lower-left/centre (Continue 360×72, New Game, Save Slots, Extras 360×64); secondary row bottom-right (Settings, Credits, Quit); version text bottom-left. |
| Elements | `BTN-Continue`, `BTN-NewGame`, `BTN-Saves`, `BTN-Extras`, `BTN-Settings`, `BTN-Credits`, `BTN-Quit`, progress card (`AST-UI-007`) with region name, next stage, Mote count; logo `AST-UI-028`; background layers `AST-ENV-WKS-FAR/MID/NEAR/FG`. |
| States | FirstRun (Continue disabled, New Game primary), HasSave (Continue primary + "Slot 1 — Region 2, LVL-02-03"), AllSlotsFull, Loading. |
| Actions | Continue → `SCR-HUB-01`; New Game → `SCR-MENU-02`; Save Slots → `SCR-MENU-02`; Extras → `SCR-MENU-05`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-MENU-04`; Quit → `SCR-CONFIRM-01` → exit. |
| Animations | `ANM-SCR-002` in, `ANM-SCR-003` out, button `ANM-UI-001`–`005`, gear idle `ANM-UI-001`, logo shimmer. |
| Sounds | `MUS-001` menu base; `SFX-UI-001`/`002`/`003`. |
| Back behaviour | B/Esc on main menu → Quit confirm; no hidden screen. |
| Edge cases | Rapid Continue double click debounced 300 ms; no save → Continue disabled with focus on New Game; 24-char slot name wraps; ultrawide extends backdrop. |
| Accessibility | Keyboard/gamepad focus starts on Continue; labels include slot/region; 150% text reflows buttons to 72 px height; reduced motion static backdrop; sound-off unaffected. |
| Analytics | N/A — no runtime analytics. |

### 10.3 `SCR-MENU-02` — Save Select

| Field | Content |
|---|---|
| Purpose | Choose one of three local save slots to continue, start a new game, or delete. |
| Requirement IDs | `REQ-015`, `REQ-020` |
| Preconditions | From Main Menu. |
| Layout | Title "Choose a Save"; three 360×420 cards centered in a row; each shows slot number, region/stage, play time, Echo Motes x/42, Living Voices x/4, last-played local date, and a primary action. Bottom row: Back. |
| Elements | `CARD-Slot-1..3` (`AST-UI-007`), `BTN-Continue`/`BTN-NewGame`/`BTN-Delete` per card, `BTN-Back`. |
| States | Empty (New Game), Existing (Continue + Delete), Corrupt (Recover Backup), Selected, ConfirmPending. |
| Actions | Continue → load slot → `SCR-HUB-01`; New Game on empty → create slot → `SCR-INTRO-01`; New Game on existing → `SCR-CONFIRM-01` → overwrite; Delete → `SCR-CONFIRM-01`; Back → `SCR-MENU-01`. |
| Animations | `ANM-SCR-002`, card select `ANM-UI-009`, confirm modal `ANM-SCR-005`. |
| Sounds | `MUS-001` continues; `SFX-UI-001`/`002`/`007`. |
| Back behaviour | Esc/B → `SCR-MENU-01`. |
| Edge cases | All three slots full → New Game starts replace confirm; rapid clicks debounced; corrupt slot shows "Backup available" instead of raw errors. |
| Accessibility | Slot cards are a single focus stop with labelled action buttons; 150% card height grows and scrolls; keyboard focus order left-to-right then Back. |
| Analytics | N/A — no runtime analytics. |

### 10.4 `SCR-INTRO-01` — Opening Story

| Field | Content |
|---|---|
| Purpose | Establish the silent world, Melody, Coda and the workshop in 45 seconds; skippable at any time. |
| Requirement IDs | `REQ-011`, `REQ-015`, `REQ-023` |
| Preconditions | New Game on an empty or confirmed-overwrite slot. |
| Layout | Letterboxed 2.5D/3D tableau: silent clockwork town (far/mid/near), Melody walking to the workshop door, Coda waking on a shelf; subtitle box bottom-center; Skip button top-right; progress dots 1–4. |
| Elements | 4 shots: town, Melody at door, workshop interior, flute on bench; `SCR-STORY-01`-style dialogue lines `STB-001`–`STB-003`; `BTN-Skip`; `BTN-Continue` appears on final frame. |
| States | Playing, Paused (focus loss), Skipped, Complete. |
| Actions | Skip → confirm? No confirm; jump directly to `SCR-HUB-01` with beats marked seen; Continue/Space/Enter → skip/advance when final frame; Settings shortcut hidden to keep cinematic clean. |
| Animations | `ANM-SCR-007`/`008` curtain, camera drift `ANM-SCR-012`, character `ANM-CH-001`, `ANM-CH-011`. |
| Sounds | `MUS-001` sparse opening phrase → `MUS-002` on workshop reveal; `SFX-CH-001`, `SFX-CH-007`. |
| Back behaviour | Esc = Skip (never blocks); returns only to Hub, never loses the new save. |
| Edge cases | Focus loss pauses; reduced motion uses static tableau per shot; sound-off shows captions and a "sound: silent town" caption. |
| Accessibility | Subtitles 2 lines, speaker labels, Skip 48 px+, no flashing; audio-described caption line `caption/intro.N`. |
| Analytics | N/A — no runtime analytics. |

### 10.5 `SCR-MENU-04` — Credits

| Field | Content |
|---|---|
| Purpose | Credit the team, composer, fonts, tools and living-voice cast; show licence notices. |
| Requirement IDs | `REQ-015`, `REQ-028` |
| Preconditions | From Main Menu. |
| Layout | Dark ink panel 960×720 centred, scroll view of sections: WaterWheel team, cast, music, fonts (with OFL notice), tools, special thanks; Back button fixed bottom. |
| Elements | `SCR-CreditsList`, `BTN-Back`, `AST-UI-009` panel. |
| States | Scrolling top→bottom, at end Back highlighted. |
| Actions | Scroll (wheel/stick), Page Up/Down, Back → `SCR-MENU-01`. |
| Animations | `ANM-SCR-011` slow scroll (static list in reduced motion), panel open. |
| Sounds | `MUS-001` low; `SFX-UI-002`. |
| Back behaviour | Esc/B → `SCR-MENU-01`. |
| Edge cases | Long names wrap; no external links open automatically. |
| Accessibility | Scrollable with focusable headings; font sizes ≥ body; reduced motion no auto-scroll. |
| Analytics | N/A — no runtime analytics. |

### 10.6 `SCR-MENU-05` — Extras (Gallery, Story Replay, How to Play)

| Field | Content |
|---|---|
| Purpose | Browse crafted instruments, replay seen story beats, read How to Play cards and open tutorial replay. |
| Requirement IDs | `REQ-009`, `REQ-011`, `REQ-015` |
| Preconditions | Save loaded; Gallery shows only designs present in the save; Story Replay shows only seen beats. |
| Layout | 4 tabs top: Instrument Gallery, Story Replay, How to Play, Tutorials; content grid/list below; Back bottom-left. |
| Elements | `TAB-Gallery`, `TAB-Story`, `TAB-HowTo`, `TAB-Tutorial`, grid of `CARD-Instrument` (`AST-UI-022` generic card + live design data), story list (`STB-*`), How-to cards (Move, Aim, Play, Breath, Craft, Affinity, Ensemble, Coda Perch), `BTN-ReplayTutorial`, `BTN-Back`. |
| States | Empty Gallery ("Build instruments in the workshop to see them here"), Locked story beat (undiscovered count), Playing replay. |
| Actions | Select instrument → rotate/Test Phrase in a read-only preview; select beat → `SCR-STORY-01` replay; Tutorial card → choose stage → prompt replay; Back → `SCR-MENU-01`. |
| Animations | `ANM-SCR-002`, `ANM-UI-008` tabs, `ANM-UI-009` cards, `ANM-UI-018` preview turn. |
| Sounds | `MUS-001`; `SFX-UI-006`/`007`. |
| Back behaviour | Esc/B closes replay overlay first, then returns to Extras, then Menu. |
| Edge cases | No story seen → list shows "Story beats appear here as you meet them"; 24-char names wrap in 2 lines; reduced motion stops preview turntable. |
| Accessibility | Tab list roles, focus order, cards labelled "Instrument name, Body, Material, Tune tier"; story list shows beat title/stage. |
| Analytics | N/A — no runtime analytics. |

### 10.7 `SCR-HUB-01` — Workshop Hub

| Field | Content |
|---|---|
| Purpose | The player's home: walk a small side-view workshop; choose Crafting Bench, Satchel, Vault, Cosmetics, Map or Journal; see restoration progress. |
| Requirement IDs | `REQ-013`, `REQ-015`, `REQ-016` |
| Preconditions | Save loaded at the workshop. |
| Layout | 16:9 2.5D diorama: workshop interior across three tiers; bench centre-left with glow; instrument shelves right; map table far right; window garden upper-left; Skylight top. HUD-free; floating context labels appear over 5 hotspots when Melody is within 1.5 u or when navigating via gamepad focus list. Bottom-left prompt "Interact", bottom-right "Map" shortcut; top-left Echo Dust chip. |
| Elements | Hotspots: `HUB-Bench` (`AST-UI-019` icon), `HUB-Satchel`, `HUB-Vault`, `HUB-Cosmetics`, `HUB-Map`, `HUB-Journal`; restoration layers `AST-ENV-WKS-FAR/MID/NEAR/FG` × states; cosmetic props `AST-ENV-COS-01..06`; Echo Dust chip `AST-UI-014`; Coda idle `ANM-CH-011`; Melody `ANM-CH-001`/`002`. |
| States | Dormant workshop (start), partially restored (per region), post-game (both endings), any cosmetic owned, active interaction focus. |
| Actions | Interact near hotspot → `SCR-HUB-02`/`03`/`04`/`05`, `SCR-MAP-01`, `SCR-JOURNAL-01`; D-pad/arrow shortcut opens a focus list of hotspots (keyboard-only and gamepad quick access); Pause/Esc → `SCR-MENU-01` via confirm (progress already saved). |
| Animations | `ANM-AMB-033..036` workshop ambient layers per restoration state, `ANM-UI-012` hotspot label, `ANM-UI-001` hover, Melody idle/walk `ANM-CH-001`/`002`, Coda hover `ANM-CH-011`, restoration `ANM-FX-007` when re-entering after a region milestone. |
| Sounds | `MUS-002` workshop layered theme; `SFX-AMB-001` room tone, `SFX-UI-003` focus, `SFX-UI-001` select. |
| Back behaviour | Esc/B opens a small hub menu (Resume, Map, Settings, Main Menu) rather than quitting; Main Menu autosaves. |
| Edge cases | Focus loss pauses ambient animation and ducks music; no ads/purchases; rapid Interact debounced; hotspot list accessible when the player cannot walk precisely. |
| Accessibility | All hotspots reachable by a focus list with labels and shortcuts (B Bench, S Satchel, V Vault, C Cosmetics, M Map, J Journal); no timed interaction; subtitles for ambient voice; reduced motion freezes ambient drift; sound-off uses icons/labels. |
| Analytics | N/A — no runtime analytics. |

### 10.8 `SCR-HUB-02` — Crafting Bench

| Field | Content |
|---|---|
| Purpose | Assemble Body + Core + Material + Accent + Tuning; preview/Test Phrase; name and save the instrument to Vault or assign to Satchel/Coda slot. |
| Requirement IDs | `REQ-001`, `REQ-013`, `REQ-014`, `REQ-015`, `REQ-025` |
| Preconditions | Workshop hub; parts unlocked; Vault has a free slot or the design already exists. |
| Layout | 3-column 16:9: left 320 px part picker tabs (Body, Core, Material, Accent, Tuning) with owned cards and locks; centre 560 px live 3D instrument preview on turntable with socket callouts and stat bars (Reach, Arc, Potency, Duration, Breath); right 440 px summary card: auto-name, rename field, stats, "Test Phrase" (large), "Assemble / Save to Vault", "Equip in Satchel", "Reset", "Back". Echo Dust chip top-right; Coda watches from the bench. |
| Elements | `TAB-Body/Core/Material/Accent/Tuning`, `CARD-Part-*`, `SOCKET-Body/Core/Material/Accent`, `PREVIEW-Instrument` (`ANM-UI-018`), `BAR-Reach/Arc/Potency/Duration/Breath`, `INPUT-Name`, `BTN-TestPhrase`, `BTN-Assemble`, `BTN-Equip`, `BTN-Reset`, `BTN-Back`, `CHIP-EchoDust`. |
| States | New design, Existing design (Assemble disabled/"Already in Vault — Equip"), Editing, Insufficient Vault (disabled + Dismantle shortcut), Locked part (silhouette + source stage), Test playing (button busy 900 ms), Saved toast. |
| Actions | Select parts → live preview, stats, sound sample; rename; Test Phrase; Assemble → save to Vault (free; DM-019); Equip → assign to Satchel/Coda slot and close to hub; Reset → restore starter parts; Back/Esc → hub (unsaved draft discarded after confirm only if it differs from a saved design). |
| Animations | `ANM-UI-009`, `ANM-UI-018` preview turn (auto-slow; pauses in reduced motion), `ANM-UI-019` socket snap, `ANM-UI-020` Test Phrase shape pulse, `ANM-FX-010` assembly spark, `ANM-UI-015` dust count. |
| Sounds | `MUS-002`; `SFX-UI-019` snap, `SFX-UI-006` tab, `SFX-RWD-013` assembly, `SFX-INS-*` Test Phrase, `SFX-UI-007`. |
| Back behaviour | Esc/B closes any open part sub-list first; otherwise opens "Discard draft?" only if unsaved changes exist; otherwise returns to `SCR-HUB-01`. |
| Edge cases | Reselecting invalid Core for Body impossible by list filtering; Vault full disables Assemble with explanation and "Dismantle" shortcut; rename empty → auto-name restored; 24-char name truncates with counter; rapid Assemble debounced 300 ms and idempotent; no sound plays if sound off (visual waveform shown instead). |
| Accessibility | Keyboard/gamepad: left/right columns with Tab/Shoulders, Enter selects, visible focus, 48 px targets; parts list has labels "Bellows Core — Flute, wide cone, +25% potency"; stat bars have numeric text; Test Phrase shows a waveform and shape in sound-off; 150% text makes the right column scroll; reduced motion stops turntable. |
| Analytics | N/A — no runtime analytics. |

### 10.9 `SCR-HUB-03` — Satchel & Loadout

| Field | Content |
|---|---|
| Purpose | Assign up to 3 Melody instruments and, after `LVL-03-02`, 1 Coda-slot instrument; save/recall 4 presets; see suggested loadouts for the next stage. |
| Requirement IDs | `REQ-001`, `REQ-007`, `REQ-013`, `REQ-015` |
| Preconditions | Workshop hub; at least one Vault design. |
| Layout | Left: Vault list of designs (card + name + Body/Material icons + Tune tier); Centre: 4 large slots — Melody 1–3 (teal frames) + Coda slot (plum-gold frame, locked until unlock); Right: 4 preset tabs, "Suggested for next stage" card, "Clear", "Auto-fill suggestion", "Back". Bottom: selected design stats. |
| Elements | `LIST-VaultDesigns`, `SLOT-Melody-1..3`, `SLOT-Coda`, `TAB-Preset-1..4`, `BTN-SavePreset`, `BTN-Suggested`, `BTN-Clear`, `BTN-Back`. |
| States | Default, Slot selected, Empty slot, Coda locked ("Clear The East Tower to unlock Coda's instrument"), Preset empty, Suggestion available, Drag-over (optional). |
| Actions | Select Vault card → choose "Put in Melody slot" or "Put in Coda slot" (click-to-assign; drag also works); Coda slot disabled/locked before unlock; save preset; recall preset; Auto-fill suggestion (fills matching Body+Material designs if owned; opens Bench if missing); Back → hub. |
| Animations | `ANM-UI-009` card select, `ANM-UI-019` slot snap, `ANM-UI-008` preset tab, `ANM-UI-016` error if Coda locked. |
| Sounds | `MUS-002`; `SFX-UI-007`/`019`/`006`; `SFX-UI-004` locked. |
| Back behaviour | Esc/B → hub; changes auto-save immediately (no confirm needed). |
| Edge cases | Empty Melody slot allowed in menu but Start blocks until ≥1 filled; duplicate design in two slots blocked with toast "Already in slot 2" (except two distinct designs with same parts are allowed? Designs are unique by part set; duplicates not allowed); 24-char names wrap; Coda slot before unlock hidden/disabled with reason. |
| Accessibility | Entire flow works with click-to-assign and keyboard only; slot labels include slot number, role and contents; focus ring; 150% layout scrolls; no drag-only action. |
| Analytics | N/A — no runtime analytics. |

### 10.10 `SCR-HUB-04` — Instrument Vault

| Field | Content |
|---|---|
| Purpose | Browse, preview, rename, assign or dismantle all saved instrument designs (max 24). |
| Requirement IDs | `REQ-001`, `REQ-013`, `REQ-014`, `REQ-015` |
| Preconditions | Workshop hub or Extras read-only mode. |
| Layout | 4×2 visible grid of instrument cards (scroll for up to 24); selecting shows a large preview on the right with stats, Test Phrase, Rename, Equip, Dismantle, and Tune panel (current tier, next cost, Reset Tune refund). |
| Elements | `GRID-Vault`, `PREVIEW-Instrument`, `BTN-TestPhrase`, `INPUT-Rename`, `BTN-Equip`, `BTN-Dismantle`, `BTN-Tune`, `BTN-ResetTune`, `CHIP-EchoDust`, `BTN-Back`. |
| States | Default, Empty (only starter), Vault full, Design selected, Starter selected (Dismantle disabled with reason), Tune maxed, Refund preview shown. |
| Actions | Select; preview/rotate; Test Phrase; rename; Equip → `SCR-HUB-03`-style quick slot picker; Dismantle → confirm modal shows exact refund (Tune dust), then frees slot; Tune next tier → spend Echo Dust, confirm if >0; Reset Tune → refund dust and reset tier; Back. |
| Animations | `ANM-UI-009`, `ANM-UI-018`, `ANM-UI-019`, `ANM-UI-015`, `ANM-SCR-005`. |
| Sounds | `MUS-002`; `SFX-UI-007`, `SFX-UI-012`/`013`, `SFX-RWD-013`. |
| Back behaviour | Esc/B closes confirm first, then returns to hub. |
| Edge cases | Dismantle the last non-starter instrument when Satchel would become empty: allowed only if at least one other design remains; starter can never be deleted; Tune purchase/Restart double-click idempotent; insufficient dust shows "Need X more" not a purchase prompt. |
| Accessibility | Grid labelled by position and name; buttons ≥48 px; confirmations focus Cancel; refund number read aloud; 150% layout scrolls; no drag requirement. |
| Analytics | N/A — no runtime analytics. |

### 10.11 `SCR-HUB-05` — Workshop Cosmetics

| Field | Content |
|---|---|
| Purpose | Spend Echo Dust on six pure-cosmetic restorations for the workshop; no gameplay effect. |
| Requirement IDs | `REQ-013`, `REQ-014`, `REQ-015` |
| Preconditions | Workshop hub; milestone unlocks per `economy.md` §4. |
| Layout | 2×3 grid of cosmetic cards (preview image, name, cost, status), Echo Dust chip top-right, preview pane showing the workshop corner, "Restore (cost)" / "Owned" button, Back. |
| Elements | `CARD-COS-01..06` (`AST-ENV-COS-*`), `BTN-Buy`, `CHIP-EchoDust`, `BTN-Back`. |
| States | Locked (source milestone), Available (cost shown), Insufficient ("Need X more"), Owned, Confirming. |
| Actions | Select; Restore → confirm ("Spend 60 Echo Dust on a purely decorative rug? This does not affect puzzles.") → spend and apply (`DM-022`); Back. |
| Animations | `ANM-UI-009`, `ANM-UI-015`, `ANM-UI-016` if insufficient, `ANM-SCR-005`. |
| Sounds | `MUS-002`; `SFX-UI-012` spend, `SFX-AMB-001` accent. |
| Back behaviour | Esc/B closes confirm, then returns to hub. |
| Edge cases | Double click idempotent; no purchase currency; total dust insufficient shows exact shortfall; cosmetics never alter puzzle or readability. |
| Accessibility | Cards labelled "Cosmetic — no gameplay effect"; cost and balance text; 150% grid scrolls; focus order row-wise. |
| Analytics | N/A — no runtime analytics. |

### 10.12 `SCR-MAP-01` — World Map

| Field | Content |
|---|---|
| Purpose | Choose the next story stage or Echo Study; see regions, chords, voices, Motes, studies and the next unlock. |
| Requirement IDs | `REQ-010`, `REQ-012`, `REQ-015`, `REQ-016` |
| Preconditions | Workshop hub → Map; save loaded. |
| Layout | Full-screen illustrated valley map (`AST-UI-030`, 2.5D paper diorama): four region nodes (Lullaby Lane lower-left, Anvil Heights upper-left, Twofold Reach right-centre, Quiet Spire top-centre); each region shows 3–4 stage tokens along a path and a chord ribbon; 6 study tokens as smaller diamonds; top-left title "The Valley"; right-side detail card for the focused stage (title, tier, seals, Motes, first-clear reward, status); bottom bar: Back to Workshop, Journal, Echo Dust chip. |
| Elements | `NODE-REG-01..04`, `NODE-LVL-*`, `NODE-X-*`, `RIBBON-REG-*`, `CARD-StageDetail`, `BTN-Back`, `BTN-Journal`, `CHIP-EchoDust`, voices strip (`VOICE-01..04`), ending stamps. |
| States | Locked (reason "Clear The Steady Hammer"), Available, Current (pulse ring), Complete (check + chord), Study locked/available/complete, Finale choice available. |
| Actions | Navigate nodes (mouse/D-pad/stick), focus → detail card; Confirm → `SCR-PRE-01`; final `LVL-04-02` crown already completed → `SCR-FINALE-01` shortcut from detail card ("Continue to The Last Score"); Back → `SCR-HUB-01`. |
| Animations | `ANM-SCR-003` in, `ANM-UI-009` node focus, `ANM-FX-007` region ribbon animation when a chord is restored, ambient map clouds reuse the far-layer drift `ANM-AMB-001` at 0.15 parallax. |
| Sounds | `MUS-002`/region motif on node focus; `SFX-UI-003`/`007`/`001`. |
| Back behaviour | Esc/B → `SCR-HUB-01`; closes detail card first if open on narrow view. |
| Edge cases | All nodes complete → focus on Encore card; first stage locked? No, `LVL-01-01` always available; 24-char stage titles not applicable (localised); focus loss pauses ambient; reduced motion stops clouds/pulse ring (static current ring). |
| Accessibility | Node labels include "Lullaby Lane 2 of 4, Kite Weather, Easy, complete, 2 of 3 Motes"; list view toggle ("Map List") gives a vertical accessible list of the same stages; 150% detail card scrolls; no colour-only state (icon + text). |
| Analytics | N/A — no runtime analytics. |

### 10.13 `SCR-PRE-01` — Pre-Stage Briefing

| Field | Content |
|---|---|
| Purpose | Show what the stage asks for before entering: goal, required Verb/Affinity signatures, suggested loadout, Motes, first-clear reward; start or go to workshop. |
| Requirement IDs | `REQ-007`, `REQ-008`, `REQ-013`, `REQ-015`, `REQ-025` |
| Preconditions | Stage node selected on map; not locked. |
| Layout | Modal 1100×760: header with stage name, region, tier, expected time; left: goal summary, 3–4 signature chips (Verb icon + Affinity icon + pattern + name, for Ensemble locks a "Shared window 10.0 s" chip); centre/right: 4-card loadout strip with suggested instruments (Melody 1–3 + Coda slot if unlocked), each card shows whether the player owns a matching design ("Ready" / "Missing — craft at bench" / "On Coda" / "Coda slot locked"); bottom: Mote slots 0/3, "First clear 80 Echo Dust", buttons **Start**, **Workshop**, Back. |
| Elements | `TXT-StageTitle`, `CHIP-Signature-*`, `CHIP-Window`, `CARD-Suggested-*`, `STATUS-Ready/Missing`, `BTN-Start`, `BTN-Workshop`, `BTN-Back`, `MOTE-Row`. |
| States | Loadout ready, Missing one or more matching designs (Start still enabled — the player may enter and recall later; message "You can recall to the workshop from Pause at any seal"), Coda slot locked, Story stage vs Study, Finale. |
| Actions | Start → stage load (`ANM-SCR-007`); Workshop → `SCR-HUB-02` bench with relevant Body+Material filter pre-selected; "Use suggested" fills owned matching designs into Satchel/Coda slots; Back → `SCR-MAP-01`. |
| Animations | `ANM-SCR-005`/`006` modal, `ANM-UI-009` cards, `ANM-UI-020` signature chip pulse. |
| Sounds | `MUS-002`; `SFX-UI-008` open, `SFX-UI-001` start, `SFX-UI-004` missing/muted. |
| Back behaviour | Esc/B → `SCR-MAP-01`. |
| Edge cases | Missing parts not yet unlocked? Validator prevents a stage being available before its parts; Coda stage shows 4-card strip; no loadout presets filled; rapid Start debounced; 150% text scrolls; long localised stage names wrap. |
| Accessibility | Signature chips include text ("Bloom + Memory, door lock") not icons alone; "Ready/Missing" text; Start focused by default; all explanations readable at 150%; keyboard-only can use "Use suggested" without mouse. |
| Analytics | N/A — no runtime analytics. |

### 10.14 `SCR-PLAY-01` — Gameplay HUD

| Field | Content |
|---|---|
| Purpose | Show Breath, three Melody instruments + Coda card, seals, shared window, chain badge, controls prompts, subtitles and contextual hints without obscuring the play plane. |
| Requirement IDs | `REQ-002`–`REQ-009`, `REQ-017`, `REQ-022`–`REQ-025`, `REQ-033` |
| Preconditions | In a stage (`PLAYING`). |
| Layout | Top-left: 3 instrument cards 220×84 px (icon, name short, Breath-independent cooldown ring, key bind 1/2/3, active highlight), Coda card 220×72 px (Coda slot name, perch timer when playing, or "Coda: Nudge [H]"); top-centre: seal chips + chain badge "Chain 1–4" (text + ring count + colour); top-right icon buttons: Hint (H), Rewind (R), Reset hold (T/ring), Pause (Esc); bottom-center: 2-line subtitles/captions; bottom-right: contextual Interact prompt ("E — Read plaque", "X — Place Coda's piano on the perch"); bottom-left: Breath pips 3 notes (when depleted, "Refilling…"). |
| Elements | `HUD-InstCard-1..3`, `HUD-CodaCard`, `HUD-BreathPips`, `HUD-SealChips`, `HUD-ChainBadge`, `HUD-WindowRing` (world-space over receivers), `HUD-SubtitleBox`, `HUD-InteractPrompt`, `HUD-IconButtons`, `HUD-CodaPerchTimer`. |
| States | Default, Channeling (card glows, Breath spending), Pulse cooldown, Breath 0, Instrument empty slot, Coda slot locked, Coda playing at Perch (timer 12→0), Ensemble window active (text "Window 6.0 s"), Chain 1–4, Hint available after 3 Resets/8 min (small dot), Low health N/A, Subtitles active, Hint panel open (HUD dims), Story overlay. |
| Actions | 1/2/3 or LB/RB switch; H hint; R rewind; T hold reset; Esc pause; Interact prompt; all also mapped on `SCR-CONTROLS-01`. |
| Animations | `ANM-UI-009` card switch, `ANM-UI-014` Breath/seal fill, `ANM-UI-012` hint toast, `ANM-FX-001..004` chain steps, `ANM-FX-005` seal latch, `ANM-GP-0NN/1NN` world objects; reduced-motion static equivalents. |
| Sounds | `MUS-*` region adaptive, `SFX-INS-*`, `SFX-GP-*`, `SFX-UI-003` focus, `SFX-RWD-*`; subtitles for all story/meaningful audio. |
| Back behaviour | Esc/Start opens `SCR-PLAY-02` Pause; never exits the stage directly. |
| Edge cases | Pause during channel cancels it without refund (one note spent, clearly shown by Breath pip); focus loss auto-pauses; 4:3 letterboxed keeps HUD inside safe frame; ultrawide keeps HUD centered 16:9 area; rapid switching stops at slots; no mouse needed with Assisted Aim. |
| Accessibility | All HUD text ≥18 px at 100% and 150%; instrument cards show name + Body/Affinity icons + pattern; Breath pips have numeral "2/3"; window ring has numeric seconds; chain has text; sound-off shows every world cue via Visual Sound Language; high contrast outlines; reduced motion stops pulses; screen-reader announces focused instrument, Breath, seal latch and hint availability via non-spammy live-region rules. |
| Analytics | N/A — no runtime analytics. |

### 10.15 `SCR-PLAY-02` — Pause Menu

| Field | Content |
|---|---|
| Purpose | Pause safely; recover (Rewind/Reset), request hint, open Journal/Settings, recall to workshop or quit. |
| Requirement IDs | `REQ-006`, `REQ-008`, `REQ-013`, `REQ-015`, `REQ-020` |
| Preconditions | `PLAYING`; opened by Esc/Start, focus loss or Pause. |
| Layout | Modal 760×720 over dimmed stage: title "Paused"; buttons Resume (primary), Rewind 5 s, Reset Room, Coda's Nudge, Journal, Settings, Return to Workshop, Quit to Menu; footnote "Progress since the last Chord Seal is not saved yet." and current seal progress "Seals 1/2". |
| Elements | `BTN-Resume`, `BTN-Rewind`, `BTN-Reset`, `BTN-Hint`, `BTN-Journal`, `BTN-Settings`, `BTN-ReturnWorkshop`, `BTN-QuitMenu`, `TXT-SealProgress`. |
| States | Paused, Settings open (returns to Pause), Hint open (returns to Pause), Background focus loss. |
| Actions | Resume → `PLAYING`; Rewind → confirm? No, immediate snapshot restore + resume; Reset → hold ring 0.6 s; Hint → `SCR-PLAY-04`; Journal → `SCR-PLAY-05`; Settings → `SCR-SETTINGS-01` (modal); Return to Workshop → checkpoint save at last seal + `SCR-HUB-01`; Quit to Menu → autosave checkpoint + `SCR-MENU-01` (confirm only if unlatched work exists). |
| Animations | `ANM-SCR-005`/`006` modal, `ANM-UI-002` focus, button states. |
| Sounds | `SFX-UI-008` open, `SFX-UI-001`/`002`, music duck −6 dB; pause tick `SFX-UI-018`. |
| Back behaviour | Esc/B = Resume (closes Pause); B never quits stage. |
| Edge cases | Focus loss opens Pause automatically; rapid Esc toggles safely; Reset during Ensemble is allowed and restores room; Quit while a save transaction is in progress waits for the atomic write (≤200 ms) then proceeds. |
| Accessibility | Focus starts on Resume; all text 150%-safe with scroll; keyboard shortcuts shown; no timer; screen reader labels. |
| Analytics | N/A — no runtime analytics. |

### 10.16 `SCR-PLAY-04` — Hint Panel (Coda's Nudge)

| Field | Content |
|---|---|
| Purpose | Provide free, unlimited, three-tier hints derived from validated stage data while pausing the domain tick. |
| Requirement IDs | `REQ-008`, `REQ-015`, `REQ-025`, `REQ-033` |
| Preconditions | From HUD, Pause, or quiet toast; always available except during a story overlay or ending. |
| Layout | Left-side modal card 560×620 over dimmed stage: Coda portrait, title "Coda's Nudge", tier dots (Nudge / Point / Plan), hint text (localisation key), highlighted object/instrument reference card, buttons "Next tier" (disabled at Plan), "Show on stage" (applies highlight ring when closing), "Close"; footer "Free and unlimited. Game is paused while you read." |
| Elements | `PORTRAIT-Coda`, `HINT-TierDots`, `TXT-Hint`, `CARD-HintRef`, `BTN-NextTier`, `BTN-ShowOnStage`, `BTN-Close`. |
| States | Tier 1 Nudge, Tier 2 Point, Tier 3 Plan, No hint available (stage already complete), Not enough matching instruments (shows "Recall to workshop and craft X" as Tier 2), Paused. |
| Actions | Open (H / Y / HUD lightbulb) → pauses tick; Next tier cycles up to Plan; Show on stage → closes panel and highlights receiver/pad/instrument card for 6 s (or until next Play); Close/Esc → resume. |
| Animations | `ANM-SCR-010` slide in, `ANM-UI-008` tier dots, highlight ring `ANM-FX-012` (static in reduced motion). |
| Sounds | `SFX-CH-008` Coda hint chirp, `SFX-UI-006` tier step. |
| Back behaviour | Esc/B = Close and resume; "Next tier" at Plan disabled with label. |
| Edge cases | Hint opened during Ensemble pauses the timer; opening hint does not consume Breath; if the player's build differs from the canonical solution, hints still name a valid next action; Plan steps regenerate after Reset/Rewind; no purchase or ad button exists. |
| Accessibility | All text 150% scrolls; tier dots have text labels; hints are plain language with Verb/Affinity names; screen-reader announces the hint text; reduced motion uses static highlight; sound-off shows Coda portrait + text. |
| Analytics | N/A — no runtime analytics. |

### 10.15b `SCR-PLAY-05` — Journal Overlay (in-stage)

| Field | Content |
|---|---|
| Purpose | Quickly review Echo Letters, Living Voices, controls and Motes without leaving the stage. |
| Requirement IDs | `REQ-011`, `REQ-015`, `REQ-025` |
| Preconditions | In a stage via Pause/Journal (J). |
| Layout | Right-side drawer 720×900 over dimmed stage with 4 tabs: Letters, Voices, Controls, Story; list on left, reader pane on right; Close bottom. Role hint progress "Voices 2/4", echoes read count. |
| Elements | `TAB-Letters`, `TAB-Voices`, `TAB-Controls`, `TAB-Story`, `LIST-Entries`, `PANE-Reader`, `BTN-Close`. |
| States | Empty tab, unread marker, read entry, playing story replay (opens `SCR-STORY-01` then returns). |
| Actions | Switch tabs; select entry; replay story; close/Esc → resume. |
| Animations | `ANM-SCR-010`/`011`, `ANM-UI-008`, `ANM-UI-009`. |
| Sounds | `SFX-UI-008`/`002`; music ducked −6 dB. |
| Back behaviour | Esc/B closes top replay first, then drawer. |
| Edge cases | Pause-safe; 150% text scrolls; no external links. |
| Accessibility | Tab roles; reader text 22 px+; voice entries include character portrait and caption of signature sound; keyboard shortcut list read in order. |
| Analytics | N/A — no runtime analytics. |

### 10.16b `SCR-STORY-01` — Dialogue Overlay

| Field | Content |
|---|---|
| Purpose | Deliver a two-line skippable story beat in-stage or from replay. |
| Requirement IDs | `REQ-011`, `REQ-015`, `REQ-023` |
| Preconditions | A beat trigger at stage start/checkpoint/seal/completion, or Story Replay. |
| Layout | Bottom-center dialogue box 1100×200 px: portrait 160×160 left (`AST-UI-024`), speaker name, line A/line B, Continue indicator; top-right Skip button; small "Replay in Journal" note after first show. Dim 20% only over the bottom. |
| Elements | `BOX-Dialogue`, `PORTRAIT-Speaker`, `TXT-Speaker`, `TXT-LineA`, `TXT-LineB`, `BTN-Continue`, `BTN-Skip`. |
| States | Line A typing (or instant in reduced motion / text speed max), Line B shown, Complete, Skipped. |
| Actions | Continue/Space/A/Click → show line B then complete; Skip/Esc/B → mark beat skipped and close immediately; in Ending choice cards, story dialogue cannot skip the choice itself. |
| Animations | `ANM-CH-017`/`021` portrait speaking (non-generated keyframe), `ANM-UI-010`, typewriter off in reduced motion; `ANM-UI-012`. |
| Sounds | `SFX-CH-*` signature voice; `SFX-UI-001`/`002`; `MUS-*` continues (ducked −3 dB). |
| Back behaviour | Esc/B = Skip, returns to `PLAYING`; no progress lost. |
| Edge cases | Beats never trigger during an active Ensemble timer; if queued, they wait until the group resolves or pauses; focus loss pauses; 150% box grows upward and scrolls; 140% localization wraps within two lines or the box expands (no truncation). |
| Accessibility | Captions are the primary text; speaker labels; all beats two short lines; no audio-only story; Skip 48 px+, no timed auto-advance. |
| Analytics | N/A — no runtime analytics. |

### 10.17 `SCR-COMPLETE-01` — Movement Complete

| Field | Content |
|---|---|
| Purpose | Close a stage warmly and honestly: show seals, Motes, first-clear dust and next choices; autosave. |
| Requirement IDs | `REQ-006`, `REQ-009`, `REQ-014`, `REQ-015`, `REQ-017` |
| Preconditions | Win predicate true; Crown interaction completed. |
| Layout | Full-screen overlay: stage name/region at top; a 2.5D parchment panel centre with 3 seal medallions, 3 Mote icons with "Echo Motes n/3", time, "First clear: +80 Echo Dust" (or "Already cleared — no repeat reward"), optional "Clean movement" stamp; buttons: Continue (to workshop/map), Map, Replay; small next-step preview line "Next: The Steady Hammer" with no timer. |
| Elements | `PANEL-Complete`, `SEAL-Medallions`, `MOTE-Row`, `TXT-Time`, `TXT-Dust`, `STAMP-CleanMovement`, `BTN-Continue`, `BTN-Map`, `BTN-Replay`. |
| States | First clear, Replay (no dust), All Motes collected, New part unlocked (extra card), Region finale (leads to `SCR-COMPLETE-02` after Continue), Study complete (compact variant), Saving (button disabled ≤200 ms), Saved. |
| Actions | Continue → `SCR-COMPLETE-02` if finale else `SCR-HUB-01`; Map → `SCR-MAP-01`; Replay → stage reload (no dust); auto-save already done before screen opens. |
| Animations | `ANM-SCR-009` panel slide, `ANM-FX-006` confetti (off in reduced motion), `ANM-UI-015` count-up, `ANM-FX-005` seal stamps. |
| Sounds | 150–300 ms quiet dip then `SFX-RWD-010` stage chord; afterglow loop of `MUS-*`; `SFX-UI-001`. |
| Back behaviour | Esc/B = Continue (same as primary) so no dead end. |
| Edge cases | Double-click Continue debounced; app kill before save? Save completes before screen displays; replaying a completed stage still shows first-clear "Already cleared" honestly; 150% panel scrolls; long translated stage names wrap. |
| Accessibility | Summary values in text not colour; Motes labelled; no auto-advance; confetti off in reduced motion; audited count-up reads final value; keyboard focus on Continue. |
| Analytics | N/A — no runtime analytics. |

### 10.18 `SCR-COMPLETE-02` — Region Chord Restored

| Field | Content |
|---|---|
| Purpose | Milestone overlay after a region finale: show the region's chord and Living Voice returning, then return to the restored workshop. |
| Requirement IDs | `REQ-006`, `REQ-011`, `REQ-012`, `REQ-015`, `REQ-017` |
| Preconditions | `LVL-01-04`, `02-04`, `03-03` completed for the first time. |
| Layout | Full-screen region tableau with layers crossfading Still → Breathing; large chord name (e.g., "Lullaby Lane — The Laughing Round"); Living Voice card with portrait/sigil and 1-line caption; "Return to Workshop" primary, "Map" secondary. |
| Elements | `TABLEAU-REG-*` (layers), `CARD-LivingVoice` (`VOICE-01..03`), `TXT-ChordName`, `BTN-Return`, `BTN-Map`. |
| States | First restore, replay (not shown again unless viewed from Journal), reduced motion static, sound-off static. |
| Actions | Return → `SCR-HUB-01` (workshop restoration moment `DM-018` plays once); Map → `SCR-MAP-01`. |
| Animations | 150–300 ms quiet dip before `ANM-FX-007` restoration wave; layer crossfade; confetti petals; voice orb arc `ANM-FX-008`; camera pan 2 s. |
| Sounds | `SFX-RWD-011` region cadence; `SFX-RWD-012` voice motif; `MUS-*` full region layer. |
| Back behaviour | Esc/B = Return to Workshop. |
| Edge cases | Not shown for Echo Studies; not shown again on replay unless selected in Journal; can be skipped with Continue; save already committed. |
| Accessibility | Reduced motion uses static restored tableau + text card; captions name the chord and voice; no flashing; buttons focused on Return. |
| Analytics | N/A — no runtime analytics. |

### 10.19 `SCR-FINALE-01` — The Last Score Choice

| Field | Content |
|---|---|
| Purpose | Present the brief's central choice as two equal, informed, unhurried options after `LVL-04-02`. |
| Requirement IDs | `REQ-012`, `REQ-015`, `REQ-029` |
| Preconditions | `LVL-04-02` Crown completed, all four Living Voices collected; `choice_final == none` or replaying after an ending. |
| Layout | Full-screen quiet ink/aurora backdrop; title "The Last Score"; four Living Voice icons across the top; two equal 640×800 cards side by side: **The Maestro's Cadence** (amber; "Complete Grandfather's World Symphony exactly as written. Every voice will be held in a perfect, unchanging chord.") and **The Open Symphony** (teal-gold; "Write a new symphony that returns each voice to its owner and asks every village to answer."); each card has a "Choose this" button; bottom: "You can see the other ending after this one. Nothing is lost." and a Back/Not yet button (returns to workshop; choice remains available). No timer, no default selection, no "recommended" tag. |
| Elements | `CARD-Cadence`, `CARD-Open`, `BTN-ChooseCadence`, `BTN-ChooseOpen`, `ICON-Voice-1..4`, `BTN-NotYet`, `TXT-Note`. |
| States | Default (nothing selected), Focused (keyboard/gamepad), Confirming (inline second press or `SCR-CONFIRM-01`-style inline "Begin The Maestro's Cadence? / Begin The Open Symphony?"), Returning. |
| Actions | Focus cards; Choose → inline confirm (same card copy + Begin/Back) → sets `choice_final`, loads `LVL-04-03A` or `B`; Not yet → `SCR-HUB-01`; Back → close confirm. |
| Animations | `ANM-SCR-012` card crossfade/in, `ANM-UI-009` focus lift, `ANM-FX-004` subtle ribbon in card header (static in reduced motion). |
| Sounds | `MUS-007` Last Score base with four voice motifs; `SFX-UI-007` focus, `SFX-RWD-014` confirm chord (`DM-027`). |
| Back behaviour | Esc/B closes inline confirm, or "Not yet" returns to workshop; never silently defaults to an ending. |
| Edge cases | Both cards always enabled; replaying after ending A re-opens the same screen with "You have seen: The Maestro's Cadence" note and both cards enabled; no accidental double-confirm (300 ms debounce); focus loss pauses music and persists. |
| Accessibility | Card text fully describes outcomes in plain language; equal visual weight; screen-reader reads title, outcome paragraph, consequence note and button; 150% cards scroll; reduced motion crossfades; no colour-only differentiation (amber/teal plus distinct icons: tuning fork vs open door). |
| Analytics | N/A — no runtime analytics. |

### 10.20 `SCR-END-01` — Ending & Credits

| Field | Content |
|---|---|
| Purpose | Play the chosen ending with its full emotional payoff, save the ending flag, and offer return to workshop or the other ending. |
| Requirement IDs | `REQ-012`, `REQ-011`, `REQ-015`, `REQ-017`, `REQ-018` |
| Preconditions | Completion of `LVL-04-03A` or `B`. |
| Layout | Full-screen sequence: 4–6 moving tableau cards (region responses), the four Living Voices, final beat `STB-052..053` or `STB-056..057`, ending title card, credits scroll; buttons at end: Back to Workshop (primary), See the Other Ending, Replay Credits. |
| Elements | `SEQ-Ending` (tableaux, `AST-END-*`), `TXT-StoryBeat`, `CARD-EndingTitle` (`AST-UI-025`), `BTN-Workshop`, `BTN-OtherEnding`, `BTN-ReplayCredits`. |
| States | Playing, Skippable (Skip button top-right; does not skip the ending flag or save), Complete, Ending A seen, Ending B seen, Both seen (shows "Both endings seen — Encore"). |
| Actions | Skip → jump to ending card (flag saved); Continue/Space advance; Back to Workshop → `SCR-COMPLETE-02`-style hall returns to `SCR-HUB-01` post-game (`postgame_unlocked=true`); See Other Ending → `SCR-FINALE-01` (or `LVL-04-02` crown checkpoint) with no dust/parts loss; Replay Credits → `SCR-MENU-04`-style panel. |
| Animations | `ANM-SCR-012` card transitions, `ANM-FX-007`/`008` restoration, `ANM-CH-*` cameo reactions; 32 petals (off in reduced motion); slow camera drift. |
| Sounds | `MUS-008A` (Cadence) or `MUS-008B` (Open) full cues; `SFX-RWD-012` voice motifs; `SFX-CH-*` character signatures; credits `MUS-001`. |
| Back behaviour | Esc/B = Skip sequence to ending card; at ending card, Esc/B = Back to Workshop; never discards the ending flag. |
| Edge cases | App kill mid-ending: ending flag saved at sequence start; replaying ending via Extras shows card only (no duplicate dust); focus loss pauses sequence. |
| Accessibility | All story lines are captions; no audio-only information; reduced-motion static tableaux with crossfade; 150% text cards; skip always visible; no flashing. |
| Analytics | N/A — no runtime analytics. |

### 10.21 `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Purpose | One place for Audio, Video, Gameplay, Accessibility, Controls, Language and Data/save info. |
| Requirement IDs | `REQ-015`, `REQ-020`, `REQ-022`–`REQ-026` |
| Preconditions | Reachable from Main Menu, Pause, or (partially) the Hub. |
| Layout | Modal/screen 1100×760; left tab list (Audio, Video, Gameplay, Accessibility, Controls, Language, Save Info); right scrollable panel; Back/Apply bottom-right; changes apply instantly except text scale/colourblind mode which preview immediately; "Apply" not required (all instant, saved on change). |
| Elements | `TAB-Audio`, `TAB-Video`, `TAB-Gameplay`, `TAB-Accessibility`, `TAB-Controls`, `TAB-Language`, `TAB-SaveInfo`, sliders `SLD-Master/Music/SFX/Instrument/UI`, toggles `TGL-MonoAudio`, `TGL-ReducedMotion`, `TGL-HighContrast`, `TGL-Colourblind`, `TGL-AssistedAim`, `TGL_HoldFree`, `TGL-Subtitles`, `TGL_Captions`, `TGL_TutorialPrompts`, `TGL_AmbientMotion`, `TGL_ScreenShake`, `DD-TextScale (100/125/150)`, `DD-AimAssist (Low/Standard/High)`, `TGL-SkipStoryBeats`, `TGL-ShowHintsOffer`, `BTN-Remap` → `SCR-CONTROLS-01`, `DD-Language (English)`, `TXT-SaveInfo`, `BTN-Back`. |
| States | Default, Changed (toast "Saved"), Disabled option (e.g., language list only English; greyed with "More languages may come later" — no promise), Reset to Defaults (per tab). |
| Actions | Adjust; open remap; reset tab; back → previous screen; all saved immediately to the active save profile (or global profile for audio/video). |
| Animations | `ANM-SCR-005`/`006`, `ANM-UI-007` toggle, `ANM-UI-013` slider, `ANM-UI-008` tab. |
| Sounds | `SFX-UI-005` toggle, `SFX-UI-003` slider tick, `SFX-UI-001`/`002`; audio preview updates immediately. |
| Back behaviour | Esc/B → closes sub-screen first, then Settings, returning focus to opener. |
| Edge cases | Changing text scale reflows the Settings panel live without losing focus; changing language (only English) is a no-op; focus loss pauses game if opened from Pause. |
| Accessibility | Fully keyboard/gamepad operable; sliders announce percentages; toggles announce On/Off; text scale 100/125/150; high contrast applies instantly; reduced motion applies instantly; no external links. |
| Analytics | N/A — no runtime analytics. |

Settings defaults (ASM): Master 80%, Music 70%, SFX 80%, Instrument 85%, UI 70%; Mono Audio Off; Subtitles On; Captions On; Reduced Motion Off; High Contrast Off; Colourblind-safe palette Off; Screen Shake On (tied to Reduced Motion); Ambient Motion On (tied to Reduced Motion); Assisted Aim On; Aim Assist Standard; Hold-free Play Off; Tutorial Prompts On (First time); Skip All Story Beats Off; Hint Offer On; Text Scale 100%; Language English.

### 10.22 `SCR-CONTROLS-01` — Controls & Remapping

| Field | Content |
|---|---|
| Purpose | Show and remap keyboard and gamepad actions, choose hold-free play and aim-assist options, reset to defaults. |
| Requirement IDs | `REQ-002`, `REQ-015`, `REQ-025` |
| Preconditions | From Settings → Controls. |
| Layout | Two columns: Keyboard and Gamepad action rows (`CTRL-01`–`CTRL-14` minus UI navigation), each with primary binding + optional alternate; right column: Hold-free Play toggle, Assisted Aim toggle, Aim Assist level, "Reset Defaults"; bottom: conflict warning line, Back. |
| Elements | `ROW-Move/Climb/Aim/Play/Switch1-3/Interact/Hint/Rewind/Reset/Pause/Journal`, `BTN-Rebind`, `TGL-HoldFree`, `TGL-AssistedAim`, `DD-AimAssist`, `BTN-ResetDefaults`, `TXT-Conflict`, `BTN-Back`. |
| States | Default, Listening for input (3 s timeout), Conflict (new binding clears the conflicting binding with a confirm line), Unbound (action shows "Unbound" and gamepad/keyboard fallback remains), Unsaved? (saved immediately). |
| Actions | Select row → press key/button; Esc cancels listening; Reset Defaults restores canonical map; Back → Settings. |
| Animations | `ANM-UI-009`, `ANM-UI-012` toast, `ANM-UI-016` conflict. |
| Sounds | `SFX-UI-003`/`005`, `SFX-UI-001`/`002`. |
| Back behaviour | Esc during listening cancels the capture (does not leave screen); otherwise Back → Settings. |
| Edge cases | Rebinding Pause to Esc is disallowed (Esc always reserved for back/pause); duplicate binding prompts; keyboard-only rescue available via "Reset Defaults" focused on conflict; gamepad disconnect shows "Reconnect controller" toast but keyboard remains. |
| Accessibility | Every action has a keyboard binding; no action requires simultaneous multi-key chord by default; remap UI keyboard operable; labels read action, primary, alternate. |
| Analytics | N/A — no runtime analytics. |

### 10.23 `SCR-JOURNAL-01` — Journal (full screen)

| Field | Content |
|---|---|
| Purpose | Read Echo Letters (4), Living Voices (4), Story Replay (60 beats), How to Play, and a compact instrument list; tie story to progress. |
| Requirement IDs | `REQ-011`, `REQ-013`, `REQ-015`, `REQ-025` |
| Preconditions | From Hub or Main Menu, save loaded. |
| Layout | Full-screen book spread: left page = tabs and list; right page = reader with illustration/portrait; top strip = Voice slots 1–4 and letters read x/4; bottom-left Back. |
| Elements | `TAB-Letters`, `TAB-Voices`, `TAB-Story`, `TAB-HowTo`, `LIST-Entries`, `PANE-Reader`, `VOICE-Strip`, `BTN-Back`. |
| States | Locked entry (silhouette + "Echo Letter 2 — found in Anvil Heights"), Read, Unread dot, Replaying beat, Empty Story list on new save. |
| Actions | Switch tabs; select entry; replay story → `SCR-STORY-01`; Back. |
| Animations | `ANM-SCR-002`/`003`, `ANM-UI-008` tabs, `ANM-UI-009` list. |
| Sounds | `MUS-002` or `MUS-001` depending origin; `SFX-UI-006`/`002`. |
| Back behaviour | Esc/B closes replay first, then returns to origin. |
| Edge cases | 150% text: book becomes single-column scroll; 24-char custom names; no unread entries; no external links. |
| Accessibility | Screen-reader-friendly tabs and reader; all lore also captions; text sizes 18–22 px minimum; no text baked into illustrations. |
| Analytics | N/A — no runtime analytics. |

### 10.24 `SCR-ERROR-01` — Save Error / Recovery

| Field | Content |
|---|---|
| Purpose | Recover from a corrupt, unreadable or unwritable save in plain language without losing data unnecessarily. |
| Requirement IDs | `REQ-020`, `REQ-015`, `REQ-019` |
| Preconditions | Save read/checksum failure or write failure. |
| Layout | Centered modal 720×420: friendly icon (sad brass gear), title "We couldn't read that save", one short plain-language explanation, details disclosure (path + error class, no stack trace or PII), buttons: **Retry**, **Load Backup** (if valid `.bak`), **Start New Game** (does not overwrite corrupt files until confirmed), **Back**. |
| Elements | `TXT-Title`, `TXT-Message`, `BTN-Retry`, `BTN-LoadBackup`, `BTN-StartNew`, `BTN-Back`, `TXT-Details` (folded). |
| States | Corrupt active save with valid backup, without backup, storage unwritable, retry succeeded. |
| Actions | Retry; Load Backup → recovers backup into active slot and returns to Menu; Start New Game → confirm → archive corrupt files to `corrupt_<timestamp>.json` then open `SCR-MENU-02`; Back → Menu if possible. |
| Animations | `ANM-SCR-005`; `ANM-UI-012` retry progress; no scary shake. |
| Sounds | `SFX-UI-008`, `SFX-UI-020` gentle recovery chime on success. |
| Back behaviour | Esc/B = Back (no destructive action). |
| Edge cases | Both files corrupt → Start New Game only after confirm; read-only storage shows Retry and "Open save folder" hint text only (no auto-link); no PII exists in save. |
| Accessibility | Plain language at 9+ reading level; focus on Retry; screen-reader announces error and options; 150% scrolls. |
| Analytics | N/A — no runtime analytics. |

### 10.25 `SCR-CONFIRM-01` — Quit / Leave / Destructive Confirm

| Field | Content |
|---|---|
| Purpose | Confirm destructive or progress-affecting actions: overwrite save, delete save, quit with unsaved work, return to menu, discard bench draft. |
| Requirement IDs | `REQ-015`, `REQ-020` |
| Preconditions | Triggered by a specific action. |
| Layout | Centered modal 640×340: title, one-sentence consequence, exact items affected; primary destructive button text matches action ("Overwrite Slot 1", "Delete Save", "Quit Without Saving This Room"); Cancel secondary; focus starts on Cancel. |
| Elements | `TXT-Title`, `TXT-Consequence`, `BTN-Confirm`, `BTN-Cancel`. |
| States | Default, Confirm in progress (disabled ≤200 ms), Cancelled. |
| Actions | Confirm → perform action; Cancel/Esc/B → close with no change. |
| Animations | `ANM-SCR-005`/`006`; `ANM-UI-002` focus. |
| Sounds | `SFX-UI-008` open, `SFX-UI-002` cancel, `SFX-UI-001` confirm. |
| Back behaviour | Esc/B = Cancel always. |
| Edge cases | Never used for Tune purchase or cosmetic purchase? Purchases use inline confirm; this dialog for destructive/loss actions only; rapid confirm debounced. |
| Accessibility | Focus on Cancel; destructive action described in text, not colour alone; 150% scrolls. |
| Analytics | N/A — no runtime analytics. |

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, purpose, layout, elements, states, actions, animations, sounds, back behaviour, edge cases, accessibility and analytics field; N/A screens (shop, ads, consent, daily, notifications) are recorded with a reason.
- [x] Every interactive element maps to an asset ID or a typography token; fonts are licensed and recorded.
- [x] Every shared component has default, pressed, disabled, focused, selected/locked and error states where relevant; keyboard/gamepad focus is visible.
- [x] The 2.5D UI look is applied through explicit light/bevel/shadow/gradient/outline/elevation rules; no flat final rectangles.
- [x] Every screen transition, button state, world-object state and character state uses real `ANM` IDs from `animation-audio.md`.
- [x] The `reward-map.md` colour combo is wired to chain badge, seal, complete and milestone UI; no extra reward palette is defined here.
- [x] Layout test matrix covers 16:9, 16:10, 21:9, 100%/150% text, 140% pseudo-localisation and 24-char names; actual device verification is `HOLD` until build.
- [x] Text remains readable at 150% without losing actions; no colour-only information; flash ≤3/s.
- [x] All sounds, animations and references use real IDs; runtime analytics is explicitly N/A, not missing.
- [x] First-launch has no ad, purchase or consent overlays (N/A by design); menu has no daily nudge or fake urgency.
- [x] Back, debounce, focus-loss and pause rules are specified for every screen and tested in `test-notes.md`.

**Compliance note:** this file owns screen IDs, UI tokens, components and UI scene/prefab plan. Asset contracts/prompts are in `art-assets.md`/`asset-engine.md`; animation and audio IDs are defined in `animation-audio.md`; measurable accessibility limits are owned by `accessibility-localization.md`.
