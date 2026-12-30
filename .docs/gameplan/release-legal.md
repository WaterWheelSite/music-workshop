# Release, Legal and Production — Music Workshop: The Symphony of a Silent World

Standard preset checklist-level package. Owner of production scope, milestones, budget assumptions, store/launch checklist, soft-launch plan, 90-day maintenance plan, privacy/age-rating/licence/IP records and sign-off. Policy rows live in `registers/policy-register.md`; risks in `registers/risk-register.md`; ethics in `ethics-audit.md`.

## 1. Policy summary

- Platform: **Steam (Windows 10/11 PC) + Steam Deck Verified target**; no other storefront or platform at launch.
- Policy register `POL-001`–`POL-012` records Steam assets/page/Deck/refund, AI disclosure, ESRB, PEGI, IARC, GDPR, COPPA, CCPA/CPRA and WCAG 2.2 AA. All checked 2026-12-30; next review 2027-03-31 and again at store-page submission, beta and launch. **Verify current platform policy** at every review; conservative values used.
- Business model: premium one-time purchase, base USD 19.99 (`ASM-025`); no ads, IAP, subscriptions, battle pass, live ops, accounts, telemetry, notifications or external service. No age gate or parent gate is required inside the game because no purchase, data sharing, external link or online feature exists; the store rating questionnaire and platform family settings remain the release controls.
- Data: v1.0 collects **no personal data** at runtime. Local save contains game progress/settings only. No privacy consent flow exists because nothing is collected; a plain-language privacy notice is still required on the store page.

## 2. Production plan and scope

### 2.1 MVP scope (what ships)

| Area | MVP scope | Out of MVP / cut list (in order) |
|---|---|---|
| Story | 4 regions, 14 story stages (including two finale variants), 60 beats, 4 Living Voices, 2 complete endings, Encore replay | Additional epilogue scenes; voiced dialogue; animated 3D cutscenes beyond tableaux and short character beats |
| Optional content | 6 Echo Studies (`LVL-X-01`–`06`), 42 Echo Motes, 6 purely cosmetic Workshop restorations, 4 loadout presets | Cut order if schedule slips (`OQ-013`): `X-06`, `X-05`, `X-04`, `X-02`, then `X-01`/`X-03`; cosmetics `COS-06`, `COS-05`; then reduce Tune UI polish. **Never cut:** 14 story stages, both endings, 4 Living Voices, 16 part families, free hints, accessibility core, save safety |
| Workshop | 3 Melody slots + 1 Coda slot, 24-slot Vault, 1,200 configurations, 4 Tune tiers, 4 presets, 6 cosmetics | Extra bodies/cores/accents after launch only; no fourth Body; no endless procedural instruments |
| Systems | 4 Verbs, 4 Affinities, 29 objects, Ensemble windows, Coda Perch, Rewind/Reset/Coda Lift, 3-tier hints, tutorial prompts | New Verb/Affinity; online sharing of instruments; user-generated content; multiplayer (BLOCKED — no network module) |
| Presentation | 2.5D plane-constrained 3D + 47 environment layers + 115 UI outputs + 18 VFX + 6 ending tableaux; 170 animations; 121 SFX bases / 222 variants; 30 music stems | Fully voiced characters; orchestral live recording; ultra-wide 32:9; console ports; mobile |
| Platforms | Windows PC via Steam, Steam Deck Verified target | macOS, Linux native, consoles, mobile, web |
| Business | Premium base purchase, no ads/IAP | Any ads/IAP/live-ops model would require new modules and a new ethics/consent audit |

### 2.2 Post-launch backlog (not committed in v1.0, `ASM-026`)

| Update | Window (ASM) | Candidate content | Gate / rollback |
|---|---|---|---|
| Update 1 — Stability & tuning | Weeks 1–4 | P0/P1 hotfixes, balance tunings from reviews/telemetry-free feedback, accessibility fixes | Any patch re-runs validator, replay, smoke, save migration; rollback to prior Steam build within one hour if P0 |
| Update 2 — Free Echo Pack (optional) | Weeks 5–8 | Two extra Echo Studies reusing existing kits (no new Verb/Affinity, no paid progression), small QoL | Only if M3 velocity and sales support; same validation/replay/ethics audit; no fake urgency or FOMO window |
| Update 3 — Quality & accessibility pass | Weeks 9–12 | Localisation groundwork for the most requested language (`OQ-007`), performance polish, additional cosmetic shelf slot if earned | Localisation only with full 150% / 140% layout matrix, font coverage, store metadata; rollback per patch |

No live events, daily rewards, limited-time offers, paid content, loot boxes or battle pass will be added to this title. Any future paid expansion would require a new design, pricing, rating and ethics review.

### 2.3 Definition of Done (DoD)

- **Feature:** requirement + acceptance criterion exists; design section and traceability links updated; code reviewed; automated tests pass; accessibility and reduced-motion variants present; save/load covered where persistent; no open P0/P1; performance within budget.
- **Stage:** `music-stage/1` valid; validator + canonical replay pass; every receiver within 5.0 u of a pad; hints Plan valid; exactly 3 Motes; no soft-lock; human play on PC and Deck; time within tier target ±25% or re-tiered; no placeholder art/audio in beta.
- **Screen:** every field in `screens-and-ui.md` §10 satisfied; all states implemented (default/loading/empty/error/locked where relevant); back, debounce, focus-loss, 150% text, keyboard and gamepad pass; real `ANM`/`SFX` IDs.
- **Asset:** contract fields complete; acceptance check passed in the actual camera/UI; licence/provenance logged; no `TEMP-ASSET`; LODs/import/compression set; review recorded.
- **Build:** Windows IL2CPP build promoted from CI; release scan proves no `MW_DEV`/debug console; version + manifest; smoke list passes on PC; Deck test passes; ethics/save/accessibility checks updated.

### 2.4 RACI (small team; one person may hold several roles)

| Role | Count (ASM) | Key responsibilities | Approval authority |
|---|---|---|---|
| Producer / game designer | 1 | Scope, design, milestones, level direction, decisions register, store copy, RACI owner | Scope changes, cut-list decisions, release go/no-go shared |
| Tech lead / Unity developer | 1 | Domain, save, data pipeline, input, build/CI, performance, Steam Deck | Technical baseline, save schema, release build sign-off |
| Unity developer / tools & UI | 1 | UI/UX, hint/tutorial systems, stage editor, tools, analytics-free QA hooks | UI system, tools, test automation |
| Art director / 3D artist | 1 | Art direction, character/object/instrument meshes, rigs, LODs, lighting | Asset visual sign-off |
| 2D/UI artist | 1 | Backdrops, UI art, icons, portraits, VFX flipbooks, store capsules | UI visual consistency, store art |
| Audio lead (contract) | 1 | Original score, instrument layers, SFX, mixing, haptics, music stems | Audio mix and loudness sign-off |
| QA lead (shared/part-time) | 0.5–1 | Test cases, replay/validator runs, playtests, device matrix, defect triage | Gate 4/6 test evidence sign-off |
| Legal/privacy reviewer (contract) | 0.2 | Privacy notice, licence/provenance, IP/trademark check, age-rating prep | Legal/privacy sign-off |
| Accessibility reviewer (contract) | 0.2 | Sound-off, reduced-motion, colourblind, Narrator, 150% audit | Accessibility sign-off |

### 2.5 Milestones (all durations `ASM`; design package is the starting baseline)

| Milestone | Window | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Design baseline | Complete 2026-12-30 | This package, registers, asset prompt pack, prototype/production plan | Every Deliverable Manifest item `Written` or `N/A`; validator passes; design baseline signed by owner | — |
| M1 — Prototype | Weeks 1–3 | Unity greybox P1 + adapted P2, bench overlay, 12 `TEMP-ASSET`s, 5-player Round 1 playtest | Gate 4 `PASS` (or `REVISE` and retest); crafting-understanding and want-to-play thresholds met; no P0 | M0; Unity project bootstrap; team available |
| M2 — Vertical slice | Weeks 4–10 | `LVL-01-01`, `01-03`, `01-04`, `02-01`, `02-02` with final art/audio kits, save, settings, bench/Satchel/Vault, tutorial, one full region | Internal vertical-slice review; 60 FPS target on min PC; systems `SYS-001`–`015` working; go/no-go for full production | M1 PASS; team confirmed (`OQ-006`); audio/art contracts active |
| M3 — System/content complete | Weeks 11–28 | All 14 story stages and 6 studies playable, all 16 part families, Coda Perch, 2 endings, 47 env layers, full audio/SFX, accessibility modes | All stages validator+replay pass; all requirements implemented; 0 open P0; content lock minus polish | M2 go; velocity ≥1 stage per 5–7 days; cut-list decisions if slip |
| M4 — Content complete / beta | Weeks 29–36 | Final art/audio replacement, all UI states, 150% layout, captions, 4 region overlays, ending tableaux; Round 2 playtest | Beta build feature/content complete; 0 placeholder; Round 2 metrics meet targets; accessibility internal pass | M3; playtest recruiting; localisation-ready string audit |
| M5 — Release candidate | Weeks 37–42 | Steam page, capsules, 6 real screenshots, 15–30 s preview video, age-rating questionnaires, privacy notice, licence/IP sign-off, Deck verification, 30-min soak | Gate 6 PASS: no P0/P1, save fault tests pass, performance measured, Ethics re-audit all PASS, store/legal sign-off | M4; external accessibility review (`OQ-011`); legal review |
| M6 — Launch | Week 44 (target) | Public build on Steam default branch, launch comms, day-1 patch readiness | Store live; support/incident process active; rollback build staged | M5 PASS; store page approved |
| Post-launch 90 days | Weeks 45–56 | Monitoring, hotfixes, tuning, optional free Echo Pack, localisation groundwork | Stability, review sentiment, no open P0/P1; decisions logged | M6 launch |

### 2.6 Work breakdown, cadence and budget (`ASM`, verify with vendors)

- **Cadence:** weekly design/implementation sync; two-week milestone demos; daily asynchronous build/CI status during M2–M5; content pipeline validation on every commit; playtest rounds at M1, M3 (internal) and M4 (Round 2); decision and assumption registers reviewed at every milestone.
- **Budget assumption:** 6–7 people × 11 months average loaded cost ≈ USD 170k–230k; contract music/SFX ≈ USD 20k–35k; contract art polish/store key art ≈ USD 10k–20k; fonts/tools ≈ USD 1k–3k (OFL fonts free; Unity free licence tier subject to eligibility); QA devices (one Steam Deck, one minimum PC, one mid PC) ≈ USD 2.5k–4k; Steam fee USD 100; legal/rating/IP search ≈ USD 3k–6k; contingency 10–15% ≈ USD 20k–40k. Total indicative **USD 220k–300k** (`ASM-014`, `ASM-025`). No user-acquisition spend is committed; a Steam demo, Next Fest participation and creator outreach are organic alternatives (`RSK-020`).
- **Build-start gate:** M0 design baseline accepted by the owner; Gate 4 protocol agreed; prototype pass criteria confirmed; Unity version/packages pinned; no open P0/P1 design gaps. Any scope change after sign-off goes to the Decision Log and re-traces requirements/tests.
- **Risk summary:** `registers/risk-register.md` has 20 active risks, including core fun (`RSK-001`), crafting-menu risk (`RSK-002`), instrument audio/visual coherence (`RSK-003`/`004`), determinism/soft-lock (`RSK-005`), onboarding (`RSK-006`), Ensemble fiddliness (`RSK-007`), scope (`RSK-009`), performance (`RSK-010`), save (`RSK-011`), accessibility (`RSK-012`), music rights (`RSK-013`), localisation readiness (`RSK-014`), policy (`RSK-015`), IP (`RSK-016`), economy (`RSK-017`), scope creep (`RSK-018`), Echo Studies (`RSK-019`) and discoverability (`RSK-020`).

## 3. Store and launch assets

### 3.1 Platform checklist (verify current requirements via `POL-*` at submission)

| Platform | App icon | Capsule / cover | Screenshots | Video | Short / long description | Keywords / category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Steam (Windows PC) | Library/Desktop icon per current Steamworks spec; master `AST-STORE-006` logo; icon derived from logo/emblem | Main, Small, Header, Library Capsule and Library Hero masters (`AST-STORE-001`–`005`), cropped to current exact sizes at export | **6** real 1920×1080 gameplay screenshots (`AST-STORE-008`–`013`), ordered per §3.3 | 15–30 s preview video built from real gameplay (`AST-STORE-014`) plus `AST-STORE-007` thumbnail | Provided below, English, accurate to build; no guaranteed claims | Indie, Adventure, Puzzle, Music, Relaxing, Story Rich, Cute, Building, 2.5D; verify current tags | ESRB E / PEGI 7 target (questionnaires at beta) | Complete content survey, AI disclosure (`POL-005`), Deck compatibility review (`POL-003`), no online services, no IAP/ads, privacy notice URL, support URL |

Steam is the only launch platform; PlayStation, Xbox, Nintendo, mobile, web, macOS and Linux native are **N/A — out of launch scope**. The game targets Steam Deck Verified through Steam Play/Proton.

### 3.2 Store copy (English source; review against `ETH-044`/`ETH-045` before publishing)

- **Title:** Music Workshop — The Symphony of a Silent World
- **Short description (≤ 300 characters target):** *"When the world forgot how to sing, one little clockwork inventor discovered that every broken thing could make a beautiful sound. Craft unique instruments, play their sound into the world, and help Melody wake four forgotten regions in a cozy 2.5D musical adventure."*
- **Long description:**
  *"Long ago, every town in the valley had its own music. Then came the Great Silence, and people slowly forgot what music felt like. Melody, a small clockwork inventor, finds her missing grandfather's abandoned workshop and one cracked flute — and discovers that the instruments she builds can physically change the world around her.*

  *Craft instruments from Bodies, Cores, Materials, Accents and Tuning. A wooden flute calls gentle wind that wakes sleeping flowers and lifts kites; a mechanical violin makes ghost bridges solid; a big drum pushes ore and rings ancient bells; a crystal piano restores forgotten places for a heartbeat. With your three-instrument Satchel and Coda the clockwork songbird at your side, combine their forces to open the way through four handcrafted regions.*

  *Laugh with Hush-Hollow, find courage in Anvil Heights, bridge Twofold Reach and climb the Quiet Spire, where the truth about the World Symphony waits. Meet a warm cast, collect Living Voices, bring every region's music back to life, and choose how the story ends.*

  *Features:*
  - *A workshop of your own: combine 4 instrument bodies, 12 cores, 4 materials, 4 accents and 5 tuning keys into instruments that look and sound like yours.*
  - *Sound that shapes the world: Gust, Resonance, Pulse and Bloom act on 29 handcrafted mechanisms across four regions.*
  - *A cozy 2.5D storybook world: handcrafted clockwork, paper-cut dioramas, adaptive music and 8–10 hours of story, puzzles and optional studies.*
  - *Play your way: no fail state, free Rewind and Reset, unlimited free hints, no ads, no purchases inside the game.*
  - *Accessible by design: completable with sound off, reduced-motion mode, high-contrast mode, colourblind-safe palette with shape backups, 150% text, keyboard/gamepad remapping and full captions.*
  - *Two complete endings and an Encore option to see both.*

  *No timers, no streaks, no daily grind, no loot boxes. Just a little inventor, a lot of broken things, and the sound they make."*

- **What's New template:** *"Patch [version]: [one-line summary of fixes/keyboard/gamepad/accessibility improvements]. No new purchases, no data collection."*
- **Keywords / tags:** as §3.1; avoid trademarked terms and competitor game names.
- **Competitor differentiation:** the instrument-crafting grammar (Body + Material + Core + Accent) with immediate physical world effects and the two-ending musical story; no combat, fail state, ads or live ops. Do not name or disparage competitors in store copy. Claimed playtime "6–8 hours main path, 8–10 hours with optional studies" is `ASM` and must be confirmed by Round 2 before publishing.
- **Copy rules:** no "addictive", "you won't be able to stop", "guaranteed", "best", "#1", "must-buy", countdowns, launch-discount pressure, "limited time", "only today"; pricing shown by Steam automatically.

### 3.3 Screenshot and preview-video plan

- **Screenshots (6, 1920×1080, real gameplay only, no fake UI or placeholder art):**
  1. `AST-STORE-008` — Crafting Bench: the instrument grammar and live modular preview (the key differentiator).
  2. `AST-STORE-009` — Lullaby Lane: Melody plays a Gust ribbon that wakes two Sleepbells, Coda nearby, clean HUD.
  3. `AST-STORE-010` — Coda Perch: Coda holds the piano while both Ghost Gears turn and the bridge restores.
  4. `AST-STORE-011` — The Quiet Spire: four Verb ribbons around a four-signature ensemble with Living Voice strip.
  5. `AST-STORE-012` — The Last Score choice: two equal ending cards, readable outcomes, no cursor on a recommendation.
  6. `AST-STORE-013` — Restored workshop hub: all handmade instruments on the Vault shelf, window garden, cosmetic lanterns.
- **Ordering:** first screenshot must prove "you build instruments and they change the world"; later screenshots broaden world, cast, choice and home. Captions ≤ 60 chars, factual, no fake review quotes.
- **Preview video storyboard (15–30 s, 1920×1080, 30/60 fps, no spoilers of the endings):**

| Time | Visual (real gameplay) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | Silent grey village; Melody plays one flute note; a Sleepbell blooms in colour | "When the world forgot how to sing…" | Near silence → single flute note + soft bloom chime | Hook in first 3 seconds; show the promise |
| 3–8 s | Bench: parts snap into a Wooden Reed Flute, then a Lumen Quartz Chime Piano; Test Phrase shape | "Build instruments from broken parts." | Workshop theme + instrument layers | Prove the crafting system |
| 8–13 s | Kite lifts, Glider Kite rises; click to Resonance ghost bridge becoming solid; Pulse pushes an ore cube | "Every sound changes the world." | Layered instrument phrases and object responses | Prove the core mechanic variety |
| 13–18 s | Unheard Bridge: Coda on Perch, gears turn, bridge forms, east/west chimes answer, finches | "Combine your instruments. Wake a region." | West/east motifs joining into duet | Show Ensemble and emotional payoff |
| 18–24 s | Restored workshop, cast wave, Journal/Living Voice strip, ending cards without spoiling text | "A cozy 2.5D story about the sounds we share." | Warm workshop/region theme swelling | Emotional promise and scope |
| 24–30 s | Title lockup, "Coming [window/year]" and wishlist line | "Music Workshop — Wishlist now" | Title motif, gentle resolve | Call to action; no fake urgency |

No voice-over required; text captions on every card; captions available for the video; music is original from `MUS-003/004/005/008`.

## 4. Beta, soft-launch checklist and 90-day plan

### 4.1 Beta and pre-launch gates (Standard checklist)

- **Beta window:** 3–4 weeks with a small closed group (10–20 players plus 2 accessibility reviewers) before public launch (`ASM`). Since there is no telemetry, feedback comes from moderated sessions, written surveys, Steam demo responses and store-page conversion; no personal data is collected by the game.
- **Round 2 playtest (M4):** 5–8 target players plus at least 2 accessibility/low-skill testers; tasks include first 30 seconds, tutorial, one new mechanic, one Reset/Rewind, one reward moment, one stage ending, settings and sound-off check; measures from `test-notes.md` §6. **Go/no-go:** Gate 4-style thresholds (≥4/5 understand, ≥4/5 want to play more, median enjoyment ≥4, median fairness ≥4, ≥4/5 explain Body+Material, 0 P0/P1) or fix-and-retest; no public launch while a threshold fails without owner-approved exception in the Decision Log.
- **Soft-launch/Steam demo:** participate in a Steam demo/festival with the first region (P1 + P2 + `LVL-01-04`) if build timing allows; measure demo completion, wishlist conversion, public-playtest survey sentiment and crash-free sessions via platform crash reports only if the platform provides them; no in-game telemetry. Gate: wishlist velocity and sentiment reviewed at M5; no fake urgency or countdown in demo/store.
- **Launch checklist:** store assets in every required size; 6 real screenshots and 15–30 s video; accurate English description and tags; content survey complete; privacy notice URL and support email live; ESRB/PEGI questionnaires complete; AI disclosure answer ready; Deck verification submitted; no placeholder; save fault tests pass; 30-min soak pass; Ethics re-audit all PASS; accessibility review signed; rollback build staged in Steam; support/FAQ ready; patch notes template ready.

### 4.2 90-day post-launch plan (with rollback/kill switches)

| Weeks | Focus | Actions | Rollback / kill switch | Review cadence |
|---|---|---|---|---|
| 1–2 | Monitor & hotfix | Triage reviews, support reports, crash patterns; fix P0/P1 only; no balance churn without evidence | Steam default branch reverted to previous known-good build within 1 hour if P0; save schema forward-compatible | Daily during week 1, then every 2 days |
| 3–4 | Tune from evidence | Adjust hint copy, difficulty parameters via `DEC`, performance on Deck; respond to reviews within 3 business days (`ASM`) | Each patch re-runs validator/replay/smoke; rollback to prior build if regression | Weekly |
| 5–8 | Optional free Echo Pack | If M3 velocity and sales support: add 2 studies reusing kits (no new Verb/Affinity), new validation/replay/ethics rows | Ship as normal patch; remove pack via build rollback if any stage fails; no live server kill switch needed | Weekly; go/no-go at week 5 |
| 9–12 | Localisation groundwork / quality | Only if demanded and resourced: add one language with full 150%/140% layout, font and store metadata; performance and accessibility polish | Language ships only with full QA; revert to English-only build if layout fails; no partial localisation | Week 12 review and post-mortem |

No seasonal events, daily rewards, limited-time offers, paid power, loot boxes, battle passes or FOMO mechanics are planned. Every change requires a `DEC`, updated traceability/tests and an Ethics re-check; any new monetisation, data collection or online feature stops the release and re-routes the affected modules.

## 5. Legal, privacy and compliance

### 5.1 Age rating and content descriptors

- **Target audience:** 9+ family-friendly (`ASM-004`); reading age 9+; no child-directed advertising or data collection.
- **Rating preparation:** ESRB **E (Everyone)** target; PEGI **7** target; IARC questionnaire only if a participating storefront requires it. Descriptors expected: none for violence, language, sex, drugs, gambling, online interaction or purchases; content notes for "mild thematic elements (a missing grandparent, a silent world)". Final questionnaires at M5; verify current rating rules (`POL-006`, `POL-007`, `POL-008`).
- **Family suitability:** no chat, UGC, external links, accounts or social features; no in-game purchases; no ads. The store page states "No in-game purchases, no ads, no data collection."

### 5.2 Privacy notice and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Game progress and settings (local save) | Remember story, instruments, unlocks, settings | Yes, local only | Not personal data as designed (no identifiers); contract/legitimate interest if local file treated as user data | The player's device | Nobody | Until the player deletes the save | Delete slot in game or remove local save folder | N/A — no collection by developer | Applies equally to children; stored locally only |
| Telemetry, analytics, crash uploads, account, email, device ID, IP-linked data | N/A — none collected | No | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Microphone, camera, contacts, location, photos | N/A — no such permissions or features | No | N/A | N/A | N/A | N/A | N/A | N/A | N/A |

- **Privacy notice outline (store page + in-game Credits/Manual link text, no automatic browser opening):** what the game is; that it collects **no personal data**, has no accounts, no telemetry, no ads, no in-game purchases and no online features; that saves/settings are stored only on the player's device and can be deleted in-game; the support contact (email alias on the store page; not embedded in the game); rights and how to exercise them (contact); children's privacy; changes to the notice; effective date. Regional frameworks (GDPR, UK GDPR, CCPA/CPRA, COPPA) are addressed by the no-collection design; legal counsel verifies the final notice (`POL-009`–`POL-011`).
- **Children:** no personal information is collected from anyone; no behavioural advertising; no social pressure; no external links auto-open; no parent gate is needed because there is no purchase, data sharing, external link or online feature inside the game. The store page's age rating and platform family settings carry the parental controls.
- **Ad and IAP disclosures:** the game **contains no ads and no in-game purchases**. Store page states this plainly. There are no loot boxes, randomized paid items, battle passes or subscriptions. If this ever changes, the game must stop release, re-route Monetization/Retention/Analytics modules, add consent and parent-gate design, and re-run the Ethics Audit.

### 5.3 Licence register

All third-party items are listed; proofs kept in the project `licences/` folder (to be created and populated before M2). "Commercial use" must be verified for each proof; no asset ships without a row.

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Unity 6 LTS (6000.0.x) + URP + TextMeshPro + Input System + Addressables + Cinemachine + Localization + Test Framework | Unity Technologies | Engine / packages | Unity Companion License and platform terms; verify seat eligibility | Yes under valid Unity licence | Per Unity terms (typically none in-game beyond engine notice) | Permitted under terms | Unity package manifests + licence folder; verify current Unity terms | Pending at M2 |
| `LIC-002` | `unity-publishing-pipeline` | WaterWheelSite (org-owned) | Build/release tooling | Org-owned; verify LICENSE in repo | Yes (org use) | Internal | Permitted | Org repo licence file | Pending at M2 |
| `LIC-003` | `game-dev-unity-skills` | WaterWheelSite (org-owned) | Reference documentation | Org-owned; verify LICENSE before copying snippets | Reference use only | Internal | N/A | Org repo licence file | Pending at M2 |
| `LIC-004` | Fraunces | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | OFL notice kept; no in-game attribution required unless licence requires | Permitted | Google Fonts / OFL proof in licences/ | Pending at M2 |
| `LIC-005` | Atkinson Hyperlegible | Braille Institute / Google Fonts | Font | SIL Open Font License 1.1 | Yes | OFL notice kept | Permitted | Google Fonts / OFL proof in licences/ | Pending at M2 |
| `LIC-006` | Original score, instrument layers, SFX (`MUS-*`, `SFX-*`) | Contract composer/audio lead (commission) | Audio | Work-for-hire / exclusive distribution rights in game, trailers, store | Yes | Negotiated in contract | Permitted | Signed commission contract + stems delivery | Pending at M1 contract |
| `LIC-007` | Original art, UI, VFX, characters, environments (`AST-*`) | WaterWheel team / commissioned artists | Art | Org-owned work-for-hire; provenance log per asset | Yes | None required | Permitted | Artist agreements + provenance log | Pending at M2 |
| `LIC-008` | Python 3 and standard library (build tools) | Python Software Foundation | Tooling (not shipped) | PSF License | N/A — not distributed in game | Not required | N/A | Tool environment notes | N/A |
| `LIC-009` | Git / Git LFS (development tooling) | Open source | Tooling (not shipped) | GPL-2.0 (tool only) | N/A — not linked | Not required | N/A | Tooling notes | N/A |
| `LIC-010` | Steamworks SDK / Steam distribution | Valve | Platform distribution | Steam Distribution Agreement; Steamworks terms | Yes under Steamworks agreement | Per Steam terms | Per Steam terms | Steamworks partner records | Pending at M2 |
| `LIC-011` | Optional reference/placeholder assets (prototype only) | None sourced; all `TEMP-ASSET` primitives made in-engine | Placeholder art | Org-owned | N/A — never shipped | None | N/A | Prototype record | N/A |

**AI-assisted content:** default is human-authored or human-retopologised final assets (`ASM-024`); any generative-AI-assisted concept, texture, icon or audio draft must be recorded in the provenance log with tool/role and disclosed on the store survey as required (`POL-005`, `OQ-009`). No AI-generated output is copied from an unlicensed source or trained on protected characters.

### 5.4 IP clearance and originality

- **Title search:** "Music Workshop" is a descriptive working title; formal trademark and store similarity search is required before store-page creation (`OQ-001`). If the title or subtitle collides, rename before asset lock and update every ID/register occurrence via a `DEC`.
- **Mechanics/art originality:** the combination of modular instrument crafting and physically transforming sound is the game's own expression; no existing game's characters, levels, UI, music, sound effects, story or art are copied. Inspirations are limited to broad genre conventions (music-making games, crafting, side-view puzzle adventures).
- **Character names:** Melody, Coda, Aurel Vox, Mara Bellweather, Tobin, Orin, Brindle, Sena, Daro and the Twin Finches are original working names; run a character-name similarity search alongside the title search and rename if needed.
- **Audio:** all music/SFX are original commission work with signed rights; no library track or sampled copyrighted melody is used. The composer confirms originality in writing.
- **Fonts:** OFL permits embedding and commercial use; keep licence files with the project and include notices in Credits.
- **Provenance:** maintain `licences/provenance.csv` for every asset (human author, tools, date, source); required for store AI disclosure and legal review.

### 5.5 Support, incident handling and sign-off

- **Support contact:** `support@waterwheel.example` placeholder alias on the store page (real address must be created before M5; not embedded in game). FAQ: save location, how to back up saves, how to report a bug (no personal data needed), accessibility feedback, refunds handled through Steam.
- **Incident process:** detect (review/support/QA) → classify P0/P1 → contain (rollback Steam build or hotfix; no in-game kill switch exists because there is no online service) → notify owner within 24 hours for privacy/purchase/policy issues → fix → verify → document in Decision/Risk log and re-run Ethics Audit if relevant.
- **Security note:** no secrets in client; no accounts or network calls; no PII in logs or saves; local logs contain only error codes and stage IDs and can be cleared in Settings → Save Info → "Open log folder" text guidance.

### 5.6 Sign-off table (design baseline and release gates)

| Role | Name | Design baseline (M0) | Release candidate (M5) | Exceptions with owner |
|---|---|---|---|---|
| Product owner / producer | _to be signed_ | Pending | Pending | None at design; cut list owned by producer |
| Tech lead | _to be signed_ | Pending | Pending | Runtime/Deck verification HOLD until build |
| Art director | _to be signed_ | Pending | Pending | Asset production HOLD |
| Audio lead | _to be signed_ | Pending | Pending | Audio production/loudness HOLD |
| QA lead | _to be signed_ | Pending | Pending | Gate 4/6 execution HOLD |
| Accessibility lead | _to be signed_ | Pending | Pending | External review HOLD (`OQ-011`) |
| Legal / privacy reviewer | _to be signed_ | Pending | Pending | Final privacy notice, IP search, rating HOLD |
| Accessibility / ethics reviewer | _to be signed_ | Pending | Pending | RC Ethics re-audit HOLD |

**Sign-off meaning:** design baseline confirms this document set and the `ASM` defaults are accepted for production start; release-candidate sign-off requires a tested build and all Gate 6 evidence. This package records design-stage status only; no build or legal sign-off is claimed.

## 6. Acceptance checklist

- [x] Every platform policy item has a `POL` row with source URL, checked date, owner and next review, and the consuming sections say verify current platform policy.
- [x] Store assets, copy, preview-video storyboard and screenshot plan are specified for Steam; no non-launch platform is silently omitted.
- [x] Soft-launch/beta plan has a 3–4 week window, metrics and go/no-go gates (`ASM`), with no in-game telemetry.
- [x] MVP scope, cut list, roles/DoD, milestones, budget assumptions and a 20-row risk register exist.
- [x] Age rating, privacy notice/data inventory, children's rules, no-ads/no-IAP disclosure and licence register are specified.
- [x] Trademark/similarity and IP clearance are specified as required before store page; no clearance is falsely claimed complete.
- [x] 90-day post-launch plan has rollback/kill switches and review cadence.
- [x] Legal/privacy sign-off owner and pending status are recorded; no legal sign-off is claimed.
- [x] No store copy violates `references/ethics.md` rule 15 or promises retention, revenue or addiction; "playtime 6–8 hours" is marked `ASM` and must be confirmed by Round 2.
- [ ] Final legal review, trademarks, privacy notice, age-rating questionnaires, Steam page approval, provenance log and all sign-offs — **HOLD — pending production, build and counsel**.

**Compliance note:** this file owns production/release scope, store plan, legal/privacy/licence records and sign-off. Policies are in `registers/policy-register.md`; risks in `registers/risk-register.md`; ethics in `ethics-audit.md`; performance budgets in `technical-plan.md`; technical/policy checks in `test-notes.md`.
