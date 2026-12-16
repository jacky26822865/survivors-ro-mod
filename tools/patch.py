#!/usr/bin/env python3
"""從 original/ 重新套用修改到 site/（可重複執行）。"""
import pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
ORIG, SITE = ROOT / "original", ROOT / "site"

PATCHES = {
    "build/soul_linker-JI7_ZzFw.js": [
        # 1. 離線/本機模式：遊戲內建的本機測試模式旗標（原本固定 false）
        ("let PO = !1,", "let PO = !!(globalThis.__MOD__?.offline ?? !0),"),
    ],
    "build/main-B5fPZH1M.js": [
        # 2. 玩家數值：Player.recomputeStats() 在上限截斷之後、Z0() 之前呼叫 mod hook
        ("Z0(t), t.maxHp = Math.max(30, Math.round(t.maxHp))",
         "globalThis.__MOD_STATS__?.(t), Z0(t), t.maxHp = Math.max(30, Math.round(t.maxHp))"),
        # 3. 怪物強度/數量：Game.setDifficulty()
        ("this.difficulty = Sn(e, !this.coop)",
         "this.difficulty = (globalThis.__MOD_DIFF__ ?? (d => d))(Sn(e, !this.coop))"),
        # 4. 子路徑部署（例如 GitHub Pages /survivors-ro-mod/）：首頁背景圖改相對路徑
        ('const IK = "/splash/geffen.jpg", RK = "/splash/geffen-mask.svg"',
         'const IK = "splash/geffen.jpg", RK = "splash/geffen-mask.svg"'),
    ],
    "index.html": [
        ('<script src="./__local/balance.js"></script>',
         '<script src="./mod-config.js"></script>\n    <script src="./__local/balance.js?v=2"></script>'),
    ],
}

for rel, edits in PATCHES.items():
    src = (ORIG / pathlib.Path(rel).name).read_text(encoding="utf-8")
    for old, new in edits:
        n = src.count(old)
        if n != 1:
            sys.exit(f"{rel}: 找到 {n} 處 {old!r}（應為 1）")
        src = src.replace(old, new)
    (SITE / rel).write_text(src, encoding="utf-8")
    print("patched", rel)
