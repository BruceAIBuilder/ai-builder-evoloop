# Security Policy · 安全策略

## 报告方式

**请不要在公开 issue、PR 或 Discussion 中披露安全问题或泄露的凭据。**

请使用 GitHub 的私密漏洞报告（已启用）：仓库页面 → **Security** → **Advisories** → **Report a vulnerability**，或直接打开 <https://github.com/BruceAIBuilder/ai-builder-evoloop/security/advisories/new>。

## 范围

- `scripts/` 中的代码缺陷（例如校验器可被绕过、导致不诚实案例被接受）；
- Skill 或模板中可能诱导 Agent 越权、泄露数据或执行危险动作的内容；
- 仓库中意外出现的凭据、个人信息或客户数据。

## 如果你发现仓库中有泄露的凭据或个人数据

1. 私下报告（见上）；
2. 维护者会：移除内容 → 评估是否需要重写历史 → 通知相关方轮换凭据 → 在 CHANGELOG 中记录（不含敏感细节）。

## 响应目标

首次响应 ≤ 5 个工作日；严重问题优先处理。本项目为社区项目，不提供商业 SLA。
