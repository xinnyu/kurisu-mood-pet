#!/usr/bin/env python3
"""
Pixel art conversion engine.
Converts high-res character sprites into pixel art PNGs.
"""

from PIL import Image, ImageEnhance
import os
import sys


def pixelate(
    input_path: str,
    output_path: str,
    pixel_size: int = 128,
    num_colors: int = 32,
    upscale: int = 4,
    outline: bool = True,
    saturation: float = 1.2,
    contrast: float = 1.1,
) -> str:
    """
    Convert a high-res sprite to pixel art.

    Args:
        input_path: Path to source PNG (transparent background).
        output_path: Where to save the pixel art PNG.
        pixel_size: Height of the pixel grid (width auto-calculated).
        num_colors: Color palette size for quantization.
        upscale: Nearest-neighbor upscale factor for final output.
        outline: Add dark outline around character.
        saturation: Color saturation multiplier.
        contrast: Contrast multiplier.

    Returns:
        The output_path.
    """
    img = Image.open(input_path).convert('RGBA')

    # Crop to content, then add transparent padding around it
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
        # Add padding as transparent border (works even if content touches edge)
        pad = max(6, int(img.height * 0.03))
        padded = Image.new('RGBA', (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
        padded.paste(img, (pad, pad))
        img = padded

    # Calculate dimensions maintaining aspect ratio
    aspect = img.width / img.height
    pw = int(pixel_size * aspect)
    ph = pixel_size

    # Split channels
    r, g, b, a = img.split()
    rgb = Image.merge('RGB', (r, g, b))

    # Enhance colors
    if saturation != 1.0:
        rgb = ImageEnhance.Color(rgb).enhance(saturation)
    if contrast != 1.0:
        rgb = ImageEnhance.Contrast(rgb).enhance(contrast)

    # Downscale
    rgb_small = rgb.resize((pw, ph), Image.LANCZOS)
    a_small = a.resize((pw, ph), Image.LANCZOS)

    # Quantize colors
    rgb_quantized = rgb_small.quantize(colors=num_colors, method=Image.MEDIANCUT)
    rgb_small = rgb_quantized.convert('RGB')

    # Crisp alpha
    a_small = a_small.point(lambda x: 255 if x > 80 else 0)

    # Recombine
    pixel_img = Image.merge('RGBA', (*rgb_small.split(), a_small))

    # Outline
    if outline:
        pixel_img = _add_outline(pixel_img)

    # Upscale with nearest-neighbor
    final = pixel_img.resize((pw * upscale, ph * upscale), Image.NEAREST)

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    final.save(output_path)
    return output_path


def _add_outline(img: Image.Image) -> Image.Image:
    """Add 1px dark outline around non-transparent pixels."""
    w, h = img.size
    result = img.copy()
    pixels = img.load()
    out = result.load()
    outline_color = (40, 30, 35, 255)

    for y in range(h):
        for x in range(w):
            if pixels[x, y][3] == 0:
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and pixels[nx, ny][3] > 0:
                        out[x, y] = outline_color
                        break
    return result


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <input.png> <output.png> [pixel_size]")
        sys.exit(1)
    psize = int(sys.argv[3]) if len(sys.argv) > 3 else 128
    result = pixelate(sys.argv[1], sys.argv[2], pixel_size=psize)
    print(f"Saved: {result}")
