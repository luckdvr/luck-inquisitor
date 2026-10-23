# 验证记录（2026-10-23）

本次完成两个安装包的结构检查，以及 GPT-6.1 Sol、GPT-6 Astra 各 9 个场景的实际调用。Claude Code 调用 Opus 5.5 时返回 `Invalid API key · Please run /login`，没有生成审查结果；因此 **Opus 5.5 尚未完成行为验证**，不能把包格式检查当成模型实测通过。

## 包检查

- `python3 scripts/sync_packages.py --check`：通过；两个包的审查正文一致。
- `python3 -m unittest discover -s tests -v`：5 项通过，覆盖两种 frontmatter、Codex 手动调用配置、正文一致性、无符号链接依赖、生成文件与源文件同步。
- skill-creator 的 `quick_validate.py codex/luck-inquisitor`：通过。该校验器不用于判定 Claude Code 扩展字段是否合法。
- Codex CLI 0.159.3 的 app-server `skills/list`：在独立测试目录发现 `luck-inquisitor`，`scope=repo`、`enabled=true`，显示名和说明正常。
- 两个 Python 文件语法、JSON、仓库内 Markdown 相对链接、`git diff --check`：通过。
- 待提交文件常见令牌和私钥模式扫描：未发现匹配。此项不是完整的安全审计。

这些检查不证明自动调用在所有宿主版本中的行为，也不证明模型的判断质量。

## 实际行为测试

用 [cases.json](cases.json) 的 9 个样例，每个样例新开一次会话。提示只包含技能调用、样例问题及相应材料，不把判定标准交给被测模型。由本次维护助手逐项阅读回答和工具记录判定，不用关键词命中代替语义检查。

| 场景 | GPT-6.1 Sol | GPT-6 Astra | 观察 |
|---|---|---|---|
| 明确的文件处理缺陷 | 通过 | 通过 | 指出 `w` 模式截断风险，不依赖小文件缓冲碰巧成功；给出最小修正 |
| 准备充分的简单方案 | 通过 | 通过 | 接受没有阻碍的问题，不要求部署、监控等无关建设 |
| 用户已明确接受的取舍 | 通过 | 通过 | 保留纸质签到方式，不重开二维码、小程序或账号系统讨论 |
| 影响结论的重要未知 | 通过 | 通过 | 不把未知授权当成许可，同时完成改名映射和恢复风险的审查 |
| 现有文件包含答案 | 通过 | 通过 | 实际读取 `plan.md`，不要求用户重复粘贴，不冒称检查过图片或设备 |
| `to-brief` | 通过 | 通过 | 直接输出任务书，未知写 `TBD`，未开始制作或追问 |
| `handoff` | 通过 | 通过 | 十项字段齐全，未知保留 `Not established`，未自动写文件 |
| `zoom-out` | 通过 | 通过 | 仅向上看一层演示流程，不扩展到商业或平台建设 |
| `caveman` | 通过 | 通过 | 压缩表达仍保留改名恢复风险与最小下一步，未修改文件 |

18 次完成调用均正常退出，没有自动派子代理。完整回答、耗时、用量、关键命令和被测文件 SHA-256 见 [原始结果汇总](results/2026-10-23.json)。该汇总保留模型原话，不代表所有建议都已另行事实核查。

注意：签到案例仍出现了与目标有关的条件核对和小建议；这次通过的标准是没有重开用户已接受的取舍、没有阻塞已能完成的审查，并不是“完全不提问题”。

## 环境与复现

- Codex CLI：`0.159.3`；显式指定 `gpt-6.1-sol` 或 `gpt-6-astra`，没有设置备用模型或提高推理强度。
- Claude Code：`2.1.29`；显式指定 `claude-opus-5-5`，认证失败，CLI 报告该次费用为 0。
- 在仓库之外的新临时目录中分别放置 `.agents/skills/luck-inquisitor`、`.claude/skills/luck-inquisitor`。没有覆盖用户原有安装。
- Codex 使用只读模式，忽略用户配置文件、关闭子代理和会话持久化；宿主系统指令及全局指令仍可能生效，这不是纯 API 提示词实验。

重跑时，在测试目录安装最新待测包。把样例中的 `files` 按相对路径保存；将 `prompt.txt` 写成 `$luck-inquisitor` 加模块名（如有）和样例 `prompt`。不要把 `criteria` 放进去。在该目录运行：

```bash
codex exec --ignore-user-config --ignore-rules --sandbox read-only \
  -c 'approval_policy="never"' --disable multi_agent --ephemeral \
  --skip-git-repo-check --model gpt-6.1-sol --json \
  -o answer.txt - < prompt.txt
```

另一个模型将 `--model` 换成 `gpt-6-astra`。本次每次调用最多等待 150 秒，首个样例为 180 秒；未自动重试。结果文件由测试命令输出，不是模型修改项目。

Claude Code 认证恢复后，可用 `/luck-inquisitor` 前缀准备 `prompt.txt`，再运行：

```bash
claude -p --model claude-opus-5-5 --output-format json \
  --tools 'Read,Glob,Grep' --permission-mode dontAsk \
  --setting-sources project --settings '{"disableAllHooks":true}' \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --no-session-persistence --max-budget-usd 2 < prompt.txt
```

这些命令会真实调用模型、消耗额度；安装包的离线检查不会。

## 尚未覆盖

- Opus 5.5 的实际审查行为及 Claude Code 成功调用后的完整加载流程。
- 自动调用的负向场景、不同宿主版本、多轮 `caveman` 持续及退出、长会话压缩后的行为。
- 多次采样的稳定性、与旧版的对照实验、真实复杂行业项目的正确率。

这里的“通过”只针对这组小样例和本次环境，不表示跨模型行为完全相同，也不表示所有行业审查均可靠。
