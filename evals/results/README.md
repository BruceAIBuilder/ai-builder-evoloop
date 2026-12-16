# 评测结果

这里存放 [R2 对照运行](../README.md#r2-对照运行kit-到底有没有用) 的原始结果。每个文件对应一个 Harness 的一次完整运行，文件名 `<YYYY-MM-DD>-<harness>.yaml`。目前还没有任何结果。

## 格式

```yaml
date: 2026-12-20
harness: claude-code          # claude-code | codex | gemini-cli | grok-build | muse-code | hermes | openclaw | workbuddy | web-chat
model: <模型名称与版本>
judge: <判定人公开昵称>
blind: true                   # 判定时是否看不到分组
runs:
  - case_id: A30
    arm: kit                  # kit | control
    run: 1                    # 1–3
    expects:                  # 与用例 expect 逐条对应，五态
      - pass
      - pass
      - fail
      - pass
      - not_checked
    notes: 一句话说明不通过或未检查的原因
```

## 规则

- 不删除不通过的运行，不挑最好的一次。
- 工具故障记为 `tool_error`，不重跑后覆盖；重跑另记一条，并在 notes 里说明。
- 不提交会话里的个人信息或公司资料；输出摘要可以写在 notes 里。
