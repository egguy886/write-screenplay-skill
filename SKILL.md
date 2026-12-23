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
- **跨段连戏与运镜编排**：（标定 `PREV_TAIL` / 两级景别跳切 / 跨场转场桥，及核心镜头运动如双景深变焦、急摇、穿前景推轨）
- **入画要素**：…

△ （具体可拍调度、前景视差物、活表演微动作与现场声效）

**角色名**
（具体肌肉/呼吸/手上活计骤停微动作）
“短锋对白”

**【第 N 集完 · 集尾钩子：……】**
```

## Irreducible Dramatic & Director Judgment Calls

Only keep what linters cannot judge:

1. **Zero silent cuts of source causality & signature prop reversals**: Preserve every plot-turning motive, foreshadowing prop, and key line from source material. Never flatten a high-contrast source prop beat (e.g., untying the priceless stolen sachet and tossing it directly into the thief's lap) into generic silver-tossing or verbal nodding; translate inner monologue into visible actions, objects, or sharp dialogue.
2. **Living acting & interrupted business (anti-puppetry)**: Never stage static talking heads or motionless freezes. Give listeners active physical business (wiping a blade, sorting resin, sliding abacus beads) whose **sudden stop** mid-sentence is the beat's dramatic accent; write phased physiological reactions (`eyes lock first, head turns half a beat later`) and dynamic expression shifts rather than static mood labels.
3. **Sensory blade opening & half-beat cliffhanger**: Enter second 1 on tactile/auditory tension or mid-stride momentum (`already mid-action`); cut the episode end half a beat before impact, reveal, or irreversible choice (or on a speech-end 3-frame snap-zoom beat) with zero trailing wrap-up.
4. **Deliberate 3-tier seams, Motion Spine & cause-before-effect**: Mark every boundary as `PREV_TAIL` (continuous enclosed space/prop lock), `两级景别跳切 + 动量匹配` (same-scene rhythmic turn), or cross-space bridges (`运动脊线 Motion Spine` sharing a continuous smoke/liquid/line trajectory across cuts, `冷暖门槛`, `Match Cut`, `物理遮挡擦除`, or `跨镜对白声桥 <scenetrans>`). Stage choreography with physical camera verbs and foreground parallax objects (`双景深变焦 Rack Focus`, `起点→落点急摇 Whip Pan`, `穿双侧前景物急推 Super Dolly In`, `脚底慢仰摇揭示 Tilt Up Reveal`) rather than cosmetic `mm` lens labels, and stage causal actions before showing their prop result.
