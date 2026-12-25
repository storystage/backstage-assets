# Models made fit for children

Five models had things on them that don't belong in an app for children. They were found on 25 December 2026, and the owner chose to change each one and keep it. Each keeps its id, so a film that already uses it still opens.

`clean.py` makes them all: the rune stone from `../sketchfab-history/rune-stone.glb`, and the rest from Backstage's own copies as they were at commit 5c33b4dd: `python clean.py <folder of those copies> <folder for the clean ones>`. It needs numpy and Pillow. The lettering is Aileron (CC0), which comes with Pillow.

| File | Id | Original | Licence | What changed | SHA-256 |
|---|---|---|---|---|---|
| `math-book.vrm` | `osa/Biped/math-book` | [Math Book](https://arweave.net/_mnuVHD1HqIIBPST7PlJGn4RN5ic-0jSTTzjq0LbINo), Polygonal Mind, 100Avatars | CC0 | What it had in its mouth is gone, its eyes are clear, and the drawings and words on its covers, spine and sleeves are painted over. Its lips close in a small smile where the roll-up held them open. The cover says "Mathematics" and "Numbers and shapes" | `34d0e4f1d12bdd02cc2d802d807840248414dfb1cb2f1b8d02cc1dac0020f5d1` |
| `mr.vrm` | `osa/Biped/mr` | [Mr. Receipt](https://arweave.net/jJaRNO38jEjBzn0SPpl3d7Yo91NTXxNtPVMb0JdsNyA), Polygonal Mind, 100Avatars | CC0 | The receipt lists apples, bread, milk and bananas, and its two square codes are gone | `b2498e4bccac4cf815f83c6d036d99689d5845f6df09c3ccff8393c6d481f0ae` |
| `lil-teddy.vrm` | `osa/Biped/lil-teddy` | Lil Teddy, Polygonal Mind, 100Avatars | CC0 | The knives and words on its chest, the teardrop under its eye (a gang and prison sign) and the face with crossed-out eyes on its back are painted out | `5994cc5d7d9ad6eec84a819bff4b2813c31199fb586b375be71248fe07098459` |
| `mug.glb` | `kaykit/Prop/mug` | [mug_full](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0), Kay Lousberg | CC0 | The froth is hot chocolate with marshmallows | `e6e1f69261c1398698f26bed47aa790adc0dd5ba80c2edca3c913d354e394310` |
| `rune-stone.glb` | `sketchfab-history/Prop/rune-stone` | [Rune's Stone](https://sketchfab.com/3d-models/runes-stone-5a650aec439c4c308343a6a6e50f7f46), chelloveco | CC BY 4.0 | The red that looked like blood and the handprints are gone. Its runes were f, z and o; far-right groups now use the last two (algiz and othala) as badges. They now spell "run", Old Norse for a rune or a secret | `218c6c0732b013724f392786f3759277cf704d42b587f38f95e0835280b67dfb` |

**Before a model goes into Backstage,** look at it from the back as well as the front, and look at its pictures laid flat, at full size. Check for writing, smoking, drink, weapons, blood, hate symbols and square codes. A thumbnail shows only the front.
