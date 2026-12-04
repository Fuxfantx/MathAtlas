# MathAtlas

[English](README.md) | **简体中文**

[![License: MIT-0](https://img.shields.io/badge/License-MIT--0-blue.svg)](LICENSE)
[![Lean 4](https://img.shields.io/badge/Lean-4-8a2be2.svg)](https://lean-lang.org/)
[![Status: research atlas](https://img.shields.io/badge/status-research%20atlas-orange.svg)](#状态与可信度)

[English](README.md) | **简体中文**

**一份面向三套大型 Lean 4 仓库的数学技术导航与记忆图谱。** 它记录每套仓库里有什么数学技术、
这些技术叫什么、能做什么、去哪里找，使后续任务可以从一张地图开始，而不是从冷读开始。

MathAtlas 是研究性资料，不是证明检查器，不替代源仓库，也不对其中陈述的定理作独立背书。

## 图谱内容

| 区域 | 源仓库 | 本图谱补充什么 |
|---|---|---|
| **GRH-compact** | [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) | 所声称的 GRH 证明主线、`src/New` 逐模块地图、`src/Lib` 支撑地图、Lean 惯用法与复用指南。 |
| **OpenAI/math** | [`openai/math`](https://github.com/openai/math) | 248 条 `lean/docs/NNN.md` scope note 的目录、按学科整理的技术综述、Lean 库结构与复用指南。 |
| **P vs NP fleet** | [`open-goat/pequalnp-proofs`](https://github.com/open-goat/pequalnp-proofs) | 路线图、38 类技术分类、21 个案例研究、术语表、`Outside` 索引、证明系统/证明族表、42 条 claim 审计，以及原始逐文件索引。 |
| **跨仓库技术卡** | 上述三者 | 55 张技术卡，含“是什么 / 在哪里 / 回忆提示”。 |
| **回忆材料** | 上述三者 | 闪卡、快速索引与自测题。 |

## 快速开始

1. 先读 [`CORE.md`](CORE.md) —— 一页式回忆骨架。
2. 再读 [`READY.md`](READY.md) —— 就绪简报与三套仓库各一段的摘要。
3. 按路线进入：
   - **GRH：** [`grh/00-architecture.md`](grh/00-architecture.md) → [`grh/01-new-proof.md`](grh/01-new-proof.md) → [`grh/02-lib-map.md`](grh/02-lib-map.md)。
   - **OpenAI/math：** [`oai/00-overview.md`](oai/00-overview.md) → [`oai/01-catalog.md`](oai/01-catalog.md) → [`oai/02-techniques.md`](oai/02-techniques.md)。
   - **P vs NP：** [`pnp/00-overview.md`](pnp/00-overview.md) → [`pnp/03-route-map.md`](pnp/03-route-map.md) → [`pnp/01-proof-techniques.md`](pnp/01-proof-techniques.md)。
4. 记得技术名但忘了仓库时，查 [`techniques/index.md`](techniques/index.md)；需要自测时，用
   [`recall/flashcards.md`](recall/flashcards.md)。

## 来源与固定提交

本图谱固定到具体提交，使计数与行号引用可复现。

| 仓库 | 研究的提交 | 提交日期 |
|---|---|---|
| `lsernau/grh-lean` | `72fead102f663d5c7a407964a13dc0cf9d977207` | 2026-11-25 |
| `openai/math` | `3344da59991ed94f9ba711217b29c1d760badfa6` | 2026-11-24 |
| `open-goat/pequalnp-proofs` | `f323a947b8230bdb62d1f5561cd5b7c98eafe642` | 2026-11-27 |

引用约定、源仓库目录约定与派生数据见 [`sources.md`](sources.md)；计数与路径审计见
[`AUDIT.md`](AUDIT.md)。

## 仓库结构

```text
MathAtlas/
├── README.md                 英文首页
├── README_zh.md              本文件
├── LICENSE                   MIT No Attribution（MIT-0）
├── CITATION.cff              引用元数据
├── CHANGELOG.md              版本记录
├── CONTRIBUTING.md           纠错与贡献指南
├── CODE_OF_CONDUCT.md        社区行为准则
├── CORE.md                   密集回忆骨架
├── READY.md                  一页式就绪简报
├── AUDIT.md                  路径、计数、声明审计
├── progress.md               20 轮构建的研究日志
├── fleet-playbook.md         P vs NP Desk 的现场笔记
├── sources.md                链接、提交与引用约定
├── grh/                      GRH-compact：架构、证明地图、库地图
├── oai/                      OpenAI/math：概览、目录、技术、Lean 结构
├── pnp/                      P vs NP：概览、技术、路线图、案例
├── techniques/               跨仓库技术卡
├── recall/                   闪卡、快速索引、自测
├── Makefile                  `make check`
├── scripts/check_links.py    本地链接、JSON、旧仓库名检查
└── .github/                  CI、issue 与 PR 模板
```

两个最大的文件是生成的索引：

- `pnp/lean-inventory.json` —— 18,610 个 Lean 文件的逐文件大小、行数、import 与特征计数。
- `pnp/theorem-catalog.json` —— docstring 与 13,808 条 `Outside` 定理陈述。

它们被有意提交，以便在不克隆源仓库的情况下审计本图谱。

## 状态与可信度

- **GRH-compact** 声称证明了所有 Dirichlet L-函数的 GRH。按该项目在固定提交上的说明，Lean
  接受这些文件；但本图谱只记录“论证是什么”，不独立验证该定理。
- **OpenAI/math** 是异构集合。在固定提交上，`formalization.yaml` 标注
  `review.status: unchecked`、`automation: agent`、`scope: partial`；许多条目形式化的是支撑性
  估计，而不是标题结果。
- **pequalnp-proofs** 是由单文件 Lean 引理组成的 fleet。一个合并文件只表示其精确陈述通过了
  检查器，不表示一条路线已经闭合；该仓库也明确不声称 P vs NP 已经解决。

本图谱是**导航与识别工具**。它不重放源证明，也不替代源仓库中的检查器。涉及关键结论时，请沿
引用找到文件与行号，再到固定提交的源仓库核对。

### 本图谱使用的标签

| 标签 | 含义 |
|---|---|
| **源仓库已检查** | 在固定提交上，源仓库的检查器接受了带有该精确陈述的文件。这只说明该文件，不说明路线已闭合，也不是独立验证。 |
| **源仓库声称** | 源项目或其文档这样声称；MathAtlas 只做转述，不独立确认其数学内容。 |
| **图谱摘要** | 本图谱基于阅读所引文件写成的导航性摘要；可能不完整或有误，以源仓库为准。 |
| **开放 / 计划** | 在固定提交上尚未检查，或明确标为计划、猜想、建议路线。 |

## 文档纪律

- 所有文档使用 UTF-8、LF 换行；不使用 BOM。
- 不写入 PowerShell 代码页造成的 mojibake；示例中需要 Unicode 字符时，优先写码点或使用正确的
  UTF-8 文本。
- 不使用空的待办标记、空白段落或未说明的尖括号文本。
- 措辞保持防御性：区分“源仓库声称 / Lean 检查通过 / 本图谱摘要 / 尚待验证”，避免把计划、
  猜想或 docstring 写成已证明定理。
- 本地检查：`python3 scripts/check_links.py`，或 `make check`。

## 引用

在学术或技术工作中使用 MathAtlas 时，请通过 [`CITATION.cff`](CITATION.cff) 引用。底层结果请引用
原始项目及上表所列提交。

## 贡献

欢迎纠错、报告坏链、补充技术卡。请先读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。核心规则很简单：
每条新的事实性陈述都应带仓库、文件路径，并尽可能带行号或声明锚点。

## 许可证

MathAtlas 以 **MIT No Attribution（MIT-0）** 发布，详见 [`LICENSE`](LICENSE)。你可以使用、修改和
再分发本图谱，无需署名；署名会被感谢，但不是要求。

源仓库保留各自的许可证与引用要求。本许可证覆盖本图谱的文本与派生索引（作为对源仓库的描述），
不重新许可上游 Lean 源码、引文或第三方材料。若有疑问，请遵循上游仓库的许可证与
[`sources.md`](sources.md) 中的引用约定。
