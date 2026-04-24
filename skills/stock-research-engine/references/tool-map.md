# 前 4 层工具映射

## 第 1 层：数据层

目标：抓事实，不做结论。

插件：

- Financial Datasets：财务报表、价格、公司新闻。若无数据，记录失败。
- Web/官方信源：公司 IR、SEC、港交所、交易所公告、财报 PDF、电话会文本、官方新闻稿。

核心 skill：

- financial-report-analyst：解析 10-K、10-Q、20-F、年报、季报。
- earnings-call-analysis：解析电话会语气、指引、管理层措辞。

输出：

- 财务事实
- 经营事实
- 新闻/公告事实
- 管理层指引
- 数据缺口

## 第 2 层：分析层

目标：把事实转成结构化判断。

插件：

- Financial Datasets：辅助拉财务序列和估值输入。
- Web/行业信源：补行业数据和竞争格局。

核心 skill：

- fundamental-analysis：财务质量、收入、利润、现金流、资产负债。
- stock-valuation：多方法估值。
- competitor-analysis：竞争格局、护城河、行业动态。
- stock-eval：综合估值和基本面摘要。

输出：

- 公司画像
- 主估值锚
- 财务质量
- 竞争位置
- 预期差
- 核心投资问题

## 第 3 层：图表层

目标：判断市场位置，不做仓位。

插件：

- TradingView MCP：图表状态、指标、价格线、表格/标签。
- 价格数据源：Yahoo Finance 等作为备份。

核心 skill：

- technical-analysis：趋势、均线、RSI、MACD、支撑阻力、成交量、相对强弱。

输出：

- 趋势状态
- 关键区间
- 动能状态
- 市场确认/背离

## 第 4 层：催化剂层

目标：寻找未来 1-12 个月重估触发器。

插件：

- Web/新闻/官方公告
- Financial Datasets 新闻
- 行业、监管、供应链、产品、另类数据源

核心 skill：

- catalyst-engine（催化剂引擎）

按需 skill：

- sector-analysis：行业 beta 和轮动。
- short-interest：空头拥挤、挤空风险、做空论点。
- institutional-ownership：机构持仓变化。
- insider-trading：内部人交易，仅适用于有高价值数据的市场。
- options-analysis：期权隐含波动和市场定价。

输出：

- 公司 archetype
- 主估值锚
- 催化剂池
- 证据链
- 催化剂时间线
- 负面催化剂
- 失效观察点
