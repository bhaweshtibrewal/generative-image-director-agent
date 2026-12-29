# Worked example: six banners with one consistent character

Invented brief. A small accounting app wants six banners for a spring campaign. The buyer is an owner of a small shop,
aged about 40 to 55. The text sits in the right half.

1. **Consent gate.** No real person is shown. The character is invented. Noted in `job.md`.
2. **Lock the reference.** The client's sample shows a person at a counter, warm daylight, a plant on the left of the
   picture. Kept: pose, framing, plant. May improve: light, detail.
3. **Camera-true prompt.** "A shop owner in their late forties, standing behind a wooden counter, on the left of the
   picture. Plain white wall. Soft daylight from the left of the picture. The right half of the picture is empty for
   text." Mood words removed after the first render turned the wall peach.
4. **One element per generation.** Background, character, counter and plant made as separate images.
5. **Consistency.** One project for the character, the same description block in every request.
6. **Gate.** Render 3 read too young. Rejected and regenerated with "late forties, a few grey hairs".
7. **Lint.** `prompt_lint.py prompts.txt` flagged one prompt that said "on her left". Changed to the viewer's side.
8. **Layers.** Each banner delivered as numbered transparent layers plus `00-preview.png`.

A seventh banner needed a 3D shop front. The prompt followed the five stages in `3d-realism-stack.md`: painted wood
and glass as PBR materials, an emissive shop sign, shadow mapping with bounced light and a warm grade.
