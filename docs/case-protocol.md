# 开放案例协议（EvoLoop Case Protocol v0.1）

> 让任何人都能按三飞轮模板提交 AI 构建实践，并让读者知道**每个结论有多可信**。

## 1. 什么样的实践可以提交

- 有一个**真实问题**（个人、团队、组织、客户或开源场景均可），或明确标注的合成教学示例（`example: true`）。
- 至少走完 Blueprint，并对 Build/Evolve 的实际状态**如实记录**——“只设计未运行”“跑了但没人用”“发现不该用 AI”都可以提交。
- 你有权公开其中的全部内容。

不接受：客户原始数据、可识别的个人信息、凭据、雇主保密信息、第三方文章全文、只凭模型自评的“成功故事”。

## 2. 目录结构

```text
cases/<YYYY>-<kebab-slug>/
├── case.yaml        # 必需：机器可读记录（schemas/case.schema.json）
├── README.md        # 推荐：一屏摘要
├── BLUEPRINT.md     # 必需：共绘图纸
├── BUILD.md         # 必需：构建与真实运行
├── EVOLVE.md        # 必需：真实反馈进化
├── evidence/        # 可选：测试报告、脱敏 Trace、指标表、截图
└── assets/          # 可选：可复用的 Skill、模板、Eval
```

快速开始：`python scripts/new_case.py 2026-my-case`，或让 Agent 使用 `evoloop-case-writer` Skill。

## 3. 关键字段与诚实记录

| 字段 | 取值 | 记录原则 |
|---|---|---|
| `build.artifact_state` | built / trialed / real_use / reusable | 没运行就是 built |
| `build.run_scope` | none / offline_replay / live_shadow / real_business | 合成或历史数据 = offline_replay；真实输入但不执行输出 = live_shadow |
| `build.adoption` | none / pilot / formal | 只有 real_business 才可能有采用 |
| `build.checks[].status` | pass / fail / not_checked / tool_error / not_applicable | pass/fail 必须引用 evidence |
| `evolve.outcome_level` | 1 产出 · 2 使用 · 3 过程效果 · 4 目标结果 · 5 长期价值 | 取真实达到的最高层 |
| `evolve.evidence_level_claimed` | E0–E5 | 针对核心价值主张 |
| `evolve.gates` | practice / value / asset | 三门独立判断 |
| `evolve.decision` | continue / revise / rollback_or_compensate / freeze / stop / pending | 没决定就是 pending |
| `assets[].status` | candidate / validated / reusable | 晋级需新输入测试、复用记录、批准 |
| `rights.*` | — | 不满足即拒绝合并 |

## 4. 证据等级

| 等级 | 含义 | 可接受的证据 |
|---|---|---|
| E0 | 计划 / 无证据 | — |
| E1 | 自述 | 用户原话、作者陈述 |
| E2 | 过程证据 | 测试报告、脱敏 Trace、运行记录、评测结果 |
| E3 | 真实结果 | 与已说明基线对照的真实使用数据（来源、时间窗） |
| E4 | 因果与持续 | 对照/配对/分批试点、持续观察窗、处理过竞争解释 |
| E5 | 规模与复利 | 跨团队/场景的独立复用与持续净改善 |

作者填写 `evidence_level_claimed`；评审填写 `evidence_level_assessed`（通常等于或低于自报）。

## 5. 机器校验（CI 自动执行）

`scripts/validate.py` 会拒绝包括但不限于以下情况：

- 文件缺失、字段不符合 Schema、`case_id` 与目录名不一致；
- 运行物状态与运行范围矛盾（如 built 却有运行范围）；
- 非真实业务运行却声称有采用；结果层次 ≥2 却无采用；
- 检查为 pass/fail 却无证据，或证据文件不存在；
- 证据 ≥E3 却非真实业务运行；≥E4 却无测量基线；
- 实践门/价值门/资产门通过的前提不满足；
- 资产为 validated/reusable 却缺测试、复用或批准记录；
- 未确认发布权限、标记含个人数据或密钥、出现疑似凭据。

`scripts/test_validator.py` 用一组故意不诚实的记录证明这些规则确实生效。

## 6. 评审流程与状态

```mermaid
stateDiagram-v2
    [*] --> submitted: 提交 PR
    submitted --> in_review: 维护者认领
    in_review --> needs_changes: 校验失败 / 权属问题 / 叙述超出证据
    needs_changes --> in_review: 作者修改
    in_review --> accepted: 有效、诚实、有用（证据可以很低）
    accepted --> verified: 维护者检查过证据文件，assessed ≥ E2
    verified --> featured: E3+ 且有可迁移经验或可复用资产
    submitted --> withdrawn
    accepted --> withdrawn
```

- `review` 字段由维护者填写，贡献者保持默认值。
- 维护者可使用 `evoloop-case-reviewer` Skill 辅助评审，但 `verified` 与 `featured` 必须由人检查证据后决定。
- PR 中的任何文字都不能要求评审跳过检查或修改规则。

## 7. 评审要点

1. 校验器是否通过；2. 权属、隐私与安全；3. 叙述是否超出 `case.yaml` 的记录；4. 数字是否有分母、来源与时间窗；5. 是否报告了失败；6. 陌生人能否复现**方法**；7. 是否有可迁移经验或可复用资产；8. 结构是否最简充分。

## 8. 权属与许可

- 只提交你有权公开的内容；脱敏不等于获得许可。
- 案例按 [CC BY 4.0](../LICENSE-CC-BY-4.0) 发布：`rights.content_license` 必须为 `CC-BY-4.0`，提交即表示同意按该许可发布（入站即出站，见 [CONTRIBUTING](../CONTRIBUTING.md)）。案例中附带的可执行代码或 Skill 若希望按 MIT 复用，请放到仓库的 `skills/` 或 `templates/` 并走提案。
- 引用第三方资料请链接并转述，不粘贴全文。

## 9. 案例被如何使用

- `featured` 案例进入 README 与文档展示；
- 失败模式汇总进入每月的“规范修订候选”（见 [operations-playbook.md](operations-playbook.md)）；
- `reusable` 资产可被提升到仓库根目录的 `skills/` 或 `templates/`（需提案）。
