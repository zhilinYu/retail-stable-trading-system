# Data Source Routing

## Purpose

Use Tongdaxin MCP and Tencent WeStock together to improve stability for A-share trading system execution.

## Priority order

1. Use Tongdaxin MCP first for A-share selection, market regime, K-line, quotes, indicators, announcements, reports, and macro data.
2. Use Tencent WeStock as fallback when Tongdaxin is disconnected, returns incomplete data, or lacks a field.
3. Use both sources for cross-check when producing concrete trading plans.

## Tongdaxin MCP routes

| Need | Preferred tool |
|---|---|
| Real-time quotes | `tdx_quotes` |
| K-line | `tdx_kline` |
| Stock lookup | `tdx_lookup_stock` |
| Natural-language screening | `tdx_screener` |
| Technical / financial indicators | `tdx_indicator_select` |
| News and theme information | `wenda_news_query` |
| Announcements and risk events | `wenda_notice_query` |
| Research reports | `wenda_report_query` |
| Macro / industry data | `wenda_macro_query` |

## Tencent WeStock routes

| Need | Preferred route |
|---|---|
| Stock lookup | `westock-data search` |
| Real-time quote | `westock-data quote` |
| K-line | `westock-data kline` |
| Technical indicators | `westock-data technical` |
| Chips / cost distribution | `westock-data chip` |
| Risk events | `westock-data risk` |
| Announcements | `westock-data notice list` |
| News | `westock-data news article` |
| Sector / concept | `westock-data sector` |
| Whole-market selection | `westock-tool` |

## Cross-check fields

For each concrete candidate, compare:

- Latest price.
- Change percentage.
- Volume / turnover amount.
- Turnover rate.
- Volume ratio.
- MA5 / MA10 / MA20 structure.
- Recent risk announcements.
- Whether stock is ST or has obvious regulatory risk.

## Conflict handling

If the two sources conflict materially:

1. State the conflicting field and source.
2. Avoid a decisive buy/add recommendation.
3. Use wait/observe or ask for confirmation if the conflict blocks execution.
4. Never fabricate missing data.

## Missing connector handling

If Tongdaxin is disconnected:

- State that Tongdaxin is unavailable.
- Use WeStock where possible.
- Mark the plan as fallback data mode.

If both are disconnected:

- Do not produce data-backed candidates.
- Provide only the execution framework or ask the user to reconnect data sources.
