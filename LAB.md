# lab-skills

这是 [mattpocock/skills](https://github.com/mattpocock/skills) 的 fork，面向科研项目。原则：上游文件尽量不动，新能力放在新文件里，这样合并上游更新时冲突最少。

## 相比上游改了什么

新增四个 skill，在 `skills/lab/`：

| skill | 类型 | 作用 |
| --- | --- | --- |
| `setup-lab` | 用户调用 | 科研项目的启动。先走原版 setup（有 GitHub 远程就用 GitHub，没有远程才提议本地 markdown），再问记录放哪、什么算检查、哪些由你拍板（预算和重试次数不预设，到时候和你商量），写出 `docs/agents/research.md` 和 `RESEARCH_STANDARDS.md` |
| `to-protocol` | 用户调用 | `to-spec` 的科研版：假设、设计、成功/失败/不确定的判据，实验前定好 |
| `lab-notebook` | 模型调用 | 实验日志（只追加、带日期、失败也记）和结论台账（每条结论挂证据，状态由你确认） |
| `ask-lab` | 用户调用 | 科研流程的路由器 |

修改上游的 8 个文件，每处只有一两行：

- `implement`：研究项目里按 `research.md` 的检查做，并记录每次运行
- `diagnosing-bugs`：触发词加"实验结果异常"，回路手段补一句科研做法
- `domain-modeling`、`GLOSSARY-FORMAT.md`：词汇表可收符号、指标、数据集
- `ADR-FORMAT.md`：决策标准加"重做代价高"
- `research`：研究项目里笔记放进文件地图，没核对过的引用标"未核实"
- `grilling`：碰到光靠谈话难以决定的问题，提示你考虑做原型，由你决定做不做
- `prototype`：研究项目里的试跑，只是参考，不当证据，用 lab-notebook 记录

清单文件：`plugin.json` 改名为 `lab-skills` 并登记新 skill，`marketplace.json` 改名为 `lab`。版本号没动，避免合并上游时冲突。

## 科研审查不另写 skill

`code-review` 会自动读取仓库里的标准文件和 `.scratch/` 下的规格文件。把方法标准放进 `RESEARCH_STANDARDS.md`，把协议放进 `.scratch/<项目>/protocol.md`，原版 `code-review` 就能审研究。

## 文件治理

文件分三类，各有各的规矩：

| 类别 | 例子 | 规矩 |
| --- | --- | --- |
| 现状 | `GLOSSARY.md`、`lab/STATUS.md` | 只有一份，每个关口后重写 |
| 历史 | 实验日志、结论状态历史、ADR | 只追加；一个研究任务结束后写收尾记录并归档到 `.scratch/_archive/` |
| 临时 | handoff 文件、试跑分支、原始输出 | 按 `research.md` 里的保留规则处理，删除需要你批准 |

`research.md` 里有一份文件地图，规定 markdown 文件只能放哪里；Agent 不许新建 `SUMMARY.md` 这类总结文件。`lab-notebook/scripts/lab-lint.py` 在每个关口前运行，只报告不修改，检查：地图之外的文件、没被引用的旧日志、已完成未归档的任务、坏链接、没有证据或没经你确认的结论、STATUS 与台账不一致或过期。

多智能体派活（GPT、Gemini）不在这个仓库里，它依赖本机环境，放在个人的 `~/.claude/skills/delegate/`。这里的 skill 只说"另一家模型"，不写具体模型名。

## 同步上游

```
git fetch upstream
git merge upstream/main
```

冲突只可能出现在上面列的 5 个文件和两个清单文件里。

## 流程

不确定该用哪个 skill 时，输入 `/ask-lab`。完整的流程、用法、多智能体嵌入和维护说明见 [GUIDE.md](./GUIDE.md)。
