# Look checklist

Use this after stage 1, and again when `rea-video review` asks you to look. Confirm the sheet and the three package files agree. Where they disagree, trust the frames you can see and say so.

Read only:

- `survey_sheet.jpg` (the one image)
- `rea/VIDEO.md`
- `rea/video/look.md`
- `rea/video/rhythm.md`

Then:

```bash
rea-video review out/job/rea
rea-video apply-review out/job/rea --by <your-name>
```

Fill `review_answers.json` from the images that command lists. Run `apply-review` again after any edit to that file. Skip `breakdown.json`.

If rea-video is missing, `rea/MISSING.md` says so. Build the look lock from the sheet and this list, and say that forensics did not run.

## Look lock

Every shot in the director file carries these three lines. Copy them into every generation prompt. Keep them when a first frame or a reference still is attached.

- Light. Source, direction, hard or soft, and what is not lit.
- Palette. Field, accent, and ink or shadow, as colors you can match. Add words like "teal and orange" only after the frames show that grade.
- Motion. Holds, snaps, or a slide; one camera move; what stays still.

## By picture type

The same lock covers every source. The words change with the picture.

| Picture | What to record |
|---|---|
| Live action | Key, fill, rim, color temperature, grade, coverage, practicals |
| Ad or product review | Hero light, surface reflection, insert rhythm, prop list |
| Film clip | Grade, screen direction, scale, coverage. Craft only |
| AI video | Texture drift, extra limbs, unmotivated camera float. Match or avoid on purpose |
| 2D animation | Local color, ink, holds, on-1s / on-2s / on-3s, smear |
| 3D | Material, light rig, camera path |
| Motion graphics | Palette, easing, grid, in and out of each element |
| Screen recording | UI, cursor path, cuts. The interface is the picture |

A border that is brighter on one side is often the subject sitting off center. Call it a key light only when the empty field itself is graded that way.

## Sound

decompose separates vocals, music, and effects under `rea/stems/` when it was allowed to. Use `video/rhythm.md` for cut rhythm. Describe music and effects by role, tempo, and the frame they hit. Do not copy a commercial track into the deliverable.

## Review rules

- Low-confidence shots get a look. Near ties get a look.
- Say "unconfirmed" when the frame does not prove the claim.
- Platform re-encodes strip sensor noise. Noise is not proof of AI.
- 2D animation, stop motion, and a clip cut from a film are visual calls. The measurement tools do not label those three on their own.
- Packaging (subtitles, stickers, titles) stays out of the generation prompt unless the mode is documenting the overlay system. `--no-packaging` means you skipped that layer on purpose.
