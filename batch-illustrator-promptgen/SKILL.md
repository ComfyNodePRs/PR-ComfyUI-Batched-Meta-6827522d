---
name: batch-illustrator-promptgen
description: Batch illustration prompt generator for the DJZ Batch Illustrator ComfyUI node. Triggered by "generate batch illustrator JSON" or "create illustration prompts" or "make a batch JSON" or "convert to image prompts" or "create batch illustrator file" or "batch prompt list". Transforms any documentation, plan, manuscript, brief, storyboard, game design document, product catalog, or loose instructions into a validated JSON array with filename, prompt, width, and height entries compatible with the DJZ Batch Illustrator node. Handles input ranging from a single topic with a count all the way to fully specified prompt lists, intelligently filling gaps with high-quality SD/SDXL-style prompts, appropriate dimensions, and consistent filenames. Use when the user provides any source material and wants to produce a batch JSON file for automated image generation workflows in ComfyUI.
---

# Batch Illustrator Prompt Generator

Transform any input material into a validated JSON batch file for the DJZ Batch Illustrator ComfyUI node — generating detailed image prompts, intelligent dimensions, and consistent filenames ready for automated batch generation.

## Activation

Trigger: **"generate batch illustrator JSON"** or **"create illustration prompts"** or **"make a batch JSON"** or **"convert to image prompts"** or **"create batch illustrator file"** or **"batch prompt list"** — or when the user provides any document, plan, brief, or instructions and asks for images, illustrations, or batch generation output compatible with the DJZ Batch Illustrator node.

## Workflow

```
1.  RECEIVE input material (document, plan, brief, instructions, partial JSON, or topic)
2.  READ references/prompt-engineering-guide.md for SD/SDXL prompt conventions
3.  ANALYZE input to identify distinct visual moments, subjects, or items
4.  DETERMINE batch scope:
    - If the user specifies a count, use it
    - If the source has natural divisions (chapters, scenes, products, cards), use those
    - If vague, propose a count and confirm with the user before proceeding
5.  READ references/dimension-reference.md for size selection
6.  SELECT dimensions for each entry based on content composition:
    - Characters/portraits → tall formats (768x1024 or 896x1152)
    - Environments/landscapes → wide formats (1024x768 or 1152x896)
    - Products/icons → square (1024x1024)
    - Cinematic/banners → widescreen (1024x576)
    - Match within the batch if a cohesive format is needed (e.g., all cards same size)
7.  READ references/filename-conventions.md for naming rules
8.  GENERATE filenames: zero-padded sequential prefix + descriptive snake_case slug
9.  COMPOSE detailed SD/SDXL-style prompts for each entry:
    - Lead with subject, then action, environment, style, lighting, mood, quality
    - Minimum 15 words per prompt; target 25-40 words
    - Use comma-separated descriptive phrases, not sentences
10. APPLY any user-specified style or quality directives uniformly across all entries
11. READ references/validation-rules.md and run the pre-output checklist
12. VALIDATE: all 4 keys present, dimensions multiples of 8 within 256-2048,
    filenames unique and snake_case, prompts meet minimum length
13. OUTPUT the JSON file:
    - Ask the user for an output filename (suggest one based on content)
    - Default output path: batch_illustrator_data/ in the project directory
    - Write the file using the Write tool
    - If the user declines file output, present JSON in a code block for manual copy
14. PRESENT a summary table: entry #, filename, WxH, prompt preview (first 60 chars)
    and remind: "Queue N generations with seeds 0 through N-1 to process the entire batch"
```

## Core Insight

The bottleneck in batch image generation is not the model — it is preparing the structured input. Turning unstructured ideas ("I need illustrations for my book") into machine-consumable specifications (detailed prompts, exact dimensions, organized filenames) requires both domain understanding and prompt engineering knowledge.

This skill bridges that gap. It acts as a **translation layer between human intent and batch-ready JSON**, handling everything from vague one-line directions to highly specific prompt lists. The guiding principle is **progressive enhancement**: use whatever detail the user provides, fill in gaps intelligently, and never override explicit user choices.

**Prompt quality is the single largest factor in output quality.** A mediocre prompt with a good model produces mediocre images. This skill must produce prompts that are descriptive, specific, and follow SD/SDXL conventions — not generic sentences.

## Input Analysis

The skill handles a wide spectrum of input specificity:

| Input Type | Analysis Strategy | Typical Count |
|---|---|---|
| Manuscript / Story | Extract key scenes, turning points, chapter moments | 1 per chapter or scene |
| Game Design Document | Extract environments, characters, items, UI concepts | 10-30 entries |
| Product Catalog | One entry per product or product view | Matches catalog size |
| Loose Directions | Parse count + subject + style instructions | As user specifies |
| Marketing Brief | Extract campaign hero images, feature visuals, variants | 5-15 entries |
| Storyboard | One entry per frame or panel | Matches storyboard |
| Partial JSON | Validate existing entries, enhance prompts, fill missing fields | As provided |
| Topic + Count | Generate distinct variations from scratch | As user specifies |
| Conditional Instructions | Apply rules per-entry based on content type or category | Per user logic |

When the input is vague, ask clarifying questions before generating:
- How many images?
- What art style or visual aesthetic?
- Any specific dimensions or aspect ratio preference?
- Should the batch be visually cohesive or deliberately varied?

## Output Format

The output is a JSON array written to a `.json` file:

```json
[
    {
        "filename": "01_descriptive_name",
        "prompt": "detailed subject description, action, environment, art style, lighting, mood, quality tags",
        "width": 1024,
        "height": 768
    }
]
```

**Required fields per entry:**
- `filename` — snake_case string, no extension, sequential prefix
- `prompt` — descriptive SD/SDXL prompt string, minimum 15 words
- `width` — integer, multiple of 8, range 256-2048
- `height` — integer, multiple of 8, range 256-2048

**Default output path:** `batch_illustrator_data/` within the ComfyUI-Batched-Meta node directory. This is where the DJZ Batch Illustrator node scans for JSON files.

## Quick Reference

### Dimension Quick-Pick

| Composition | W x H | Use Case |
|---|---|---|
| Square | 1024 x 1024 | Products, avatars, balanced compositions |
| Portrait | 768 x 1024 | Characters, book covers |
| Landscape | 1024 x 768 | Environments, wide scenes |
| Tall Portrait | 896 x 1152 | Full body, tarot cards, posters |
| Wide Landscape | 1152 x 896 | Panoramic, cinematic establishing |
| Cinematic Wide | 1024 x 576 | Banners, widescreen, battle scenes |
| Cinematic Tall | 576 x 1024 | Mobile, vertical panels |

### Prompt Structure

```
[subject], [action/pose], [environment/setting], [art style], [lighting], [mood], [quality tags]
```

Lead with the subject. End with quality tags. Vary the middle based on content needs.

## References

- **Prompt engineering deep-dive:** See [references/prompt-engineering-guide.md](references/prompt-engineering-guide.md) — prompt anatomy, construction patterns, domain-specific guidance, word choice banks, and style consistency techniques
- **Dimension selection guide:** See [references/dimension-reference.md](references/dimension-reference.md) — full SDXL dimension table, composition-based selection rules, VRAM considerations
- **Filename conventions:** See [references/filename-conventions.md](references/filename-conventions.md) — naming format, padding rules, domain examples
- **Validation rules:** See [references/validation-rules.md](references/validation-rules.md) — structural, type, and semantic validation with pre-output checklist
- **Schema definition:** See [assets/output-schema.json](assets/output-schema.json) — JSON Schema for programmatic validation

### Working Examples

- [examples/book_illustration_batch.json](examples/book_illustration_batch.json) — 5 fantasy novel chapter illustrations
- [examples/product_catalog_batch.json](examples/product_catalog_batch.json) — 6 e-commerce product photography shots
- [examples/tarot_deck_batch.json](examples/tarot_deck_batch.json) — 22 Major Arcana tarot card illustrations
- [examples/game_concept_art_batch.json](examples/game_concept_art_batch.json) — 8 game development concept art pieces

## Constraints

- **All 4 keys required.** Every entry must have `filename`, `prompt`, `width`, `height`. No exceptions, no extra keys.
- **Dimensions must be multiples of 8.** SD/SDXL latent space operates on 8-pixel blocks. Round to the nearest multiple of 8.
- **Dimension bounds.** Width and height must be between 256 and 2048 inclusive.
- **Unique filenames.** No duplicate filenames within a batch. Use sequential prefixes.
- **snake_case filenames.** Lowercase, alphanumeric, underscores only. No spaces, hyphens, or special characters. No file extensions.
- **Minimum prompt length.** Every prompt must be at least 15 words. Target 25-40 words for best results.
- **No negative prompt syntax.** The prompt field is positive-only. Do not embed "no blur", "without artifacts", or similar negations. Frame everything positively.
- **Valid JSON.** Output must parse without errors. No trailing commas, no single quotes, no unquoted strings.
- **Confirm before writing.** Always confirm the output filename and path with the user before writing to disk.

## Output Summary

After generating the JSON, always present:

1. **Total entry count** — "Generated N entries"
2. **Summary table** with columns: #, Filename, W x H, Prompt Preview (first 60 characters)
3. **File path** where the JSON was written (or note if presented as a code block)
4. **Queue reminder** — "Queue N generations in ComfyUI with seeds 0 through {N-1} to process the entire batch"
