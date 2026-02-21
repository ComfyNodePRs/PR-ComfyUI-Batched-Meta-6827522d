# Validation Rules

Every JSON file produced by this skill must pass the DJZ Batch Illustrator node's validation without errors. The node checks for required keys and type-casts values at runtime. These rules go beyond what the node enforces to ensure high-quality, consistent output.

---

## 1. Structural Validation

| Rule | Requirement |
|---|---|
| Top-level type | Must be a JSON array `[...]`, not an object |
| Non-empty | Array must contain at least 1 entry |
| Entry type | Each element must be a JSON object `{...}` |
| Required keys | Every object must have exactly: `filename`, `prompt`, `width`, `height` |
| No extra keys | Do not include additional keys (the base node ignores them, but keeping output clean ensures forward compatibility) |
| Valid JSON | Output must parse without errors. No trailing commas, unquoted strings, or single quotes |

---

## 2. Type Validation

| Field | Type | Constraints |
|---|---|---|
| `filename` | string | Non-empty. No whitespace. Matches `^[a-z0-9_]+$` |
| `prompt` | string | Non-empty. Minimum 15 words |
| `width` | integer | Multiple of 8. Range: 256-2048 |
| `height` | integer | Multiple of 8. Range: 256-2048 |

### Why Multiples of 8?

Stable Diffusion and SDXL encode images in a latent space that operates on 8-pixel blocks. Non-multiples of 8 cause padding, misalignment, or errors depending on the pipeline. Always round to the nearest multiple of 8.

### Why 15-Word Minimum for Prompts?

Short prompts produce vague, low-quality images. The entire value of this skill is generating detailed, effective prompts. Fifteen words ensures at minimum: a subject, an environment or context, and one style/quality descriptor. Aim for 25-40 words per prompt for best results.

---

## 3. Semantic Validation

| Rule | Requirement |
|---|---|
| Unique filenames | No two entries may share the same `filename` value |
| Unique prompts | Each prompt must be meaningfully different from every other. Identical or near-identical prompts waste batch slots |
| Reasonable dimensions | Total pixels (width x height) should be between 65,536 (256x256) and 4,194,304 (2048x2048) |
| No negative prompt syntax | Do not embed negative concepts in the positive prompt (e.g., "no blur", "without artifacts"). The prompt field is positive-only. Negative prompts belong in a separate negative prompt node downstream |
| Consistent style | If the batch represents a cohesive project, prompts should share a consistent style suffix or quality tag set unless the user explicitly requests variety |

---

## 4. Dimension Sanity Checks

Common mistakes to catch before output:

| Mistake | Fix |
|---|---|
| Width/height = 0 | Invalid. Minimum 256 |
| Width or height > 2048 | Reduce to 2048 or nearest standard size |
| Non-integer dimensions | Round to nearest integer, then snap to multiple of 8 |
| Very small dimensions (< 256) | Scale up to 256 minimum |
| Total pixels > 4,194,304 | Reduce dimensions to stay within VRAM limits |
| Odd aspect ratio (e.g., 1000x100) | Flag as unusual and confirm with user |

---

## 5. Pre-Output Checklist

Run through this checklist before writing the final JSON file:

```
[ ] 1. Output is valid JSON (parseable, no syntax errors)
[ ] 2. Top-level is a non-empty array
[ ] 3. Every entry has all 4 required keys: filename, prompt, width, height
[ ] 4. All filenames are unique
[ ] 5. All filenames are snake_case, lowercase, no extensions
[ ] 6. All dimensions are multiples of 8, within 256-2048
[ ] 7. All prompts are at least 15 words
[ ] 8. No duplicate or near-identical prompts
[ ] 9. No negative prompt syntax in positive prompts
[ ] 10. Style is consistent across entries (if batch is a cohesive project)
[ ] 11. Sequential filename prefixes are zero-padded and ordered
[ ] 12. Total entry count matches what user requested or what the source material requires
```

---

## 6. Error Recovery

If validation fails, fix inline before outputting. Never output invalid JSON.

| Error | Recovery |
|---|---|
| Missing key | Add the key with a sensible default or generate content for it |
| Dimension not multiple of 8 | Round to nearest multiple of 8 |
| Filename has spaces/uppercase | Convert to snake_case lowercase |
| Filename has extension | Strip the extension |
| Duplicate filename | Append a distinguishing suffix (e.g., `_alt`, `_v2`) |
| Prompt too short | Expand with appropriate subject details, style keywords, and quality descriptors |
| Duplicate prompts | Revise to differentiate (different angle, lighting, mood, or composition) |
| Invalid JSON syntax | Fix syntax (trailing commas, quote issues) before outputting |

---

## 7. Node Validation Reference

The DJZ Batch Illustrator node (`DJZ_batch_illustrator.py`) performs these runtime checks:

1. File must exist in `batch_illustrator_data/` subdirectory
2. Content must parse as JSON
3. Parsed data must be a non-empty list
4. Each entry must contain keys: `filename`, `prompt`, `width`, `height`
5. Values are cast: `str(filename)`, `str(prompt)`, `int(width)`, `int(height)`

If any check fails, the node raises an exception and the workflow halts. The validation rules in this document are a strict superset — if a file passes these rules, it will always pass the node's validation.
