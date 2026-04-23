# Catalyst Engine

A branch-routed catalyst research skill for different company archetypes.

## 中文简介

`Catalyst Engine` 是一个用于公司催化剂研究的结构化 skill。

它的核心目标不是用一套固定模板分析所有公司，而是先判断公司属于什么类型，再进入对应的研究分支，最后把潜在催化剂识别、验证、排序，并映射成可执行的研究动作。

它特别适合这些场景：

- 单一股票的未来 1-12 个月催化剂梳理
- 财报前后的催化剂盘点
- 多季度重估逻辑拆解
- 隐藏产品管线、内容储备、资产释放、资本运作等非显性催化剂挖掘
- 上行与下行催化剂的同时追踪

这个 skill 的基本思路是：

1. 先识别公司原型
2. 再找估值锚点
3. 用第一性原理拆解关键矛盾
4. 进入对应分支做催化剂搜索
5. 补做隐藏管线搜索
6. 建立证据链
7. 构建催化剂池并评分
8. 输出时间线、行动映射和复盘计划

## What this is
Catalyst Engine is a structured investment research skill designed to identify, validate, rank, and monitor catalysts across different types of companies.

It does **not** assume all companies should be analyzed with the same catalyst template.

Instead, it works in this order:

1. Identify the company archetype
2. Identify valuation anchors
3. Break down the thesis using first principles
4. Route into the appropriate catalyst branch
5. Run latent pipeline search
6. Build evidence chains
7. Construct the catalyst pool
8. Rank catalysts
9. Map them into actions
10. Review after the event

## Why it exists
Different companies re-rate for different reasons.

- Tesla-like companies: technology leap, manufacturing ramp, infrastructure, deployment
- Pop Mart-like companies: creator pipeline, IP bench, content expansion, collaborations
- Alibaba-like companies: AI/cloud monetization, capital allocation, asset unlock, platform economics
- Biotech companies: clinical data, approvals, BD
- Cyclicals: pricing, inventory, supply cuts, policy
- Consumer brands: hero products, channels, overseas expansion, marketing bursts

This skill is built to reflect that reality.

## Core design principles
- First principles before headlines
- Evidence before narrative
- Archetype before catalyst
- Hidden pipeline search is mandatory
- "No sufficient evidence found" is a valid output
- Always include downside catalysts

## Repository structure
- `SKILL.md`: master orchestration file
- `ARCHETYPES.md`: company-type routing rules
- `BRANCH_LIBRARY.md`: branch-specific catalyst logic
- `LATENT_PIPELINE_SEARCH.md`: hidden pipeline search rules
- `MODULES/`: individual modules
- `BRANCHES/`: archetype-specific branch execution templates
- `EXAMPLES/`: sample case studies

## Typical use cases
- Single-stock catalyst workup
- Pre-earnings catalyst mapping
- Multi-quarter rerating analysis
- Hidden pipeline / pre-announcement signal mining
- Downside catalyst tracking

## Outputs
The skill produces:
- valuation anchors
- first-principles evidence boards
- explicit catalysts
- latent pipeline findings
- evidence chain grading
- catalyst scorecards
- timeline
- action map
- review log

## Status
Framework complete. Users are expected to customize branch weights and archetype definitions to fit their own style.
