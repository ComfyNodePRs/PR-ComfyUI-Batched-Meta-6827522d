# Filename Conventions

Filenames in Batch Illustrator JSON files serve as output stems — the node passes them downstream for use by save nodes, metadata writers, and file organizers. Consistent naming prevents collisions, keeps directories scannable, and makes batch outputs easy to sort.

---

## Format

```
{nn}_{descriptive_slug}
```

- `{nn}` — Zero-padded sequential number (`01`, `02`, ... `99`; use `001` for batches over 99 entries)
- `{descriptive_slug}` — Brief snake_case description of the image content (2-5 words)

---

## Rules

1. **All lowercase.** Never use uppercase letters.
2. **snake_case only.** Use underscores between words. No spaces, hyphens, dots, or special characters.
3. **Alphanumeric plus underscores.** Must match the pattern `^[a-z0-9_]+$`.
4. **Sequential prefix required.** Every filename starts with a zero-padded number so entries sort in batch order.
5. **No file extension.** The filename is a stem. Downstream nodes handle `.png`, `.jpg`, etc.
6. **No duplicates.** Every filename in a batch must be unique.
7. **Maximum 60 characters.** Keep slugs concise. Trim unnecessary words.
8. **Descriptive enough to identify at a glance.** Someone browsing the output folder should know what each image is without opening it.

---

## Padding Width

| Batch Size | Padding | Example |
|---|---|---|
| 1-99 entries | 2 digits | `01_`, `02_`, ... `99_` |
| 100-999 entries | 3 digits | `001_`, `002_`, ... `999_` |
| 1000+ entries | 4 digits | `0001_`, `0002_`, ... |

---

## Domain Examples

### Book / Story Illustrations
```
01_chapter_cover_forest
02_village_at_dusk
03_dungeon_corridor
04_battle_on_hillside
05_throne_room_empty
```

### Product Photography
```
01_red_sneaker_front
02_red_sneaker_side
03_red_sneaker_detail
04_red_sneaker_on_foot
05_red_sneaker_box
06_red_sneaker_lifestyle
```

### Game Concept Art
```
01_overworld_map
02_protagonist_idle
03_sword_of_dawn
04_forest_dungeon_entrance
05_boss_arena_lava
06_inventory_ui_mockup
07_npc_merchant
08_title_screen
```

### Tarot / Card Art
```
01_the_fool
02_the_magician
03_the_high_priestess
04_the_empress
05_the_emperor
```

### Marketing / Campaign
```
01_hero_banner
02_feature_spotlight_speed
03_feature_spotlight_design
04_testimonial_background
05_cta_banner_signup
```

### Educational / Technical
```
01_cell_structure_overview
02_mitosis_phase_one
03_mitosis_phase_two
04_dna_double_helix
05_protein_synthesis
```

---

## When the User Provides Filenames

If the user supplies their own filenames:

1. **Compliant filenames** — Use as-is. Do not modify.
2. **Minor violations** (uppercase, spaces, hyphens) — Convert to compliant form silently: lowercase, replace spaces/hyphens with underscores.
3. **Missing sequential prefix** — Prepend one based on entry order.
4. **Includes file extension** — Strip the extension, keep the stem.
5. **Major issues** (special characters, extremely long) — Suggest a corrected version and confirm with the user before using it.
