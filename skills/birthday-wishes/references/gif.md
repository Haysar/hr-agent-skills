# Birthday GIF

Optional. Requires an environment that can run Python with `pillow`, `imageio` and `numpy` installed.

## Generate

```bash
python scripts/create_birthday_gif.py "FirstName" output.gif
```

Optional arguments:
- `--primary "#1F6FB2"` and `--secondary "#2B2F36"`: gradient colours, e.g. the company's brand colours (default: neutral blue to dark grey)
- `--accent "#9CC8EA"`: light accent colour for the cake and confetti
- `--size 480`: width and height in pixels
- `--fps 15`: frames per second

Use the person's **preferred first name**, the one colleagues use.

The script creates a square animated GIF: gradient background, "Happy Birthday" bouncing in, the name with a pulse effect, confetti and a drawn cake. Typical size is about 500 KB, small enough for common chat tools.

## Delivery

Deliver the message and the GIF together so the user can paste the text and upload the GIF in one go. If Python is not available, skip the GIF and say so in one line.
