# Backstage sources: build report

Written by `tools/backstage-sources` (WP3.7). Before merging, look at each item's sketches (`sketches/<id>/`) for respectful, age-appropriate representation (licence audit, section 1), and at `sketches/touch-up.md`.

| Item | Name | Licence | Section | Triangles | Largest texture | Fits budget | Skeleton | Height | Format | Removed | Sketches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `osa/Biped/lil-teddy` | Lil Teddy | CC0-1.0 | cast | 11380 | 1024 | yes | mapped | 1.08 m | VRM 0 | — | 16 |
| `osa/Biped/math-book` | Math Book | CC0-1.0 | cast | 14210 | 1024 | yes | mapped | 0.96 m | VRM 0 | — | 16 |
| `storystage/Biped/amara-pirate` | Amara the pirate | CC0-1.0 | cast | 28988 → 19944 | 1024 | yes | mapped | 1.07 m | glTF | — | 16 |

Triangles and textures show fetched → shipped where the build reduced them to the section's budget (`ITEM_BUDGETS`, provisional until the reference devices have run). VRM files are kept byte for byte, so they aren't reduced. VRM 0.x avatars face -Z and must be turned by the stage's loader.

**Taken out:** none. An item its source list no longer names (renamed, or taken off the list) is taken out with its files.

**Prompter catalogue:** the index in its system prompt is about 10,800 of 12,000 tokens; every full line, which requests carry a few at a time, about 81,103. `prompter-catalogue.txt` holds every full line exactly as Claude reads it; check its descriptions with the sketches.
