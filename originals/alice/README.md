# New artwork for Alice's four circus posters

Alice 3's circus posters advertise a sideshow, and three of them show Black performers, children among them, as its acts. So the owner chose new pictures (24 December 2026), and then had all four repainted whole, as one set (25 December 2026).

- **What they show:** Prenderghast's Haunted Circus and its four acts: Esther the Flying Bat, Gideon the Dancing Skeleton, Nicholas the Pumpkin Clown and Adelaide the Enchanting Cat. Each act is painted from one of Alice's own models: its bat, its skeleton, its pumpkin head, and its black cat with its cauldron. The names are the ones on Alice's posters.
- **The style:** Alice's "Prenderghast" plays on the name of the Prendergast brothers, so the posters are painted in their manner. The streaky ink, pale scratched lines, lanterns and crowd follow Maurice Prendergast's circus monotypes of about 1895, and the gold moon follows Charles Prendergast's gilded panels. Nothing is copied from their pictures.
- **How they were made:** a program written for StoryStage paints them, stroke by stroke, over pictures of the models. The lettering is drawn for these posters, so no font is used.
- **Files:** each `.png` is the whole texture of `Prop/CircusPoster` for that look, laid out as the model reads it. `tools/convert-alice-models` in storystage2 puts it in place of Alice's.
- **Licence:** they're made from Alice 3's models, so they're used with Carnegie Mellon University's permission, like the models. They aren't under the Apache License or any open licence.

# Two models with marks painted out

The owner chose on 25 December 2026 to ship these two with other people's marks painted out. Each `.png` is the model's whole texture, with only the marks covered, in the colour and grain of the panel round them.

- **`Biplane_PLANE3.png`:** the red biplane. Two First World War German crosses are gone, from the side and the wing.
- **`RedRover_DEFAULT.png`:** Red Rover. The logos of the Google Lunar X Prize and Carnegie Mellon University are gone, from its front.

They're used with Carnegie Mellon University's permission, like the posters.

# A model with a part taken off

The owner chose on 25 December 2026 to take the pipe off the snowman (`Biped/SnowMan`), as app stores count any sign of tobacco in an age rating. It was a part of its own, so nothing under it is missing. `tools/convert-alice-models` in storystage2 takes it off (`src/take-off.ts`).
