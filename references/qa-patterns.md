# Visual QA

Read this only at stage 4. Run the scripts with `--help`. Do not open their source.

## Dev server

`scripts/with_server.py` is the unmodified webapp-testing helper. It starts the server, waits until the port accepts a connection, runs your command, then stops the server.

```bash
python3 scripts/with_server.py --help
python3 scripts/with_server.py --server "npm run dev" --port 5173 -- python3 scripts/vrs.py qa --url http://127.0.0.1:5173 --times 0,1.5,3 -o out/job/qa
```

On Windows, use `py -3.12` in both places. The port in `--port` must be the port the server actually binds.

## Static HTML

```bash
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

This serves the file itself. Use it for a character sheet, a scene sheet, or a single HTML preview.

## What the page should do

Seek must be a pure function of time:

```html
<script>
  window.__vrsSeek = (seconds) => { /* draw that time; no clock, no random */ };
</script>
```

`qa` loads the page, waits for `networkidle`, calls `__vrsSeek` when it exists, then writes `t_<seconds>.png`.

## What a pass is

Open the PNGs. Check only the mode you built.

- `prompt` / `shoot`: the still matches the look lock (light, palette, horizon, screen direction).
- `code`: frame time matches the spec, type is inside the safe area, and nothing flashes white without a reason.
- `clone`: the new subject is original. The grade, rhythm, and overlay system match the formula. Source names, logos, and lines are absent.

A failed check names the axis (light, color, motion, or content) and the timestamp. Change that axis and shoot the same times again.
