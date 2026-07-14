---
name: retail-stable-trading-system
description: This skill should be used when the user wants to execute a retail
  investor stable trading system for A-share trading, including daily pre-market
  plans, market regime scoring, mainline theme identification, candidate stock
  pools, entry triggers, position sizing, stop-loss/take-profit rules, and
  post-market review. It integrates Tongdaxin MCP as the primary data source and
  Tencent WeStock as the fallback/cross-check source to improve data stability.
---

# Retail Stable Trading System

## Overview

Execute a simplified but disciplined A-share trading system for retail investors. Focus on repeatable process, risk-first position sizing, conditional execution, and post-trade review rather than prediction or one-off stock tips.

## Core principle

Use the system to decide whether to trade before deciding what to buy:

1. Judge market regime.
2. Identify active mainline themes.
3. Build a small candidate pool.
4. Wait for explicit entry triggers.
5. Size positions from risk budget.
6. Define exits before entry.
7. Review whether each trade followed the system.

Never provide unconditional buy/sell instructions. Always express outputs as conditions, triggers, position limits, invalidation rules, and risks.

## Data-source policy

Load and use the available finance connectors before producing data-driven trading plans.

### Primary source: Tongdaxin MCP

Use Tongdaxin as the preferred source when available, especially for A-share trading workflows and the user's AI stock-selection system.

Use these routes:

- `tdx_quotes`: real-time quotes for stocks, indices, and sectors.
- `tdx_kline`: daily and intraday K-line data.
- `tdx_lookup_stock`: code lookup by stock name.
- `tdx_screener`: natural-language A-share candidate screening.
- `tdx_indicator_select`: technical, financial, and structural indicators.
- `wenda_news_query`: news, themes, and company information.
- `wenda_notice_query`: announcements and risk events.
- `wenda_report_query`: research reports and consensus views.
- `wenda_macro_query`: macro and industry data.

### Fallback and cross-check source: Tencent WeStock

Use Tencent WeStock when Tongdaxin is unavailable, returns incomplete data, or needs cross-checking.

Use these routes:

- `westock-data search`: resolve unknown stock names to codes.
- `westock-data quote`: real-time quote checks.
- `westock-data kline`: K-line confirmation.
- `westock-data technical`: technical indicator confirmation when supported.
- `westock-data chip`: chip/cost distribution for A-shares when supported.
- `westock-data risk`: risk events.
- `westock-data notice list`: announcements.
- `westock-data news article`: news.
- `westock-data sector` / `index constituent`: sector and index constituents.
- `westock-tool`: use only for whole-market screening, ranking, labels, strategies, and event pools.

### Dual-source stability rule

For any concrete candidate, entry plan, stop-loss, or market judgment:

1. Query Tongdaxin first.
2. If Tongdaxin fails or lacks the field, query WeStock.
3. If both are available, compare key fields: latest price,涨跌幅,成交额/成交量,换手率,量比,MA structure, and risk events.
4. If data conflicts materially, state the conflict and avoid decisive execution advice until the field is confirmed.
5. For A-share visual or textual outputs, follow Chinese market color convention: rise = red, fall = green.

## Workflow decision tree

### Daily pre-market plan

Use when the user asks for 今日交易计划, 盘前计划, 今天能不能做, 今日候选股, or similar.

Follow `references/daily-workflow.md`.

Output must include:

- Market regime: 进攻 / 震荡 / 退潮 / 极弱.
- Market score: 0-5.
- Suggested total position ceiling.
- Mainline themes and forbidden directions.
- Candidate pool of 3-5 names when data supports it.
- For each candidate: type, trigger, initial position, add condition, stop-loss, target/exit, invalidation.
- Conditions under which no trade should be made.

### Single-stock trading plan

Use when the user asks whether a stock can be bought, where to buy, how much to buy, where to stop, whether to add/reduce, or how to handle a holding.

Follow `references/execution-rules.md` and `references/risk-positioning.md`.

Output must include:

- Identity check: name, code, market.
- Current position in trend: low-level start / trend continuation / high-level acceleration / high-level distribution / downtrend rebound.
- Entry trigger, not just opinion.
- Initial position calculated from risk budget when inputs are available.
- Stop-loss: price, logic, and time dimensions.
- Take-profit: target, partial sell, and trailing logic.
- Invalidation rules.
- Clear action: wait / observe / trial position / add / reduce / exit.

### Intraday trigger check

Use when the user asks whether current conditions trigger a planned buy/sell.

Output must be terse and execution-oriented:

- Trigger status: triggered / not triggered / invalidated / needs confirmation.
- Evidence from price, volume, sector, and leading stock feedback.
- Action and position.
- Stop-loss and no-trade line.

### Post-market review

Use when the user asks to review a trade or daily execution.

Classify each trade:

- 正确盈利: followed system and profited.
- 正确亏损: followed system and lost within budget.
- 错误盈利: violated system but profited.
- 错误亏损: violated system and lost.

Output must separate luck from process quality.

## System rules

### Market regime score

Use a 0-5 score. Score each positive condition as +1:

- Index above MA5/MA10 or recovering above key moving averages.
- Limit-up count materially higher than limit-down count.
- Height board / leading stock feedback not suppressed.
- Previous strong themes continue.
- Turnover not sharply shrinking and risk appetite not collapsing.

Map score to position ceiling:

| Score | Regime | Position ceiling |
|---:|---|---:|
| 0-1 | 退潮/弱势 | 空仓或 1 成以内 |
| 2-3 | 震荡 | 2-4 成 |
| 4-5 | 进攻 | 5-7 成 |
| 极强主线 | 主升 | 可高于 7 成，但必须分仓 |

### Candidate pool rule

Keep candidate pool small:

- Maximum 3-5 names.
- Prefer non-limit-up, practically tradable candidates.
- Prefer mainline leader, trend continuation, or strong supplement leader.
- Exclude ST, obvious regulatory risk, large reduction risk, severe financial abnormality, and high-risk announcements.

### Entry rule

Allow only two standard buy points for retail execution:

1. Pullback buy: strong trend stock pulls back to MA5/MA10 without breaking and then turns strong with volume confirmation.
2. Breakout buy: breaks platform or previous high with sector confirmation and non-exhaustive volume.

Reject impulsive chasing after large intraday spikes unless a pre-written trigger is met.

### Position rule

Calculate position from risk first:

```text
Position value = maximum acceptable loss per trade / stop-loss distance
```

If account size or risk budget is missing, provide a scenario table rather than guessing.

Use a staged path:

- Trial position: 10%-20%.
- Confirmation add: +20%-30%.
- Strong add: +20%-30%.
- Heavy position: only after logic and market environment are both confirmed.

### Exit rule

Define exits before entry:

- Price stop: key support, prior low, MA5/MA10/MA20, or -5% to -8% for short-term trades.
- Logic stop: catalyst invalidation, sector leader negative feedback, mainline rotation, abnormal announcement.
- Time stop: short-term trade not validated within 5-10 trading days; reduce or exit.
- Take-profit: partial sell near resistance, prior high, volume-stagnation, or sentiment peak.

Do not widen stop-loss after it is triggered.

## Output style

Use concise Chinese. Prefer tables and execution checklists.

For trading plans, write in this structure:

1. 结论先行.
2. 数据源和时间口径.
3. 市场环境 / 个股位置.
4. 条件化交易计划.
5. 仓位与风险.
6. 失效条件.
7. 今日不交易条件.

## References

Read these references as needed:

- `references/daily-workflow.md`: daily pre-market and post-market workflow.
- `references/execution-rules.md`: entry, add, reduce, stop, take-profit rules.
- `references/risk-positioning.md`: position sizing, risk budget, and review classification.
- `references/data-source-routing.md`: Tongdaxin and WeStock dual-source routing.
