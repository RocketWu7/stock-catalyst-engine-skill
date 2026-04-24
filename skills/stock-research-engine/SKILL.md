---
name: stock-research-engine
description: 中文股票研究总控 skill。用于用户要求“深度调研”“跑前四层”“Research Card”“基本面+图表+催化剂”“先不做决策层”时，按数据层、分析层、图表层、催化剂层组织股票研究，并显式记录调用过的插件、读取过的 skill、失败工具、替代信源、每层中间产物和最终 Research Card。
---

# 股票研究引擎

## 核心定位

把一只股票的深度研究组织成前 4 层 Research Engine：

1. 数据层：抓事实
2. 分析层：形成结构化判断
3. 图表层：判断市场位置与节奏
4. 催化剂层：寻找未来 1-12 个月重估触发器

本 skill 的重点是**可审计**。每次输出都必须说明调用了哪些插件、读取了哪些 skill、哪些失败、用了哪些替代数据源。

## 边界

- 不输出仓位、买点、止损、最大仓位；这些交给 `stock-decision-engine`。
- 不把新闻摘要当成研究结论。
- 不声称调用了未实际调用的插件或 skill。
- 不机械调用所有增强 skill；但必须说明哪些未调用及原因。
- 如果数据缺失，明确标注数据缺口和替代信源。

## 必需输入

至少需要：

- 公司名称
- ticker
- 市场
- 研究日期
- 研究深度或时间窗口

如果用户只给公司名，先合理识别 ticker；不确定时说明假设。

## 默认工具链

读取 `references/tool-map.md` 获取完整映射。

默认深度调研应覆盖：

- 插件：Financial Datasets、TradingView MCP、Web/官方信源
- 核心 skill：financial-report-analyst、fundamental-analysis、stock-valuation、competitor-analysis、technical-analysis、catalyst-engine（催化剂引擎）
- 按需 skill：earnings-call-analysis、sector-analysis、short-interest、institutional-ownership、insider-trading、options-analysis

注意：skill 是本地流程说明，不是 MCP 工具。使用某个 skill 时，应读取其 `SKILL.md` 或明确应用其流程，并在审计表里标注为 `skill-read` 或 `skill-applied`。

## 执行流程

### 0. 建立调用审计

从一开始就维护审计表。模板见 `references/audit-template.md`。

审计表必须包含：

- 层级
- 插件/skill/信源
- 实际动作
- 状态：成功、失败、跳过、替代
- 失败原因或跳过原因
- 输出进入哪一层

### 1. 数据层

优先抓一手硬证据：

- 公司 IR
- SEC / 港交所 / 交易所公告
- 年报、季报、20-F、10-K、10-Q
- 财报电话会原文
- 官方交付、订单、指引、产品发布

插件优先：

- 用 Financial Datasets 拉财务报表、价格、新闻；失败时记录失败。
- 用 Web/官方信源补齐最新和一手资料。

数据层输出：

- 关键财务表
- 经营指标
- 最新事件
- 管理层指引
- 数据缺口

### 2. 分析层

把事实转成结构化判断：

- 公司画像
- 主估值锚
- 核心投资问题
- 财务质量
- 竞争位置
- 估值大致区间或估值压力
- 市场共识和预期差

需要时读取并应用：

- `financial-report-analyst`
- `fundamental-analysis`
- `stock-valuation`
- `competitor-analysis`
- `earnings-call-analysis`

分析层输出必须区分事实、判断、假设。

### 3. 图表层

使用 TradingView MCP 或可靠价格数据判断：

- 当前趋势
- 支撑/阻力
- 均线位置
- RSI/MACD/成交量
- 相对强弱
- 是否已反映研究逻辑

图表层只回答“市场位置与节奏”，不输出交易建议。

### 4. 催化剂层

使用 Catalyst Engine Master 的顺序：

1. 公司 archetype
2. 估值锚
3. 第一性原理证据板
4. 分支催化剂
5. 潜在管线搜索
6. 证据链
7. 催化剂池
8. 催化剂评分
9. 时间线
10. 复盘循环

催化剂层必须包含正面和负面催化剂，不能只找上涨理由。

### 5. 输出 Research Card

使用 `references/research-card-template.md` 的格式。必须包含：

- 公司一句话判断
- 主估值锚
- 核心投资问题
- 市场共识
- 预期差
- 图表位置
- 主催化剂
- 证据链
- 失效观察点
- 数据缺口
- 调用审计

## 输出顺序

最终回答按这个顺序：

1. 调用审计摘要
2. 四层研究摘要
3. Research Card
4. 数据缺口与未调用项
5. 是否可以进入 `stock-decision-engine`

## 质量规则

- 最新事实必须用当前来源验证。
- 财务、价格、新闻、公司管理层信息属于高变化信息，必须联网或用插件确认。
- 对插件失败保持透明，不用“综合资料显示”掩盖失败。
- 对 skill 未读取/未应用保持透明。
- 如果研究深度不足以形成 Research Card，输出“研究未完成”，列出缺口。
