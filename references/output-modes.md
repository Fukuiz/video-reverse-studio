# Output modes

`vrs.py direct` copies one mode into `director/<mode>.md`. Fill the blanks from the sheet and the three package files. Leave a line blank when the source does not show it.

The look lock is repeated on every shot. Keep it in full when you attach a first frame.

When the user does not own the clip, describe craft and replace protected characters, logos, dialogue, and music with original material.

## mode: prompt

AI Video Prompt Pack. The same shot text is the director brief for Veo, Sora, Kling, Runway, Seedance, Hailuo, and MiniMax. Change only the wrapper a model requires (duration, aspect, how it names a reference image).

```
## Delivery
- Aspect:
- Duration:
- Model wrapper:

## Look lock (whole piece)
- Light:
- Palette:
- Motion:

## Shot 1
- In / out:
- Purpose:
- Subject and action:
- Shot size:
- Angle and height:
- Lens and focus:
- Light (source, key / fill / rim or local color, temperature):
- Camera move (one; direction, speed, start, end, what stays still):
- Pace and limits:
- Depth: FG / MG / BG
- Screen direction:
- Source frame (time on the survey sheet, described; do not embed the source image):
- Motion prompt (only what changes):
- Sound cue (hit, not a copied track):
- Look lock (repeat):
```

Add a shot block per cut from `video/rhythm.md`.

## mode: shoot

Live-action shooting blueprint. Write a plan a crew can shoot. AI wording stays out of the lighting plot.

```
## Format
- Aspect, fps, duration:

## Look lock
- Light:
- Grade:
- Motion and coverage:

## Lighting plot
- Key (where, how hard, color temperature):
- Fill:
- Rim or backlight:
- Practicals:
- What not to add:

## Camera and lens
- Body / lens assumptions:
- Shot list (size, angle, move, start, end):

## Edit
- Cut rhythm and what the cut lands on:
- Screen direction:

## Props and set
- Must have:
- Must not appear:
```

## mode: code

Code / skill rebuild spec for Remotion, Three.js, or HyperFrames. Times are frames at the source fps, not rounded seconds.

```
## Target
- Remotion | Three.js | HyperFrames:
- fps, frame size, duration in frames:

## Look lock
- Palette constants (hex):
- Light model:
- Motion model (holds, easing, or snap):

## Beat grid
- BPM, bar length, cut frames:

## Layers
- FG:
- MG:
- BG:
- What moves inside the frame besides the camera:

## Timeline
- Shot, start frame, end frame, one move, what stays fixed:

## Preview contract
- Page defines window.__vrsSeek(seconds)
- QA timestamps:
- Server command for with_server.py, or the static HTML path:
```

## mode: clone

Full style-clone blueprint. This is a formula for a new video. Subjects, words, music, and pictures are original.

```
## New video
- One-sentence story:
- Original subject (not the source's):
- Aspect and duration:

## Story shape
- How it opens, turns, and lands:
- What the viewer knows at each step:

## Cut rhythm
- Shot lengths and what each cut lands on:
- The one held beat:

## Light and color formula
- Light:
- Palette:
- Grade, only if the sheet shows it:

## Sound formula
- Music role, tempo, and where it changes:
- Effects and the picture event they hit:
- Do not reuse the source recording:

## Overlay system
- Subtitle, title, and sticker rules (position, timing, motion):
- The words themselves are new:

## Leave behind
- Protected names, designs, lines, logos, melodies:
```
