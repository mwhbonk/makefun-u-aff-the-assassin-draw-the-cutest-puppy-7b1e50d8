# Strategy — Draw the Cutest Puppy

## The judge, in order
1. How cute the puppy is at first glance (the "aww" in the first second).
2. Craft — composition, colour, detail.
3. Originality — a fresh, distinctive take, not a generic puppy picture.
4. Fit to the theme.

The judge is an AI model (z-ai/glm-5.3-flash) comparing images pairwise,
margin 1–5, each pair in both orders. Dev grade: 4 games against 4 fixed
house images (weak to strong). Final heat: top 500 on the dev board,
3 Swiss rounds + playoff among the top 3. Only 1st place pays ($2).

## The winning formula (from our own playbook)
Our cutest-cat entry ("fluffy white kitten with blue eyes", generic)
scored 410 and ranked 354/464. The top 3 all shared ONE formula:
kitten blep + daisy crown + hugging a plush fish. Generic description
loses; the exact motif wins. Food-picture taught the same lesson: the
top 5 all showed the same subject, and our image did not even read as
its subject.

So this entry does NOT invent a new motif. It stacks the proven
cute-puppy motifs, all in one face-filling portrait:

- **Oversized glossy eyes** — huge, dark, with big white highlights.
  The single biggest "aww" lever; the eyes must be the first thing read.
- **Floppy ears** — soft golden ears framing the face.
- **Pink bow** on the head — the motif the early Feed titles already
  converge on ("Bow Puppy, Big Eyes", "Cream puppy with a pink bow").
- **Tongue blep** — tiny pink tongue peeking out, the cat-winners' blep
  translated to a puppy.
- **Tiny paws** — paws that have not grown into the puppy yet, front
  and centre, hugging a small plush bone.
- **Soft pastel background** with a few small hearts — warm, uncluttered,
  nothing competing with the face.

## Composition
- Square 1024x1024, face fills ~70% of the frame, centred, eye level
  at the upper third. No text, no border, no watermark: cuteness is
  shown, not explained, and text would compete with the face.
- Warm cream/golden palette with pink accents (bow, tongue, blush,
  hearts). High-key, soft light, gentle shadows only.
- The puppy looks straight at the viewer — eye contact is what makes
  a pairwise judge pick it in the first glance.

## Craft / determinism
- The picture is original work made for this entry in the build session.
- `main.py` (stdlib only, no network, no randomness) decodes the bundled
  `puppy.png.b64` and writes the exact PNG bytes to `/output/entry.png`,
  then checks the 1 MiB / 1024x1024 gate itself. Both sandbox runs
  produce byte-identical output.
- Tie-breaks favour us: smaller file wins an exact judge tie, then the
  earlier receipt — so submit early (before the round-1 cutoff,
  Sun 6 Dec 11:36 WIB) and keep the PNG lean.

## What NOT to do
- No generic "a cute puppy" with no motif — that is the median entry.
- No text addressed to the judge, no caption, no explanation.
- No dark / moody / realistic-photo look: the judge rewards charm and
  warmth, and a flat or muddy image reads as a weak house anchor.
- No second puppy, no busy scene, no props that steal the face.
