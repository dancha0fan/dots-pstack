# dots-pstack

简体中文 | [English](README.en.md)

将 [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack)（`v0.15.51`）与 [`klarkxy/gemini-pstack`](https://github.com/klarkxy/gemini-pstack) 适配为 **OpenAI Dots** 原生工程工作流（v0.1）：保留 24 条工程原则与 4 级实证阶梯（`Prove It Works`），针对 Dots 的真实运行机制做了专门改造。

## 为什么专门适配 OpenAI Dots

直接把 Cursor 或 Gemini App 的技能照搬进 Dots 会水土不服，本项目针对实测确认的 Dots 机制做了 5 项核心改造：

1. **显式入口加载（不靠文件名猜测）**：Dots 不会像 Codex 那样自动读取 `AGENTS.md` 或 `INDEX.md`。入口指令 [`dots-pstack/INSTRUCTIONS.md`](dots-pstack/INSTRUCTIONS.md) 保持精简（< 8 KiB），明确要求开工先读 `INDEX.md` 和项目 `TASKS.md`，并避开 Space 单次 128 块 / 256 KiB 读取上限导致的上下文截断。
2. **按岗位路由子代理模型与推理档位**：与单模型池平台不同，Dots 派发子代理时支持显式指定可用模型和推理档位。[`dots-pstack/INDEX.md`](dots-pstack/INDEX.md) 为架构、对抗审查、调研、执行与维护分别定义了模型路由建议，同时限制单波并发数（`<= 6`）。
3. **单写者 + CAS 乐观并发**：Dots 没有跨工具全局锁。所有子代理默认只读或只写各自独立切片/分支，共享 `TASKS.md` 与交接文档唯一由主协调者写入（利用 Space 原文核对、Library 版本校验、Google Docs 版本一致性与 GitHub SHA）。
4. **防半路清盘的增量存档**：云电脑和子代理树存在不定时清理风险，不能只靠手动 `pause`。[`checkpoint.md`](dots-pstack/references/workflows/checkpoint.md) 要求每个原子子步完成后自动向外部可靠存储增量落盘。
5. **通用内核与个人扩展彻底隔离**：[`dots-pstack/`](dots-pstack/) 核心目录零私有依赖，只假设 OpenAI Dots 原生能力与官方连接器；个人私有 MCP（如记忆库、本地桥接）全部隔离在 [`examples/local-overrides.example.md`](examples/local-overrides.example.md)。

## 3 分钟快速接入

按 [`INSTALL.md`](INSTALL.md) 操作，只需两步：
1. 把 [`dots-pstack/INSTRUCTIONS.md`](dots-pstack/INSTRUCTIONS.md) 粘贴到你的 Dots 自定义指令（或固定加载页）。
2. 将 [`dots-pstack/`](dots-pstack/) 放入你的 Space、Google Drive 或工作仓库，发送 `pstack doctor` 自检连通性。

## v0.1 核心命令速查

| 命令 | 作用 | 说明文档 |
| --- | --- | --- |
| `pstack help` / `status` / `doctor` | 命令速查、只读进度查看、环境自检 | [`help-status.md`](dots-pstack/references/workflows/help-status.md) |
| `pstack bro` / `man` / `unslop` | 大白话翻译 / 无语自省纠偏 / 清理 AI 腔调 | [`communicate.md`](dots-pstack/references/workflows/communicate.md) |
| `等等` / `wait` · `干它` / `doit` | 先说清目标、做法、验收再等确认 / 事情讲清楚就直接开工 | [`sharpen.md`](dots-pstack/references/workflows/sharpen.md#step-back-or-start-等等--wait-干它--doit) |
| `pstack sharpen` / `reframe` | 打磨模糊想法成可验收指令 / 术语对齐 | [`sharpen.md`](dots-pstack/references/workflows/sharpen.md) |
| `pstack arch` / `plan` | 先定数据结构与边界，再写逻辑或路线图 | [`architect.md`](dots-pstack/references/workflows/architect.md) |
| `pstack interrogate` / `review` | 多视角对抗式代码与方案审查（只报实证） | [`interrogate.md`](dots-pstack/references/workflows/interrogate.md) |
| `pstack blast-radius` | 排查 diff 之外的下游波及面并跑代码证明 | [`blast-radius.md`](dots-pstack/references/workflows/blast-radius.md) |
| `pstack tdd` | 先写必败复现测试，再用最小改动修绿 | [`tdd.md`](dots-pstack/references/workflows/tdd.md) |
| `pstack pause` / `resume` | 原子暂停、增量防清盘存档与跨会话冷启动续接 | [`checkpoint.md`](dots-pstack/references/workflows/checkpoint.md) |

### 中文顺手别名

支持直接语音或打字触发：`等等`（`wait`）、`干它`（`doit`）、`讨论一下`（`sharpen`）、`审查` / `锐评`（`interrogate`）、`影响范围`（`blast-radius`）、`说人话`（`bro`）、`跑偏了` / `无语了`（`man`）、`去味`（`unslop`）、`先定架子`（`arch`）、`先写测试`（`tdd`）、`暂停存档` / `接着干`（`pause` / `resume`）。

## 本地校验与验收

- 静态结构与防泄漏校验：`python3 tools/validate.py`
- 单元测试：`python3 -m unittest discover -s tests -v`
- Dots 真机冷启动 4 项验收（3 正 + 1 负）：见 [`ACCEPTANCE.md`](ACCEPTANCE.md)

## 开源协议

MIT 许可证，详见 [`LICENSE`](LICENSE) 与 [`NOTICE.md`](NOTICE.md)。
