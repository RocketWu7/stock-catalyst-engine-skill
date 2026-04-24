# 调用审计模板

每次深度调研必须输出调用审计。

## 摘要格式

```text
插件调用：
- Financial Datasets：成功/失败/未调用，原因
- TradingView MCP：成功/失败/未调用，原因
- Web/官方信源：成功/失败/未调用，来源

Skill 使用：
- financial-report-analyst：skill-read/skill-applied/未调用，原因
- fundamental-analysis：skill-read/skill-applied/未调用，原因
- stock-valuation：skill-read/skill-applied/未调用，原因
- competitor-analysis：skill-read/skill-applied/未调用，原因
- technical-analysis：skill-read/skill-applied/未调用，原因
- Catalyst Engine Master：skill-read/skill-applied/未调用，原因
```

## 表格格式

| 层级 | 插件/Skill/信源 | 动作 | 状态 | 结果/失败原因 | 进入输出 |
|---|---|---|---|---|---|
| 数据层 | Financial Datasets | 拉收入表 | 失败 | 无该 ticker 数据 | 改用官方 IR |
| 数据层 | 公司 IR | 查财报 | 成功 | 获得 Q4/FY 数据 | 财务事实 |
| 图表层 | TradingView MCP | 读指标 | 成功 | RSI/MACD/成交量 | 图表位置 |

## 规则

- 不得把未调用工具写成已调用。
- 工具失败不等于研究失败；但必须说明替代信源。
- 如果使用了网页搜索，列出主要来源类别，不必列出每个搜索结果。
- 如果只读取了 skill 的说明，状态写 `skill-read`。
- 如果按 skill 流程实际组织输出，状态写 `skill-applied`。
