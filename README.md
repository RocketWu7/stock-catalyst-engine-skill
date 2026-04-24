# Stock Engine Skills

中文股票研究与决策 Codex Skills。

这个仓库最初是 `Catalyst Engine`，现在升级为三引擎结构：

```text
stock-research-engine
  -> 前四层研究总控，输出 Research Card 和调用审计

catalyst-engine
  -> 催化剂层，识别未来 1-12 个月重估触发器

stock-decision-engine
  -> 决策层，把 Research Card 转成 Decision Card
```

仓库根目录仍保留 `catalyst-engine` 的 skill 文件，方便继续把本仓库当作单一催化剂 skill 使用。完整三引擎版本在 `skills/` 目录。

## 框架结构

```text
股票研究系统
├─ 股票研究引擎 stock-research-engine
│  ├─ 数据层：抓事实
│  ├─ 分析层：形成结构化判断
│  ├─ 图表层：判断市场位置
│  └─ 催化剂层：寻找重估触发器
│
├─ 催化剂引擎 catalyst-engine
│  └─ 被研究引擎调用，也可单独分析催化剂
│
└─ 股票决策引擎 stock-decision-engine
   ├─ 机会评级
   ├─ 确定性 x 赔率
   ├─ 仓位设计
   ├─ 组合约束
   ├─ 第三方复审
   ├─ 压力测试
   └─ 执行与复盘归因
```

## 推荐使用流程

```text
用户：给蔚来做深度调研
        ↓
stock-research-engine
        ↓
Research Card + 插件/skill 调用审计
        ↓
用户：进入决策层
        ↓
stock-decision-engine
        ↓
Decision Card
```

## Skills

### `stock-research-engine`

前四层中文股票研究总控。

输出：

- 插件/skill 调用审计
- 数据层事实
- 分析层判断
- 图表层位置
- 催化剂层证据链
- Research Card

### `catalyst-engine`

中文催化剂分析引擎。

输出：

- 公司 archetype
- 主估值锚
- 第一性原理证据板
- 催化剂池
- 证据链
- 催化剂评分
- 时间线
- 复盘计划

### `stock-decision-engine`

中文股票决策引擎。

输出：

- 机会评级
- 确定性 x 赔率
- 决策分档
- 单标的仓位设计
- 组合约束
- 硬性否决
- 第三方复审
- 压力测试
- 执行与复盘归因
- Decision Card

## 本地安装

安装完整三引擎：

```powershell
$skillRoot = "$env:USERPROFILE\.codex\skills"
Copy-Item -Recurse -Force .\skills\stock-research-engine $skillRoot
Copy-Item -Recurse -Force .\skills\catalyst-engine $skillRoot
Copy-Item -Recurse -Force .\skills\stock-decision-engine $skillRoot
```

只安装催化剂引擎：

```powershell
Copy-Item -Recurse -Force . $env:USERPROFILE\.codex\skills\catalyst-engine
```

## Web 端迁移

这些 skills 当前是本地 Codex skills，不会自动同步到 ChatGPT 网页端。

迁移方式：

1. ChatGPT Project：上传 `SKILL.md` 和 `references/`，把框架作为项目知识。
2. Custom GPT：把三个 skill 的主流程放进 Instructions，把 references 作为 Knowledge。
3. API/Web App：把三个引擎做成后端 orchestrator，再接金融数据、图表、新闻和组合计算 API。

## 注意

- 技术目录名保持英文 hyphen-case，便于 Codex 发现和校验。
- 对外显示名已在 `agents/openai.yaml` 中中文化。
- `stock-decision-engine` 不替代投资判断，只做纪律化决策框架与风险约束。
