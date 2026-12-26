# Agentic RL 入门
我在美团LongCat做基座预训练&code agent----Mid-training/SFT/Agentic RL--code agent ##===================================##===================================

我从上交芯片系➡️华为诺亚实习➡️24届校招腾讯➡️美团LongCat，帮助像曾经的我一样想转行的朋友！

持续更新论文、基座技术报告。可写简历的工业级项目也会持续完善更新，把我的know how蒸馏出来

小红书看更多干货&基座打工日常：[小red](https://xhslink.com/m/2dKOxmxjYcC)

组里主要做通用工具调用和code agent ##===================================##===================================
，上海/北京的LongCat人才计划实习/校招、社招HC充沛，欢迎投递 315835497@qq.com

有任何问题、需求、想看更新方向都可以直接提issue（预训练/Mid-training/SFT/Agentic RL方向）
----
----
----
----
## 三个项目方向
本仓库目前沿着三个方向持续更新：实验可视化、Agentic RL 代码实战，以及 Agentic RL 技术论文阅读。
### 1️⃣ Agent Forge: Agent/RL Experiment Visualization
这是本仓库重点推荐的可视化项目：把两组 Agent / RL 实验的训练趋势、离线评测、工具调用成本和证据强度放进同一个交互式看板。
**[进入可视化项目](agent-forge可视化step1/)** · **[查看完整使用说明](agent-forge可视化step1/docs/USAGE.md)** · **[下载数据模板](agent-forge可视化step1/data/experiment.example.json)**
----
----
----
----
### 2️⃣ agentic-tau-rl 代码实战
一套可运行、可单测的 Agentic RL 实现，覆盖多轮 rollout、信用分配、策略优化和行为塑形，并提供从离线验证迁移到真实模型训练的完整说明。
**[进入代码实战项目](<./agentic-tau-rl代码实战/>)** · **[阅读技术报告](<./agentic-tau-rl代码实战/技术报告.html>)** · **[查看真机迁移指南](<./agentic-tau-rl代码实战/docs/MIGRATION.md>)**
----
----
----
----
### 3️⃣ Agentic RL 技术论文阅读
从基础概念、信用分配和多轮工具调用，
到 LongCat、GLM 与 Kimi 等代表性工作，持续整理 Agentic RL 论文与技术实践。
**[进入技术论文在线阅读](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/)** ##===================================##===================================
按学习顺序整理：先建立 Agentic RL 的基础和代码直觉，再进入长程任务里的信用分配、模型架构、算法接口、skill-based 方法和多轮工具调用。
- [Agentic RL入门1：基础、代码](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A81%EF%BC%9A%E5%9F%BA%E7%A1%80%E3%80%81%E4%BB%A3%E7%A0%81.html)
从trajectory、environment、reward、policyupdate  到Search-R1 等代码案例。Agentic RL 的核心目标，是把 LLM 从一个静态回答器训练成能和环境交互的决策者。
它的基本范式是：环境怎么定义,决策模型生成action怎么表示，环境返回observation，reward怎么打,最后根据任务完成情况更新policy-哪些token应该被训练。
等这些跑通之后，再进入信用分配、processreward、PRM、长程稳定训练这些进阶问题。
RAGEN--
Search-R1--https://github.com/PeterGriffinJin/Search-R1 --
Long-Horizon Interactive LLM Agents --
- [Agentic RL入门2：信用分配](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A82%EF%BC%9A%E4%BF%A1%E7%94%A8%E5%88%86%E9%85%8D.html)
credit assignment：把最终outcome reward 合理分配给中间每一步 action。解释长程多步任务中-如何把最终outcome reward 分配到中间decision steps。
这类方法包括：
同 state 下比较不同 action，例如 GiGPO / HGPO。
学 step-level progress reward，例如 SPA-RL。
学 process reward model 或 Q(s,a)，例如 AgentPRM。
用模型自身信号做 dense reward，例如 entropy、information gain。
这部分适合作为读者掌握基本 Agentic RL 之后的下一步，因为它解决的是“怎么让长程 agent 学得更精细”。
----
可以把信号理解成三层::，从最终结果一路落到具体 token：当前 GRPO-style Agentic RL 的很多工作，本质上都是在构造更好的Ai,t 
三类方法总览::为了构造 step-level advantage，当前可以把方法分成三类。它们的区别不在于最后怎么更新 policy，而在于 step-level 信号从哪里来：
【信用分配难题：：1树GiGPO--HGPO】GiGPO 问“同一个 state 下哪个动作更好”，HGPO 进一步问“在同一个 state 且历史上下文相近时，哪个动作更好”。
【信用分配难题：：2SPA-RL综合为R、AgentPRM过程的训练】Process / Progress Reward：额外训练步级scorer
【信用分配难题：：3arpo剩下M-N留给局部分叉 、IGPO】不额外训练 PRM-policy自身的 entropy / belief 变化..   IGP：如果某一轮交互让模型更容易生成正确答案，这一轮就该被奖励；如果让模型偏离正确答案，这一轮就该被惩罚。


- [Agentic RL入门3：：：：transformer 架构](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A83%EF%BC%9Atransformer%E6%9E%B6%E6%9E%84.html)
位置编码 / Attention 全家桶（MHA·MLA·DSA·NSA·SSM·MoBA）/ 归一化全家桶 / MoE / MTP / KV Cache。
- [Agentic RL入门4：Credit 错分与算法接口](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A84%EF%BC%9ACredit%20%E9%94%99%E5%88%86%E4%B8%8E%E7%AE%97%E6%B3%95%E6%8E%A5%E5%8F%A3.html)
从 credit 错分问题出发，梳理 Agentic RL 中的算法接口和关键方法。
- [Agentic RL入门5：Skill-based Agentic RL](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A85%EF%BC%9ASkill-based%20Agentic%20RL.html)
从 Skill-RM、StraTA、Maestro、Evolving-RL 到 SDAR，梳理 skill-based Agentic RL 的主线方法。
- [Agentic RL入门6：：：：多轮工具调用](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Agentic%20RL%E5%85%A5%E9%97%A86%EF%BC%9A%E5%A4%9A%E8%BD%AE%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.html)
围绕 τ-bench，串起 TARL、MT-GRPO、MUA-RL、CodeGym 和 Fission-GRPO 的多轮工具调用 RL 方法。
##
##
##
-LongCat-2.0 [如何在 5 万张国产芯片训练出 1.6T 万亿参数模型？](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/longcat-2.0/如何在%205%20万张国产芯片训练出%201.6T%20万亿参数模型？.html)
国产万亿参数模型系统工程拆解，含小红书长图切片。
##
- [GLM-5.2 长程任务的 RL 怎么做？](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/glm-5.2-longhorizon-rl/GLM-5.2%20%E9%95%BF%E7%A8%8B%E4%BB%BB%E5%8A%A1%E7%9A%84%20RL%20%E6%80%8E%E4%B9%88%E5%81%9A%EF%BC%9F.html)
拆解CompactionRL 与SAO：长轨迹压缩、跨段信用分配和 single-rollout异步训练。
##
- [Kimi-K3 为什么这么强？](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/Kimi-K3%20%E4%B8%BA%E4%BB%80%E4%B9%88%E8%BF%99%E4%B9%88%E5%BC%BA%EF%BC%9F.html)
拆解 KDA、AttnRes、Stable LatentMoE、训练配方与 Agent/Coding 推理预算。
- [Kimi K3 百万token的agentic RL怎么做？](https://xiaored5.github.io/Agentic-RL-Most-Detailed-Intro/kimi-k3-report-posttraining-xhs.html)
拆解 SFT 冷启动、百万 Token RL、跨领域 9 专家训练与 TaskSynth 蒸馏






## 本地预览
```bash
python3 -m http.server 8000
```
然后访问：
```text
http://localhost:8000
```
