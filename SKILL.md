---
name: catalyst-engine
description: 中文催化剂分析引擎。用于识别并排序一家公司未来 1-12 个月最重要的重估触发器；适合用户要求“催化剂分析”“未来有什么触发点”“预期差在哪里”“跑催化剂层”“找主估值锚和重估路径”时使用。流程包含公司 archetype、主估值锚、第一性原理证据板、分支催化剂、潜在管线搜索、证据链、催化剂评分、时间线和复盘循环。
---

# 催化剂引擎

## 核心定位

识别并排序一家公司未来 1-12 个月最可能改变市场共识的催化剂。

不要套用单一模板。先判断公司靠什么被市场定价，再寻找能够改变这个定价逻辑的事件和证据链。

## 必须执行顺序

1. Module 0 - 公司 archetype 路由
2. Module 1 - 主估值锚识别
3. Module 2 - 第一性原理证据板
4. Module 3 - 分支催化剂执行
5. Module U - 潜在管线搜索
6. Module 4 - 证据链构建
7. Module 5 - 催化剂池
8. Module 6 - 催化剂评分
9. Module 7 - 重点催化剂深挖
10. Module 8 - 时间线
11. Module 9 - 动作映射
12. Module 10 - 复盘循环

除非用户明确要求部分输出，否则不要跳过或重排模块。

## 必需输入

- `ticker`
- `company_name`
- `market`
- `industry`
- `research_date`
- `horizon`

建议输入：

- `position_status`
- `investment_thesis`
- `current_market_context`
- `chart_context`
- `primary_focus`
- `consensus_view`

可选输入：

- `recent_news`
- `upcoming_events`
- `management_guidance`
- `special_topic`
- `must_search_topic`

如果关键输入缺失，先说明假设再继续。

## 必需输出

- 公司 archetype
- 主估值锚
- 当前主要矛盾
- 第一性原理证据板
- 分支催化剂发现
- 潜在管线搜索结果
- 证据层级与交叉验证表
- 催化剂池
- 催化剂评分表
- Top 催化剂深挖
- 催化剂时间线
- 动作映射
- 复盘计划

## 硬规则

1. 不从新闻标题开始。
2. 不跳过 archetype 识别。
3. 不对所有公司套一个催化剂模板。
4. 不把传闻当证据。
5. 不忽略潜在管线搜索。
6. 不忽略负面催化剂。
7. 证据不足时输出“没有找到足够证据”。
8. 对综合体/多业务公司，必须包含资本配置和资产释放搜索。
9. 对平台/IP 公司，必须包含隐藏管线、创作者、内容或生态搜索。
10. 对技术跃迁公司，必须包含制造、基础设施和商业化路径搜索。

## 参考文件

- `ARCHETYPES.md`：公司 archetype 路由
- `BRANCH_LIBRARY.md`：分支催化剂执行
- `LATENT_PIPELINE_SEARCH.md`：潜在管线搜索
- `INPUT_TEMPLATE.md`：输入模板
- `OUTPUT_TEMPLATE.md`：输出模板
- `SCORING_RULES.md`：催化剂评分规则
- `CHECKLIST.md`：执行检查清单
