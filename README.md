# luck-inquisitor

`luck-inquisitor` 是一个需要手动调用的跨领域方案盲区审查技能，提供 Claude Code 和 Codex 两个独立安装包，共用相同的核心指令。

它适合在你已经有一个大致成形的方案、草稿、流程、APP、文案、视觉方向、prompt 或另一个 skill 时使用。它不假装自己是所有行业专家，也不替你赢过本行专家；它的目标是把你从“我不知道自己不知道什么”，推进到“我知道目标行业的基本检查点是什么”。

不绑定模型名称，也不设置推理强度。模型由 Claude Code 或 Codex 选择。包格式兼容与模型审查效果是两回事，已执行的检查和限制见 [测试记录](tests/RESULTS.md)。

## 仓库结构

```text
.
├── README.md
├── SOURCES.md
├── claude/luck-inquisitor/     # Claude Code 安装包，同时作为核心指令源文件
│   ├── SKILL.md
│   └── 使用说明.md
├── codex/luck-inquisitor/      # Codex 安装包，正文与 Claude Code 相同
│   ├── SKILL.md
│   ├── 使用说明.md
│   └── agents/openai.yaml
├── scripts/sync_packages.py   # 同步正文与使用说明，不参与运行
└── tests/                    # 包检查、审查样例与测试记录
```

按平台安装对应的整个 `luck-inquisitor` 文件夹。两个包都能独立使用，不依赖仓库中的脚本或另一个包。

## 安装到 Claude Code

在仓库根目录执行。下面的首次安装命令遇到已有安装会停止，避免覆盖你自己改过的版本：

```bash
python3 -c 'from pathlib import Path; import shutil; shutil.copytree("claude/luck-inquisitor", Path.home()/".claude/skills/luck-inquisitor")'
```

安装后，命令名来自目录名，所以它的手动召唤命令是：

```text
/luck-inquisitor
```

## 安装到 Codex

在仓库根目录执行：

```bash
python3 -c 'from pathlib import Path; import shutil; shutil.copytree("codex/luck-inquisitor", Path.home()/".agents/skills/luck-inquisitor")'
```

手动调用：

```text
$luck-inquisitor 审一下这个方案的盲区。
```

也可以在 Codex 技能选择器中明确选中它。未出现时重新启动会话。项目内安装则分别放到项目的 `.claude/skills/luck-inquisitor` 或 `.agents/skills/luck-inquisitor`。

更新已有安装前，先备份并比较本地改动，再把对应包内文件复制到原位置；不要把新文件夹再次套进旧文件夹中。同一平台只保留一个有效安装位置，避免同名技能重复出现。

参考规范：[Claude Code Skills](https://code.claude.com/docs/en/skills)、[Codex Skills](https://learn.chatgpt.com/docs/build-skills)。

## 为什么它不会自动冒出来

Claude Code 的 `SKILL.md` 保留：

```yaml
disable-model-invocation: true
```

Codex 的 `agents/openai.yaml` 使用：

```yaml
policy:
  allow_implicit_invocation: false
```

Claude Code 请把 `/luck-inquisitor` 放在消息开头；Codex 用 `$luck-inquisitor` 或技能选择器。仅在自然语言里提到名称，不作为可靠的加载方式。后文示例使用 Claude Code 写法，Codex 将前缀换成 `$luck-inquisitor` 即可。

## 主审查模式怎么用

最常见用法：

```text
/luck-inquisitor 审一下这个方案的盲区：
这里贴你的方案……
```

或：

```text
$luck-inquisitor 看看这个 APP 方案有哪些外行容易漏掉的问题。
```

它会做的事：

- 判断这个方案真正卷入了哪些领域。
- 找最可能影响目标成败的盲区。
- 区分致命问题、重要问题、可以知情放过的小问题。
- 区分补丁级问题和换代级问题。
- 判断哪些能靠测试、命令、标准、资料或对照验证。
- 标出哪些属于审美、手感、法律、健康、金钱安全等需要交还给用户或专业人士的部分。
- 给一条“够到目标行业基准线”的路径，而不是只扔缺陷清单。

它不会做的事：

- 不替你做最终价值判断。
- 不把所有审查工具都上一遍来显得完整。
- 不默认派子代理。
- 不把相似产品或现成轮子当成唯一标准答案。
- 不假装能在高风险安全、法律、医疗、财务问题上直接下结论。

## 输出节奏

先给最影响结果的几条，完成你已经要求的审查深度，不在每一条之后反复询问是否继续。

先查对话、文件和可用的只读资料。只有缺失信息会实质改变结论或建议、又无法查到时，才问一个关键问题；不依赖答案的部分继续完成。轻微不确定之处可以说明假设后继续，重要未知不能当作已确认。

没有发现阻碍目标的问题时，可以直接给出这个结论，并说明检查范围和证据限制。不会为凑齐严重程度分类而编造缺陷。已经确认的取舍，除非有新证据，否则不再反复追问。

普通审查允许读取相关材料，不自动授权改文件、付费调用或对外发布；用户已经授权的后续工作，不需要因技能规则再次确认。

陌生行业词第一次出现时，应该顺手给一句中文白话解释。

## 四个内部召唤模块

这四个模块都在同一个 skill 里，但都需要显式召唤。普通盲区审查不会自动切进这些模式。

| 模块 | 什么时候用 | 召唤示例 |
|---|---|---|
| `zoom-out` | 你感觉卡在局部细节里，怕漏掉全局关系。 | `/luck-inquisitor zoom-out 看全局` |
| `caveman` | 你嫌输出啰嗦，要极限压缩。 | `/luck-inquisitor caveman，进入超压缩模式` |
| `to-brief` | 你已经聊清楚了，要把内容交给 Codex、Claude 或别人执行。 | `/luck-inquisitor to-brief，把刚才聊清的收成任务书` |
| `handoff` | 你要跨窗口、换会话、交给子代理，怕上下文丢。 | `/luck-inquisitor handoff，做一份上下文快照` |

## `zoom-out`：看全局

`zoom-out` 的作用是让 skill 从当前细节里退一步，把这一块放回整个系统里看。

适合这些情况：

- 你已经围着某个按钮、页面、流程、文案句子、技术选型转太久。
- 你怀疑这个局部改动会影响别的模块。
- 你想知道“这块在整个系统里到底承担什么角色”。
- 你怕自己只修了眼前问题，却漏了上游目标或下游后果。

它会重点看：

- 这一块在系统里的位置。
- 它依赖什么。
- 谁依赖它。
- 它会制造哪些相邻风险。
- 放回全局后，原本的局部判断是否还成立。
- 是否已经偏离最初目标。

示例：

```text
/luck-inquisitor zoom-out 看全局：
我现在只在改注册页的文案，但怕它影响整个转化流程。
```

不适合让它做的事：

- 不要让它画一张无边无际的系统地图。
- 不要让它把所有可能相关的领域都铺开。
- 它仍然要受当前目标约束，够用就停。

## `caveman`：闭嘴只给干货

`caveman` 是超压缩输出模式。它会砍掉铺垫、客套、过渡和排场，只留下判断、理由、下一步。

适合这些情况：

- 你已经知道背景，不想再听解释。
- 你只要结论和行动项。
- 你在快速比较多个方案。
- 你觉得当前输出太长，已经影响判断。

召唤：

```text
/luck-inquisitor caveman，进入超压缩模式
```

退出：

```text
退出 caveman
```

或：

```text
normal mode
```

压缩后仍必须保留：

- 精确术语。
- 关键警告。
- 不可逆操作确认。
- 不确定性标签。
- 必要 caveat。
- 陌生术语第一次出现时的中文白话解释。

示例：

```text
/luck-inquisitor caveman 审这个方案，只给致命问题和下一步。
```

注意：`caveman` 不是“删掉风险提示”。如果涉及法律、健康、金钱、人身安全、不可逆操作或重大不确定性，它仍然要说清楚。

## `to-brief`：转任务书

`to-brief` 会把当前对话里已经聊清楚的内容，整理成一份可执行任务书，交给 Codex、Claude、子代理或另一个执行方。

适合这些情况：

- 你和模型已经讨论完方向，准备交给执行者做。
- 你要把长对话压成一份清晰任务单。
- 你要跨工具协作，比如“Claude 审查，Codex 落盘”。
- 你要避免执行者重新问一堆已经聊过的问题。

召唤：

```text
/luck-inquisitor to-brief，把刚才聊清的收成任务书。
```

它应该包含：

- 目标。
- 背景。
- 当前已确认决策。
- 范围。
- 不做什么。
- 约束。
- 交付物。
- 验收标准。
- 待确认项。
- 建议执行顺序。

它不应该做：

- 不继续访谈。
- 不脑补没定的决定。
- 不把未知写成已确认。
- 不发布 issue。
- 不把任务书写成宣传稿。

没有定下来的地方要写 `TBD`。

示例：

```text
/luck-inquisitor to-brief
把我们刚才定下的 luck-inquisitor README 修订需求整理成任务书，交给 Codex 执行。
```

## `handoff`：防丢上下文

`handoff` 会把当前会话里不能丢的东西，锁成一份强制字段快照，方便换窗口、换会话、交给子代理或隔天继续。

适合这些情况：

- 当前对话太长，怕压缩后丢关键约束。
- 你要开新窗口继续做。
- 你要把任务交给另一个模型或子代理。
- 你要记录哪些决定不要再反复讨论。

召唤：

```text
/luck-inquisitor handoff，做一份上下文快照。
```

默认行为：

- 只在聊天里输出。
- 不自动落盘。
- 只有你明确说“保存到文件”或“落盘”，才写文件。

快照必须包含：

- 当前目标。
- 当前状态。
- 已确认决策。
- 已知情砍掉的取舍。
- 硬约束。
- 已发现问题。
- 待办。
- 相关文件。
- 下一步建议。
- 不要重开的旧结论。

如果某个字段还没聊清，必须写 `Not established`，不能悄悄省略。

示例：

```text
/luck-inquisitor handoff
我要换到新窗口继续，把别丢的上下文锁一下。
```

如果以后你单独安装了一个叫 `handoff` 的 skill，可以把这里的内部模块改名成 `context-handoff`，避免召唤名冲突。

## 子代理怎么用

默认不派子代理。轻量审查单跑就够。

只有你明确要求时，才派多双独立眼：

```text
/luck-inquisitor 并派子代理并行审：
一个查行业标准，一个红队，一个找现成轮子。
```

子代理的定位：

- 是独立视角。
- 不是裁判。
- 不是并行施工队。
- 结论可能互相打架。
- 最终仍然由你判断哪些是知情取舍，哪些是真漏。

## 什么时候用 luck-inquisitor，什么时候用 grill

用 `grill-with-project-docs`：

- 方案还没定型。
- 你要逼清目标、约束、口径。
- 你要对齐项目文档。
- 你要被拷问“这个方案到底成立不成立”。

用 `luck-inquisitor`：

- 方案已经大致定了。
- 你怕自己作为跨领域用户漏掉行业盲区。
- 你要知道目标领域的基本检查点。
- 你要路径，不只是缺陷清单。

两者是平级入口。`luck-inquisitor` 不复制、不调用、不依赖、不重造 `grill-with-project-docs`。

## 借鉴说明

所有借鉴和取舍都写在 [SOURCES.md](SOURCES.md)。

简要说：

- Claude 官方文档提供 skill 包结构和 `disable-model-invocation` 用法。
- mattpocock/skills 提供 `zoom-out`、`caveman`、`to-prd`、`handoff` 的意图参考。
- psenger/ai-agent-skills 提供 design-critique 种子问句和 handoff 结构化快照思路。
- superpowers 提供独立上下文/子代理视角参考。
- wdkns/wdkns-skills 提供子代理显式触发约束参考。
- agent-review-panel 看过但不采纳，因为固定多角色辩论太重。
- 六条护栏、自适应引擎、诚实切分、找现成轮子/给路径、补丁级/换代级、grill 边界、四模块进 runtime 的决定来自用户设计。

## 维护与验证

修改 `claude/luck-inquisitor/SKILL.md` 或其使用说明后，同步 Codex 包：

```bash
python3 scripts/sync_packages.py
python3 scripts/sync_packages.py --check
python3 -m pip install -r tests/requirements.txt
python3 -m unittest discover -s tests -v
```

同步脚本只去掉 Claude Code 专用的 frontmatter 字段，保留完全相同的审查正文。Codex 的 `agents/openai.yaml` 单独维护。包检查不能代替行为测试，样例与判定标准见 [cases.json](tests/cases.json)，执行方法和结果见 [测试记录](tests/RESULTS.md)。

不要把 Claude Code 的 `disable-model-invocation` 字段直接拿给 Codex 或 claude.ai 上传校验器；它属于 Claude Code 扩展。本仓库的 Claude 包面向 Claude Code，不声称可直接上传 claude.ai。

## 远端

GitHub 仓库：

[luckdvr/luck-inquisitor](https://github.com/luckdvr/luck-inquisitor)
