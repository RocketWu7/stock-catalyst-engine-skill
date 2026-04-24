# 安装说明

## 安装到 Codex 本地 skills

在仓库根目录运行：

```powershell
$skillRoot = "$env:USERPROFILE\.codex\skills"
Copy-Item -Recurse -Force .\skills\stock-research-engine $skillRoot
Copy-Item -Recurse -Force .\skills\catalyst-engine $skillRoot
Copy-Item -Recurse -Force .\skills\stock-decision-engine $skillRoot
```

## 校验

如果本机有 skill-creator 的校验脚本：

```powershell
$validator = "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py"
python $validator .\skills\stock-research-engine
python $validator .\skills\catalyst-engine
python $validator .\skills\stock-decision-engine
```

## 典型提示词

```text
使用 $stock-research-engine 对蔚来做中文深度调研，并输出插件/skill 调用审计、四层中间产物和 Research Card。
```

```text
使用 $catalyst-engine 分析泡泡玛特未来 1-12 个月的主催化剂、证据链、评分和时间线。
```

```text
使用 $stock-decision-engine，把已有 Research Card 转成中文 Decision Card，包含机会评级、仓位设计、组合约束、第三方复审、压力测试和复盘归因。
```
