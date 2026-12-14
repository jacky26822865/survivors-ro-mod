# 修改紀錄（MODS.md）

所有修改都可從 `original/` 用 `python3 tools/patch.py` 重新套用；倍率數值在 `site/mod-config.js`（`window.__MOD__`）調整，重新整理頁面即生效。網址加 `?mod=off` 可暫時關閉所有倍率做對照。

基準版本：`v2026.12.11 · b3d0bfe7d`（`build/main-B5fPZH1M.js`、`build/soul_linker-JI7_ZzFw.js`）

## 程式碼修補（共 5 處）

| # | 檔案 | 位置 | 原始碼 | 修改後 |
|---|------|------|--------|--------|
| 1 | `build/soul_linker-JI7_ZzFw.js` | 存檔模組的本機模式旗標 `PO`（`EX()` 回傳它；main.js 匯入為 `Mt()`） | `let PO = !1,` | `let PO = !!(globalThis.__MOD__?.offline ?? !0),` |
| 2 | `build/main-B5fPZH1M.js` | `Player.recomputeStats()`，在各種上限截斷之後、`Z0(t)` 之前 | `Z0(t), t.maxHp = Math.max(30, …)` | `globalThis.__MOD_STATS__?.(t), Z0(t), …` |
| 3 | `build/main-B5fPZH1M.js` | `Game.setDifficulty(e)` | `this.difficulty = Sn(e, !this.coop)` | `this.difficulty = (globalThis.__MOD_DIFF__ ?? (d => d))(Sn(e, !this.coop))` |
| 4 | `index.html` | `<head>` | — | 在 `__local/balance.js` 之前載入 `./mod-config.js` |
| 5 | `build/main-B5fPZH1M.js` | 首頁背景常數 `IK` / `RK` | `"/splash/geffen.jpg"`、`"/splash/geffen-mask.svg"` | `"splash/geffen.jpg"`、`"splash/geffen-mask.svg"`（相對路徑，可放在子路徑下） |

### 1. 離線模式
`Mt()` 為 true 時，遊戲跳過「需要帳號」流程、所有雲端存檔/排行/結算 API（`Ys`、`Z4`、`iB`… 開頭都有 `if (!se || Mt()) return`），角色存在瀏覽器 localStorage（`ro-survivors.dev.*`）。這是遊戲本身的本機測試模式，副作用是建立角色時會直接給 Lv 60 測試角色、角色畫面多出 `dev:` 轉職按鈕。
多人大廳 WebSocket（`ws` / `ws-run`）與 `api/` 都用相對網址，在本機會打到 `localhost`，`tools/serve.py` 一律回 404，因此不會連到正式伺服器。

### 2. 玩家數值（`__MOD_STATS__(t)`）
`t` 是當次重算出的玩家數值物件（基礎值見 soul_linker 中 `expMult: 1, potionMult: 1, potionDropMult: 1 …` 的預設物件）。實際使用處：

| 欄位 | 用在哪裡 | 原值 | 預設修改 |
|------|----------|------|----------|
| `expMult` | `Game.gainExp(e)`：`this.exp += e * this.stats.expMult` | 1（+ 裝備/天賦加成） | ×3 |
| `zenyMult` | 掉落 Zeny：`n * L7 * this.stats.zenyMult`；偷竊技能 | 1 | ×3 |
| `damageMult` | 所有技能傷害總乘數 | 1（+ 等級 `lg*r` 等） | ×2 |
| `speedMult` | 玩家移動：`classDef.speed * pm * stats.speedMult * …` | 1 | ×1.3 |
| `potionDropMult` | 怪物死亡掉肉機率：`S7 * stats.potionDropMult` | 1 | ×3 |
| `potionMult` | 吃肉回復量 | 1（+ VIT） | ×1.5 |
| `maxHp` | 最大 HP | 職業值 | ×1（未改） |
| `pickupRadius` | 撿取半徑 | 130 | ×1.5 |

實測（Lv 2→3 重算時）：`expMult 1→3`、`zenyMult 1→3`、`damageMult 1.2826→2.5652`、`speedMult 1.06→1.378`、`potionDropMult 1→3`。

### 3. 怪物（`__MOD_DIFF__(d)`）
`Sn()` 回傳難度物件 `{hp, damage, count, speed, events, pace, …}`（遊戲「難度」視窗那幾條 100% 滑桿），`setDifficulty` 之後換算成 `this.mobHp` / `this.mobDmg`，`count` 用在每秒生成量與同時存活上限（`n.maxAlive * l * r`）及屍潮數量，`speed` 用在怪物移動。

| 設定 | 對應欄位 | 預設 |
|------|----------|------|
| `enemyHpMult` | `difficulty.hp` | 1 |
| `enemyDmgMult` | `difficulty.damage` | 1 |
| `enemyCountMult` | `difficulty.count` | 1 |
| `enemySpeedMult` | `difficulty.speed` | 1 |

### 5. 子路徑
掃過 `index.html`、`build/*.js`、`build/*.css`，同源的絕對路徑只有這兩個首頁背景圖；`api/`、`ws`、`ws-run`、`lobbies` 本來就是相對 `document.baseURI`。唯一剩下的 `/api/admin/endless-run/…` 是管理員示範功能，沒改（子路徑下一樣會失敗，不影響遊戲）。
已在 `http://127.0.0.1:8090/site/` 子路徑實測：建角、進大廳、開一場都正常，沒有站外 404。

## 補抓的檔案
鏡像缺少、遊戲執行時 404 的公開檔：`assets/items/2404.png`，以及 `assets/runitems/` 的 `b_area b_cd b_reach b_regen b_wisdom e_surprise p_area p_armor p_cast p_discovery p_greed p_hp p_pickup`。
