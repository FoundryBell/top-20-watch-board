# P29 cover coding — deconstruction programme (2026-12-07)

Research date: 2026-12-07. Method: human visual coding of the 19 stored poster
images (`posters/*.jpg` in the public repo) by Muse personally, one pass,
under the rules stated in `cover-p29.json`; script
`~/workspace/tools/p29_cover.py`; public dataset `cover-p29.json`;
`boards.json signature.cover_p29` ×19; boards.html Cover coding line rendered.

## Key discipline point
The poster is NOT always the first frame. Coded from the poster image itself:
05-massspec's poster is a wide lab shot (its first panel is a hands-only CU);
01-carvalho's poster is a blue "OVER 60" title graphic with an illustrated
figure; 09-foodactions' poster is a mortar bowl still; 10-smartfood's poster
is a throne character scene. Any coding from shot 1 would have been wrong on
at least these four.

## Findings (n=19 posters)
- Face presence: human face 7/19 (Parrish, Gartner inset-only, Perez,
  TardiBabe, MassSpec, FoodScienceBabe ×2, ALBY ×2); rendered/illustrated
  face 5/19 (InsideBody anatomical, Carvalho cartoon, InsideYourBody
  anatomical, SmartFood character, FoodieFun characters ×2); no face 7/19
  (Zack leg, Bowring tray — person cropped at chin/neck, IHL artery, FoodActions
  bowl, IYB Daily garlic, AnatomyBite GI tract, Yuka aisle).
- Cover text present 9/19, absent 10/19. Transcribed on the posters in
  cover-p29.json (e.g. Perez "MELATONINA — Cuál es la mejor según tu problema
  de sueño"; AnatomyBite "CRUSHING GARLIC RELEASES ALLICIN"; ALBY title card
  "Replacing Onion & Garlic — Low FODMAP Diet Tips").
- Concreteness (stated tangible-noun rule): concrete 6/9, abstract 3/9
  (IHL "HERE'S ONE NATURAL", Carvalho "OVER 60", InsideYourBody "MOST PEOPLE
  THINK EATING" — no tangible noun).
- Sentiment (stated valence lists, poster text only): negative 1/9 (Gartner
  "bad burn"), neutral 6/9, positive-leaning 2/9 (Perez "mejor", IHL "natural").
  No text = n/a, never neutral.
- Safe-zone: text zone coded by eye — lower ×4, middle/middle-lower/lower-middle
  ×3, centre ×1 (Carvalho graphic), upper ×1 (ALBY title card, whose text block
  is the poster's top half by design). No overlay cover text intersects the
  P11C top UI band (top 9.4–11.5% of frame height) as coded. Subject
  grid/search safe-zone compliance ships n/d with reason (no segmentation
  instrument passed R0; subject pixel bounds not measured). Product-packaging
  text on the photographed shelves (Yuka) is not cover text.
- Measured fields carried: poster colourfulness 17.7 (FoodActions) – 127.3
  (Carvalho); edge density 0.99 (Zack) – 10.58 (MassSpec) — Phase 1 values,
  unchanged.

Health claims: none made; poster texts are transcribed, not endorsed.
