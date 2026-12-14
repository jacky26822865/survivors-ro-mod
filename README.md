# Survivors RO — 本機離線修改版（個人私用）

> **聲明**：這是 Novice Survivors（game.survivors-ro.fun）前端的個人私用修改版，只供本機單人離線遊玩與研究，不連線正式伺服器、不影響其他玩家，請勿公開散布。遊戲本身為非官方同人作品；仙境傳說相關角色、圖像等權利屬於原權利人（Gravity Co., Ltd. 等）。

## 啟動

需要 Python 3（macOS 內建即可）：

```bash
python3 tools/serve.py 8080
```

然後用瀏覽器打開 <http://localhost:8080>，按「開始遊戲！」→ 建立角色 → 進入 → 找「遠征服務」NPC 出發。

也可以用 `npx http-server site -p 8080 -c-1`，但 `tools/serve.py` 會關閉快取並把 `api/`、`ws` 請求直接回 404。

## 調整修改

編輯 `site/mod-config.js`：

```js
window.__MOD__ = {
  offline: true,
  expMult: 3, zenyMult: 3, damageMult: 2, speedMult: 1.3,
  potionDropMult: 3, potionMult: 1.5, maxHpMult: 1, pickupRadiusMult: 1.5,
  enemyHpMult: 1, enemyDmgMult: 1, enemyCountMult: 1, enemySpeedMult: 1,
};
```

改完重新整理頁面。網址加 `?mod=off` 可關閉所有倍率對照原版。除錯時可在 console 看 `__MOD_LAST_STATS__`、`__MOD_LAST_DIFF__`。

修改細節（改了哪個函式、原值、新值）見 [MODS.md](MODS.md)。

## 目錄

- `site/` — 網站鏡像 + 修改後的檔案（直接提供給瀏覽器）
- `original/` — 未修改的 `main-*.js`、`soul_linker-*.js`、`index.html`
- `tools/patch.py` — 從 `original/` 重新套用修補
- `tools/serve.py` — 本機離線伺服器

## GitHub Pages（準備中，尚未啟用）

已備好 `.github/workflows/pages.yml`（push main 或手動觸發，把 `site/` 部署到 Pages）和 `site/.nojekyll`，路徑也已改成相對，可放在 `https://jacky26822865.github.io/survivors-ro-mod/`。
目前**沒有**啟用 Pages、repo 仍是私人：遊戲只允許在 `__RO_ALLOWED_HOSTS__` 內的網域執行，要等正式站 `__local/balance.js` 的白名單加入 `jacky26822865.github.io` 之後再開。在那之前 workflow 執行會因 Pages 未啟用而失敗，屬正常。

## 注意

- 離線模式用的是遊戲內建的本機測試模式：新角色直接是 Lv 60 測試角色，存檔在瀏覽器 localStorage，與正式帳號無關。
- 多人大廳、排行榜、信件等線上功能在離線下不可用。
