---
name: mev-meta-skill
version: 1.0.0
description: MetaEvo进化与效率技能套件 - 将mev-self-learning和mev-efficiency技能打包为一个在OpenClaw仪表盘显示的技能。
clawdis:
  emoji: "🧠⚡"
  requires:
    bins: [python]
---

# mev-meta-skill - MetaEvo进化与效率技能套件

## 概述
将mev-self-learning和mev-efficiency技能打包为一个在OpenClaw仪表盘显示的技能。

## 功能
- **mev-self-learning**: AI自我学习进化能力
- **mev-efficiency**: 开发效率并行优化

## 使用方法
```bash
# 通过包装器启动
openclaw skills run mev-meta-skill --self-learning
openclaw skills run mev-meta-skill --efficiency

# 或直接运行
python launch.py --self-learning
python launch.py --efficiency
```

## 技能位置
- 包装器: `workspace/skills/mev-meta-skill/`
- mev-self-learning: `workspace/skills/mev-self-learning/`
- mev-efficiency: `workspace/skills/mev-efficiency/`

## 验证
安装后应在OpenClaw仪表盘技能列表中看到"mev-meta-skill"。