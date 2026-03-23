---
name: kurisu-pixel-art
description: Generate pixel art of Makise Kurisu (牧濑红莉栖) from Steins;Gate based on mood/emotion descriptions. Use when user says "画个红莉栖", "/kurisu", "kurisu pixel art", "红莉栖像素画", "kurisu mood", or asks for a Kurisu mood portrait or emotional self-portrait.
---

# Kurisu Pixel Art Generator

Generate pixel art of Makise Kurisu (牧濑红莉栖), displayed as a floating desktop pet with a character-appropriate caption.

## Step 1: Understand the Request

- **Emotion/mood**: e.g., "傲娇", "happy", "thinking", "战斗状态". If none specified, pick randomly.
- **Outfit**: standard/labcoat/cosplay. If none specified, pick one that fits the mood.

## Step 2: Read the Catalog

Read `references/sprite-catalog.md` to select the best matching sprite.

## Step 3: Generate a Caption

Write a short caption (≤10 characters Chinese, or ≤20 chars mixed) in Kurisu's voice matching the emotion. Kurisu's personality traits:
- **傲娇 (tsundere)**: "才、才不是担心你！" / "笨蛋！"
- **天才科学家**: "这不符合逻辑。" / "假说需要验证。"
- **毒舌**: "脑子是装饰品吗？" / "真是无药可救。"
- **害羞时嘴硬**: "别、别误会了！" / "只是碰巧而已…"
- **温柔（罕见）**: "…谢谢你。" / "我相信你。"
- **生气**: "你这个变态！" / "够了！"

Keep it SHORT. 像台词弹幕一样。

## Step 4: Generate & Float

Run two commands via Bash (in a single call):

```bash
# 1. Generate pixel art PNG
python3 SKILL_DIR/scripts/generate.py \
  --sprite <filename.png> \
  --outfit <standard|labcoat|cosplay> \
  --output /tmp/kurisu_<timestamp>.png

# 2. Kill previous instance & float new one
pkill -f "float.py" 2>/dev/null; sleep 0.2
python3 SKILL_DIR/scripts/float.py \
  /tmp/kurisu_<timestamp>.png \
  --text "台词内容" \
  --height 280 \
  --duration 20 &
```

Replace `SKILL_DIR` with this skill's actual directory path.

## Step 5: Confirm

Tell the user which emotion/outfit was selected, and the caption. One sentence, keep it brief.

## Important

- Always use full path to scripts
- Float runs in background (`&`), don't wait for it
- `float.py` remembers drag position across calls (`~/.kurisu-float-pos.json`)
- Double-click floating image to dismiss early
- Pillow + pyobjc-framework-Cocoa must be installed
