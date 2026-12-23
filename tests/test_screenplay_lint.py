#!/usr/bin/env python3
"""Unit tests for write-screenplay-skill script_lint.py (v6.4 compliance + regressions)."""

from __future__ import annotations

import argparse
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import script_lint as sl  # noqa: E402


def make_args(**overrides) -> argparse.Namespace:
    base = dict(
        mode="cn",
        aspect="auto",
        words=300,
        genre="suspense",
        seg_words=28,
        seconds=120,
        max_scenes=5,
        strict_staging=True,
        allow_native_bgm=False,
    )
    base.update(overrides)
    return argparse.Namespace(**base)


CLEAN_MODE_A_CN = """# 《沉香如局》第 1 集：暗缆寒潮（16:9 · 预计时长：120 秒 · 明代写实悬疑）

> **导演总纲**：35mm 冷暖湿木实拍 / 同场环境声底（暴雨砸甲板 + 船身浪涌吱呀，禁原生 BGM）/ **集尾钩子**：血指印落纸半拍被铁钩撞门打断

### 场 01. 货船主甲板 · 外 · 暴雨夜
- **GEO 纯地标地图（同场锁定）**：画左=浸油主桅与铁滑轮 | 画中=湿木甲板与缆绳桩 | 画右=压低船舷与黑海浪涌 | 180°轴线=甲板内侧 | 主光=左上方晃动琥珀风灯
- **跨段连戏与景别跳切**：35mm 手持随浪倾侧近景直入 → 85mm 眼部特写两级景别跳切
- **入画要素**：沈吟（湿透玄色背心，指尖捻缆绳黑水）、老周（腰间佩短斧）

△ 暴雨泼打甲板，浸油麻缆在铁滑轮上勒出黑水发出崩响。沈吟二指刮过湿缆黑水凑近鼻端轻嗅，瞳孔骤缩。

**沈吟**
（手指骤然停在缆绳上，喉结微动）
“这船载的不是檀木。”

**老周**
（右掌按住腰间斧柄，下颌绷紧）
“少管闲事。”

### 场 02. 底舱铁笼房 · 内 · 暴雨夜
- **GEO 纯地标地图（同场锁定）**：画左=渗水木梯 | 画中=生锈铁笼与矮木桌 | 画右=滴水舱壁与悬灯 | 180°轴线=木桌前侧 | 主光=画右暖琥珀油灯
- **跨段连戏与景别跳切**：门槛冷暖色温反差转场桥（外冷靛暴雨 → 内暖琥珀油灯），接 PREV_TAIL 同场连续链
- **入画要素**：沈吟、阿奴（伏卧木板）、空白羊皮契约

△ 舱门拍合隔断风雨，暖琥珀灯光落在矮木桌的空白羊皮上。沈吟咬破拇指按向纸角，刚压出半道红痕，铁笼外忽响沉重铁钩拖地声。

**【第 1 集完 · 集尾钩子：铁钩逼近门锁】**
"""


class ScriptLintTests(unittest.TestCase):
    def _run_lint(self, text: str, **kw):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ep01.md"
            p.write_text(text, encoding="utf-8")
            return sl.lint(p, make_args(**kw))

    def test_clean_v64_mode_a_template_passes(self) -> None:
        errs, warns, stats = self._run_lint(CLEAN_MODE_A_CN)
        self.assertEqual(errs, [], f"Unexpected errors: {errs}")
        self.assertEqual(warns, [], f"Unexpected warnings: {warns}")
        self.assertIn("16:9", stats)

    def test_a14_geo_action_leak_is_error(self) -> None:
        bad = CLEAN_MODE_A_CN.replace(
            "画中=湿木甲板与缆绳桩",
            "画中=沈吟拔刀冲向老周",
        )
        errs, _warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A14 GEO纯地标]" in e for e in errs), f"Expected A14 error, got {errs}")

    def test_a15_missing_seam_markers_warns(self) -> None:
        bad = CLEAN_MODE_A_CN.replace("跨段连戏与景别跳切", "拍摄备注").replace("两级景别跳切", "常规切换").replace("门槛冷暖色温反差转场桥", "切到下一场").replace("PREV_TAIL", "继续")
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A15 三阶跨段衔接]" in w for w in warns), f"Expected A15 warn, got {warns}")

    def test_a16_empty_opening_and_boot_scan_warns(self) -> None:
        bad = CLEAN_MODE_A_CN.replace(
            "△ 暴雨泼打甲板，浸油麻缆在铁滑轮上勒出黑水发出崩响。沈吟二指刮过湿缆黑水凑近鼻端轻嗅，瞳孔骤缩。",
            "△ 先拍5秒无人空船静止，镜头从靴子往上扫过沈吟全身。",
        )
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A16 感官钩子直入]" in w for w in warns), f"Expected A16 warn, got {warns}")

    def test_a17_emotion_only_parenthetical_warns(self) -> None:
        bad = CLEAN_MODE_A_CN.replace("（手指骤然停在缆绳上，喉结微动）", "（震惊）")
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A17 活表演]" in w for w in warns), f"Expected A17 warn, got {warns}")

    def test_a18_native_bgm_warns_unless_allowed(self) -> None:
        bad = CLEAN_MODE_A_CN.replace(
            "铁笼外忽响沉重铁钩拖地声。",
            "悲伤BGM响起，背景音乐渐强。",
        )
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A18 禁原生BGM]" in w for w in warns), f"Expected A18 warn, got {warns}")
        _errs2, warns2, _ = self._run_lint(bad, allow_native_bgm=True)
        self.assertFalse(any("[A18 禁原生BGM]" in w for w in warns2))

    def test_a9_composite_subspace_slug_blocked(self) -> None:
        bad = CLEAN_MODE_A_CN.replace("### 场 02. 底舱铁笼房 · 内 · 暴雨夜", "### 场 02. 走廊与囚室 · 内 · 暴雨夜")
        errs, _warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A9 子空间混场]" in e for e in errs))

    def test_a11_closed_eyes_scent_without_carrier_warns(self) -> None:
        bad = CLEAN_MODE_A_CN.replace(
            "△ 暴雨泼打甲板，浸油麻缆在铁滑轮上勒出黑水发出崩响。沈吟二指刮过湿缆黑水凑近鼻端轻嗅，瞳孔骤缩。",
            "△ 暴雨泼打甲板，沈吟闭目闻着空气中的暗香，眉头微蹙。",
        )
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A11 感官外化]" in w for w in warns))

    def test_a13_modern_slang_in_period_drama_warns(self) -> None:
        bad = CLEAN_MODE_A_CN.replace("“这船载的不是檀木。”", "“这波稳了，完全拿捏了。”")
        _errs, warns, _ = self._run_lint(bad)
        self.assertTrue(any("[A13 古装现代词出戏]" in w for w in warns))

    def test_trailing_content_after_hook_blocked(self) -> None:
        bad = CLEAN_MODE_A_CN + "\n**沈吟**\n“且慢。”\n"
        errs, _warns, _ = self._run_lint(bad)
        self.assertTrue(any("结束标记之后" in e for e in errs))

    def test_a19_to_a21_ablation_failure_modes_enforced(self) -> None:
        # A19: unshootable drugging label without visual cue
        bad19 = CLEAN_MODE_A_CN.replace(
            "舱门拍合隔断风雨，暖琥珀灯光落在矮木桌的空白羊皮上。",
            "舱门拍合隔断风雨，角落躺着被下药昏迷的阿奴。",
        )
        _e, w19, _ = self._run_lint(bad19)
        self.assertTrue(any("[A19 不可拍标签]" in w for w in w19), f"Expected A19 warn, got {w19}")

        # A20: comic onomatopoeia + villain cliche
        bad20 = CLEAN_MODE_A_CN.replace("“少管闲事。”", "“休要血口喷人！”").replace(
            "铁笼外忽响沉重铁钩拖地声。",
            "轰！！！舱壁猛震。",
        )
        _e, w20, _ = self._run_lint(bad20)
        self.assertTrue(any("[A20 漫画拟声词]" in w for w in w20), f"Expected A20 warn, got {w20}")
        self.assertTrue(any("脸谱反派" in w for w in w20), f"Expected villain cliche warn, got {w20}")

        # A21: interior scene showing exterior hull breach without sound/vibration framing
        bad21 = CLEAN_MODE_A_CN.replace(
            "铁笼外忽响沉重铁钩拖地声。",
            "一根官船铁钩砸穿船舷木板。",
        )
        _e, w21, _ = self._run_lint(bad21)
        self.assertTrue(any("[A21 内景穿外景]" in w for w in w21), f"Expected A21 warn, got {w21}")

    def test_a22_static_freeze_warns_and_motion_spine_seam_passes(self) -> None:
        bad22 = CLEAN_MODE_A_CN.replace(
            "沈吟二指刮过湿缆黑水凑近鼻端轻嗅，瞳孔骤缩。",
            "沈吟完全静止站立，僵直不动。",
        )
        _e, w22, _ = self._run_lint(bad22)
        self.assertTrue(any("[A22 禁僵直冻结]" in w for w in w22), f"Expected A22 warn, got {w22}")

        spine_ok = CLEAN_MODE_A_CN.replace(
            "跨段连戏与景别跳切**：35mm 手持随浪倾侧近景直入 → 85mm 眼部特写两级景别跳切",
            "跨段连戏与运镜编排**：双景深变焦 Rack Focus 直入 → 起点→落点急摇 Whip Pan",
        ).replace(
            "跨段连戏与景别跳切**：门槛冷暖色温反差转场桥（外冷靛暴雨 → 内暖琥珀油灯），接 PREV_TAIL 同场连续链",
            "跨段连戏与运镜编排**：运动脊线 Motion Spine 转场（顺时针香烟接海雾），跨镜声桥 <scenetrans>",
        )
        e_sp, w_sp, _ = self._run_lint(spine_ok)
        self.assertEqual(e_sp, [])
        self.assertEqual(w_sp, [])


if __name__ == "__main__":
    unittest.main()
