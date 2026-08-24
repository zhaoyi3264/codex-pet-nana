# Nana pet specification

## Identity

- Name: Nana
- Age and build: 10-year-old, approximately 15-pound chubby adult tabby
- Face: broad mature face, green eyes, long white whiskers, and Nana's asymmetric white muzzle markings
- Coat under neutral natural light: cool dark charcoal-brown and black tabby; never warm orange
- White pattern: irregular white muzzle and neck bib, white chest, mottled off-white belly patch, and white paws
- Tail: slender, naturally tapered, dark ringed tail
- Style: painterly, realistic, and clearly readable at Codex-pet size

Preserve Nana's mature face, cool coat color, markings, green eyes, chubby body shape, white-fur pattern, and naturally proportioned tail. Do not add accessories, text, scenery, detached effects, extra limbs, or kitten-like proportions.

## Motion

All loops should read as restrained, weight-bearing motion from a sedentary adult cat. Feet and paws must remain anatomically coherent, body mass should settle naturally, and loop boundaries should not pop.

| State | Frames | Motion direction |
| --- | ---: | --- |
| `idle` | 6 | Quiet seated or loafed breathing and tiny attentive motion |
| `running-right` | 8 | Slow, grounded rightward walk cycle with stable body mass |
| `running-left` | 8 | Slow, grounded leftward walk cycle with stable body mass |
| `waving` | 4 | Small natural forepaw lift and return; no detached marks |
| `jumping` | 5 | Compressed takeoff, short airborne phase, and weighted landing |
| `failed` | 8 | Smooth transition from sitting directly into a loaf |
| `waiting` | 6 | Planted seated pose with subtle head, ear, or breathing motion |
| `running` | 6 | Restrained working/hold loop with planted, anatomically consistent paws |
| `review` | 6 | Calm focused look with small eye, head, or ear motion |

The final two `running` poses intentionally hold nearly still to avoid an unnatural extra step or duplicate paw.

## Atlas contract

- Sprite version: 2
- Frame size: 192×208 pixels
- Atlas: 8 columns × 9 rows, 1536×1872 pixels
- Pixel format: RGBA
- Unused cells: fully transparent
- Row order: `idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, `review`
