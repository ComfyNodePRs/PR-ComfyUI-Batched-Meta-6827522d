# Dimension Reference

Image dimensions directly affect composition, VRAM usage, and output quality. This reference covers standard SD/SDXL sizes, composition-based selection logic, and technical constraints.

---

## SDXL Optimal Dimensions

These dimensions are tuned for SDXL's latent space and produce the best results. Use these as the default palette.

| Name | Width | Height | Aspect | Total Pixels | Best For |
|---|---|---|---|---|---|
| Square | 1024 | 1024 | 1:1 | 1,048,576 | Balanced compositions, avatars, icons, product shots |
| Portrait | 768 | 1024 | 3:4 | 786,432 | Characters, book covers, vertical compositions |
| Landscape | 1024 | 768 | 4:3 | 786,432 | Environments, wide scenes, group shots |
| Tall Portrait | 896 | 1152 | ~3:4 | 1,032,192 | Full-body characters, tarot cards, posters, phone wallpapers |
| Wide Landscape | 1152 | 896 | ~4:3 | 1,032,192 | Panoramic views, cinematic establishing shots |
| Cinematic Wide | 1024 | 576 | 16:9 | 589,824 | Widescreen banners, battle scenes, cinematic frames |
| Cinematic Tall | 576 | 1024 | 9:16 | 589,824 | Mobile stories, vertical banners, tall panels |
| Ultra Wide | 1344 | 768 | 7:4 | 1,032,192 | Website hero banners, ultra-wide panoramas |

---

## SD 1.5 Dimensions

For workflows using SD 1.5 models (lower resolution, lower VRAM requirement):

| Name | Width | Height | Aspect | Total Pixels |
|---|---|---|---|---|
| Square | 512 | 512 | 1:1 | 262,144 |
| Portrait | 512 | 768 | 2:3 | 393,216 |
| Landscape | 768 | 512 | 3:2 | 393,216 |
| Tall | 512 | 896 | ~4:7 | 458,752 |
| Wide | 896 | 512 | ~7:4 | 458,752 |

---

## Composition-Based Selection

Choose dimensions based on the content and composition of each image:

### Characters and People

| Content | Recommended Size | Rationale |
|---|---|---|
| Head/shoulders portrait | 1024x1024 (Square) | Centers face, balanced framing |
| Half body (waist up) | 768x1024 (Portrait) | Natural portrait crop |
| Full body standing | 896x1152 (Tall Portrait) | Room for full figure with headroom |
| Character action pose | 1024x768 (Landscape) | Horizontal movement space |
| Group of 2-3 characters | 1024x768 (Landscape) | Side-by-side framing |
| Large group / crowd | 1152x896 (Wide Landscape) | Wide framing for many figures |

### Environments and Scenes

| Content | Recommended Size | Rationale |
|---|---|---|
| Landscape / nature vista | 1024x768 (Landscape) | Wide natural framing |
| Panoramic / establishing shot | 1152x896 (Wide Landscape) | Cinematic scope |
| Vertical interior (tower, cathedral) | 768x1024 (Portrait) | Emphasizes height |
| Widescreen cinematic frame | 1024x576 (Cinematic Wide) | Film-like aspect ratio |
| Deep corridor / tunnel | 1024x1024 (Square) | Depth without directional bias |

### Objects and Items

| Content | Recommended Size | Rationale |
|---|---|---|
| Single product / object | 1024x1024 (Square) | Clean, centered, e-commerce standard |
| Tall object (sword, staff, bottle) | 768x1024 (Portrait) | Matches vertical object shape |
| Wide object (vehicle, furniture) | 1024x768 (Landscape) | Matches horizontal object shape |
| Small detail / texture | 1024x1024 (Square) | Maximum detail in square crop |

### Specialized Formats

| Content | Recommended Size | Rationale |
|---|---|---|
| Book cover | 768x1024 (Portrait) | Standard book proportion |
| Tarot / playing card | 896x1152 (Tall Portrait) | Card proportions |
| Social media banner | 1024x576 (Cinematic Wide) | Standard banner ratio |
| Mobile wallpaper | 576x1024 (Cinematic Tall) | Phone screen proportion |
| Website hero | 1344x768 (Ultra Wide) | Wide desktop hero layout |
| Album cover | 1024x1024 (Square) | Standard album art |
| Icon / avatar | 1024x1024 (Square) | Square format, detail focus |
| Storyboard panel | 1024x768 (Landscape) | TV/film panel proportion |
| Comic panel (vertical) | 768x1024 (Portrait) | Manga/comic page proportion |

---

## The 8-Pixel Rule

All dimensions MUST be multiples of 8. Stable Diffusion and SDXL encode images through a VAE that downscales by a factor of 8 into latent space. Non-multiples cause:

- Tensor dimension mismatches
- Padding artifacts at image edges
- Pipeline errors in some implementations

**Rounding formula:** `round(value / 8) * 8`

| User Requests | Round To |
|---|---|
| 1000 | 1000 (already multiple of 8) |
| 1080 | 1080 (already multiple of 8) |
| 1920 | 1920 (already multiple of 8) |
| 500 | 504 |
| 700 | 704 |
| 1023 | 1024 |
| 1025 | 1024 |

---

## VRAM Considerations

Total pixel count determines VRAM usage during generation. For consumer GPUs:

| GPU VRAM | Max Recommended Pixels | Practical Max Dimensions |
|---|---|---|
| 6 GB | ~786,432 | 1024x768 or 768x1024 |
| 8 GB | ~1,048,576 | 1024x1024 |
| 12 GB | ~1,500,000 | 1344x1024 or similar |
| 16+ GB | ~4,194,304 | Up to 2048x2048 |

When generating large batches, prefer dimensions in the 786,432-1,048,576 total pixel range for reliability across hardware. If the user mentions VRAM constraints or GPU model, adjust accordingly.

---

## When the User Specifies Dimensions

1. **Valid SDXL dimensions** — Use as-is.
2. **Valid but non-standard** — Use if they are multiples of 8 and within 256-2048. Note they may not be optimal.
3. **Not multiples of 8** — Round to nearest multiple of 8 silently.
4. **Out of range** — Clamp to 256-2048 and inform the user.
5. **Named sizes** ("landscape", "portrait", "square") — Map to the corresponding SDXL optimal dimension from the table above.
6. **Ratios** ("16:9", "4:3") — Map to the closest SDXL optimal dimension matching that ratio.
7. **No dimensions specified** — Choose based on composition analysis of the content described in the prompt.
