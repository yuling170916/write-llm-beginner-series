# 大模型初学者系列写作 Skill

`write-llm-beginner-series` 是一个面向中文初学者的大模型知识写作 Skill，用于策划、撰写、续写和审校“从零读懂大模型”系列文章。

它把七篇已经验证过的课程结构、99条逐篇权威来源、扁平化视觉规范和发布前检查流程封装为可复用工作流，可用于公众号长文、Markdown文章以及带配图的Word发布稿。

## 能做什么

- 为零基础读者解释大模型概念、术语、架构、训练、应用和安全
- 按七篇课程地图生成单篇文章或继续完整系列
- 统一“先讲直觉，再给定义，最后说明边界”的表达方式
- 规划二维扁平化主题插画、彩色流程图、循环图和知识链
- 使用正文 `[n]` 编号与文末原始来源建立可追溯引用
- 审查术语未解释、模型与系统混淆、引用遗漏和发布结构缺口
- 在需要时配合 `imagegen` 与 `documents` Skill 生成插画和Word发布稿

## 七篇课程

| 篇章 | 主题 | 读者最终应理解 |
| --- | --- | --- |
| 01 | 认识大模型 | 发展路线、下一个Token预测、规模与基本边界 |
| 02 | 常见名词 | Token、参数、上下文、采样、RAG、工具与Agent |
| 03 | 工作原理与架构 | Transformer、Attention、Decoder Block、Prefill与Decode |
| 04 | 大模型如何训练 | 数据治理、预训练、反向传播、分布式训练与后训练 |
| 05 | 大模型的应用 | Copilot、RAG、Agent、行业应用与场景选择 |
| 06 | 能力边界、安全与未来 | 幻觉、提示注入、纵深防御、治理与未来路线 |
| 07 | 实战附录 | Prompt、最小RAG、受控Agent、评测与上线检查 |

完整的学习目标、必讲章节、常见误解和推荐图示见 [`references/curriculum.md`](references/curriculum.md)。

## 项目结构

```text
write-llm-beginner-series/
├── SKILL.md                         # Skill触发条件与执行工作流
├── agents/
│   └── openai.yaml                 # Codex界面名称与默认提示词
├── references/
│   ├── curriculum.md               # 七篇课程地图与跨篇概念口径
│   ├── editorial-style.md          # 公众号叙事、引用、配色和视觉规范
│   └── source-library.md           # 逐篇来源库，共99条原始或官方链接
└── scripts/
    └── validate_article.py         # Markdown/纯文本文章审计工具
```

## 安装

克隆仓库后，把整个目录复制到 Codex Skills 目录：

```bash
git clone https://github.com/yuling170916/write-llm-beginner-series.git
cp -R write-llm-beginner-series "${CODEX_HOME:-$HOME/.codex}/skills/"
```

重新启动或刷新 Codex 后即可调用。

## 使用示例

显式调用 Skill：

```text
使用 $write-llm-beginner-series，给初学者写第04篇《大模型是如何训练出来的》，
输出微信公众号文章，加入扁平化插画、彩色训练流程图、正文引用和文末知识链。
```

继续系列：

```text
使用 $write-llm-beginner-series，继承前文口径，继续写“能力边界、安全与未来”。
```

审校现有文章：

```text
使用 $write-llm-beginner-series 检查这篇大模型文章是否适合零基础读者，
重点检查术语解释、技术边界、引用编号、视觉缺口和公众号发布结构。
```

## 默认文章标准

- 以一句“先记住这句话”建立文章主线
- 使用6—10个递进章节，不连续堆叠未解释术语
- 默认规划2幅主题插画和6—8幅解释图
- 使用统一的海军蓝、蓝、青绿、紫、琥珀和珊瑚配色
- 把模型、外部知识、工具、权限和产品体验分层解释
- 关键技术主张使用原始论文、研究机构、标准组织或法规正文
- 结尾包含常见误解、系列衔接、参考资料和知识链

详细规范见 [`references/editorial-style.md`](references/editorial-style.md)。

## 文章验证

审计Markdown或纯文本文章：

```bash
python3 scripts/validate_article.py article.md
```

严格模式会把警告也视为失败：

```bash
python3 scripts/validate_article.py article.md --strict
```

输出JSON报告：

```bash
python3 scripts/validate_article.py article.md --json
```

审计内容包括：

- 主标题与章节数量
- 核心摘要、结语、能力边界和知识链
- 正文引用编号与文末条目的对应关系
- 来源编号连续性、重复编号和链接缺失
- 图片、Mermaid或配图占位符数量
- TODO、内部工具引用和本机路径泄露

验证脚本只依赖 Python 标准库。

## 来源与时效性

[`references/source-library.md`](references/source-library.md) 保存的是研究起点，而不是无需复核的静态结论。涉及当前模型、产品能力、法规、标准、安全清单和行业数据时，应重新核对最新版本与发布日期。

## 发布边界

Skill 默认只创建本地草稿和文件。上传GitHub、发布公众号或发送到其他外部服务前，必须取得用户明确确认。

## 许可证

本仓库当前未附带开源许可证。在仓库所有者明确添加许可证前，保留所有权利。

