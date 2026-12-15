# Contributing · 贡献指南

感谢你让三飞轮变得更真实。最有价值的贡献按顺序是：

1. **案例**（尤其是有证据的、或诚实的失败）→ [docs/case-protocol.md](docs/case-protocol.md)
2. **评测结果**：在你的 Harness 上运行 `evals/` 并提交结果 → [evals/README.md](evals/README.md)
3. **可复用资产**：经过新输入测试的 Skill、模板、Eval
4. **框架改进**：先开 issue 或在 `proposals/` 写提案
5. 文档、翻译、兼容性说明

## 流程

1. Fork → 新建分支（`case/<slug>`、`docs/<topic>`、`proposal/<topic>`）。
2. 案例：`python scripts/new_case.py <YYYY>-<slug>`，填写后运行 `python scripts/validate.py cases/<slug>`。
3. 其他改动：运行 `python scripts/validate.py` 与 `python scripts/test_validator.py`。
4. 提交 PR，诚实填写 PR 模板的自查清单。
5. 维护者评审；案例状态见案例协议第 6 节。

## 用 AI 贡献

欢迎用 AI Agent 协助贡献（本仓库就是为此设计的）。请在案例的 `ai_disclosure` 中说明 AI 的参与方式，并由你本人对内容的真实性与权属负责。

## 不接受

客户原始数据 · 可识别的个人信息 · 凭据 · 雇主保密信息 · 第三方文章全文 · 只有模型自评的成功声明。

## 许可

本仓库按内容类型双重许可（见 [README](README.md#license--许可)）：代码与可复用构件（`scripts/`、`schemas/`、`skills/`、`templates/`、`evals/` 等）为 [MIT](LICENSE)；文档与案例（`ENGINEERING.md`、`docs/`、`cases/`、`proposals/` 等）为 [CC BY 4.0](LICENSE-CC-BY-4.0)。

**入站即出站（inbound = outbound）**：提交 PR 即表示你同意，你的贡献按其所在路径对应的许可发布，并且你有权这样授权。案例的 `rights.content_license` 必须填 `CC-BY-4.0`（校验器会检查）。

如果你的贡献中包含第三方材料，请只链接与转述，不要粘贴；确需引用的短引文请注明来源，第三方材料不因进入本仓库而改变其原有许可。

## 行为准则

参与即表示同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
