# Risk Positioning

## Core rule

Derive position from acceptable loss, not confidence.

```text
Position value = maximum acceptable loss per trade / stop-loss distance
```

Example:

If account is 100000, maximum acceptable loss is 1%, and stop-loss distance is 5%:

```text
100000 * 1% / 5% = 20000
```

Maximum position value is 20000, or 20% of account.

## Default risk budgets

When the user does not provide risk budget, avoid guessing one exact answer. Provide scenario table:

| Single-trade risk budget | Suitable user |
|---:|---|
| 0.5% | Conservative / learning stage |
| 1.0% | Standard retail execution |
| 1.5%-2.0% | Skilled, disciplined, high-confidence setup |

## Position sizing table

| Stop-loss distance | 0.5% risk | 1.0% risk | 2.0% risk |
|---:|---:|---:|---:|
| 4% | 12.5% | 25.0% | 50.0% |
| 5% | 10.0% | 20.0% | 40.0% |
| 8% | 6.25% | 12.5% | 25.0% |
| 10% | 5.0% | 10.0% | 20.0% |

## Staged position path

- Trial position: 10%-20%.
- Confirmation add: +20%-30%.
- Strong add: +20%-30%.
- Heavy position above 70%: only when market regime, mainline, candidate, and profit cushion all support it.

## Portfolio exposure rules

Check correlation before adding new trades:

- Multiple semiconductor names count as one semiconductor exposure.
- Multiple AI names count as one AI exposure.
- Do not treat correlated names as independent risks.
- If one theme already dominates the portfolio, new same-theme positions must be smaller or replace weaker names.

## Review metrics

Track at least these fields:

| Metric | Meaning |
|---|---|
| Win rate | Whether the setup direction works often enough |
| Average profit | Whether winners are large enough |
| Average loss | Whether losses are controlled |
| Profit/loss ratio | Whether payoff compensates for failure rate |
| System compliance rate | Whether trades follow rules |
| Error trade ratio | Whether emotions are leaking into execution |

## Minimum positive expectancy check

Use:

```text
Expectancy = win rate * average profit - loss rate * average loss - costs
```

Do not judge a system from one trade. Judge from a sample of comparable trades.
