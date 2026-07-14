# retail-stable-trading-system

散户稳定交易系统 Skill（WorkBuddy / CodeBuddy 用户级 Skill）

一套适合 A 股散户长期执行的纪律化交易系统闭环：先判断能不能做，再决定做什么；看错时亏得可控，看对时逐步扩大战果。

## 系统核心

- 市场环境评分（0-5 分）→ 决定仓位上限
- 主线识别 → 只做资金聚焦的方向
- 候选池（3-5 只）→ 只做有地位、有趋势、可实际买入的标的
- 两类买点：回踩买点、突破买点
- 仓位由风险预算反推：`仓位金额 = 最大可承受亏损 ÷ 止损距离`
- 价格 / 逻辑 / 时间 三维止损
- 盘后四类复盘：正确盈利 / 正确亏损 / 错误盈利 / 错误亏损

## 数据源

- 主数据源：通达信 MCP（Tongdaxin）
- 回退 / 交叉校验：腾讯自选股 WeStock

## 使用方式

将本仓库内容放入 WorkBuddy 用户级技能目录：

```
~/.workbuddy/skills/retail-stable-trading-system/
```

在对话中说「按照散户稳定交易系统…」即可自动调用，例如：

- 按照散户稳定交易系统，帮我做今天盘前交易计划
- 按照散户稳定交易系统，判断 XXX 是否触发买点
- 账户资金10万，单笔风险1%，买入价10，止损价9.5，帮我计算仓位

## 目录结构

```
retail-stable-trading-system/
├── SKILL.md                       # 主说明
├── references/
│   ├── daily-workflow.md          # 每日盘前/盘中/盘后流程
│   ├── execution-rules.md         # 买点、加减仓、止损止盈
│   ├── risk-positioning.md        # 仓位与风险预算
│   ├── data-source-routing.md     # 通达信 + 腾讯自选股双源路由
│   └── api_reference.md           # 参考索引
├── assets/
│   └── execution-template.md      # 执行模板
└── scripts/
    └── position_calculator.py     # 仓位计算脚本
```

## 免责声明

本文档与 Skill 是交易流程与风险管理框架，不构成证券投资咨询或收益保证。任何交易都可能产生亏损，请根据个人风险承受能力独立决策。
