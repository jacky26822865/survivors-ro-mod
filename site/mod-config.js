// Survivors RO 本機修改版設定 — 改這裡的數字後重新整理頁面即可生效。
// 可以在網址加 ?mod=off 暫時關閉全部倍率（offline 仍保持開啟）。
// 1 = 原版數值。
window.__MOD__ = {
  offline: true,        // 使用遊戲內建的本機模式：不需帳號、存檔在瀏覽器 localStorage，不連任何伺服器帳號 API

  // ---- 玩家 ----
  expMult: 3,           // 經驗值倍率
  zenyMult: 3,          // 金錢（Zeny）倍率
  damageMult: 2,        // 傷害倍率
  speedMult: 1.3,       // 移動速度倍率
  potionDropMult: 3,    // 補品（肉）掉落機率倍率
  potionMult: 1.5,      // 補品回復量倍率
  maxHpMult: 1,         // 最大 HP 倍率
  pickupRadiusMult: 1.5,// 撿取範圍倍率

  // ---- 怪物 ----
  enemyHpMult: 1,       // 怪物 HP 倍率
  enemyDmgMult: 1,      // 怪物傷害倍率
  enemyCountMult: 1,    // 怪物生成數量倍率（越大越多）
  enemySpeedMult: 1,    // 怪物移動速度倍率
};

(function () {
  const M = window.__MOD__;
  const off = /[?&]mod=off\b/.test(location.search);
  const k = (name) => (off ? 1 : Number(M[name] ?? 1));

  // 由 Player.recomputeStats() 呼叫（見 MODS.md）
  globalThis.__MOD_STATS__ = function (t) {
    t.expMult *= k("expMult");
    t.zenyMult *= k("zenyMult");
    t.damageMult *= k("damageMult");
    t.speedMult *= k("speedMult");
    t.potionDropMult *= k("potionDropMult");
    t.potionMult *= k("potionMult");
    t.maxHp *= k("maxHpMult");
    t.pickupRadius *= k("pickupRadiusMult");
    globalThis.__MOD_LAST_STATS__ = t; // 除錯用：在 console 看目前玩家數值
  };

  // 由 Game.setDifficulty() 呼叫（見 MODS.md）
  globalThis.__MOD_DIFF__ = function (d) {
    return (globalThis.__MOD_LAST_DIFF__ = {
      ...d,
      hp: d.hp * k("enemyHpMult"),
      damage: d.damage * k("enemyDmgMult"),
      count: d.count * k("enemyCountMult"),
      speed: d.speed * k("enemySpeedMult"),
    });
  };

  console.info("[mod] Survivors RO 本機修改版", off ? "(倍率已關閉)" : M);
})();
