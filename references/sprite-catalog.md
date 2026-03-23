# Kurisu Sprite Catalog

Use this catalog to select the best sprite for a given emotion/mood description.

## Naming Conventions

### Original SG sprites (standard, labcoat, cosplay)

Files: `crs_{outfit}{distance}{group}{number}a.png`

- **Outfit prefix**: `a` = standard & cosplay (same filenames, different dirs), `b` = labcoat
- **Distance**: `l` = close-up, `m` = medium, `s` = full-body
- **Group**: `a` = neutral/serious, `b` = arms-crossed, `c` = relaxed/casual
- **Number**: `01`–`09` (groups a,b) or `01`–`06` (group c)

### SG0 / Darling sprites (amadeus, casual, kimono, labcoat_gadget)

Files: `CRS_{outfit}{distance}{group}_4000{emotion}{mouth}.png`

- **Outfit prefix**: `J` = amadeus, `A` = casual, `E` = kimono, `F` = labcoat_gadget
- **Distance**: `L` = close-up, `M` = medium, `S` = full-body
- **Group**: `A` = neutral, `B` = arms-crossed, `C` = casual, `D`/`E` = amadeus-specific
- **Emotion**: `01`–`09` (same mapping as original)
- **Mouth**: `00` = closed (use this), `01`/`02` = variants

### Quick Reference for Claude

When selecting a sprite, use these patterns:
- Original outfits: `crs_ala01a.png` (lowercase)
- New outfits: `CRS_ALA_40000100.png` (uppercase, use `00` mouth)

## Outfit Directories

| Outfit | Directory | Style | Description |
|--------|-----------|-------|-------------|
| `standard` | `assets/sprites/` | Original | White shirt, red tie, khaki jacket |
| `labcoat` | `assets/sprites_labcoat/` | Original | Future Gadget Lab white coat |
| `cosplay` | `assets/sprites_cosplay/` | Original | Phantom Breaker battle suit |
| `amadeus` | `assets/sprites_amadeus/` | SG0 HD | AI digital avatar, formal white shirt |
| `casual` | `assets/sprites_casual/` | SG0 HD | Shirt + khaki jacket (HD remake) |
| `kimono` | `assets/sprites_kimono/` | Darling HD | Purple/lavender kimono |
| `labcoat_gadget` | `assets/sprites_labcoat_gadget/` | Darling HD | Lab coat + Future Gadget No.12 |

## Emotion Map

Each number maps to the same emotion across all outfit/distance/pose combinations:

### Group A (neutral/serious) & Group B (arms-crossed/defensive) — Numbers 01–09

| # | Emotion | Mood Keywords | Best For |
|---|---------|---------------|----------|
| 01 | neutral | 冷静, calm, composed, observing, 平静, default | Default state, no strong emotion |
| 02 | slight_smile | 微笑, content, amused, 满意, pleased | Mild happiness, satisfaction |
| 03 | annoyed | 傲娇, irritated, tsundere, 不爽, 烦, not impressed | Classic tsundere reaction, mild anger |
| 04 | serious | 认真, focused, determined, 专注, thinking hard, analyzing | Deep focus, concentration |
| 05 | concerned | 担心, worried, uneasy, 不安, troubled | Worry, anxiety |
| 06 | gentle | 温柔, soft, understanding, 理解, kind, caring | Empathy, warmth |
| 07 | surprised | 惊讶, startled, taken aback, 吃惊, shocked | Unexpected events |
| 08 | angry | 生气, frustrated, furious, 愤怒, defiant, outraged | Strong anger, confrontation |
| 09 | sad | 悲伤, melancholy, downcast, 难过, hurt, grief | Sadness, loss |

### Group C (relaxed/casual) — Numbers 01–06

| # | Emotion | Mood Keywords | Best For |
|---|---------|---------------|----------|
| 01 | shy | 害羞, embarrassed, 不好意思, looking away, bashful | Embarrassment, vulnerability |
| 02 | thinking | 沉思, contemplating, pondering, 思考, eureka, scientific | Deep thought, problem-solving |
| 03 | happy | 开心, joyful, genuine smile, 高兴, 笑, laughing | True happiness, rare unguarded joy |
| 04 | flustered | 脸红, blushing, flustered, 慌张, caught off guard | Romantic embarrassment |
| 05 | curious | 好奇, intrigued, interested, 感兴趣, investigating | Curiosity, scientific interest |
| 06 | teasing | 得意, playful, smirk, 捉弄, intellectual superiority, smug | Teasing, confidence, being right |

## Pose Guide

| Pose | When to use |
|------|-------------|
| Group A (arms_down) | Neutral standing, most versatile |
| Group B (arms_crossed) | Defensive, skeptical, tsundere moments, judging |
| Group C (casual) | Relaxed, emotional, intimate moments |

## View Distance Guide

| Distance | Code | When to use |
|----------|------|-------------|
| Close-up | `l` | Best for showing facial expressions (recommended default) |
| Medium | `m` | Shows upper body + pose |
| Full-body | `s` | Shows complete outfit |

## Selection Examples

| User says | Best sprite | Why |
|-----------|-------------|-----|
| "傲娇地瞪了一眼" | `crs_alb03a.png` (standard) | annoyed + arms crossed = peak tsundere |
| "刚解出难题的得意" | `crs_alc06a.png` (labcoat) | teasing/smug + casual + scientist outfit |
| "安静地思考" | `crs_alc02a.png` | thinking + casual pose |
| "生气了" | `crs_ala08a.png` | angry + direct |
| "难过" | `crs_ala09a.png` | sad + arms down = vulnerable |
| "害羞脸红" | `crs_alc04a.png` | flustered + casual |
| "战斗准备" | `crs_alb04a.png` (cosplay) | serious + arms crossed + battle suit |
| "Amadeus模式" | `CRS_JLD_40000100.png` (amadeus) | AI avatar, formal, neutral |
| "穿和服好美" | `CRS_ELC_40000300.png` (kimono) | happy + casual + kimono |
| "高清版傲娇" | `CRS_ALB_40000300.png` (casual) | annoyed + HD art style |
| Random/no description | Pick random outfit, random group, random number | Surprise the user |
