# Found characters to rig

Characters found with no skeleton the joint map can read. The **Rig found characters** workflow gives each one a skeleton with storystage2's `tools/backstage-sources/blender/autorig.py`, and `sources/sketchfab.json` then adds them to Backstage (spec 17, section 3). `rigs.json` lists them, with any joints given by hand. Animals and borrowed walks are at the end.

| File | Model | Maker | Licence | Downloaded | SHA-256 of the download |
|---|---|---|---|---|---|
| `Granny.glb` | [Old Village Granny](https://sketchfab.com/3d-models/old-village-granny-0f2d99b04b1c4918a41c3834a0285891) | Imagine (Imagineis) | CC BY 4.0 | 14 Nov 2026, the original format, through the owner's sign-in | `06661fcf71c084ef99423ecf0f0098ad8f999d04e98fed00b49f85cfa7b951f5` (zip) |
| `CAPVERM.fbx` | [Capuchinho Vermelho (Little Red Riding Hood)](https://sketchfab.com/3d-models/capuchinho-vermelho-little-red-riding-hood-38f5e17dbd8745bc8ac865610fd859aa) | Rafasilart (leafar112) | CC BY 4.0, with Sketchfab's NoAI flag | 14 Nov 2026, the original format, through the owner's sign-in | `305660915df6c5d39cad0fc4590d2e0720cee142dff46abfcdc15946caded846` (zip) |
| `gingerbread.glb` | [Gingerbread](https://poly.pizza/m/AoZ5bbpoqh) | Polygonal Mind | CC0 1.0 | 29 Nov 2026, from Poly Pizza (`https://static.poly.pizza/98415a90-fcc8-44f4-81e7-eaf1ac22aae6.glb`) | `3584344b70f16e2fc8ec918fc732d4a3a4330054a935fc2a4c7324011f6cbc0f` |

- **Why they were chosen:** both were checked against storystage2's `docs/backstage/storybook-cast-brief.md`, section 4. Each is its maker's own design, not a copy of a film.
- **The NoAI flag:** the model may not be used to train or feed generative AI. StoryStage does neither with models; the Prompter is sent only the catalogue's words. The asset kit for Claude leaves the model out from version 0.4.0; its versions 0.2.0 to 0.3.1 had a small picture and a drawing of it. The penguin (`originals/sketchfab-animals/`) has the flag too.
- **The Granny's own skeleton is replaced:** its bones are unnamed, it has no feet, and its legs end in IK handles.
- **The Gingerbread Man** (the owner's pick of 29 Nov 2026, from S4's sheet of Backstage gaps) is for *The Gingerbread Man* in use case 1. Polygonal Mind's model stands with its arms and legs apart and has no skeleton; it is rigged as a Biped so he can run. It is added by `sources/polypizza.json`, so this workflow builds every source list, not only `sketchfab`. The model is made facing the side, so `"turn": -90` stands him facing the front before his joints are found. His arms hang down, which makes the finder take them for a wide body and miss the narrow gap between his feet. So `legWidth` is given: his legs' middles are 0.27 of his half-width from the centre, measured from the corners of his lower quarter. S3 spotted this in their review of storystage2#824.

## Animals, and two people from Poly by Google (25 December 2026)

`rigs.json` also lists the Astronaut in white and the Chimpanzee, and `animals.json` lists 20 four-legged animals, which storystage2's `tools/backstage-sources/blender/animals.py` gives skeletons (the owner: "Yes, all 20"). Their files are in `../poly-google` and `../polyhaven`, with their makers and licences.

`moves.json` says which of them take another model's walk, which `tools/backstage-sources/blender/moves.py` carries over: the Orangutan and the Gorilla a knuckle walk and a gallop, and the Chimpanzee an upright walk.

| File | Model | Maker | Licence | Downloaded | SHA-256 of the download |
|---|---|---|---|---|---|
| `chimpanzee-moves.glb` | [Male Chimpanzee Hairless: Rigged, Animated](https://sketchfab.com/3d-models/male-chimpanzee-hairless-rigged-animated-c53e8ca04bb54d5e8649d95b437e2ca3) | [Animal Animator](https://animalanimator.com) | CC BY 4.0. The maker asks for a link to animalanimator.com and to [the model's own page](https://animalanimator.com/free-3d-animated-male-chimpanzee-reference/) | 25 Dec 2026, by the owner, who chose to use its movements with credit | `8fc14bb16d46bab64e12a2a42443825e82571c6715a2f9b50de03e7ad2a86a26` (zip) |

**Changed:** only its skeleton and four of its five clips are kept here. The body and its pictures are taken out, but for one small triangle that a glTF file needs to hold a skeleton.

