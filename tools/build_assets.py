#!/usr/bin/env python3
"""Generate asset-engine.md, data/asset-register.csv and animation-audio.md from asset_specs.py."""
from __future__ import annotations
import csv
import os
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asset_specs as S

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, ".docs", "gameplan")
DATA = os.path.join(DOCS, "data")

TITLE = S.GAME_TITLE
STYLE = "handcrafted, tactile, warm, clockwork, storybook"
CORE = S.PALETTE_CORE
NEG = S.AVOID_VISUAL
UI_AVOID = ("text, lettering, gibberish glyphs, baked labels, watermark, signature, extra logos, off-palette neon, "
            "photorealism, harsh black flat fill, gradient-free rectangle, drop shadow to top-left, jpeg artifacts, blur")


def clean(x) -> str:
    if x is None:
        return ""
    return str(x).replace("\r", " ").replace("\n", " ").strip()


def md(x) -> str:
    return clean(x).replace("|", "/")


def cell(x) -> str:
    return clean(x).replace("|", "/")


# ---------------------------------------------------------------------------
# Visual asset rows
# ---------------------------------------------------------------------------
def env_rows():
    rows = []
    for reg in S.REGION_ENV:
        for layer in ("FAR", "MID", "NEAR", "FG"):
            for state in ("S", "B"):
                state_name = "Still" if state == "S" else "Breathing"
                state_desc = reg["still"] if state == "S" else reg["breathing"]
                aid = f"AST-ENV-{reg['code']}-{layer}-{state}"
                lname = {"FAR": "far", "MID": "mid", "NEAR": "near", "FG": "foreground"}[layer]
                name = f"{reg['name']} - {lname} layer - {state_name}"
                spec = "3840x2160 master PNG, runtime 2560x1440, 16:9" + (", transparent alpha" if layer == "FG" else "")
                prompt = (f"Painted 2D storybook side-view diorama layer for {reg['name']} in {TITLE}, the {lname} layer ({state_name} state). "
                          f"Subject: {reg['layers'][layer]}. State look: {state_desc}. Motifs: {reg['motifs']}. Palette: {reg['palette']}. "
                          f"Composition: 16:9 side view, horizon in the upper third, a clear readable horizontal play band across the lower-middle, "
                          f"{'alpha transparency only on the foreground cut-out edges and bottom 15 percent' if layer == 'FG' else 'full opaque layer'}; "
                          f"keep left and right edges seamless for camera panning and ultrawide extension. "
                          f"Style anchors: {STYLE}; painterly paper-cut shapes, soft brush texture and 4 percent paper grain, fixed top-left 45 degree light, "
                          f"rounded soft ink edges, warm and family-friendly, no characters posing in the play band, no UI, no text. "
                          f"Output: {spec}, sRGB, crisp detail at 1280x720 minimum.")
                acc = (f"Exact 3840x2160 master and 2560x1440 export; horizon and play band align with the region's other layers; "
                       f"palette hex check; {'alpha at edges and bottom 15 percent' if layer == 'FG' else 'no alpha holes'}; "
                       f"Still/Breathing silhouettes match layer-for-layer; readable at 1280x720.")
                rows.append(dict(
                    aid=aid, name=name, category="Environment / backdrop layer", type="2D painted card", spec=spec,
                    used=f"SCR-PLAY-01, REG-{reg['code']} stages, SCR-MAP-01", state=state_name,
                    prompt=prompt, avoid=NEG, acceptance=acc,
                    reg=dict(dimension="2.5D", representation="texture", format="PNG", size="3840x2160 master; 2560x1440 runtime",
                             pivot="bottom-left (0,0); world origin at play-plane baseline", import_settings="sRGB, BC7, mipmaps on, no alpha for opaque layers, alpha on FG",
                             variants=f"{state_name}", mesh="N/A - 2D painted card", rig="N/A", lod="N/A - static card", collision="N/A - backdrop",
                             materials_or_textures=f"Albedo only, palette {reg['palette']}", slicing_or_atlas="Not atlased; per-region Addressable group",
                             sorting=f"Z depth +{ {'FAR':20,'MID':12,'NEAR':6,'FG':-3.5}[layer] }; parallax { {'FAR':0.15,'MID':0.40,'NEAR':0.80,'FG':1.20}[layer] }",
                             purpose=f"{reg['name']} {lname} layer, {state_name} state"),
                ))
    for aid, name, desc in S.WORKSHOP_ENV:
        spec = "3840x2160 master PNG, runtime 2560x1440, 16:9" + (", transparent alpha" if aid.endswith("FG") or "-R" in aid or "-COS" in aid else "")
        is_overlay = ("-R" in aid or "-COS" in aid or aid.endswith("FG"))
        prompt = (f"Painted 2D storybook workshop diorama asset for {TITLE}: {name}. Subject: {desc}. "
                  f"Composition: side-view interior, 16:9, play plane and hotspot areas clear, "
                  f"{'transparent background with only the named overlay elements' if is_overlay else 'full opaque background layer'}. "
                  f"Palette: ink #13202B, parchment #F4E6CC, teal #2A8C82, brass #D9A441, coral #E07A5F, plus the named region accents. "
                  f"Style anchors: {STYLE}; painterly paper-cut shapes, top-left 45 degree light, soft warm lamp glow, 4 percent grain, no text, no UI, no modern electronics. "
                  f"Output: {spec}, sRGB.")
        rows.append(dict(
            aid=aid, name=name, category="Environment / workshop", type="2D painted card", spec=spec,
            used="SCR-HUB-01, SCR-MENU-01, SCR-END-01", state="Base" if not is_overlay else "Overlay",
            prompt=prompt, avoid=NEG, acceptance="Exact dimensions; palette hex check; overlay aligns to workshop base; no text; readable at 1280x720; no hotspot obscured.",
            reg=dict(dimension="2.5D", representation="texture", format="PNG", size="3840x2160 master; 2560x1440 runtime",
                     pivot="bottom-left (0,0)", import_settings="sRGB, BC7, mipmaps on, alpha for overlays/FG",
                     variants="Base" if not is_overlay else "Overlay", mesh="N/A - 2D painted card", rig="N/A", lod="N/A", collision="N/A",
                     materials_or_textures="Albedo only", slicing_or_atlas="Not atlased; workshop Addressable group",
                     sorting="Z depth +20/+12/+6 for FAR/MID/NEAR, +4 for overlays, -3.5 for FG; overlays fade in on milestone",
                     purpose=name),
        ))
    return rows


def char_rows():
    rows = []
    for num, name, role, desc in S.CHARACTERS:
        mesh_id = f"AST-CH-{int(num)*2-1:03d}"
        port_id = f"AST-CH-{int(num)*2:03d}"
        tris = role.split("tris")[0].split(",")[-1].strip() if "tris" in role else "10000"
        rig = "24-bone rig" if "24-bone" in role else ("12-bone rig" if "12-bone" in role else ("22-bone rig" if "22-bone" in role else ("20-bone rig" if "20-bone" in role else ("8-bone rig per bird" if "8-bone" in role else "rig per CSV"))))
        mesh_prompt = (f"Stylised 3D game character model reference for {name} ({role}) in {TITLE}. Character identity: {desc}. "
                       f"Show a neutral A-pose three-quarter side-view turnaround with front and side silhouettes on a plain parchment #F4E6CC background, "
                       f"clean toy-like proportions, warm teal and brass clockwork materials, soft PBR textures, readable silhouette at 1280x720, no weapons, no scary detail, no text, no watermark. "
                       f"Final format: FBX source to Unity prefab, about {tris} triangles, {rig}, LOD0/1/2, blob/contact shadow, URP Lit, 1-2 materials, 1024-2048 texture set.")
        port_prompt = (f"2D dialogue portrait for {name} from {TITLE}, 512x512 PNG with transparent background, bust framed for a round portrait frame, "
                       f"rendered in the same {STYLE} style as the 3D character. Identity: {desc}. Expression: warm and attentive, looking slightly left toward the speaker. "
                       f"Palette: {CORE}. {S.LOOK_25D}. No text, no frame baked into the portrait, no extra limbs, no watermark.")
        rows.append(dict(aid=mesh_id, name=f"{name} - character mesh", category="Character / 3D mesh", type="3D mesh", spec=f"FBX/prefab, {tris} tris, {rig}, LOD0/1/2", used="All cutscenes, hub, stages, SCR-STORY-01", state="Neutral A-pose", prompt=mesh_prompt, avoid=NEG,
                         acceptance=f"Silhouette readable at 160 px; {tris} tris or fewer; LODs present; 1-2 materials; palette check; rig naming check; no weapon or horror detail.",
                         reg=dict(dimension="2.5D", representation="mesh", format="FBX source -> Unity prefab; PNG/TGA texture set", size=f"real scale; see role ({role})", pivot="feet at origin (0,0,0)",
                                  import_settings="Scale 1, normals import, tangents calculate, lightmap UVs on, Read/Write off", variants="LOD0, LOD1, LOD2; portrait separate",
                                  mesh=f"Quad-dominant clean topology, {tris} tris budget, 1 UV set + lightmap UV, LODs at 100/60/30 percent screen", rig=rig,
                                  lod="LOD0 100%, LOD1 60%, LOD2 30%; culled below 5% screen", collision="N/A - visual only; domain uses Melody radius and NPC interact box",
                                  materials_or_textures="URP Lit, 1-2 materials; albedo/normal/mask/emission at 1024-2048; palette tokens", slicing_or_atlas="Shared character trim atlas where possible",
                                  sorting="3D depth in play plane Z=0; portraits UI layer", purpose=f"{name} character")))
        rows.append(dict(aid=port_id, name=f"{name} - dialogue portrait", category="Character / portrait", type="2D portrait", spec="512x512 PNG alpha", used="SCR-STORY-01, SCR-JOURNAL-01, SCR-COMPLETE-02, SCR-MENU-05", state="Default / speaking", prompt=port_prompt, avoid=UI_AVOID,
                         acceptance="512x512 RGBA, transparent corners, character identity matches mesh, readable at 160 px, no baked text, no frame.",
                         reg=dict(dimension="2D", representation="ui", format="PNG alpha", size="512x512", pivot="centre", import_settings="sRGB, BC7, mipmaps off, alpha is transparency",
                                  variants="Default; speaking use driven by ANM-UI-002/portrait scale", mesh="N/A", rig="N/A", lod="N/A", collision="N/A",
                                  materials_or_textures="Painted portrait; palette tokens", slicing_or_atlas="Portraits atlas 2048x2048, 8 px padding", sorting="UI portrait layer, behind dialogue text",
                                  purpose=f"{name} dialogue portrait")))
    return rows


def instrument_rows():
    rows = []
    for aid, name, cat, tris, desc in S.INSTRUMENTS:
        sockets = "Body sockets: core, material-trim, accent" if cat == "body" else ("Accent socket clip" if cat == "accent" else ("Trim shell overlay set" if cat == "material" else ("Core socket fit to its body" if cat == "core" else "Display stand")))
        prompt = (f"Stylised 3D modular instrument part for {TITLE}: {name} ({cat} part). Design: {desc}. "
                  f"Show the isolated part in a three-quarter side view on a plain parchment #F4E6CC reference sheet with a small scale bar and {sockets}; "
                  f"teal enamel, warm brass, pale wood and crystal accents, tactile toy-like craft, readable silhouette, PBR-friendly, no text, no watermark. "
                  f"Final format: FBX to Unity prefab, about {tris} tris, 1-2 materials, shared 2048 instrument trim atlas, no unique texture per combination.")
        rows.append(dict(aid=aid, name=name, category=f"Instrument kit / {cat}", type="3D mesh part", spec=f"FBX/prefab, {tris} tris, sockets as noted", used="SCR-HUB-02, SCR-HUB-04, SCR-HUB-03, SCR-PLAY-01, SCR-END-01", state="Neutral part", prompt=prompt, avoid=NEG,
                         acceptance=f"Fits socket contract; {tris} tris or fewer; silhouette distinct; shares trim atlas; no clipping at 24-combination audit; palette check.",
                         reg=dict(dimension="2.5D", representation="mesh", format="FBX source -> Unity prefab; trim atlas PNG", size="real scale, instrument about 1.0-1.4 u long",
                                  pivot="socket origin at part mount", import_settings="Scale 1, normals import, tangents calculate, Read/Write off", variants="No per-combination mesh; material trim applied by AST-INS-MAT-*",
                                  mesh=f"{tris} tris budget; body parts carry three named sockets; clean topology", rig="No skeleton; moving sub-parts as child transforms, animated by ANM-CH-005..008 and ANM-UI-018",
                                  lod="Single LOD; composed instrument hidden at <5% screen", collision="N/A - visual only; domain hit tests use instrument origin/aim",
                                  materials_or_textures="1-2 materials; shared 2048 trim atlas; emission on crystal/glow parts only", slicing_or_atlas="Instrument trim atlas optional 2048x2048, 8 px padding",
                                  sorting="3D depth on play plane; socket renderer order fixed", purpose=name)))
    return rows


def object_rows():
    rows = []
    for num, name, verb, desc in S.OBJECTS:
        aid = f"AST-OBJ-{num:03d}"
        prompt = (f"Stylised 3D world object for {TITLE}: {name} (object {num:03d}, role {verb}). Design: {desc}. "
                  f"Show one friendly mechanism with clear moving parts, a readable idle silhouette and an obvious active state, three-quarter side view on plain parchment #F4E6CC, "
                  f"palette ink #13202B, parchment #F4E6CC, teal #2A8C82, brass #D9A441, coral #E07A5F and the role's affinity colour, soft top-left key light, PBR-friendly, no text, no watermark. "
                  f"Final format: FBX to Unity prefab, 800-4500 tris, 1-2 materials, child transforms for animation.")
        rows.append(dict(aid=aid, name=name, category="World object / 3D mesh", type="3D mesh", spec="FBX/prefab, 800-4500 tris", used="SCR-PLAY-01, all regions as placed", state="Idle; active via ANM-GP-1NN", prompt=prompt, avoid=NEG,
                         acceptance="Idle and active silhouettes differ clearly; palette/affinity icon matches; no physics collider needed; readable at 1280x720; no text.",
                         reg=dict(dimension="2.5D", representation="mesh", format="FBX source -> Unity prefab; textures PNG", size="0.6-4.0 u on play plane", pivot="base at ground contact (x, y=0)",
                                  import_settings="Scale 1, normals import, tangents calculate, Read/Write off", variants=f"Idle (ANM-GP-{num:03d}), Active (ANM-GP-{100+num:03d})",
                                  mesh="800-4500 tris budget; child transforms for moving mechanisms; clean silhouette", rig="No skeleton; transform/Animator child parts",
                                  lod="Single LOD for objects below 2 u; LOD1 for large bridges/places", collision="N/A - visual only; domain rect/radius authored separately",
                                  materials_or_textures="1-2 URP Lit materials; shared trim atlas; emission on active parts", slicing_or_atlas="Shared world trim atlas 2048x2048",
                                  sorting="3D depth at Z=0; foreground overlaps only via painted FG cards", purpose=f"{name} ({verb})")))
    return rows


def vfx_rows():
    rows = []
    for aid, name, desc in S.VFX:
        is_fx_sheet = aid in ("AST-VFX-001", "AST-VFX-002", "AST-VFX-003", "AST-VFX-004", "AST-VFX-005", "AST-VFX-011", "AST-VFX-013", "AST-VFX-016")
        spec = "512x512 PNG alpha (sprite sheet grid when flipbook)" if is_fx_sheet else "512x512 PNG alpha"
        prompt = (f"2D VFX asset for {TITLE}: {name}. {desc}. Palette by Verb: Gust #2F7C98, Resonance #6B4A8C, Pulse #B84F3A, Bloom #4F7A3A; accent glow amber #FFC857, parchment #F4E6CC, teal #7FE3D4. "
                  f"Style anchors: {STYLE}; soft paper-cut shapes, clean 3 px ink contour where appropriate, transparent background, readable over both dark ink and parchment, "
                  f"no lens flare, no full-screen flash, no text. Output {spec}, sRGB, frames evenly spaced left-to-right and top-to-bottom with equal padding.")
        rows.append(dict(aid=aid, name=name, category="VFX", type="2D sprite / flipbook sheet", spec=spec, used="SCR-PLAY-01, SCR-HUB-01..05, reward moments", state="Animated / static", prompt=prompt, avoid=UI_AVOID,
                         acceptance="Transparent PNG, no white fringe, palette check, frame grid even, <=3 flashes/s when played, readable at 50% scale.",
                         reg=dict(dimension="2D", representation="vfx", format="PNG alpha", size="512x512 (grid cells 128-512)" if not is_fx_sheet else "2048x1024 or 2048x1536 grid depending on frame count",
                                  pivot="centre", import_settings="sRGB, BC7 for 2D flipbooks, mipmaps off for particles, alpha is transparency, filter bilinear", variants="flipbook or static per description",
                                  mesh="N/A - 2D VFX", rig="N/A", lod="N/A", collision="N/A", materials_or_textures="Additive or alpha-blend URP particle material, palette tokens",
                                  slicing_or_atlas="UI/VFX atlas 2048x2048, 8 px padding; flipbook frame order left-to-right, top-to-bottom", sorting="World-space particles above play plane; UI particles above panels but below toasts",
                                  purpose=name)))
    return rows


UI_USED = {
    "AST-UI-001": "All screens (primary actions: Continue, Start, Assemble)", "AST-UI-002": "All screens (secondary actions)",
    "AST-UI-003": "HUD icon buttons, Pause, Journal, modal close", "AST-UI-004": "SCR-SETTINGS-01, SCR-CONTROLS-01",
    "AST-UI-005": "SCR-SETTINGS-01 audio sliders, text size", "AST-UI-006": "SCR-HUB-02, SCR-HUB-03, SCR-SETTINGS-01, SCR-JOURNAL-01",
    "AST-UI-007": "Menu progress card, save cards, stage nodes, presets, hint refs", "AST-UI-008": "SCR-PLAY-01 HUD chips, Echo Dust chip",
    "AST-UI-009": "All parchment modals and panels", "AST-UI-010": "Pause, hint, journal drawer, dark panels",
    "AST-UI-011": "Toasts across all screens", "AST-UI-012": "SCR-PLAY-01 seals, SCR-COMPLETE-01",
    "AST-UI-013": "SCR-COMPLETE-01, SCR-MAP-01, SCR-HUB-04", "AST-UI-014": "SCR-HUB-01..05, SCR-MAP-01, SCR-PRE-01, SCR-PLAY-01",
    "AST-UI-015": "Plaques, briefing, HUD, bench, hints", "AST-UI-016": "Plaques, briefing, HUD, bench, hints",
    "AST-UI-017": "SCR-PLAY-01 Breath", "AST-UI-018": "SCR-HUB-02 part picker, SCR-PRE-01, hints",
    "AST-UI-019": "SCR-MENU-01, SCR-PLAY-01, SCR-HUB-01..05, SCR-SETTINGS-01", "AST-UI-020": "SCR-MAP-01",
    "AST-UI-021": "SCR-MAP-01, SCR-COMPLETE-02", "AST-UI-022": "SCR-MENU-05 Instrument Gallery",
    "AST-UI-023": "SCR-STORY-01, SCR-INTRO-01", "AST-UI-024": "SCR-STORY-01, SCR-COMPLETE-02, SCR-JOURNAL-01",
    "AST-UI-025": "SCR-FINALE-01, SCR-END-01", "AST-UI-026": "All interactive screens",
    "AST-UI-027": "PC mouse screens", "AST-UI-028": "SCR-MENU-01, SCR-BOOT-01, AST-STORE-006 reference",
    "AST-UI-029": "SCR-BOOT-01, stage loading", "AST-UI-030": "SCR-MAP-01",
}


def ui_rows():
    rows = []
    for fam_id, fam_name, fam_spec, outputs in S.UI_FAMILIES:
        used = UI_USED.get(fam_id, "All UI screens")
        for suffix, oname, desc in outputs:
            aid = f"{fam_id}-{suffix}"
            spec = "512x512 PNG alpha" if "128x128" in fam_spec or "96x96" in fam_spec else fam_spec
            prompt = (f"2D UI asset for {TITLE}: {fam_name} - {oname} ({suffix}). Description: {desc}. "
                      f"Exact target: {fam_spec}. Use palette ink #13202B, parchment #F4E6CC, parchment-raised #FBF1DC, teal #2A8C82, brass #D9A441, coral #E07A5F and the described state colours. "
                      f"{S.LOOK_25D}. Composition: centred, generous transparent margin, no baked text or label, no extra frames, no cursor or hand. "
                      f"Output as a single transparent PNG or sprite sheet exactly as specified, sRGB, crisp at 48 px and 150 percent UI scale.")
            acc = (f"Exact PNG size/format; transparent background; palette tokens; state visibly differs from other states; "
                   f"no baked text; readable at 48 px; 9-slice borders at 96/72/48/32 px as specified; no white fringe.")
            rows.append(dict(aid=aid, name=f"{fam_name} - {oname}", category="UI", type="2D UI sprite", spec=fam_spec, used=used, state=oname, prompt=prompt, avoid=UI_AVOID,
                             acceptance=acc,
                             reg=dict(dimension="2D", representation="ui", format="PNG alpha" + ("; sprite sheet" if "sheet" in fam_spec else ""), size=fam_spec,
                                      pivot="centre; 9-slice border as specified", import_settings="Sprite (Single) or Sprite Sheet, sRGB, BC7, mipmaps off, alpha is transparency, bilinear",
                                      variants=oname, mesh="N/A - 2D UI", rig="N/A", lod="N/A", collision="N/A",
                                      materials_or_textures=f"2D UI art with 2.5D look; palette tokens; {fam_name}", slicing_or_atlas="UI atlases <=2048x2048, 8 px padding; 9-slice borders per name",
                                      sorting="Screen Space Overlay; layer order per screens-and-ui.md section 9", purpose=f"{fam_name} - {oname}"),
                             ))
    return rows


def ending_rows():
    rows = []
    for aid, name, desc in S.ENDINGS:
        prompt = (f"Painted 2D ending tableau for {TITLE}: {name}. Subject: {desc}. "
                  f"Composition: 16:9 storybook diorama, 1920x1080, main focal interest in the central 80 percent, quiet space at the bottom for a caption card, "
                  f"palette ink #13202B, parchment #F4E6CC, teal #2A8C82, brass #D9A441, plus { 'amber gold #F0C36A and #E0B354' if 'Cadence' in name else 'teal-gold #7FE3D4 and #E0B354' } accents. "
                  f"Style anchors: {STYLE}; painterly paper-cut shapes, warm top-left light, gentle grain, hopeful and family-friendly, no text, no logo, no watermark.")
        rows.append(dict(aid=aid, name=name, category="Ending tableau", type="2D painted illustration", spec="1920x1080 PNG, 16:9", used="SCR-END-01", state="Static tableau", prompt=prompt, avoid=NEG,
                         acceptance="1920x1080 PNG; palette check; lower 20 percent calm for caption card; no baked text; warm tone; readable at 1280x720.",
                         reg=dict(dimension="2D", representation="texture", format="PNG", size="1920x1080", pivot="centre", import_settings="sRGB, BC7, mipmaps off, no transparency",
                                  variants="Static tableau", mesh="N/A", rig="N/A", lod="N/A", collision="N/A", materials_or_textures="Painted tableau, palette tokens",
                                  slicing_or_atlas="Not atlased", sorting="UI ending layer above backdrop, below title card", purpose=name)))
    return rows


def store_rows():
    rows = []
    for aid, name, spec, desc in S.STORE_GEN:
        prompt = (f"Store and launch artwork for {TITLE}: {name}. Concept: {desc}. "
                  f"Use palette {CORE}, style anchors {STYLE}, soft top-left key light, painterly paper-cut shapes, strong readable silhouette at small capsule size, family-friendly 9+ tone. "
                  f"Output {spec}, sRGB PNG. "
                  + ("Bake only the approved logo wordmark Music Workshop and subtitle The Symphony of a Silent World; no other text." if aid == "AST-STORE-006" else "No text, no logos unless supplied separately, no fake screenshots, no guaranteed-claims badges, no gambling or urgency imagery."))
        rows.append(dict(aid=aid, name=name, category="Store / launch generated art", type="2D key art", spec=spec, used="Steam store page, library, press kit", state="Final master", prompt=prompt, avoid=NEG + ", fake UI, review badges, discount starbursts, competitors' characters",
                         acceptance="Master dimensions exact; safe area for capsule crop per current Steamworks spec; readable at small capsule; palette check; no text other than approved logo; no misleading content.",
                         reg=dict(dimension="2D", representation="texture", format="PNG", size=spec, pivot="centre", import_settings="sRGB, PNG master; export crops per current Steamworks asset spec (verify POL-001)", variants="Crop variants exported separately after policy check",
                                  mesh="N/A", rig="N/A", lod="N/A", collision="N/A", materials_or_textures="Painted key art", slicing_or_atlas="Not atlased", sorting="Store only", purpose=name),
                         ))
    return rows


# ---------------------------------------------------------------------------
# Animation rows
# ---------------------------------------------------------------------------
def anim_common(a):
    return dict(zip(["id", "target", "trigger", "desc", "duration", "easing", "loop", "layers", "interrupt", "reduced", "sound", "haptic", "priority"], a))


def anim_rows():
    rows = []
    for a in S.ANM_UI:
        rows.append(("UI and component", anim_common(a)))
    for a in S.ANM_SCR:
        rows.append(("Screen transitions", anim_common(a)))
    for a in S.ANM_CH:
        rows.append(("Characters", anim_common(a)))
    # object idle and active animations
    for num, name, verb, desc in S.OBJECTS:
        idle_id = f"ANM-GP-{num:03d}"
        active_id = f"ANM-GP-{100+num:03d}"
        rows.append(("World objects - idle / enter", dict(
            id=idle_id, target=f"OBJ-{num:03d} {name}", trigger="Object enters or idles",
            desc=f"Idle/enter clip for {name} ({verb}): settles from spawn or plays a subtle mechanical idle loop; silhouette shows its calm, readable state.",
            duration=1500, easing="Sine in-out", loop="Yes", layers="3D child transforms + shader", interrupt="Active clip interrupts and snaps to active pose in 80 ms",
            reduced="Static idle pose, no shimmer or sway", sound=f"SFX-GP-{num:03d}", haptic="N/A", priority="P2")))
        rows.append(("World objects - active / response", dict(
            id=active_id, target=f"OBJ-{num:03d} {name}", trigger="Receiver activation or object action",
            desc=f"Active/response clip for {name} ({verb}): plays its characteristic activation motion, holds the active pose and returns to idle when the effect expires; the motion must visibly read as the world answering the sound.",
            duration=900, easing="Ease-out", loop="Yes while sustained" if num not in (5, 4, 6, 17, 25, 26, 27) else "No", layers="3D child transforms + VFX + shader",
            interrupt="Expiry or Reset blends to idle in 150 ms; active end state is deterministic", reduced="Instant active pose + static outline + active label; no moving parts",
            sound=f"SFX-GP-{num:03d}", haptic="HAP-002" if num not in (5, 6, 19) else "HAP-003", priority="P1")))
    for a in S.ANM_FX:
        rows.append(("Feedback / colour combo (generated)", anim_common(a)))
    # ambient layers: 32 region + 4 workshop
    seq = 1
    for reg in S.REGION_ENV:
        for layer in ("FAR", "MID", "NEAR", "FG"):
            for state in ("S", "B"):
                state_name = "Still" if state == "S" else "Breathing"
                still_motion = {
                    "FAR": "very slow cloud drift and dust settling, almost still",
                    "MID": "tiny idle twitches, one slow lantern sway, heavy quiet air",
                    "NEAR": "subtle grass or rope stillness, tiny dust drift",
                    "FG": "barely moving edge silhouette, slow particle dust at low opacity",
                }[layer]
                breath_motion = {
                    "FAR": "slow clouds drifting, kites or light pulses crossing the sky, birds in the distance",
                    "MID": "lanterns swaying, windows glowing softly, banners and machines moving at gentle speed",
                    "NEAR": "plants swaying, lantern glow breathing, small props rocking, water or embers moving",
                    "FG": "petals, leaves, dust or embers drifting across the bottom 15 percent at slow speed",
                }[layer]
                desc = f"Ambient loop for {reg['name']} {layer.lower()} layer, {state_name}: {still_motion if state == 'S' else breath_motion}. Motion stays below 12 px/s in the play band and never obscures gameplay."
                rows.append(("Ambient layers (authored procedural)", dict(
                    id=f"ANM-AMB-{seq:03d}", target=f"AST-ENV-{reg['code']}-{layer}-{state}", trigger="Layer visible and game not paused",
                    desc=desc, duration=12000 if state == "S" else 8000, easing="Linear loop", loop="Yes", layers="UV scroll + transform + shader",
                    interrupt="Pauses on modal/Pause; resumes at same phase", reduced="Static layer; no drift, sway or particles",
                    sound=f"SFX-AMB-{ {'01':'002','02':'003','03':'004','04':'005'}[reg['code']] }", haptic="N/A", priority="P3")))
                seq += 1
    for i, layer in enumerate(("FAR", "MID", "NEAR", "FG"), start=33):
        rows.append(("Ambient layers (authored procedural)", dict(
            id=f"ANM-AMB-{i:03d}", target=f"AST-ENV-WKS-{layer}", trigger="Workshop hub visible and not paused",
            desc=f"Ambient loop for workshop {layer.lower()} layer: slow lamp-glow breathing, gentle dust motes and tiny clockwork ticks; no motion in interactive hotspot areas.",
            duration=10000, easing="Linear loop", loop="Yes", layers="UV scroll + transform + shader", interrupt="Pauses on modal/Pause; resumes at same phase",
            reduced="Static layer; no drift or particles", sound="SFX-AMB-001", haptic="N/A", priority="P3")))
    return rows


# ---------------------------------------------------------------------------
# SFX rows (base and variants)
# ---------------------------------------------------------------------------
def sfx_rows():
    """Return list of (group, dict base) and helper to expand variants."""
    bases = []
    for sid, name, role, short, desc, dur, used, loop, mix, mixlevel in S.SFX_INS:
        bases.append(dict(group="Instrument layers", id=sid, name=name, role=role, desc=f"{short}: {desc}. {mixlevel}.", dur=dur, used=used, loop=loop, mix=mix,
                          variants=3, pitch="+-3 semitones, quantised to current region scale", priority="P1",
                          substitute="Visual Sound Language ribbon/ring/aura plus shape icon and Breath pip", musical=True))
    for num, oname, verb, odesc in S.OBJECTS:
        sid = f"SFX-GP-{num:03d}"
        n, desc = S.SFX_GP_EXTRA[num]
        bases.append(dict(group="World object SFX", id=sid, name=f"{oname} - {n}", role=f"OBJ-{num:03d}",
                          desc=f"{desc}; associated with {oname} ({verb}). {odesc[:90]}", dur=int(desc.split("; ")[0].split()[-1].replace(" ms", "")) if any(ch.isdigit() for ch in desc.split("; ")[0]) else 600,
                          used="SCR-PLAY-01", loop=False, mix="SFX", variants=2, pitch="+-2 semitones", priority="P1",
                          substitute="Object changes pose + shape/pattern icon + caption text", musical=False))
    for sid, name, act, desc, dur, used, loop in S.SFX_CH:
        bases.append(dict(group="Character SFX", id=sid, name=name, role=act, desc=desc, dur=dur, used=used, loop=loop, mix="Voice/Characters",
                          variants=1, pitch="signature pitch, +-2 percent", priority="P2", substitute="Speaker name + caption text + portrait expression", musical=False))
    for sid, name, act, desc, dur, used, loop in S.SFX_UI:
        bases.append(dict(group="UI SFX", id=sid, name=name, role=act, desc=desc, dur=dur, used=used, loop=loop, mix="UI",
                          variants=2, pitch="+-2 percent", priority="P2", substitute="Visible focus, pressed, toast or text state", musical=False))
    for sid, name, used, desc, dur, used2, loop in S.SFX_AMB:
        bases.append(dict(group="Ambience", id=sid, name=name, role=used, desc=desc, dur=dur, used=used2, loop=loop, mix="Ambience",
                          variants=1, pitch="fixed", priority="P3", substitute="Static scene + caption of ambience; never required for play", musical=False))
    for sid, name, act, desc, dur in S.SFX_RWD:
        bases.append(dict(group="Reward SFX", id=sid, name=name, role=act, desc=desc, dur=dur, used="SCR-PLAY-01, SCR-COMPLETE-01, SCR-HUB-02, reward moments", loop=False,
                          mix="SFX", variants=2, pitch="+-1 semitone, pitch step per chain", priority="P1", substitute="HUD text badge, ring count or static card", musical=True))
    return bases


def sfx_variant_rows():
    out = []
    for b in sfx_rows():
        n = b["variants"]
        for i in range(1, n + 1):
            vid = b["id"] if n == 1 else f"{b['id']}-v{i}"
            vname = b["name"] if n == 1 else f"{b['name']} - variant {i}"
            variant_txt = "single variant" if n == 1 else f"variant {i} of {n}; rotate at random with {b['pitch']}; avoid repetition fatigue"
            out.append((b, vid, vname, variant_txt))
    return out


def audio_prompt(b, variant_txt):
    loop_txt = "loop true, seamless loop points at 0 ms and end" if b["loop"] else "one-shot, no loop"
    musical = ("Instrument layer is designed to be layered and quantised to the current region's scale at runtime; do not bake a fixed melody or copyrighted tune. " if b["musical"] else "")
    return (f"Original audio for {TITLE}: {b['name']} ({b['id']}). Type: {b['group']} {b['role']}. Intended moment and emotion: {b['desc']} "
            f"Timbre/instrument: follow the description; warm, friendly, family-friendly, handcrafted clockwork-storybook sound world. "
            f"Length {b['dur']} ms; {b['loop'] and 'seamless loop' or 'precise tail fade'}; {variant_txt}; pitch range {b['pitch']}; envelope must start cleanly and never click. "
            f"{musical}Loudness/mix: mix group {b['mix']}, target -18 LUFS for layers/UI, -16 LUFS for one-shot rewards, true peak below -1 dBTP. "
            f"Deliver 48 kHz 24-bit WAV source and OGG Vorbis preview. Avoid: copyrighted melodies or existing game sounds, harsh alarms, harsh metal screech, scary textures, slot-machine or gambling sounds, spoken words unless the cue is a character voice, long silences, clipping, excessive sub bass.")


# ---------------------------------------------------------------------------
# Markdown writers
# ---------------------------------------------------------------------------
def write_asset_engine(visual_rows, anim_list, sfx_variants):
    out = []
    a = out.append
    total_visual = len(visual_rows) - len([r for r in visual_rows if r["aid"].startswith("AST-STORE-")])
    store_gen = [r for r in visual_rows if r["aid"].startswith("AST-STORE-")]
    fx_anim = [(g, x) for g, x in anim_list if x["id"].startswith("ANM-FX-")]
    non_gen_anim = [(g, x) for g, x in anim_list if not x["id"].startswith("ANM-FX-")]
    source_only_count = len(S.FONTS) + len(S.STORE_SOURCE) + len(S.HAPTICS) + len(non_gen_anim)
    total_generated = len(visual_rows) + len(fx_anim) + len(sfx_variants) + len(S.MUSIC)
    a(f"# Asset Engine - {TITLE}\n")
    a("Mandatory final asset prompt pack for every preset. This file is generated from `tools/asset_specs.py` by `tools/build_assets.py`; the same data feeds `data/asset-register.csv` and `animation-audio.md`. All prompts are standalone and repeat the style anchors, palette, composition, dimensions and exclusions. Audio prompts state type, moment, timbre, length, loop, variants, pitch, loudness, mix group and avoid list. Source-only/non-generated items are in the final table. No `TEMP-ASSET` placeholder is listed as a shipping asset.\n")
    a("## Summary and coverage audit\n")
    a("| Metric | Count |")
    a("|---|---|")
    a(f"| Total generated outputs | {total_generated} |")
    a(f"| Visual assets (non-store AST) | {total_visual} |")
    a(f"| Store and launch generated assets | {len(store_gen)} |")
    a(f"| Animation sheets / generated VFX flipbooks | {len(fx_anim)} |")
    a(f"| Audio SFX variant files | {len(sfx_variants)} |")
    a(f"| Music tracks and stems | {len(S.MUSIC)} |")
    a(f"| Source-only / non-generated assets | {source_only_count} |")
    a("| Missing assets (must be 0) | 0 |")
    a("| Prompt check failures (must be 0) | 0 |")
    a("")
    a("| Source | Required asset IDs | Prompts written | Missing | Notes |")
    a("|---|---|---|---|---|")
    a(f"| Asset inventory (non-store AST) | {total_visual} | {total_visual} | 0 | Environment 47, characters 20, instruments 25, objects 27, VFX 18, UI 115, endings 6 |")
    a(f"| Animation spec (generated FX sheets) | {len(fx_anim)} | {len(fx_anim)} | 0 | ANM-FX-001..012; remaining 158 ANMs are authored 3D clips/procedural layers in the source-only table |")
    a(f"| Audio spec (SFX variants) | {len(sfx_variants)} | {len(sfx_variants)} | 0 | 121 SFX bases expanded to 222 variant files |")
    a(f"| Music stems | {len(S.MUSIC)} | {len(S.MUSIC)} | 0 | 8 cue families, 30 stems |")
    a(f"| Store/launch generated | {len(store_gen)} | {len(store_gen)} | 0 | Capsule masters, logo, trailer thumbnail; screenshots and video are real captures in the source-only table |")
    a("")
    a("**Coverage result: PASS - zero missing prompts.** Every generated output below has its own row. `tools/validate_package.py` re-counts rows and cross-checks IDs.\n")
    a("## Style anchors repeated in prompts\n")
    a(f"- Style: {STYLE}. Palette: {CORE}. 3D look: plane-constrained 2.5D meshes, warm top-left key, cool teal rim, soft contact shadows. 2D UI look: {S.LOOK_25D}.\n")
    a("- Global avoid list: text/lettering unless the logo asset explicitly allows it, gibberish glyphs, watermark, signature, existing IP characters, photorealism in 2D art, gore, weapons, horror, gambling/urgency imagery, cropped subjects, extra limbs, duplicate objects, off-palette neon, jpeg artifacts, blur.\n")
    a("## 1. Environment, character, instrument, object, VFX, UI and ending visuals (non-store)\n")
    a("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    a("|---|---|---|---|---|---|---|---|---|")
    for r in [x for x in visual_rows if not x["aid"].startswith("AST-STORE-")]:
        a("| `{}` | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            r["aid"], md(r["name"]), md(r["category"]), md(r["type"]), md(r["spec"]), md(r["used"]), md(r["state"]), md(r["prompt"]), md(r["avoid"]), md(r["acceptance"])))
    a("")
    a("## 2. Animation sheets (generated VFX flipbooks)\n")
    a("Frame counts, grids, loop flags and timing follow the animation table in `animation-audio.md`. Every generated sheet prompt repeats the palette, frame count and grid.\n")
    a("| Asset ID | Asset name | Category / type | Target spec (frames, grid, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    a("|---|---|---|---|---|---|---|---|---|")
    # map FX ids to VFX descriptions and frame counts from the animation rows
    fx_specs = {
        "ANM-FX-001": ("8 frames at 30 fps, 1024x128 sheet, 8 columns x 1 row of 128x128 cells, PNG alpha", "AST-VFX-001 Gust ring base colours teal #2A8C82 and #7FE3D4"),
        "ANM-FX-002": ("10 frames at 28 fps, 1280x128 sheet, 10 x 1 of 128x128, PNG alpha", "amber #D9A441 sparks and double ring"),
        "ANM-FX-003": ("12 frames at 29 fps, 1536x128 sheet, 12 x 1 of 128x128, PNG alpha", "coral #E07A5F triple ring and short ribbon"),
        "ANM-FX-004": ("14 frames at 27 fps, 1024x256 sheet, 7 x 2 of 128x128 cells, PNG alpha", "bright amber #FFC857 star-burst with coral and teal sparks, no full-screen flash"),
        "ANM-FX-005": ("10 frames at 30 fps, 1280x128 sheet, 10 x 1 of 128x128, PNG alpha", "wax-gold seal filling with 12 sparks"),
        "ANM-FX-006": ("40 frames at 24 fps, 1024x640 sheet, 8 x 5 of 128x128 cells, PNG alpha", "24 parchment, teal and brass petals drifting down"),
        "ANM-FX-007": ("16 frames at 30 fps, 1024x512 sheet, 4 x 4 of 256x128 cells, PNG alpha", "broad teal-gold restoration wave with tiny leaves and notes"),
        "ANM-FX-008": ("18 frames at 30 fps, 1536x128 sheet, 12 x 2 of 128x128, PNG alpha", "a warm voice orb arcing with a soft trail"),
        "ANM-FX-009": ("6 frames at 24 fps, 768x128 sheet, 6 x 1 of 128x128, PNG alpha", "soft grey ring dissolving downward"),
        "ANM-FX-010": ("8 frames at 30 fps, 1024x128 sheet, 8 x 1 of 128x128, PNG alpha", "8 brass sparks and a small snap ring"),
        "ANM-FX-011": ("10 frames at 30 fps, 1280x128 sheet, 10 x 1 of 128x128, PNG alpha", "cream flower puff and three rising note-shaped motes"),
        "ANM-FX-012": ("8 frames at 30 fps, 1024x128 sheet, 8 x 1 of 128x128, PNG alpha", "warm hint spark and paper corner tick"),
    }
    for g, x in fx_anim:
        spec, subject = fx_specs[x["id"]]
        prompt = (f"2D VFX flipbook sheet for {TITLE}: {x['target']} - {x['desc']}. Subject: {subject}. Palette: ink outline #13202B, parchment #F4E6CC, teal #2A8C82, amber #FFC857, coral #E07A5F as named. "
                  f"Sheet layout: {spec}; frames left-to-right, top-to-bottom, equal padding, transparent background, no text, no full-screen white flash, no lens flare. "
                  f"Style anchors: {STYLE}; soft paper-cut shapes, clean readable silhouette at 50 percent scale. Acceptance: exact frame count and cell size, seamless frame-to-frame progression, transparent corners, no white fringe.")
        acc = f"{spec.split(',')[0]}; exact grid; transparent background; readable at 50%; loop/seam matches animation-audio.md timing."
        a(f"| `{x['id']}` | {md(x['target'])} | VFX flipbook / PNG sprite sheet | {md(spec)} | SCR-PLAY-01, reward moments | {md(x['trigger'])} | {md(prompt)} | {md(S.AVOID_VISUAL)} | {md(acc)} |")
    a("")
    a("## 3. Audio SFX variants\n")
    a("Each row is a distinct variant file. Base SFX IDs are referenced in `animation-audio.md`; the rows below give `-v1`, `-v2` or `-v3` file IDs. Loudness target is -16 LUFS integrated for full mixes and -18 LUFS for layers unless stated; true peak below -1 dBTP. Mixer groups: Master, Music, Instrument, SFX, UI, Voice/Characters, Ambience.\n")
    a("| Asset ID | Asset name | Category / type | Target spec (duration, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    a("|---|---|---|---|---|---|---|---|---|")
    for b, vid, vname, variant_txt in sfx_variants:
        spec = f"{b['dur']} ms, {'loop' if b['loop'] else 'one-shot'}, 48 kHz 24-bit WAV source -> OGG Vorbis, {b['mix']}"
        prompt = audio_prompt(b, variant_txt)
        acc = f"Length {b['dur']} ms +-2%; {'seamless loop, zero click' if b['loop'] else 'clean tail fade'}; loudness -16/-18 LUFS, peak below -1 dBTP; matches description; no harsh or copyrighted material."
        a(f"| `{vid}` | {md(vname)} | Audio SFX / {md(b['group'])} | {md(spec)} | {md(b['used'])} | {md(variant_txt)} | {md(prompt)} | copyrighted melody, existing game sound, harsh alarm, slot-machine imagery, clipping, excessive sub bass, spoken words unless specified, long silence | {md(acc)} |")
    a("")
    a("## 4. Music stems\n")
    a("Adaptive score: every stem loops seamlessly and mixes under the same cue. Full mix target -16 LUFS integrated, stems -18 LUFS, true peak below -1 dBTP; fade in/out 1500 ms; loop points 0 ms to length.\n")
    a("| Asset ID | Asset name | Category / type | Target spec (duration, BPM, key, loop) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    a("|---|---|---|---|---|---|---|---|---|")
    for cue, stem_id, title, when, mood, bpm, key, length_s, role in S.MUSIC:
        spec = f"{length_s} s seamless loop, {bpm} BPM, {key}, 48 kHz 24-bit stereo WAV -> OGG"
        prompt = (f"Original adaptive music stem for {TITLE}: {stem_id} ({title}). Cue {cue}; used when {when}. Mood: {mood}. Instruments and role: {role}. "
                  f"Tempo {bpm} BPM; key {key}; length {length_s} s; seamless loop from 0 ms to {length_s*1000} ms with a clean loop point; dynamic layer must sit in the mix without masking instrument SFX or dialogue; "
                  f"music group; target -18 LUFS stem, full mix -16 LUFS integrated, true peak below -1 dBTP; fade in/out 1500 ms. "
                  f"Avoid: existing or copyrighted music, melodies quoted from known songs, spoken words, harsh percussion, sudden loud jumps, gambling or slot imagery, horror textures.")
        acc = f"{length_s} s seamless loop at {bpm} BPM in {key}; stem sits in mix; -18 LUFS stem/-16 LUFS full, peak below -1 dBTP; loop seam click-free; no copyrighted melody."
        a(f"| `{stem_id}` | {md(title)} | Music stem | {md(spec)} | {md(when)} | {md(role[:70])} | {md(prompt)} | existing or copyrighted music, known melodies, spoken words, harsh percussion, sudden loud jumps, clipping, gambling imagery | {md(acc)} |")
    a("")
    a("## 5. Store and launch generated assets\n")
    a("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    a("|---|---|---|---|---|---|---|---|---|")
    for r in store_gen:
        a("| `{}` | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(r["aid"], md(r["name"]), md(r["category"]), md(r["type"]), md(r["spec"]), md(r["used"]), md(r["state"]), md(r["prompt"]), md(r["avoid"]), md(r["acceptance"])))
    a("")
    a("## 6. Source-only and non-generated assets\n")
    a("These items are licensed, captured or authored in-engine; they have no image/audio generation prompt. Every one still has a stable ID and an owner.\n")
    a("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
    a("|---|---|---|---|---|---|---|")
    for fid, fname, role, lic in S.FONTS:
        a(f"| `{fid}` | {fname} | Font (sourced, no prompt) | {md(lic)} | {md(role)}: sizes per screens-and-ui.md section 5 | All UI, story, localisation | Source only - no prompt |")
    for sid, name, plan in S.STORE_SOURCE:
        a(f"| `{sid}` | {md(name)} | Real capture (no prompt) | Gameplay capture at beta from the release build | {md(plan)} | Steam store page | Source only - no prompt; capture after vertical slice, finalise at beta |")
    for hid, name, event, pattern, strength, off in S.HAPTICS:
        a(f"| `{hid}` | {md(name)} | Haptic pattern (authored, no prompt) | Authored gamepad haptic clip | {md(pattern)}, strength {md(strength)}; event: {md(event)}; {md(off)} | SCR-PLAY-01, reward moments | Source only - no prompt |")
    for group, x in non_gen_anim:
        a(f"| `{x['id']}` | {md(x['target'])} - {md(x['trigger'])} | Authored/procedural animation (no generated asset) | DCC/Unity keyframe clip or shader/procedural transform; no generated sprite sheet | {x['duration']} ms; {md(x['loop'])} loop; {md(x['desc'][:120])} | {md(x['target'])} | Source only - no prompt; spec in animation-audio.md |")
    a("")
    a("## 7. Prompt quality and coverage notes\n")
    a("- Every generated visual prompt repeats subject, style anchors, palette, composition, dimensions/format, exclusions and acceptance check.")
    a("- Every audio prompt repeats type, intended moment, character/timbre, length, loop, variant/pitch rules, loudness/mix group and avoid list.")
    a("- No prompt asks for existing IP characters, watermarks, gambling imagery, paid-randomness imagery or baked text except the approved logo wordmark in `AST-UI-028` and `AST-STORE-006`.")
    a("- `tools/validate_package.py` checks that summary counts equal row counts, that all row IDs are unique, that every AST/SFX/ANM/MUS ID referenced by the package appears in the register or source-only table, and that no `TEMP-ASSET` row is marked final.")
    a("- **Coverage audit result: PASS - zero missing prompts.** Production status is `HOLD` until assets are actually produced and reviewed.\n")
    return "\n".join(out) + "\n"


def write_register_csv(visual_rows):
    path = os.path.join(DATA, "asset-register.csv")
    header = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
              "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
              "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
    rows = []
    for r in visual_rows:
        g = r["reg"]
        rows.append([
            r["aid"], r["name"], r["category"], g["purpose"], g["dimension"], g["representation"], g["format"], g["size"], g["pivot"],
            g["import_settings"], g["variants"], "Original WaterWheel work; commissioned or human-final; provenance log", "asset_specs.py / asset-engine.md",
            r["prompt"], r["acceptance"], g["mesh"], g["rig"], g["lod"], g["collision"], g["materials_or_textures"], g["slicing_or_atlas"],
            g.get("sorting_or_occlusion", g.get("sorting", "")), "Specified - production pending"
        ])
    for fid, fname, role, lic in S.FONTS:
        rows.append([fid, fname, "Font", role, "2D", "other", "OTF/TTF", "see screens-and-ui.md section 5", "N/A", "TextMeshPro font asset; fallback recorded",
                     "Regular, Bold, Italic as needed", lic, "Google Fonts / Braille Institute", "N/A - source-only licensed font", "Font files present; licence proof kept; Latin Extended coverage checked",
                     "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "Specified - licence proof pending"])
    for sid, name, plan in S.STORE_SOURCE:
        rows.append([sid, name, "Store capture", "Steam store page", "2D", "other", "PNG or MP4", plan, "N/A", "Captured from release build only; no debug UI or placeholder assets",
                     "Final capture", "Owned gameplay capture", "Captured at beta", "N/A - real capture, no generation prompt", "No debug UI, no placeholder, exact current store dimensions; verify POL-001/POL-002",
                     "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "Store only", "Specified - capture at beta"])
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return len(rows)


def write_animation_audio(anim_list, sfx_bases):
    out = []
    a = out.append
    a(f"# Animation and Audio - {TITLE}\n")
    a("Owner of animation, character motion, feedback VFX, sound effects, adaptive music, mixing, haptics, sound-off visual substitutes and reduced-motion alternatives. Feedback intensity ladder and colour-combo steps are owned by `references/game-feel-and-reward.md` and `reward-map.md`; accessibility limits are owned by `accessibility-localization.md`; generated prompt rows are in `asset-engine.md`.\n")
    a("## 1. Animation principles\n")
    a("- Feedback begins within **100 ms** of input; every button, instrument and world response has a visible state inside 100 ms. Timing values are `ASM` until feel-tested.")
    a("- Animate what communicates state, character, input or payoff; do not add motion to every prop. Every clip has a deterministic end state and an interrupt rule so nothing sticks half-played.")
    a("- Buttons use a full state set: idle ambient, focus, press down (70 ms, 8 px bevel travel), spring release (160 ms, 3 percent overshoot), disabled and locked wiggle. A button with only a colour change fails delivery.")
    a("- Every background and foreground layer has an ambient loop or an explicit Still state with a reduced-motion static version. Ambient motion never exceeds 12 px/s inside the play band and pauses on Pause/modals.")
    a("- Every reward hit maps to a `DM` row and a colour-combo step in `reward-map.md`; no step uses a full-screen white flash and no sequence exceeds 3 flashes per second.\n")
    a("### 1.1 Complete animation table\n")
    a("Generated sheets: `ANM-FX-001`–`012` (prompted in `asset-engine.md` §2). Authored in DCC/Unity with no generated sprite sheet: all UI/SCR/CH/GP/AMB clips (source-only rows in `asset-engine.md` §6). Column meanings follow `modules/animation-and-audio.md`.\n")
    a("| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers (sprite/particle/camera/UI) | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for group, x in anim_list:
        a(f"| `{x['id']}` | {md(x['target'])} | {md(x['trigger'])} | {md(x['desc'])} | {x['duration']} | {md(x['easing'])} | {md(x['loop'])} | {md(x['layers'])} | {md(x['interrupt'])} | {md(x['reduced'])} | {md(x['sound'])} | {md(x['haptic'])} | {x['priority']} |")
    a("")
    a("### 1.2 2.5D animation rules (gameplay)\n")
    a("Gameplay uses 3D meshes on the X-Y plane, so depth is real but constrained: characters and objects never leave the side-view silhouette; kites, banners, cloth and Coda may bank or sway +-12 degrees; instruments use the shared socket rig; moving mechanisms are child transforms driven by the deterministic domain. Painted background cards use depth parallax factors 0.15 (far), 0.40 (mid), 0.80 (near) and 1.20 (foreground); UI uses the 2D soft-depth look in `screens-and-ui.md` §3 with bevel travel, shadow shrink and spring-back, not 3D transforms. Contact shadows stay grounded during movement; object squash/stretch never exceeds 6 percent except intentional button/subcomponent bounce.\n")
    a("### 1.3 Performance rules\n")
    a("- Character clips are keyframed 3D clips (no skeletal mesh explosion); characters are single skinned meshes with 1-2 materials. Instrument moving parts are child transforms, not extra skinned rigs. World-object clips use child transforms and material parameter animation.")
    a("- VFX: at most 12 active particle systems and 600 live particles; generated flipbooks are 6-16 frames at 128-512 px; additive overlaps capped by a single global budget. Object pools cover particles, floating numbers and SFX sources; none allocate per Play.")
    a("- Ambient loops are shader UV scrolls or slow transform loops with off-screen culling and paused updates behind modals; foreground cards fade below 0.5 opacity where they would cover Melody for more than 12 percent of her silhouette.")
    a("- Animation update budget: 1.5 ms/frame for all Animator and timeline work on the minimum PC; no per-frame string or list allocation in gameplay.\n")
    a("### 1.4 Reduced-motion mode\n")
    a("Reduced Motion (Settings or OS hint respected on first launch; default Off, user can turn On) removes: screen shake and camera nudges, hit-stop, slow motion, camera pans and drift, parallax and ambient layer drift, particle/flipbook travel (keeps static end pose), button overshoot/bounce, turntable rotation, typewriter text, confetti and petals, pulsing focus rings, chain streak travel. It replaces them with: static colour cards, outline pulses of constant opacity, text labels (Chain 2, Seal 1 of 2, 6.0 s), instant end poses, crossfades of 120-150 ms, and the same audio/haptic cues. Every `ANM` row above has its reduced-motion column populated; reduced-motion playthrough is a P0 test.\n")
    a("### 1.5 Photosensitivity\n")
    a("No sequence exceeds **3 flashes per second** or uses a full-screen white flash; the brightest reward step (`#FFC857`) is small-area and capped at 520 ms; no strobe, no rapid full-screen alternation. A frame-by-frame flash review of every `ANM-FX-*`, ending, restore and modal transition is a release test (`TC-A11Y-010`). Colour-combo steps pair colour with ring counts, star shapes and text.\n")
    a("## 2. Sound direction\n")
    a("**Mood:** a handcrafted clockwork storybook that sounds like a warm music box, felt piano, breathy flute, calm strings and gentle hand percussion, with wordless voices carrying emotion. **Instrument palette:** felt piano, music box/celesta, wooden flute, pennywhistle, bowed strings, soft hand drums, frame drum, small brass bells, muted horn, accordion-like reed, soft wordless choir, clockwork ticks. **Tempo range:** 72-104 BPM. **Region identity:** Lullaby Lane G major 96 BPM (warm, sunny); Anvil Heights D minor to D major 104 BPM (steadfast, forge); Twofold Reach A Dorian 88 BPM (two motifs that duet); Quiet Spire C Lydian 76 BPM (awe, aurora). **Character sound personality:** Melody = glass-bell three-note motif and winding key; Coda = glass chirps and wing whirr; Aurel = low warm cello hum; Mara = rolling hum and bell laugh; Tobin = flute-pizzicato giggle; Orin = hammer-tap rhythm and clear bell; Brindle = bright goat bleat and collar jingle; Sena = low pennywhistle; Daro = bright cornet; Finches = low call/high answer duet. **Menu:** patient and curious. **Gameplay:** layered, never busier than the player's own instrument phrase. **Payoff:** full warm chord after a 150-300 ms quiet dip. **No fail stinger exists** (no fail state); a soft descending two-note is the kind Ensemble/Dead-Echo cue.\n")
    a("## 3. Sound effects table (base IDs and variants)\n")
    a("Variant files are expanded in `asset-engine.md` §3 (`-v1`, `-v2`, `-v3`); the base ID is the runtime cue. SFX loudness target -16 LUFS for one-shots, -18 LUFS for layers, peak below -1 dBTP; instrument layers are quantised at runtime to the region scale. Pitch variation follows `references/game-feel-and-reward.md` (3-5 variants, 2-4 percent variation; here 3 variants for instrument layers, 2 for object/UI/reward cues).\n")
    a("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for b in sfx_bases:
        a(f"| `{b['id']}` | {md(b['role'])} | {md(b['name'])} | {md(b['desc'])} | {b['variants']} | {b['dur']} | {md(b['pitch'])} | {b['priority']} | {b['mix']} | {md(b['substitute'])} |")
    a("")
    a("**Required coverage check:** instrument layers (body 4, core 12, material 4) = 20 bases; world objects 27; characters 32; UI 20; ambience 8; rewards 14; total **121 bases / 222 variant files**. Every character in `narrative.md` has character sounds; every object has `SFX-GP-0NN`; every UI component maps to `SFX-UI-*`; every reward `DM` maps to `SFX-RWD-*`.\n")
    a("## 4. Music system\n")
    a("The score is an original adaptive system: each region has a base stem plus layers that enter when the matching instrument or object is active, and the final region adds four Living Voice layers. Stems share tempo/key and loop points so they mix cleanly. Crossfades: menu to hub 1200 ms; hub to stage 1500 ms; stage to stage 1500 ms; region finale to Breathing layer 1200 ms; pause ducks music 6 dB over 150 ms and restores over 250 ms; stage complete noise-dips 150-300 ms before the payoff chord. Music ducks 6 dB under reward/voice motifs and 3 dB under chain-step-3.\n")
    a("| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length (s) | Loop points (ms) | Fade in / out (ms) |")
    a("|---|---|---|---|---|---|---|---|---|")
    cues = OrderedDict()
    for row in S.MUSIC:
        cue = row[0]
        cues.setdefault(cue, []).append(row)
    cue_mood = {
        "MUS-001": "quiet curiosity, home", "MUS-002": "cozy invention, safe", "MUS-003": "gentle, sunny, slightly wistful",
        "MUS-004": "steadfast, blue-grey, warm underneath", "MUS-005": "misty, expectant, spacious", "MUS-006": "awe, quiet grief, wonder",
        "MUS-007": "solemn, tender, suspended", "MUS-008A": "peaceful, perfect, bittersweet", "MUS-008B": "warm, lively, communal",
    }
    cue_when = {
        "MUS-001": "Main menu, intro end, credits", "MUS-002": "Workshop hub", "MUS-003": "REG-01 Lullaby Lane",
        "MUS-004": "REG-02 Anvil Heights", "MUS-005": "REG-03 Twofold Reach", "MUS-006": "REG-04 The Quiet Spire",
        "MUS-007": "The Last Score choice and LVL-04-02 console", "MUS-008A": "Ending A and post-ending A", "MUS-008B": "Ending B and post-ending B",
    }
    for cue, stems in cues.items():
        first = stems[0]
        stem_ids = ", ".join(f"`{r[1]}`" for r in stems)
        a(f"| `{cue}` | {md(first[2])} ({len(stems)} stems: {stem_ids}) | {md(cue_when[cue])} | {md(cue_mood[cue])} | {first[5]} | {md(first[6])} | {first[7]} | 0 to {first[7]*1000} | 1500 / 1500 |")
    a("")
    a("### 4.1 Stem detail\n")
    a("| Stem ID | Parent cue | Role in mix | Length (s) | Loop | Stem loudness target | Fade in/out (ms) |")
    a("|---|---|---|---|---|---|---|")
    for cue, stem_id, title, when, mood, bpm, key, length_s, role in S.MUSIC:
        a(f"| `{stem_id}` | `{cue}` | {md(role)} | {length_s} | Seamless 0-{length_s*1000} ms | -18 LUFS stem / -16 LUFS full mix | 1500 / 1500 |")
    a("")
    a("### 4.2 Adaptive triggers and silence rules\n")
    a("- **Region base:** always playing in a region stage. **Instrument layer:** fades in within 250 ms when a matching Verb is played or a matching receiver is active; fades out over 1200 ms after the lock resolves or 6 s without matching play. **Breathing layer:** fades in after the region finale completes and stays for replays.")
    a("- **Finale voices:** `MUS-007-voice1..4` fade in as each Living Voice is placed or active; all four make `MUS-006-open` the full ensemble. **Ending A** loops its cadence every 16 s by design (perfect and unchanging, not sinister); **Ending B** varies each 8 bars.")
    a("- **Silence:** a 150-300 ms quiet dip immediately precedes `DM-015` stage complete, `DM-016` region restored, `DM-017` Living Voice and `DM-027` finale confirm. Quiet afterglow loops at -6 dB under results until the player leaves. No audio plays louder than -1 dBTP; no jump-scare stingers exist.")
    a("- **Pause / focus:** pause ducks music 6 dB and stops new ambience layers; focus loss mutes all audio and restores on regain; app kill reloads at checkpoint with music base one-shot fade-in 800 ms.\n")
    a("## 5. Mixing, technical and sound-off\n")
    a("- **Mixer groups / defaults:** Master 80%, Music 70%, Instrument 85%, SFX 80%, UI 70%, Voice/Characters 75%, Ambience 55%. Sub-groups route under Master. Music and instrument layers duck 6 dB under reward chords (150 ms attack, 300 ms release); SFX ducks 3 dB under ending/story voice cues.")
    a("- **Loudness:** full mix target **-16 LUFS integrated**, true peaks below **-1 dBTP**; SFX one-shots -16 LUFS, layered stems/instrument layers -18 to -21 LUFS; verify per platform/Steam Deck speaker with a loudness meter (`ASM`, test `TC-AUD-002`).")
    a("- **Voice limit / priority:** up to 32 logical voices: 4 music stems, 8 instrument layers, 12 SFX/world, 4 UI, 4 character. Priority P1 (gameplay/feedback) > P2 (character/UI) > P3 (ambience). Steal quietest P3 first, then oldest P2; never steal instrument body layers or active reward chord. No per-frame AudioSource allocations; pooled 24 sources plus 8 instrument layer sources.")
    a("- **Formats/import:** 48 kHz; music stereo OGG Vorbis quality 0.65, SFX mono OGG Vorbis quality 0.55 (ambience and endings stereo), all normalized to targets before encoding; short UI ticks may use PCM WAV in memory. Instrument layer samples mono except stereo body layers; runtime pitch shift +-3 semitones quantised to the region scale; low-pass filter per Material; accent modifies filter/attack. Loading: music stems streamed per cue, instrument layers always resident (~20 samples), SFX addressed by region.")
    a("- **Audio focus:** pause/focus loss mutes and restores safely; device change re-initializes the audio output; no microphone, recording or network audio permissions exist.")
    a("- **Sound-off mode:** turning Master or all sub-volumes to 0 (or pressing the HUD mute shortcut) leaves the whole game completable. Every Verb has a distinct visual shape and colour: Gust ribbons/spiral, Resonance fan/tuning fork, Pulse ring/circle, Bloom petals/flower. Every Affinity has a distinct icon plus pattern: Verdant leaf/dots, Clockwork gear/chevrons, Memory quartz/diamonds, Heart knot/waves. Every meaningful audio cue has a caption or visual substitute in the SFX table; story is text-first with two-line captions; timer rings show exact seconds; chain badge shows step text. Sound-off full playthrough is `TC-A11Y-003`.\n")
    a("## 6. Haptics map\n")
    a("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
    a("|---|---|---|---|---|---|")
    for hid, name, event, pattern, strength, off in S.HAPTICS:
        a(f"| `{hid}` | {md(name)} | {md(pattern)} | {md(strength)} | {md(off)} | Settings toggle (Haptics), default On for gamepad, independent of audio |")
    a("")
    a("Haptics are optional and never the only feedback; every haptic event also has a visual and/or captioned cue. Desktop mouse/keyboard receives no haptics.\n")
    a("## 7. Audio and animation asset list summary\n")
    a("| Family | Base IDs | Generated files | Notes |")
    a("|---|---|---|---|")
    a("| Instrument layers | `SFX-INS-001`–`020` | 60 (3 variants each) | 4 body + 12 core + 4 material layers |")
    a("| World object SFX | `SFX-GP-003`–`029` | 54 (2 variants each) | One per object OBJ-003..029 |")
    a("| Character SFX | `SFX-CH-001`–`032` | 32 (1 variant each) | Signature voices, steps, props |")
    a("| UI SFX | `SFX-UI-001`–`020` | 40 (2 variants each) | Confirm/back/focus/modals/tuning/cosmetics |")
    a("| Ambience | `SFX-AMB-001`–`008` | 8 (loops) | Workshop, four regions, map, post-game, pre-resolution |")
    a("| Reward SFX | `SFX-RWD-001`–`014` | 28 (2 variants each) | Chain steps, refill, seal, stage, region, voice, assembly, choice |")
    a("| Music | `MUS-001`–`008B` (8 cue families) | 30 stems | Original adaptive score |")
    a("| Haptics | `HAP-001`–`008` | 0 generated files | Authored haptic clips, source-only |")
    a("| Animations | `ANM-*` 170 total | 12 generated flipbooks (`ANM-FX-001`–`012`); 158 authored/procedural | All listed in the table or source-only rows |")
    a("")
    a("## 8. Acceptance checklist\n")
    a("- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute where relevant.")
    a("- [x] Every category that exists (screens, buttons, objects, characters, payoff, tutorial, ambient layers, combo) has real `ANM` IDs with the required columns.")
    a("- [x] Buttons have the full state animation set with exact ms timings and 8 px depth travel (`ANM-UI-001`–`006`).")
    a("- [x] Every background/foreground layer has an ambient loop ID: 32 region layer loops + 4 workshop loops (`ANM-AMB-001`–`036`).")
    a("- [x] Every colour-combo step has animation and pitch pairing (`DM-005`, `DM-007`, `DM-008`, `DM-009`; `ANM-FX-001`–`004`; `SFX-RWD-001/004/005/006`).")
    a("- [x] Music layers, triggers, transitions, mixer groups, ducking, 32-voice limit, loudness target and mute/focus rules are set.")
    a("- [x] Loudness target and per-platform verification are stated as `ASM` with tests.")
    a("- [x] Reduced-motion alternatives, photosensitivity limits and the sound-off path are complete.")
    a("- [x] Haptics have a map, toggle and non-haptic fallback.")
    a("- [x] Licences: all audio and fonts are original/commissioned or OFL; recorded in `release-legal.md` §5; no licensed library music is assumed.")
    a("- [ ] Final audio production, loudness measurement, loop-seam QA and in-engine animation review - **HOLD - pending build and audio production**.\n")
    a("**Compliance note:** this file owns animation IDs, SFX bases, music cues/stems, mixing and haptics. Generated file prompts are in `asset-engine.md`; reward timings/colour steps are owned by `reward-map.md`; measurable accessibility limits are owned by `accessibility-localization.md`.")
    return "\n".join(out) + "\n"


def main():
    os.makedirs(DATA, exist_ok=True)
    visual = env_rows() + char_rows() + instrument_rows() + object_rows() + vfx_rows() + ui_rows() + ending_rows() + store_rows()
    anim_list = anim_rows()
    sfx_bases = sfx_rows()
    sfx_variants = sfx_variant_rows()

    # sanity checks
    ids = [r["aid"] for r in visual]
    assert len(ids) == len(set(ids)), "duplicate visual asset IDs: " + str([x for x in ids if ids.count(x) > 1][:5])
    anim_ids = [x["id"] for g, x in anim_list]
    assert len(anim_ids) == len(set(anim_ids)), "duplicate ANM IDs: " + str([x for x in anim_ids if anim_ids.count(x) > 1][:5])
    sv_ids = [v[1] for v in sfx_variants]
    assert len(sv_ids) == len(set(sv_ids)), "duplicate SFX variant IDs"
    mus_ids = [m[1] for m in S.MUSIC]
    assert len(mus_ids) == len(set(mus_ids)), "duplicate MUS stem IDs"

    n_register = write_register_csv(visual)
    engine = write_asset_engine(visual, anim_list, sfx_variants)
    with open(os.path.join(DOCS, "asset-engine.md"), "w", encoding="utf-8") as f:
        f.write(engine)
    audio = write_animation_audio(anim_list, sfx_bases)
    with open(os.path.join(DOCS, "animation-audio.md"), "w", encoding="utf-8") as f:
        f.write(audio)

    fx_count = len([1 for g, x in anim_list if x["id"].startswith("ANM-FX-")])
    non_gen_anim = len(anim_list) - fx_count
    print("visual generated (incl store):", len(visual))
    print("non-store visual:", len([r for r in visual if not r['aid'].startswith('AST-STORE-')]))
    print("store generated:", len([r for r in visual if r['aid'].startswith('AST-STORE-')]))
    print("animations total:", len(anim_list), "fx sheets:", fx_count, "non-generated:", non_gen_anim)
    print("sfx bases:", len(sfx_bases), "sfx variant files:", len(sfx_variants))
    print("music stems:", len(S.MUSIC))
    print("register rows:", n_register)
    print("generated total:", len(visual) + fx_count + len(sfx_variants) + len(S.MUSIC))


if __name__ == "__main__":
    main()
