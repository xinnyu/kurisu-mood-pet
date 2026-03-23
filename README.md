# kurisu-mood-pet

Floating pixel art desktop pet of **Makise Kurisu (牧濑红莉栖)** from Steins;Gate.

A Claude Code skill that generates pixel art based on mood descriptions, displayed as a transparent floating window on macOS — like a desktop pet with character-appropriate captions.

## Features

- **216 sprites** across 3 outfits × 15 emotions × 3 poses × 3 distances
- **Pixel art conversion** — high-res visual novel sprites → retro pixel art (128px grid)
- **Floating desktop pet** — borderless, transparent, always-on-top macOS window
- **Draggable + position memory** — remembers where you put her
- **AI-generated captions** — Claude writes short lines in Kurisu's voice (tsundere, scientist, etc.)
- **Auto-fade** — appears, lingers, gracefully fades away

## Outfits

| Outfit | Description |
|--------|-------------|
| `standard` | White shirt + red tie + khaki jacket |
| `labcoat` | Future Gadget Lab white coat |
| `cosplay` | Phantom Breaker battle suit |

## Usage (Claude Code)

```
/kurisu-mood-pet 傲娇
/kurisu-mood-pet happy
/kurisu-mood-pet 刚解出难题的得意
```

Or just say "画个红莉栖" in any conversation.

## Manual Usage

```bash
# Generate pixel art PNG
python3 scripts/generate.py --sprite crs_alb03a.png --outfit standard --output /tmp/kurisu.png

# Float on desktop
python3 scripts/float.py /tmp/kurisu.png --text "笨蛋！" --height 280 --duration 20

# Random
python3 scripts/generate.py --random --output /tmp/kurisu.png
```

## Install as Claude Code Skill

```bash
# Clone to your skills directory
git clone https://github.com/xinnyu/kurisu-mood-pet.git ~/.claude/skills/kurisu-mood-pet
```

## Dependencies

```bash
pip3 install -r requirements.txt
```

- **Pillow** — image processing (all platforms)
- **pyobjc-framework-Cocoa** — floating window (macOS only, auto-skipped on other platforms)

> **Note:** The floating desktop pet (`float.py`) is macOS-only. On Linux/Windows, use `generate.py --output` to generate PNG files.

## Credits

Character sprites from [The Spriters Resource](https://www.spriters-resource.com/pc_computer/steinsgate/) — original art by huke for the Steins;Gate visual novel series by MAGES./5pb.

## License

MIT — sprite assets are property of their original creators, provided for personal/non-commercial use.
