# Demo GIF script

Target: 12 to 20 seconds, under 5 MB, 1200 px wide.

Before recording, look at the frame you will show. It must be a clean chart with no notice on it.

1. 0 to 2 s: empty Claude Code prompt. Caption: "Connect once. No API key."
2. 2 to 5 s: type `claude mcp add --transport http maatsii https://mcp.maatsii.com/mcp`.
3. 5 to 8 s: type "Get NQ 15M (c4) from maatsii and read the fan levels off the right axis."
4. 8 to 12 s: the `maatsii_get_chart` call shows and the frame renders inline.
5. 12 to 17 s: the answer names levels from the right axis. Cut before any setup name appears.
6. 17 to 20 s: end card with the repo URL and "200 charts, 25 groups, tick to daily".

Convert:

```bash
ffmpeg -i demo.mov -vf "fps=12,scale=1200:-1:flags=lanczos,palettegen" palette.png
ffmpeg -i demo.mov -i palette.png -lavfi "fps=12,scale=1200:-1:flags=lanczos [x]; [x][1:v] paletteuse" assets/demo.gif
gifsicle -O3 --lossy=40 assets/demo.gif -o assets/demo.gif
```

Then add the GIF to the README under the install buttons.
