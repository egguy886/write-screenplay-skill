---
name: write-screenplay
description: >-
  Write and adapt cinema-grade Chinese or overseas screenplays and verify them with
  scripts/script_lint.py, bible_check.py, and outline_check.py.
---

# Write Screenplay

Run `python3 scripts/script_lint.py <script.md> --mode cn|overseas --strict-staging` before delivery (enforces header/ending format, subspace splits, GEO purity, 3-tier seam markers, empty-opening guard, physical acting cues, modern-slang & AI-cliché filters, no native BGM, speech/action duration budgets).

## Mode A Structure

```markdown
# 《剧名》第 N 集：集标题（16:9 · 预计时长：120 秒 · 风格定位）
> **导演总纲**：视觉参考系 / 核心光影色板 / 同场环境声底（禁原生 BGM）/ **集尾钩子**：…

### 场 01. 地点 · 具体子空间 · 内/外 · 时间天气
- **GEO 纯地标地图（同场锁定）**：画左=… | 画中=… | 画右=… | 180°轴线=… | 主光=…
- **跨段连戏与景别跳切**：…
- **入画要素**：…

△ （具体可拍调度、活表演微动作与现场声效）

**角色名**
（具体肌肉/呼吸/停手动作）
“短锋对白”

**【第 N 集完 · 集尾钩子：……】**
```

## Irreducible Dramatic & Director Judgment Calls

Only keep what linters cannot judge:

1. **Zero silent cuts of source causality**: Preserve every plot-turning motive, foreshadowing prop, and key line from source material; translate inner monologue into visible actions, objects, or sharp dialogue—never hide plot motives in parentheticals.
2. **Living acting (anti-puppetry)**: Never stage static talking heads. Give speakers/listeners concrete physical business (`Busy Hands`—the dramatic accent is the frame the hand stops), write pre-lap physiological reactions before the other line ends, and merge dialogue with concurrent movement.
3. **Sensory blade opening & half-beat cliffhanger**: Enter second 1 on tactile/auditory tension or immediate stakes; cut the episode end half a beat before impact, reveal, or irreversible choice with zero trailing wrap-up.
4. **Deliberate 3-tier seams & cause-before-effect**: Mark every boundary as `PREV_TAIL` (continuous enclosed space/prop lock), `两级景别跳切 + 动量匹配` (same-scene rhythmic turn), or one of four cross-space bridges (`冷暖门槛` / `Match Cut` / `物理遮挡擦除` / `器物声桥`). Stage causal actions before showing their prop result (e.g., press thumb to blank parchment before revealing the crimson mark) and give antagonists coherent self-interest.
