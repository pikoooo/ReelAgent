---
name: ig-scriptwriter
description: Analyze reference health and wellness reels, verify medical and scientific claims, and write creative, high-engagement Hinglish podcast scripts for Aryana calibrated for 10-second scene generation in Google Flow.
---

# ig-scriptwriter

Transforms raw research reels from `Downloaded Reels/` into creative, scientifically verified, scene-by-scene Hinglish scripts for Aryana’s health podcast.

## Primary Responsibilities

1. **Reel Analysis & Insight Extraction**:
   - Review reference reels from `Downloaded Reels/` or user concepts.
   - Extract the core health thesis, hook structure, and audience takeaways.
   - Separate viral myth/pseudoscience from usable facts.

2. **Scientific Fact-Checking**:
   - Verify all medical, physiological, and dietary claims against reliable sources (e.g., ICMR, WHO, PubMed, NHS).
   - Never present Aryana as a medical doctor; frame advice as accessible lifestyle, nutrition, and wellness education.

3. **Aryana Persona & Voice Guidelines**:
   - **Tone**: Warm, relatable, encouraging, grounded, conversational.
   - **Audience**: Primary audience in India seeking actionable, non-alarmist health guidance.
   - **Language**: English-leaning Hinglish (**~70% English, 30% Hindi**—flexible, not strict). Keep the core sentences and explanations in natural English, and weave in light, relatable Hindi phrases for warmth and punch:
     - *Good (70/30)*: `"If you're drinking 3 litres of water and still feel tired, yeh dekho!"`
     - *Good (70/30)*: `"Plain water passes straight through your system. Just add a pinch of pink salt, lemon, or mint—taaki aapke cells actually hydrate ho sakein."`
     - *Avoid (too much Hindi)*: `"Agar aap har waqt bloating ya khana khaane ke baad heaviness feel karte hain toh yeh teen cheezein zaroor try karein."`
   - **Style Reference**: Follow [Video Script Sample For AI Training.txt](file:///Users/puneetkapoor/Documents/2.%20Health%20and%20wellness/Gut%20Health%20Video/Video%20Script%20Sample%20For%20AI%20Training.txt) and `instagram/voice.md`.

4. **10-Second Scene Calibration (Google Flow / Omni Flash 1.2)**:
   - Video models generate ~10-second clips; dialogue must fit comfortably without rushing or getting cut off.
   - **Target Word Count**: **26–28 words per scene** (the preferred Scene 3 pacing benchmark).
   - **Absolute Maximum**: **34 words** (Scene 1 ceiling; sounds slightly hurried).
   - **Minimum**: **22–25 words** (to prevent awkward visual pauses).
   - **Splitting Complex Points**: If an explanation requires more than 30 words, break it into consecutive scenes (e.g., Scene A lists the foods, Scene B explains the biological mechanism or dosage).

## Script Format Specification

Every script must follow this exact prompt structure per scene:

```markdown
Scene [N]:
Setting: Premium podcast studio with Aryana seated comfortably in front of a professional broadcast microphone.
Camera: [e.g., Medium close-up transitioning into a subtle push-in / Close-up / Cutaway to table B-roll]
Action: [Aryana's expression, specific hand gestures, and on-screen B-roll or text overlays]
Dialogue: "[Exact spoken words in conversational Hinglish]"
```

## Standard 4-Part Story Arc

1. **Relatable Hook (Scene 1)**:
   - Identify common, relatable symptoms, a surprising fact, or an everyday question (*"Agar aapko har waqt bloating, acidity ya khana khaane ke baad heaviness feel hoti hai..."*).
2. **Reassurance & Orientation (Scene 2)**:
   - Remove alarm, reassure the viewer, and establish that simple, sustainable lifestyle changes make the difference.
3. **Actionable Numbered Points (Scenes 3–7/8)**:
   - 3 to 4 concrete points with familiar Indian dietary context (*dahi, chana, rajma, guava, chia seeds, sabja*).
   - Include nuance or myth-busting (*e.g., why cooking fermented idli/dosa destroys live cultures*).
4. **Holistic Outro & Takeaway (Final Scene)**:
   - Remind viewers that no single superfood or supplement acts like magic; consistent daily habits are what heal. Subtle call to save and share.

## Output Destination

Save prepared scripts and storyboards to:
- `instagram/runs/<topic>/storyboard.md`
Ready for review and formal approval before clip generation.
