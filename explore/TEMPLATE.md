# 上架你的作品

快速构建里的每个作品都是一个文件夹：一个能直接打开的示范、一份能复制给 AI 的蓝图，和一页说明。用 AI 做出了一个别人也想要的东西？照下面准备好，提一个 PR，或者先到 [GitHub Discussions](https://github.com/BruceAIBuilder/ai-builder-evoloop/discussions) 说一声。

## 上架条件

1. **示范能直接打开**：一个单文件网页，不联网、不上传，双击就能用。
2. **示范只用虚构数据**：不放你的真实经历、客户资料、真实名单或公司内容。示范页顶部写明“虚构示范”。
3. **有一份能复制给 AI 的蓝图或指令**：别人照着它，能在自己的 AI 里做出自己的版本。
4. **写清边界**：什么时候别用、不能交给 AI 的东西、出了错怎么发现。风险只收低和中；高风险的作品不上架。
5. **状态如实**：新作品一律是“候选”。至少 3 位其他人用过并留下记录，才能改成“已验证”。
6. **有权公开**：只提交你有权公开的内容。上架后，说明和蓝图采用 CC BY 4.0，代码采用 MIT。

## 文件放在哪里

```text
explore/<作品英文名>/README.md        作品页（下面的格式）
explore/<作品英文名>/blueprint.md     蓝图全文，可选；也可以把指令直接写在作品页里
site/public/explore/<作品英文名>/demo.html   虚构示范
site/public/explore/<作品英文名>/cover.png   卡片封面，16:10，可选
```

作品英文名只用小写字母、数字和短横线，例如 `cognitive-mirror`。

## 作品页格式

```markdown
---
title: <作品名>
tagline: <一句话：它帮谁做成什么>
category: personal-growth   # personal-growth 个人成长 | ai-work AI 作品 | work-scene 工作场景 | learning 学习
kind: <形态，例如 单文件网页、蓝图 + 单文件网页、Skill>
risk: 低                     # 只收 低 / 中
status: candidate            # candidate | verified（需要至少 3 条他人的使用记录）
version: V1.0
added: YYYY-MM-DD
maker: <公开昵称>
derived_from: null           # 改编自哪个作品：填它的英文名，例如 cognitive-mirror
demo: /explore/<作品英文名>/demo.html
demo_synthetic: true         # 示范必须是虚构的
cover: /explore/<作品英文名>/cover.png
blueprint: blueprint.md      # 没有单独的蓝图文件就写 null
needs: <开始前需要准备什么>
minutes_to_first_use: 20
tested_on: []      # - {tool: <AI 工具>, date: YYYY-MM-DD, result: pass|fail|not_checked|tool_error|not_applicable, note: <一句话>}
reuse_records: []  # - {by: <公开昵称或匿名编号>, date: YYYY-MM-DD, result: <留着用 / 改了 / 不用了>, link: <讨论或案例链接>}
---

# <作品名>

<ExploreWork />

> 两三句话：用的人会得到什么。

**状态：候选。** ……

## 你会得到什么

## 改成我的

（至少一个 ```text 代码块：复制给 AI 的那段话。改编时，让 AI 先问“和原作哪里不同、怎样算好、什么不能做”，再动手。）

## 边界

## 用过之后

## 版本与许可
```

提交前运行 `python scripts/validate.py`，它会检查上面这些字段、示范文件是否存在，以及“已验证”有没有足够的使用记录。
