# Backstage sources: build report

Written by `tools/backstage-sources` (WP3.7). Before merging, look at each item's sketches (`sketches/<id>/`) for respectful, age-appropriate representation (licence audit, section 1), and at `sketches/touch-up.md`.

| Item | Name | Licence | Section | Triangles | Largest texture | Fits budget | Skeleton | Height | Format | Removed | Sketches |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `storybook/Biped/anansi` | Anansi | CC0-1.0 | cast | 12505 → 7705 | 1024 | yes | mapped | 2.24 m | glTF | 7 parts, 35 clips | 16 |
| `storybook/Biped/beowulf` | Beowulf | CC0-1.0 | cast | 4777 | 1024 | yes | mapped | 2.4 m | glTF | 5 parts, 35 clips | 16 |
| `storybook/Biped/branwen` | Branwen | CC0-1.0 | cast | 5067 | 1024 | yes | mapped | 2.19 m | glTF | 5 parts, 35 clips | 16 |
| `storybook/Biped/doctor-watson` | The doctor | CC0-1.0 | cast | 5015 | 1024 | yes | mapped | 2.25 m | glTF | 6 parts, 35 clips | 16 |
| `storybook/Biped/fionn-mac-cumhaill` | Fionn mac Cumhaill | CC0-1.0 | cast | 4123 | 1024 | yes | mapped | 5 m | glTF | 6 parts, 35 clips | 16 |
| `storybook/Biped/king-arthur` | King Arthur | CC0-1.0 | cast | 4232 | 1024 | yes | mapped | 2.31 m | glTF | 8 parts, 35 clips | 16 |
| `storybook/Biped/maid-marian` | Maid Marian | CC0-1.0 | cast | 5067 | 1024 | yes | mapped | 2.19 m | glTF | 5 parts, 35 clips | 16 |
| `storybook/Biped/medusa` | Medusa | CC0-1.0 | cast | 7271 → 6071 | 1024 | yes | mapped | 2.44 m | glTF | 6 parts, 35 clips | 16 |
| `storybook/Biped/merlin` | Merlin | CC0-1.0 | cast | 4509 | 1024 | yes | mapped | 2.72 m | glTF | 4 parts, 35 clips | 16 |
| `storybook/Biped/robin-hood` | Robin Hood | CC0-1.0 | cast | 4005 | 1024 | yes | mapped | 2.25 m | glTF | 5 parts, 35 clips | 16 |
| `storybook/Biped/selkie` | Selkie | CC0-1.0 | cast | 4005 | 1024 | yes | mapped | 2.25 m | glTF | 5 parts, 35 clips | 16 |
| `storybook/Biped/sherlock-holmes` | The detective | CC0-1.0 | cast | 6993 → 6225 | 1024 | yes | mapped | 2.25 m | glTF | 5 parts, 35 clips | 16 |

Triangles and textures show fetched → shipped where the build reduced them to the section's budget (`ITEM_BUDGETS`, provisional until the reference devices have run). VRM files are kept byte for byte, so they aren't reduced. VRM 0.x avatars face -Z and must be turned by the stage's loader.

**Taken out:** none. An item its source list no longer names (renamed, or taken off the list) is taken out with its files.

**Prompter catalogue:** the index in its system prompt is about 10,559 of 12,000 tokens; every full line, which requests carry a few at a time, about 77,917. `prompter-catalogue.txt` holds every full line exactly as Claude reads it; check its descriptions with the sketches.
