---
name: ig-video-editor
description: Automates high-level video editing, multi-track timeline construction, kinetic captions, transitions, color grading, and clip assembly for Instagram Reels using Meta's official desktop Edits MCP server and FFmpeg.
---

# Instagram Video Editor (`ig-video-editor`)

This skill transforms raw generated clips and voice tracks into viral, broadcast-quality Instagram Reels. It operates directly inside **Meta's official Edits for Mac** desktop application via its built-in Model Context Protocol (MCP) server, with headless FFmpeg fallback.

---

## 1. Meta Edits for Mac: Power & Capabilities Overview

Meta's Edits desktop app is an industrial-grade vertical video NLE (non-linear editor) built specifically for Instagram creators. Via the live MCP server at `http://127.0.0.1:19501/mcp`, the agent has programmatic access to:

### Catalog & Effects Palette
- **52 Native Transitions** (`addTransition`): Whip pans, dynamic zooms, glitch, light leaks, smooth dissolves, and morph cuts at video boundaries.
- **147 Video Effects** (`applyEffect`): Camera shakes, film grain, retro VHS, lens flare, glowing highlights, and kinetic motions.
- **81 Color Filters** (`applyFilter`): Cinematic tones, moody warm tones, high-contrast aesthetics.
- **16 Custom LUTs** (`applyLUT`): Professional color-grading tables for studio skin-tone optimization on Aryana.
- **39 Caption Styles** (`setCaptionStyle`): Native viral animated subtitles, karaoke word-by-word highlights, and custom creator text branding.
- **77 Text Animations** (`setTextAnimation`): Kinetic bounce, typewriter, pop-up, fade-in, and slide effects.
- **36 Text Presets & 418 Fonts** (`applyTextPreset`, `setTextFont`): Editorial titles, callout stickers, and podcast typography.
- **8 Speed Curve Presets** (`setSpeedCurve`): Dynamic speed-ramping curves for visual punch and dramatic emphasis.
- **5 Mask Shapes & 5 Emphasis Styles** (`setMask`, `setEmphasis`): PiP (picture-in-picture) overlays, circular badges, and focal masks.

### Timeline Conventions & Coordinate System
- **Time**: Measured in seconds with millisecond precision along the timeline.
- **Canvas**: Normalized `0.0` to `1.0` (origin top-left, `+y` down, `(x, y)` denotes element center).
- **Rotation**: Degrees clockwise.
- **Colors**: Hex format (`#RRGGBB` or `#RRGGBBAA`).

---

## 2. Advanced Editing Recipes for Health & Wellness Reels

When assembling reels for Aryana, the editor follows these high-retention structural recipes:

### Recipe 1: High-Impact Opening (0:00 - 0:03)
1. **Import & Scale**: Place Scene 1 (the hook) on the primary video track.
2. **Speed Ramp / Push-in**: Apply a subtle speed curve or keyframe scale (+8% punch-in) on the opening question.
3. **Animated Hook Title**:
   - `addText` -> `applyTextPreset` ("Bold Editorial") -> `setTextAnimation` ("Pop / Spring").
   - Position top-third or center-safe zone.
4. **Visual Accent**: Add a subtle audio whoosh / pop sound effect at the 0:00 mark.

### Recipe 2: Beat-Synced B-Roll Overlays
1. **Layering**: While Aryana speaks on Track 1, import food/science B-roll footage (e.g., dahi, dal, fiber charts) onto Overlay Track 2.
2. **Masking**: Apply a rounded rectangular mask (`setMask`) or picture-in-picture frame.
3. **Emphasis & Transition**: Apply `addTransition` ("Smooth Zoom") on the in/out points of the cutaway.

### Recipe 3: Kinetic Auto-Captions
1. **Trigger Captioning**: Run speech-to-text generation on Aryana's spoken dialogue.
2. **Style Selection**: Apply `setCaptionStyle` using high-contrast bold fonts with animated word-tracking.
3. **Color Coding**: Highlight key medical/wellness words (*"Gut Health"*, *"25-30g Fiber"*, *"Probiotic"*) in brand accent colors (e.g., `#FFD700` or `#00E5FF`).

### Recipe 4: Professional Audio Ducking
1. **Track 1 (Voice)**: Master vocal track leveled to -14 LUFS, voice-isolated, with background noise suppressed.
2. **Track 2 (Music)**: Trending Instagram ambient background track set to -22 dB beneath speech, ducking automatically during spoken dialogue.
3. **Track 3 (SFX)**: Subtle pops, bell dings, and whooshes on numbered transitions.

---

## 3. Automation Scripts & Tools

### Edits Client CLI (`scripts/edits_client.py`)
Run automated commands against the live Edits desktop application:

```bash
# Check app state and active screen
python3 .agents/skills/ig-video-editor/scripts/edits_client.py state

# List available projects
python3 .agents/skills/ig-video-editor/scripts/edits_client.py projects

# Create a new project on the canvas
python3 .agents/skills/ig-video-editor/scripts/edits_client.py new --name "Gut-Health-Ep1"

# Import scene clips sequentially onto the timeline
python3 .agents/skills/ig-video-editor/scripts/edits_client.py add /path/to/scene-01.mp4
python3 .agents/skills/ig-video-editor/scripts/edits_client.py add /path/to/scene-02.mp4

# Import background music onto the audio track
python3 .agents/skills/ig-video-editor/scripts/edits_client.py add /path/to/music.mp3 --kind music
```

### Headless FFmpeg Assembly (`scripts/production.py`)
For headless CI or quick joins without launching the GUI:

```bash
PY=.tools/instaagent-venv/bin/python
TOOL=.agents/skills/ig-video-editor/scripts/production.py

"$PY" "$TOOL" prepare instagram/runs/gut-health --script storyboard.md --visual ref.png --source notes.md --scenes 8
"$PY" "$TOOL" approve instagram/runs/gut-health
"$PY" "$TOOL" add-clip instagram/runs/gut-health --scene 1 --file scene-1.mp4
"$PY" "$TOOL" stitch instagram/runs/gut-health --output final.mp4
```

---

## 4. Human-in-the-Loop Final Polish & Export
1. **Agent Handoff**: The agent builds the complete multi-track sequence, drops all clips in place, sets caption styles, and adds transitions.
2. **Creator Review**: Open the Edits app window to preview the live playback on your Mac.
3. **Publishing**: Select trending audio from Instagram's licensed sound picker, add your account tags, and export directly in **4K / 60fps** with zero watermarks.
