# 七篇来源库

## 使用说明

本文件保存原系列采用的来源路径和逐篇编号建议。写作时只读取对应篇章，并执行以下规则：

1. 把这些链接作为研究起点，不要假设网页内容永远不变。
2. 涉及法规、标准、安全清单、产品能力或最新模型时，联网核对当前版本、发布日期和适用范围。
3. 正文编号按实际首次出现顺序重排；删除未在正文使用的来源。
4. 优先引用论文原文、官方研究页面、标准组织和法规正文。
5. 不用来源证明它没有直接支持的结论；推断必须明确标注为推断。

## 目录

1. 第01篇：认识大模型
2. 第02篇：常见名词
3. 第03篇：工作原理与架构
4. 第04篇：训练
5. 第05篇：应用
6. 第06篇：边界、安全与未来
7. 第07篇：实战附录

## 第01篇：认识大模型

1. [Long Short-Term Memory（1997）](https://doi.org/10.1162/neco.1997.9.8.1735) — LSTM与长时间间隔信息学习。
2. [Sequence to Sequence Learning with Neural Networks（2014）](https://arxiv.org/abs/1409.3215) — 多层LSTM的序列到序列学习。
3. [Neural Machine Translation by Jointly Learning to Align and Translate（2014）](https://arxiv.org/abs/1409.0473) — 生成时动态对齐相关输入的Attention路线。
4. [Attention Is All You Need（2017）](https://arxiv.org/abs/1706.03762) — Transformer核心架构。
5. [SentencePiece（2018）](https://aclanthology.org/D18-2012/) — 语言无关的子词切分。
6. [Improving Language Understanding by Generative Pre-Training（2018）](https://openai.com/index/language-unsupervised/) — 生成式预训练与下游微调。
7. [BERT: Pre-training of Deep Bidirectional Transformers（2018）](https://research.google/pubs/bert-pre-training-of-deep-bidirectional-transformers-for-language-understanding/) — 双向Transformer预训练表示。
8. [Scaling Laws for Neural Language Models（2020）](https://openai.com/index/scaling-laws-for-neural-language-models/) — 模型、数据、计算和Loss的经验关系。
9. [Language Models are Few-Shot Learners（2020）](https://openai.com/index/language-models-are-few-shot-learners/) — GPT-3与上下文学习。
10. [Training Language Models to Follow Instructions with Human Feedback（2022）](https://arxiv.org/abs/2203.02155) — 人工示范、偏好反馈与指令遵循。
11. [Introducing ChatGPT（2022）](https://openai.com/index/chatgpt/) — ChatGPT官方发布、训练概述和局限。
12. [NIST Generative Artificial Intelligence Profile（2024）](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — 生成式AI风险与管理方法。

## 第02篇：常见名词

1. [SentencePiece（2018）](https://aclanthology.org/D18-2012/) — Tokenizer和子词切分。
2. [Efficient Estimation of Word Representations in Vector Space（2013）](https://arxiv.org/abs/1301.3781) — 连续词向量表示。
3. [Attention Is All You Need（2017）](https://arxiv.org/abs/1706.03762) — Transformer和Self-Attention。
4. [Improving Language Understanding by Generative Pre-Training（2018）](https://openai.com/index/language-unsupervised/) — 预训练与微调。
5. [Language Models are Few-Shot Learners（2020）](https://arxiv.org/abs/2005.14165) — 参数规模、上下文学习与提示示例。
6. [Scaling Laws for Neural Language Models（2020）](https://arxiv.org/abs/2001.08361) — 参数、数据和训练计算。
7. [Training Language Models to Follow Instructions with Human Feedback（2022）](https://arxiv.org/abs/2203.02155) — SFT、奖励模型与RLHF。
8. [The Curious Case of Neural Text Degeneration（2019）](https://arxiv.org/abs/1904.09751) — Nucleus / Top-P Sampling。
9. [Dense Passage Retrieval for Open-Domain Question Answering（2020）](https://arxiv.org/abs/2004.04906) — 稠密向量检索。
10. [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks（2020）](https://arxiv.org/abs/2005.11401) — RAG与非参数记忆。
11. [ReAct: Synergizing Reasoning and Acting in Language Models（2022）](https://arxiv.org/abs/2210.03629) — 推理与行动交错的Agent模式。
12. [Toolformer（2023）](https://arxiv.org/abs/2302.04761) — 学习调用API及利用返回结果。
13. [Learning Transferable Visual Models From Natural Language Supervision（2021）](https://arxiv.org/abs/2103.00020) — CLIP和跨模态表示。
14. [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers（2022）](https://arxiv.org/abs/2210.17323) — 训练后低比特量化。
15. [NIST AI 600-1（2024）](https://doi.org/10.6028/NIST.AI.600-1) — Confabulation等生成式AI风险术语。

## 第03篇：工作原理与架构

1. [SentencePiece（2018）](https://aclanthology.org/D18-2012/) — 子词切分和编号。
2. [A Neural Probabilistic Language Model（2003）](https://www.jmlr.org/papers/v3/bengio03a.html) — 分布式词表示与序列概率学习。
3. [Attention Is All You Need（2017）](https://arxiv.org/abs/1706.03762) — Transformer、缩放点积注意力、多头注意力与位置编码。
4. [BERT（2018）](https://arxiv.org/abs/1810.04805) — Encoder-only双向预训练。
5. [T5（2019）](https://arxiv.org/abs/1910.10683) — Encoder–Decoder与统一Text-to-Text路线。
6. [Language Models are Few-Shot Learners（2020）](https://arxiv.org/abs/2005.14165) — Decoder-only自回归模型与上下文学习。
7. [Layer Normalization（2016）](https://arxiv.org/abs/1607.06450) — 层归一化。
8. [RoFormer（2021）](https://arxiv.org/abs/2104.09864) — Rotary Position Embedding。
9. [LLaMA（2023）](https://arxiv.org/abs/2302.13971) — RMSNorm、SwiGLU与RoPE的Decoder-only实现。
10. [Scaling Laws for Neural Language Models（2020）](https://arxiv.org/abs/2001.08361) — 模型、数据、计算与Loss。
11. [Adam（2014）](https://arxiv.org/abs/1412.6980) — 自适应梯度优化。
12. [FlashAttention（2022）](https://arxiv.org/abs/2205.14135) — IO感知的精确注意力计算。
13. [PagedAttention / vLLM（2023）](https://arxiv.org/abs/2309.06180) — 分页式KV Cache管理。
14. [Switch Transformers（2021）](https://arxiv.org/abs/2101.03961) — 稀疏激活专家混合。
15. [The Curious Case of Neural Text Degeneration（2019）](https://arxiv.org/abs/1904.09751) — Nucleus Sampling。
16. [Training Language Models to Follow Instructions with Human Feedback（2022）](https://arxiv.org/abs/2203.02155) — 指令对齐流程。

## 第04篇：训练

1. [SentencePiece（2018）](https://aclanthology.org/D18-2012/) — Tokenizer训练。
2. [T5 / C4（2019）](https://arxiv.org/abs/1910.10683) — C4语料、预训练和迁移实验。
3. [Deduplicating Training Data Makes Language Models Better（2021）](https://arxiv.org/abs/2107.06499) — 去重、记忆、效率和评测污染。
4. [Language Models are Few-Shot Learners（2020）](https://arxiv.org/abs/2005.14165) — 大规模自回归预训练。
5. [Adam（2014）](https://arxiv.org/abs/1412.6980) — 优化器更新。
6. [Scaling Laws for Neural Language Models（2020）](https://arxiv.org/abs/2001.08361) — 规模规律。
7. [Training Compute-Optimal Large Language Models（2022）](https://arxiv.org/abs/2203.15556) — 固定计算预算下模型与Token配比。
8. [Megatron-LM（2019）](https://arxiv.org/abs/1909.08053) — 层内模型并行。
9. [ZeRO（2019）](https://arxiv.org/abs/1910.02054) — 优化器状态、梯度和参数分片。
10. [InstructGPT / RLHF（2022）](https://arxiv.org/abs/2203.02155) — SFT、偏好排序、奖励模型和RLHF。
11. [LoRA（2021）](https://arxiv.org/abs/2106.09685) — 低秩适配。
12. [QLoRA（2023）](https://arxiv.org/abs/2305.14314) — 4-bit量化底座与LoRA。
13. [Direct Preference Optimization（2023）](https://arxiv.org/abs/2305.18290) — 直接使用偏好对优化。

## 第05篇：应用

1. [Language Models are Few-Shot Learners（2020）](https://arxiv.org/abs/2005.14165) — 通用语言任务与上下文学习。
2. [Evaluating Large Language Models Trained on Code（2021）](https://arxiv.org/abs/2107.03374) — Codex与代码功能正确性。
3. [Retrieval-Augmented Generation（2020）](https://arxiv.org/abs/2005.11401) — 参数记忆与可检索记忆结合。
4. [Dense Passage Retrieval（2020）](https://arxiv.org/abs/2004.04906) — 双编码器段落检索。
5. [ReAct（2022）](https://arxiv.org/abs/2210.03629) — 推理与环境动作交错。
6. [Toolformer（2023）](https://arxiv.org/abs/2302.04761) — API调用时机、参数与返回结果。
7. [SWE-bench（2023）](https://arxiv.org/abs/2310.06770) — 真实代码仓库问题与测试评测。
8. [CLIP（2021）](https://arxiv.org/abs/2103.00020) — 图文对比预训练与多模态迁移。
9. [Large Language Models Encode Clinical Knowledge（2023）](https://www.nature.com/articles/s41586-023-06291-2) — MultiMedQA、Med-PaLM与临床评测。
10. [BloombergGPT（2023）](https://arxiv.org/abs/2303.17564) — 金融领域数据、训练与评测。
11. [LegalBench（2023）](https://arxiv.org/abs/2308.11462) — 多类型法律推理基准与专业协作。
12. [Generative Agents（2023）](https://arxiv.org/abs/2304.03442) — 记忆、反思与计划组成的Agent架构。
13. [GPTs are GPTs（2023）](https://arxiv.org/abs/2303.10130) — LLM及软件对工作任务的潜在影响。
14. [Holistic Evaluation of Language Models（2022）](https://arxiv.org/abs/2211.09110) — 多场景、多指标整体评测。

## 第06篇：边界、安全与未来

1. [TruthfulQA（2021）](https://arxiv.org/abs/2109.07958) — 模型模仿常见错误观念的真实性评测。
2. [GPT-4 Technical Report（2023）](https://arxiv.org/abs/2303.08774) — 能力、局限和安全评测示例。
3. [On the Opportunities and Risks of Foundation Models（2021）](https://arxiv.org/abs/2108.07258) — 基础模型的技术、应用和社会风险。
4. [Extracting Training Data from Large Language Models（2020）](https://arxiv.org/abs/2012.07805) — 训练样本恢复风险。
5. [Indirect Prompt Injection（2023）](https://arxiv.org/abs/2302.12173) — 间接提示注入攻击。
6. [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) — 大模型应用安全风险与缓解方向；使用前核对最新版本。
7. [NIST Generative AI Profile（2024）](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — 跨生命周期风险管理。
8. [Regulation (EU) 2024/1689 - AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32024R1689) — 欧盟AI法规正文；写作时核对当前适用时间线。
9. [Holistic Evaluation of Language Models（2022）](https://arxiv.org/abs/2211.09110) — 多场景、多指标评测。
10. [Constitutional AI（2022）](https://arxiv.org/abs/2212.08073) — 原则、自我修订与AI反馈。
11. [InstructGPT（2022）](https://arxiv.org/abs/2203.02155) — SFT、偏好排序与RLHF。
12. [Phi-3 Technical Report（2024）](https://arxiv.org/abs/2404.14219) — 手机级本地小模型路线。
13. [Qwen2.5-Omni Technical Report（2025）](https://arxiv.org/abs/2503.20215) — 端到端多模态理解与流式生成。
14. [The Era of 1-bit LLMs（2024）](https://arxiv.org/abs/2402.17764) — BitNet b1.58低比特路线。
15. [A Survey on Large Language Model based Autonomous Agents（2023）](https://arxiv.org/abs/2308.11432) — Agent构造、应用、评测与挑战。

## 第07篇：实战附录

1. [Language Models are Few-Shot Learners（2020）](https://arxiv.org/abs/2005.14165) — 自然语言指令和上下文示例。
2. [Chain-of-Thought Prompting（2022）](https://arxiv.org/abs/2201.11903) — 中间步骤示例与复杂推理任务。
3. [Self-Consistency（2022）](https://arxiv.org/abs/2203.11171) — 多路径采样与一致答案选择。
4. [Large Language Models Are Human-Level Prompt Engineers（2022）](https://arxiv.org/abs/2211.01910) — 自动提示工程APE。
5. [DSPy（2023）](https://arxiv.org/abs/2310.03714) — 按指标优化语言模型流水线。
6. [Dense Passage Retrieval（2020）](https://arxiv.org/abs/2004.04906) — 双编码器密集检索。
7. [Retrieval-Augmented Generation（2020）](https://arxiv.org/abs/2005.11401) — 可检索非参数记忆与生成结合。
8. [RAGAS（2023）](https://arxiv.org/abs/2309.15217) — 无参考RAG评测框架。
9. [ReAct（2022）](https://arxiv.org/abs/2210.03629) — 推理与动作循环。
10. [Toolformer（2023）](https://arxiv.org/abs/2302.04761) — 学习调用API。
11. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena（2023）](https://arxiv.org/abs/2306.05685) — 模型评审及位置、冗长和自我偏好。
12. [Holistic Evaluation of Language Models（2022）](https://arxiv.org/abs/2211.09110) — 多场景、多指标和透明记录。
13. [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) — 应用安全检查；使用前核对最新版本。
14. [NIST Generative AI Profile（2024）](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — 生成式AI跨生命周期风险管理。

