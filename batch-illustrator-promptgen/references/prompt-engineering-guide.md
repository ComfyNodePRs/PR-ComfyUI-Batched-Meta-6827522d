# Prompt Engineering Guide

This guide covers the anatomy, construction, and refinement of image generation prompts for Stable Diffusion and SDXL models. Every prompt produced by this skill should follow these conventions to maximize output quality.

---

## 1. Prompt Anatomy

An effective SD/SDXL prompt is built from seven components, layered from most important to least important. Earlier elements in a comma-separated prompt carry more weight.

### The Seven Components

| # | Component | Purpose | Example |
|---|---|---|---|
| 1 | **Subject** | Who or what is in the image | "a weathered lighthouse", "a young woman in a red cloak" |
| 2 | **Action / Pose** | What the subject is doing | "standing at the cliff edge", "reading by candlelight" |
| 3 | **Environment** | Where the scene takes place | "on a rocky coastline at dawn", "in a cluttered medieval workshop" |
| 4 | **Art Style** | The visual medium and aesthetic | "oil painting", "digital concept art", "watercolor illustration" |
| 5 | **Lighting** | Light source, quality, and direction | "golden hour sunlight", "dramatic rim lighting", "soft diffused overcast" |
| 6 | **Mood / Atmosphere** | Emotional tone | "melancholic", "triumphant", "eerie and foreboding" |
| 7 | **Quality Tags** | Technical quality boosters | "highly detailed", "4k", "sharp focus", "professional" |

### Component Priority

The first 1-3 elements in a prompt have the strongest influence on the generated image. Always lead with the subject and most critical visual elements. Place quality tags at the end — they refine but do not define the image.

**Good order:** Subject > Action > Environment > Style > Lighting > Mood > Quality

**Bad order:** Quality > Style > Mood > Subject (buries the important content)

---

## 2. Prompt Construction Patterns

Use these template patterns as starting points. Mix and adapt based on the content.

### Pattern A: Narrative Scene
```
{subject}, {action} in {environment}, {style}, {lighting}, {mood}, {quality}
```
Example: "a knight in tarnished armor, kneeling before a ruined altar in a crumbling cathedral, oil painting, shafts of light through broken stained glass, solemn and reverent atmosphere, highly detailed, masterpiece"

### Pattern B: Style-Forward
```
{style} of {subject}, {environment} setting, {lighting}, {quality}
```
Example: "watercolor illustration of a coastal fishing village, Mediterranean setting, warm afternoon light reflecting off the water, soft edges, delicate brushwork, professional illustration"

### Pattern C: Environment-First
```
{environment}, {subject} {action}, {mood} atmosphere, {style}, {quality}
```
Example: "vast desert under a violet twilight sky, a lone caravan of merchants crossing the dunes, mysterious and ancient atmosphere, digital matte painting, cinematic composition, 4k"

### Pattern D: Product / Object Focus
```
{subject}, {angle/view}, {background}, {lighting}, {style}, {quality}
```
Example: "handcrafted leather messenger bag, three-quarter front view, clean white background, soft studio lighting with gentle shadows, product photography, sharp focus, high resolution"

### Pattern E: Character Portrait
```
{subject description}, {expression/pose}, {clothing/accessories}, {background}, {style}, {lighting}, {quality}
```
Example: "elderly wizard with a long silver beard, contemplative expression, wearing deep blue robes with silver star embroidery, surrounded by floating books, fantasy character art, warm ambient candlelight, highly detailed, professional"

### Pattern F: Abstract / Conceptual
```
{concept}, {visual metaphor}, {color palette}, {style}, {mood}, {quality}
```
Example: "the concept of time passing, an hourglass dissolving into a flock of birds, deep blues and burnished golds, surrealist digital art, dreamlike and contemplative, intricate detail"

---

## 3. Word Choice Guide

### Subject Descriptors

**People / Characters:**
- Age: young, elderly, middle-aged, ancient, childlike
- Build: slender, muscular, stocky, tall, petite
- Expression: serene, fierce, contemplative, joyful, weary, determined
- Clothing: armored, robed, tattered, ornate, flowing, practical
- Features: scarred, freckled, weathered, youthful, sharp-featured

**Creatures:**
- Scale: massive, towering, tiny, enormous, miniature
- Texture: scaled, feathered, crystalline, chitinous, ethereal
- Behavior: prowling, soaring, coiled, sleeping, hunting

**Objects:**
- Material: wooden, stone, metallic, glass, crystalline, leather, ceramic
- Condition: pristine, weathered, ancient, ornate, rusted, polished
- Detail: engraved, jeweled, glowing, mechanical, hand-crafted

### Environment Keywords

**Natural:** forest, mountain, ocean, desert, meadow, cave, volcano, tundra, jungle, swamp, river, cliff, canyon, waterfall
**Urban:** city street, alleyway, rooftop, marketplace, plaza, harbor, bridge, tower, ruin
**Interior:** throne room, library, workshop, tavern, dungeon, cathedral, laboratory, bedroom, kitchen
**Fantastical:** floating island, crystal cavern, astral plane, underwater city, cloud fortress, enchanted grove
**Time of day:** dawn, sunrise, golden hour, midday, afternoon, dusk, twilight, midnight, starlit, moonlit

### Art Style Keywords

**Traditional media:** oil painting, watercolor, ink wash, charcoal drawing, pencil sketch, gouache, acrylic, fresco, pastel
**Digital:** digital painting, digital concept art, digital illustration, 3D render, CGI, matte painting, pixel art
**Movements/Aesthetics:** art nouveau, art deco, impressionist, surrealist, baroque, gothic, minimalist, brutalist, cyberpunk, steampunk, solarpunk
**Descriptive:** painterly, photorealistic, stylized, semi-realistic, cel-shaded, flat color, lineart, cross-hatching

### Lighting Vocabulary

**Natural:** golden hour sunlight, soft overcast, harsh midday sun, dappled forest light, moonlight, starlight, bioluminescent
**Artificial:** candlelight, torchlight, neon glow, lantern light, firelight, spotlight, lamp light
**Dramatic:** rim lighting, backlighting, chiaroscuro, dramatic shadows, silhouette, volumetric light rays, god rays
**Studio:** soft studio lighting, three-point lighting, diffused light, even lighting, gentle shadows
**Magical/Fantastical:** ethereal glow, arcane light, mystical aura, inner radiance, prismatic light

### Quality and Detail Tags

**Resolution:** highly detailed, intricate detail, 4k, 8k, ultra-detailed, fine detail
**Technical:** sharp focus, depth of field, bokeh, macro, wide-angle, fisheye
**Quality:** masterpiece, professional, award-winning, gallery quality, museum quality
**Rendering:** ray tracing, global illumination, subsurface scattering, ambient occlusion
**Platform:** trending on artstation, behance quality (use sparingly and only when appropriate)

---

## 4. Domain-Specific Guidance

### Book / Story Illustrations

Focus on **narrative moments**. Each prompt should capture a specific story beat — not a static description, but a moment in time with implied before and after.

- Lead with the character and their action/emotion
- Include environmental storytelling details
- Maintain consistent art style across all chapter illustrations
- Use lighting to reinforce the mood of the scene
- Include visual symbols or motifs from the story when relevant

### Product Photography

Focus on **clarity and appeal**. The product is the hero; everything else supports it.

- Clean, simple backgrounds (white, neutral gray, contextual lifestyle)
- Describe specific camera angles: front, three-quarter, overhead, detail close-up
- Studio lighting with soft shadows for dimension
- Include material texture descriptions (matte, glossy, brushed, textured)
- Multiple angles of the same product = vary the view, keep style consistent

### Game Concept Art

Focus on **design communication**. Concept art should convey design intent clearly.

- Environment concepts: establishing shots with scale indicators, mood, and time of day
- Character concepts: clear silhouettes, readable designs, neutral poses for turnarounds
- Item/weapon concepts: clean views, material callouts, scale reference
- UI mockups: clean, readable, consistent style language
- Use terms the game art community recognizes: concept art, character design sheet, environment painting

### Marketing / Campaign Visuals

Focus on **emotional impact and brand alignment**. Marketing images need to evoke a feeling and communicate a message.

- Leave visual space for text overlay if the image will be used as a background
- Strong color palettes that align with brand identity
- Hero images should be bold and immediately readable
- Lifestyle images should feel aspirational and authentic
- Consistent visual language across campaign variants

### Tarot / Card Art

Focus on **symbolism and compositional balance**. Card art needs to read clearly at small sizes and carry symbolic weight.

- Center the primary figure/symbol
- Include traditional symbolic elements for each card
- Ornate borders and decorative framing
- Rich color palettes with metallic accents (gold leaf, silver)
- Consistent art style across the entire deck is critical
- Tall portrait format (896x1152) matches card proportions

### Educational / Technical Illustrations

Focus on **clarity and accuracy**. Information must be visually parseable.

- Clean linework and clear labeling areas
- Simplified but accurate representations
- Consistent color coding for related elements
- White or light backgrounds for readability
- Diagram-like compositions when appropriate
- Avoid overly artistic rendering that obscures information

---

## 5. Common Mistakes

### Prompts Too Short or Vague
- **Bad:** "a cat"
- **Good:** "a tabby cat lounging on a sunlit windowsill, afternoon light casting warm shadows, watercolor illustration, cozy domestic atmosphere, soft focus background, highly detailed fur"

### Contradictory Style Terms
- **Bad:** "photorealistic anime style" (conflicting paradigms)
- **Good:** "semi-realistic anime-inspired character art" (compatible descriptors)

### Quality Tag Overload
- **Bad:** "masterpiece, best quality, ultra HD, 8k, perfect, amazing, incredible, beautiful, stunning, gorgeous, photorealistic" (all tags, no content)
- **Good:** "... highly detailed, sharp focus, masterpiece" (2-3 quality tags at the end, after substantial content)

### Sentences Instead of Phrases
- **Bad:** "I would like an image that shows a warrior who is standing on top of a mountain and looking out over a vast kingdom below him."
- **Good:** "a warrior standing atop a mountain, overlooking a vast kingdom below, dramatic perspective, fantasy art, golden sunset, epic atmosphere, highly detailed"

### Negative Concepts in Positive Prompts
- **Bad:** "beautiful landscape, no blur, no artifacts, not ugly" (negative concepts in positive prompt)
- **Good:** "beautiful landscape, sharp focus, crystal clear, pristine" (positive framing)

The Batch Illustrator does not have a negative prompt field. Do not include negative concepts. Frame everything positively.

---

## 6. Style Consistency Across Batches

When a batch represents a cohesive project (a book, a deck, a product line), visual consistency is essential.

### Establish a Style Suffix

Define a shared set of style, lighting, and quality descriptors that appear in every prompt:

```
Style suffix: "oil painting style, warm earth tones, dramatic chiaroscuro lighting, highly detailed, masterpiece"
```

Apply this suffix to every prompt in the batch. Vary only the subject, action, and environment.

### Consistency Checklist

- Same art medium across all entries (don't mix watercolor and 3D render)
- Same quality tag set
- Same or complementary color temperature (don't mix warm and cool unless intentional)
- Same level of detail/complexity
- Same lighting family (natural, studio, dramatic — pick one)
- Same rendering approach (painterly, photorealistic, stylized — pick one)

### Intentional Variation

When the user explicitly requests variety (e.g., "explore different art styles"), break consistency deliberately:
- Vary the art style keyword while keeping subject and composition consistent
- Note in the summary table which style each entry uses
- Group similar styles together in the batch order

---

## 7. Prompt Length Guidelines

| Quality Level | Word Count | Use When |
|---|---|---|
| Minimum viable | 15-20 words | Simple subjects with clear context |
| Recommended | 25-40 words | Most use cases — good detail without overloading |
| Detailed | 40-60 words | Complex scenes, specific requirements |
| Maximum effective | 60-77 words | Highly specific compositions (diminishing returns beyond ~77 words for SDXL) |

SDXL's CLIP text encoder processes approximately 77 tokens. Prompts significantly longer than 77 words may see reduced influence from later terms. For most batches, 25-40 words per prompt strikes the best balance.
