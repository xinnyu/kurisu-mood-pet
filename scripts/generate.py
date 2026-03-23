#!/usr/bin/env python3
"""
CLI entry point for generating Kurisu pixel art.
Called by Claude after selecting a sprite from the catalog.

Usage:
    python3 generate.py --sprite crs_ala03a.png --outfit standard --output /tmp/kurisu.png
    python3 generate.py --sprite crs_ala03a.png --outfit standard --terminal
    python3 generate.py --random --terminal
"""

import argparse
import os
import random
import sys

# Resolve paths relative to this script's location
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)

OUTFIT_DIRS = {
    "standard": os.path.join(SKILL_DIR, "assets", "sprites"),
    "labcoat": os.path.join(SKILL_DIR, "assets", "sprites_labcoat"),
    "cosplay": os.path.join(SKILL_DIR, "assets", "sprites_cosplay"),
    "amadeus": os.path.join(SKILL_DIR, "assets", "sprites_amadeus"),
    "casual": os.path.join(SKILL_DIR, "assets", "sprites_casual"),
    "kimono": os.path.join(SKILL_DIR, "assets", "sprites_kimono"),
    "labcoat_gadget": os.path.join(SKILL_DIR, "assets", "sprites_labcoat_gadget"),
}

sys.path.insert(0, SCRIPT_DIR)
from pixelate import pixelate


def show_image_inline(image_path):
    """Display image inline in terminal.
    Tries Kitty graphics protocol first (works in Ghostty/Kitty),
    falls back to iTerm2 protocol (works in iTerm2/WezTerm).
    """
    import base64

    term = os.environ.get('TERM_PROGRAM', '').lower()
    ghostty = 'ghostty' in term or 'ghostty' in os.environ.get('GHOSTTY_RESOURCES_DIR', '')
    kitty = 'kitty' in term

    with open(image_path, 'rb') as f:
        image_data = f.read()

    b64 = base64.b64encode(image_data).decode('ascii')

    # Write directly to /dev/tty to bypass any output capture (e.g. Claude Code's Bash tool)
    try:
        tty = open('/dev/tty', 'w')
    except OSError:
        tty = sys.stdout

    if ghostty or kitty:
        # Kitty graphics protocol (supported by Ghostty and Kitty)
        chunk_size = 4096
        chunks = [b64[i:i+chunk_size] for i in range(0, len(b64), chunk_size)]
        for i, chunk in enumerate(chunks):
            is_last = (i == len(chunks) - 1)
            if i == 0:
                tty.write(f'\033_Ga=T,f=100,m={0 if is_last else 1};{chunk}\033\\')
            else:
                tty.write(f'\033_Gm={0 if is_last else 1};{chunk}\033\\')
        tty.write('\n')
    else:
        # iTerm2 inline image protocol fallback
        tty.write(f'\033]1337;File=inline=1;preserveAspectRatio=1:{b64}\a\n')

    tty.flush()
    if tty is not sys.stdout:
        tty.close()


def random_sprite():
    """Pick a random sprite and outfit."""
    outfit = random.choice(list(OUTFIT_DIRS.keys()))
    sprite_dir = OUTFIT_DIRS[outfit]
    pngs = [f for f in os.listdir(sprite_dir) if f.endswith('.png')]
    sprite = random.choice(pngs)
    return sprite, outfit


def render_terminal(image_path, term_width=None):
    """
    Render pixel art in terminal using Unicode half-block characters.

    Uses ▀ (upper half block) where:
    - Foreground color = top pixel
    - Background color = bottom pixel
    This gives 2 vertical pixels per character cell.
    """
    from PIL import Image

    img = Image.open(image_path).convert('RGBA')

    # Get terminal width and scale image to fit
    if term_width is None:
        try:
            term_width = os.get_terminal_size().columns
        except OSError:
            term_width = 80

    # Each character = 1 pixel wide, so scale to fit terminal
    # Leave a small margin
    max_w = term_width - 2
    scale = max_w / img.width
    if scale < 1:
        new_w = max_w
        new_h = int(img.height * scale)
        img = img.resize((new_w, new_h), Image.LANCZOS)

    # Ensure even height (we process 2 rows at a time)
    w, h = img.size
    if h % 2 != 0:
        # Add one transparent row at bottom
        from PIL import Image as PILImage
        new_img = PILImage.new('RGBA', (w, h + 1), (0, 0, 0, 0))
        new_img.paste(img, (0, 0))
        img = new_img
        h += 1

    pixels = img.load()
    RESET = '\033[0m'
    lines = []

    for y in range(0, h, 2):
        line = ''
        for x in range(w):
            top = pixels[x, y]
            bot = pixels[x, y + 1] if y + 1 < h else (0, 0, 0, 0)

            top_visible = top[3] > 80
            bot_visible = bot[3] > 80

            if top_visible and bot_visible:
                # Both pixels visible: ▀ with fg=top, bg=bottom
                line += (
                    f'\033[38;2;{top[0]};{top[1]};{top[2]}m'
                    f'\033[48;2;{bot[0]};{bot[1]};{bot[2]}m▀'
                )
            elif top_visible:
                # Only top visible: ▀ with fg=top, default bg
                line += f'\033[38;2;{top[0]};{top[1]};{top[2]}m\033[49m▀'
            elif bot_visible:
                # Only bottom visible: ▄ with fg=bottom, default bg
                line += f'\033[38;2;{bot[0]};{bot[1]};{bot[2]}m\033[49m▄'
            else:
                # Both transparent
                line += f'{RESET} '

        line += RESET
        lines.append(line)

    print('\n'.join(lines))


def main():
    parser = argparse.ArgumentParser(description="Generate Kurisu pixel art")
    parser.add_argument("--sprite", help="Sprite filename (e.g. crs_ala03a.png)")
    parser.add_argument("--outfit", choices=list(OUTFIT_DIRS.keys()),
                        help="Outfit to use")
    parser.add_argument("--output", help="Output PNG path")
    parser.add_argument("--random", action="store_true", help="Pick random sprite")
    parser.add_argument("--show", action="store_true", help="Display image inline in terminal (iTerm2/Kitty/WezTerm)")
    parser.add_argument("--terminal", action="store_true", help="Render with ANSI block characters")
    parser.add_argument("--pixel-size", type=int, default=128, help="Pixel grid height")
    parser.add_argument("--term-width", type=int, help="Terminal width override")
    parser.add_argument("--colors", type=int, default=32, help="Color palette size")
    parser.add_argument("--upscale", type=int, default=4, help="Upscale factor")

    args = parser.parse_args()

    if not args.output and not args.terminal and not args.show:
        parser.error("Either --output, --terminal, or --show is required")

    if args.random or (not args.sprite):
        sprite, outfit = random_sprite()
    else:
        sprite = args.sprite
        outfit = args.outfit or "standard"

    sprite_dir = OUTFIT_DIRS[outfit]
    input_path = os.path.join(sprite_dir, sprite)

    if not os.path.exists(input_path):
        print(f"Error: Sprite not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    import tempfile
    output = args.output or os.path.join(tempfile.gettempdir(), 'kurisu_temp.png')

    # Generate pixelated PNG
    result = pixelate(
        input_path, output,
        pixel_size=args.pixel_size,
        num_colors=args.colors,
        upscale=args.upscale,
    )

    # Display inline in terminal using iTerm2/Kitty image protocol
    if args.show:
        show_image_inline(result)

    # ANSI block character mode
    if args.terminal:
        small_path = os.path.join(tempfile.gettempdir(), 'kurisu_small.png')
        pixelate(
            input_path, small_path,
            pixel_size=args.pixel_size,
            num_colors=args.colors,
            upscale=1,
        )
        render_terminal(small_path, term_width=args.term_width)
        os.unlink(small_path)

    if args.output:
        print(result)


if __name__ == "__main__":
    main()
