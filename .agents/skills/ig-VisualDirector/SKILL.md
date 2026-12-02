---
name: ig-VisualDirector
description: Convert a timed Hinglish script and brand visual rules into a 9:16 shot list (prompts, B-roll queries, and stock/avatar specs), mapping every line to concrete visuals while maintaining style and character consistency across shots.
---

# ig-VisualDirector

Translates an approved, timed script and brand visual rules into a production-ready 9:16 visual shot list for Aryana’s reels.

## Inputs

1. **Timed Script**: Scene-by-scene or timestamped script from `ig-scriptwriter` (e.g., `instagram/runs/<topic>/storyboard.md`).
2. **Brand Visual Rules**:
   - **Character Reference**: `/Users/puneetkapoor/Documents/2. Health and wellness/Virtual influencer face + Voice/Our Virtual Influencer.png`
   - **Format**: 9:16 vertical (1080×1920, 30 fps)
   - **Aesthetic**: Warm, natural daylight or clean studio lighting, crisp mobile-first framing, high-contrast legible text overlays, and consistent wardrobe/setting continuity.

## Primary Responsibilities

1. **Line-to-Visual Mapping**:
   - Map every spoken line or beat to a concrete visual (avatar/talking-head shot, B-roll cutaway, or graphic/chart overlay).
   - Ensure no visual dead air or mismatched pacing.
2. **9:16 Prompt & Spec Generation**:
   - **Avatar / AI Video Prompts**: Write 9:16 vertical generation prompts referencing Aryana’s appearance, pose, expression, lighting, and action.
   - **B-Roll Queries**: Provide specific, searchable stock/B-roll queries (e.g., `"pour clear water glass sunlight vertical"`, `"fresh mint leaves lemon water close up"`).
   - **Graphic / Chart Specs**: Define clean, mobile-friendly infographic or text-overlay specs when data/tables are shown.
3. **Style & Character Consistency**:
   - Lock wardrobe, hair, lighting, color palette, and studio/background details across all scenes so stitched clips feel like one continuous shoot.

## Output Format

Save the shot list alongside the storyboard at `instagram/runs/<topic>/shot-list.md` using this structure:

```markdown
## Shot List (9:16 Vertical)

| Shot | Time | Script Line | Visual Type | 9:16 Prompt / B-Roll Query / Graphic Spec | Continuity Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 0:00–0:02 | "..." | Avatar / AI Clip | ... | Same outfit & natural daylight |
```
