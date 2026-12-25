# Backstage sources: build report

Written by `tools/backstage-sources` (WP3.7). Before merging, look at each item's sketches (`sketches/<id>/`) for respectful, age-appropriate representation (licence audit, section 1), and at `sketches/touch-up.md`.

| Item | Name | Licence | Section | Triangles | Largest texture | Fits budget | Skeleton | Height | Format | Removed | Sketches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `storystage/Biped/amara-astronaut` | Amara the astronaut | CC0-1.0 | cast | 33973 → 19950 | 1024 | yes | mapped | 1.07 m | glTF | — | 16 |
| `storystage/Biped/amara-pirate` | Amara the pirate | CC0-1.0 | cast | 28912 → 19947 | 1024 | yes | mapped | 1.07 m | glTF | — | 16 |
| `storystage/Biped/isla-astronaut` | Isla the astronaut | CC0-1.0 | cast | 32621 → 19989 | 1024 | yes | mapped | 1.17 m | glTF | — | 16 |
| `storystage/Biped/isla-pirate` | Isla the pirate | CC0-1.0 | cast | 34517 → 19944 | 1024 | yes | mapped | 1.17 m | glTF | — | 16 |
| `storystage/Biped/kofi-astronaut` | Kofi the astronaut | CC0-1.0 | cast | 32952 → 19953 | 1024 | yes | mapped | 1.44 m | glTF | — | 16 |
| `storystage/Biped/kofi-pirate` | Kofi the pirate | CC0-1.0 | cast | 30781 → 19993 | 1024 | yes | mapped | 1.44 m | glTF | — | 16 |
| `storystage/Biped/pirate` | Pirate | CC0-1.0 | cast | 27838 → 19989 | 1024 | yes | mapped | 1.75 m | glTF | — | 16 |
| `storystage/Biped/rhys-astronaut` | Rhys the astronaut | CC0-1.0 | cast | 35265 → 19999 | 1024 | yes | mapped | 1.27 m | glTF | — | 16 |
| `storystage/Biped/rhys-pirate` | Rhys the pirate | CC0-1.0 | cast | 28383 → 19991 | 1024 | yes | mapped | 1.27 m | glTF | — | 16 |

Triangles and textures show fetched → shipped where the build reduced them to the section's budget (`ITEM_BUDGETS`, provisional until the reference devices have run). VRM files are kept byte for byte, so they aren't reduced. VRM 0.x avatars face -Z and must be turned by the stage's loader.

**Taken out:** none. An item its source list no longer names (renamed, or taken off the list) is taken out with its files.

**Prompter catalogue:** the index in its system prompt is about 10,800 of 12,000 tokens; every full line, which requests carry a few at a time, about 81,100. `prompter-catalogue.txt` holds every full line exactly as Claude reads it; check its descriptions with the sketches.
