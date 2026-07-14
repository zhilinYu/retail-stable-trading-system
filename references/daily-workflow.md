# Daily Workflow

## Purpose

Turn the trading system into a repeatable daily routine for retail A-share execution.

## Pre-market workflow

Complete these steps before selecting stocks.

### Step 1: Check data availability

1. Prefer Tongdaxin MCP.
2. Use Tencent WeStock as fallback or cross-check.
3. If both are unavailable, do not produce data-backed candidate stocks.

### Step 2: Score market regime

Score one point for each positive condition:

| Condition | Score |
|---|---:|
| Index is above MA5/MA10, or recovers above key averages | +1 |
| Limit-up count is materially higher than limit-down count | +1 |
| Leading stocks / height board are not suppressed | +1 |
| Previous strong themes continue | +1 |
| Turnover is not sharply shrinking | +1 |

Map score to action:

| Score | Regime | Action |
|---:|---|---|
| 0-1 | 退潮/弱势 | 空仓或 1 成以内，只观察 |
| 2-3 | 震荡 | 2-4 成，只做低吸或确认买点 |
| 4-5 | 进攻 | 5-7 成，可做主线龙头和趋势中继 |
| 极强主线 | 主升 | 可提高仓位，但必须分仓和有利润垫 |

### Step 3: Identify mainline themes

Rank themes by:

1.涨幅 and breadth.
2.成交额 and incremental liquidity.
3.龙头辨识度.
4. Continuity from previous day.
5. Whether followers are spreading from leader to group.

Classify:

| Type | Meaning | Action |
|---|---|---|
| 主线 | money and breadth concentrate | Focus candidates here |
| 分支 | related but weaker | Only take strongest continuation |
| 轮动 | one-day move | Avoid chasing |
| 退潮 | leader negative feedback | No new position |

### Step 4: Build candidate pool

Limit to 3-5 candidates:

| Candidate type | Required condition |
|---|---|
| 主线龙头 | clear identity, active turnover, strong trend |
| 趋势中继 | price above MA5/MA10/MA20, pullback does not break trend |
| 补涨强者 | same mainline, lower position, volume-price confirmation |
| 二次转强 | prior limit-up/power move, pullback controlled, re-strengthening |

Exclude:

- ST and obvious risk-warning stocks.
- Suspended or practically untradable names.
- Major reduction, regulatory, or financial abnormality risk.
- High-level volume stagnation without new catalyst.
- Limit-up names that cannot be practically bought unless the user explicitly asks for board trading analysis.

### Step 5: Write execution plan

For every candidate, write:

| Field | Required content |
|---|---|
| Type | 龙头 / 趋势中继 / 补涨 / 二次转强 |
| Entry trigger | exact price/structure/volume/sector condition |
| Trial position | usually 10%-20% |
| Add condition | only after original logic is confirmed |
| Stop-loss | price + logic + time |
| Take-profit | resistance/target/partial sell rule |
| Invalidation | what proves the trade should not be done |

## Intraday workflow

Do not invent new trades during the session. Check only whether pre-written triggers are met.

| Situation | Action |
|---|---|
| Candidate opens too high and spikes | Do not chase; wait for pullback and承接 |
| Pullback to MA5/MA10 with shrinking volume | Observe for re-strengthening |
| Breakout with sector confirmation | Allow trial position |
| Sector leader dives or limit-down | Stop opening same-theme positions |
| Planned stop-loss is triggered | Execute; do not rewrite plan intraday |

## Post-market workflow

Review every trade with process labels:

| Label | Definition | Treatment |
|---|---|---|
| 正确盈利 | followed rules and profited | keep rule |
| 正确亏损 | followed rules and lost within budget | accept cost |
| 错误盈利 | violated rules but profited | do not reward behavior |
| 错误亏损 | violated rules and lost | correct process |

Track daily:

- Market score accuracy.
- Whether mainline judgment was right.
- Whether candidates were system-compliant.
- Whether entries followed triggers.
- Whether stop-loss/take-profit rules were followed.
- Whether emotional trades occurred.
