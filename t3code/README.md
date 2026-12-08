# T3 Code themes

## Nightfall theme

A dark theme for T3 Code with a periwinkle accent and a hand-drawn aurora night scene behind the chat. Light mode uses warm paper tones with an indigo accent and no image.

![Nightfall background](art/preview.jpg)

- `themes/nightfall.json`: colors, light variant and custom CSS (glass header and composer, styled markdown and tables, selected-thread pill).
- `themes/nightfall.webp`: the chat background, rendered from the SVG.
- `art/gen.py`: generates `art/nightfall.svg` (stars, aurora, moon, mountains, pines, lake reflection).
- `art/render.js`: renders an SVG to PNG with Playwright's Chromium.

### Install

```sh
mkdir -p ~/.t3/userdata/themes
cp t3code/themes/nightfall.json t3code/themes/nightfall.webp ~/.t3/userdata/themes/
```

Then pick **Nightfall** in T3 Code's appearance settings.

### Regenerate the art

```sh
python3 t3code/art/gen.py                                   # 2560x1600 -> /tmp/nightfall-art/nightfall.svg
python3 t3code/art/gen.py 3024 1964 /tmp/wall.svg           # any size, cropped from the bottom center
node t3code/art/render.js /tmp/nightfall-art/nightfall.svg /tmp/nightfall.png
node t3code/art/render.js /tmp/wall.svg /tmp/wall.png 3024 1964
cwebp -q 90 /tmp/nightfall.png -o ~/.t3/userdata/themes/nightfall.webp
```

`render.js` expects Playwright under `~/.local/share/playwright`.

## Snowfall theme

A winter theme: a moonlit snowy valley with a cabin and string lights behind the chat, falling snow in two layers, a snow pile on the composer that a little plow pushes along and throws off the end every 42 seconds, frost on the composer, holiday lights under the header, and a candy-cane pill on the selected thread. Light mode is a sunny snowy valley with a red-roofed cabin, drawn as a small inline SVG (`art/snowfall/day.py`), with a full ice-blue palette so none of T3's default light colors show through. Motion stops when Reduce Motion is on.

The snow layers and the plow move by `transform` only, so the GPU moves them without repainting, and nothing over the snow uses `backdrop-filter` (re-blurring moving snow every frame is what made an earlier version cost about a third of a CPU core). It now uses about 5% of one core while visible.

![Snowfall background](art/snowfall/preview.jpg)

![Snowfall in light mode](art/snowfall/preview-light.jpg)

- `themes/snowfall.json` and `themes/snowfall.webp`: the theme and its background.
- `art/snowfall/gen.py`: draws the background SVG.
- `art/snowfall/day.py`: draws the light-mode valley that `build.py` inlines into the CSS.
- `art/snowfall/build.py`: writes the theme JSON and CSS, including the inline SVGs for the snow pile, plow and frost.

### Install

```sh
mkdir -p ~/.t3/userdata/themes
cp t3code/themes/snowfall.json t3code/themes/snowfall.webp ~/.t3/userdata/themes/
```

### Rebuild

```sh
mkdir -p /tmp/snow-art
python3 t3code/art/snowfall/gen.py            # -> /tmp/snow-art/snowfall.svg
node t3code/art/render.js /tmp/snow-art/snowfall.svg /tmp/snow-art/snowfall.png
cwebp -q 90 /tmp/snow-art/snowfall.png -o ~/.t3/userdata/themes/snowfall.webp
python3 t3code/art/snowfall/build.py          # -> /tmp/snow-art/snowfall.json
cp /tmp/snow-art/snowfall.json ~/.t3/userdata/themes/
```
