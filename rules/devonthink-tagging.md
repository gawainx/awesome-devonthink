---
trigger: model_decision
description: 调用 DEVONthink MCP 创建文档、归档资料或修改记录标签前加载，规范文档体裁与技术维度的受控打标流程。
---

# DEVONthink 标签规范

在 DEVONthink 中采用 **Group / Label / Tag 三层正交分工**：

- **Group**：项目与资料容器归属，严禁将分组名或项目名重复打成 Tag。
- **Label**：工作流状态与优先级（如 `To Do`、`Done`、`Important`、`Unimportant`、`Private`、`Work`），严禁将状态词打成 Tag。
- **Tag**：**文档体裁（必选 1 个）+ 技术维度（1–3 个）**，扁平结构，每篇文档共 **2–4 个**（硬上限 5 个）。

## 执行流程（先查后打）

1. 在调用 `create_record` 写入文档或调用 `set_record_tags` 修改标签前，**必须先调用 `list_database_tags`** 获取目标数据库已有标签全集。
2. 对照已有词表挑选标签：**复用优先**；若库内已有忽略大小写相同的词，必须严格复用标准大小写形式，严禁新建大小写或连字符变体。
3. 仅当目标概念跨多篇文档且库内无近义词可复用时，才允许按下方大小写规范新增技术标签。

## 分面定义

### 1. 文档体裁（封闭词表，新建文档必选 1 个）

统一采用英文 **Title Case**，严禁自造其他体裁词或混用中英文/简繁体裁标签：

| 体裁 Tag | 适用场景 |
| :--- | :--- |
| `Design` | 需求澄清、架构与方案设计文档 |
| `Plan` | 开发计划、执行计划、验证计划 |
| `Research` | 技术调研与分析报告 |
| `Postmortem` | 会话复盘、故障与性能复盘报告 |
| `Experiment` | 评测、压测、实验结果记录 |
| `Handover` | 交接文档、项目接手说明 |
| `Reference` | 归档的原始参考资料、论文、外部文档 |

### 2. 技术维度（1–3 个，扁平结构）

围绕以下四个正交维度按需组合，粒度停留在跨项目可复用的稳定技术概念层：

- **模型与架构**：如 `DeepSeek`、`Qwen`、`Kimi`、`VLM`、`MoE`、`TTS`、`IndexTTS`、`LoRA`
- **框架与系统**：如 `vLLM`、`vLLM-Omni`、`SGLang`、`Kubernetes`、`Envoy`、`FlashQLA`、`NIM`、`MaaS`
- **硬件与算力**：如 `NVIDIA`、`H100`、`RTX-5090`、`Ascend`（仅在结论强依赖特定硬件时标注，避免泛打 `GPU`）
- **核心技术主题**：如 `KV-Cache`、`Prefill`、`Attention`、`Profiling`、`Benchmark`、`MFU`、`Beam-Search`、`Kernel`、`Capacity-Planning`、`Deployment`、`Architecture`

## 大小写与命名规范

1. **专有名词与缩写**：严格采用官方标准大小写（如 `vLLM`、`SGLang`、`DeepSeek`、`Qwen`、`NVIDIA`、`Kubernetes`、`GPU`、`LLM`、`MoE`、`LoRA`）。
2. **通用技术术语**：统一 **Title Case**，多词用连字符 `-` 连接（如 `KV-Cache`、`Beam-Search`、`Capacity-Planning`、`Benchmark`、`Profiling`），禁止全小写英文词、空格或下划线。

## 负面清单（严禁作为 Tag）

- 文件名与扩展名（如 `router.py`、`SKILL.md`、`config.yaml`）
- 代码标识符（函数名、类名、变量名、`snake_case` 符号）
- 路径、URL、IP、主机名或代码标点符号
- 日期（`2026-12-25`）、需求 ID（`r001`）、纯数字或 commit hash
- 所属分组名、项目名，或已由 Label 承担的状态词（如 `已作废`、`Done`、`To Do`）
