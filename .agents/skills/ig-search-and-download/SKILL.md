---
name: ig-search-and-download
description: Discover and download trending Instagram reels using Apify. Searches by wellness or health keywords, records views and engagement metrics into results.json, and saves reference MP4 video files with built-in spending protections.
---

# ig-search-and-download

Discovers high-performing, presenter-led Instagram reels on health, wellness, and custom topics, and downloads reference MP4 clips for analysis and script inspiration.

## Setup and requirements

Requires an Apify API token and Python environment with `apify-client` and `requests` (installed in `.tools/instaagent-venv`).

```bash
export APIFY_TOKEN="your-apify-token"
```

## Running the search and downloader

Run the script from `ReelAgent`:

```bash
PY=.tools/instaagent-venv/bin/python
TOOL=.agents/skills/ig-search-and-download/scripts/reels.py

# Search popular reels and download top results into Downloaded Reels
"$PY" "$TOOL" --keywords "gut health, digestion, bloating, nutrition" --limit 5

# Or specify a custom subfolder inside Downloaded Reels
"$PY" "$TOOL" --keywords "sleep, insomnia" --limit 5 --output "Downloaded Reels/sleep"
```

### CLI options

- `--keywords`: Comma-separated search terms (default: `'health, wellness, nutrition, fitness'`).
- `--limit`: Maximum results per search term (1–250, default: `10`). Note: `--limit 5` with 4 keywords searches up to 20 total results.
- `--output`: Output directory for downloaded videos and metadata (default: `'Downloaded Reels'`).

## Outputs

Each search run produces:
1. `results.json`: Full Apify dataset containing captions, creators, post URLs, view counts, and engagement metadata.
2. `view-counts.txt`: Formatted human-readable summary of creators, video views, play counts, and source URLs.
3. `<shortcode>.mp4`: Individual downloaded video clips for offline review, transcription, and pacing study.

## Cost and safety limits

- **Pre-flight usage check**: Before starting any query, the script queries the Apify account billing API (`/v2/users/me/usage/monthly`) and halts immediately if total monthly spend has reached or exceeded **$4.50**.
- **Per-run cap**: Individual search actor runs are hard-capped to at most **$0.10** per run.
- **Fail closed**: If Apify account usage cannot be verified, the run will not start.
