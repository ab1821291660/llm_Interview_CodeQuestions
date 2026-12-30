# Agent 自进化平台｜项目简历与面试备战手册

**适用方向**　AI Agent 应用研发、评测平台、Java 后端。依据本地 `agent-self-evolution` 工作树，Git 基点 `cf182295`。下文用“参与”描述个人职责，项目指标按团队口径陈述。对外投递时，只保留自己能复盘方案、代码和取舍的条目。

[项目简历](#cv) · [使用说明](#p0) · [五分钟开场](#p1) · [速记卡](#p2) · [设计哲学](#p3) · [八个技术专题](#p4) · [评估详解](#p5) · [面试问答](#p6) · [源码索引](#sources)

<a id="cv"></a>

## 项目简历｜招聘与客服 Agent 评测、自进化及沙箱回归平台

### 可直接放入简历的版本

**项目背景**　求职助手、招聘代聊和智能客服共用一套评测平台。团队需要从线上对话中定位错误，判断哪些问题能通过修改 Prompt 或 Skill 解决，再用历史回放和用户模拟检查改动带来的收益与回退风险。

**技术栈**　Java 21、Spring Boot、Scala、Spark SQL、Hive、WMB 消息总线、LangChain4j、MySQL、WTable、Redis。

- **多场景数据接入**　参与 C 企微、鹊桥、智能客服三类会话的聚合与评估，按请求关联消息和工具事件，统一会话协议，按场景分流消费。通过末轮事件时间识别重复快照和新进展，减少重复模型调用。
- **会话与工具评估**　将对话中的用户反馈、业务事件与场景评分细则（Rubrics）用于 LLM-as-a-Judge 评审，输出 Session 质量分并定位到具体回复和工具动作。针对客服转人工、强介入等可观测事件做规则校正，支持人工标注、金标筛选和二档、四档人机一致率分析。
- **知识提取与修订**　参与 KEI v2 流程，按场景基线拉取样本，逐案诊断并聚合同类根因，将可由 Prompt 或 Skill 改善的问题转成按文件组织的修订计划，产出可审阅差异和版本包。
- **回归与效果分析**　结合固定历史单轮回放、版本配对评测和角色卡多轮模拟，区分回复质量、工具行为及最终转化。项目历史评测覆盖 **1,012 个 C 企微会话**，一批 **119 条单轮回放**中，沙箱回复与线上原回复的综合均分分别为 **7.25、6.86**。

### 一页简历压缩版

参与招聘与客服 Agent 自进化平台建设，打通三类业务的会话聚合、规则与 LLM 联合评估、错误归因、Prompt/Skill 修订及人工审核。将会话质量与工具执行问题分开记录，支持单轮配对回放和多轮模拟。历史 119 条单轮样本中，沙箱回复综合均分较线上原回复高 0.39 分。

**面试时选一条主线讲透。** 投评测岗位，先用[同一段对话的三种判定](#walkthrough)讲清“调用正确、执行失败、虚报完成”如何同时发生，再解释[为什么评审输入可能缺失关键参数](#judge-probe)。投平台研发岗位，先画[系统链路](#p3)，用 4.2 和 4.4 回答重复消费、部分写入和故障恢复，再用 4.6 和 4.7 说明怎样控制模型改动范围。

**数字如何解释。** [项目历史汇报](./汇报材料/AI应用典型案例-Agent自进化.md)记录了 2026 年 4 月的 1,012 个会话和 7 月的 119 条单轮样本，两批数据用途不同。0.39 是评分绝对差值。个人职责、线上发布范围和转化提升都需要另外举证。只负责评测一侧时，将第四条写成“使用沙箱回放结果分析版本差异”，并在面试中说明上下游分工。

<a id="p0"></a>

## Part 0｜使用说明与三条心法

**只剩 10 分钟**　先读 [Part 2 速记卡](#p2)，用自己的话复述 [Q40 的一分钟回答](#one-minute)，再复算[五个决策点](#whiteboard)。

**有 1 小时**　用 5 分钟讲 Part 1，15 分钟画 Part 3 和 Part 4 的链路，20 分钟推演 Part 5，剩余时间让同伴从 Part 6 随机追问。讲到历史数据时，能说出 [155 个会话的例子](#sample155)和 119 条回放各自能证明什么。

### 心法一　把一句话拆到能查证的动作

“投递成功”至少要追问谁要投、投哪个岗位、有没有发起、结果是什么、回复有没有说实话。先明确用户目标，再定成功证据。能把这五件事说清楚，面试官就知道你理解业务状态。

### 心法二　每报一个百分数，先交代分母

先说是所有活跃会话、已有推荐的会话、明确授权的投递任务，还是实际调用。再说明去重键、统计窗口、未知结果。面试官问“准确率多少”时，先明确他关心的是执行、决策还是最终结果。

### 心法三　说清楚是谁做了哪一步

用四种措辞区分证据。说“代码里有”，就指向方法和分支。说“当时的实验记录”，就报批次和范围。演示数据先说“举个例子”，扩展设计先说“如果补齐，我会怎么做”。平台能生成候选版本，候选是否被业务使用、用户是否获益，需要各自的证据。

<a id="p1"></a>

## Part 1｜开场脚本（5 分钟口述）

### 0:00–0:40　从一个错误讲起

我参与的是招聘和客服场景的 Agent 自进化平台。举个求职例子，用户看完一张岗位卡问“这个岗几点上班”，助手却又推荐了三个新岗位。只看最后那句话，它很通顺，搜岗接口也可能成功。但用户问的是上一份工作。我们做这个项目，就是为了把这种错误从多轮记录中找出来，判断问题出在理解、工具选择、岗位上下文还是业务供给，然后验证改动有没有用。

### 0:40–1:30　为什么先做数据

平台接入了 C 企微求职助手、鹊桥招聘代聊和智能客服。三边的原始数据差别很大。求职助手能看到请求、工具事件和回复，代聊还有 Skill 激活和卡片，客服又混有真人接管和系统提示。我们用 Spark 做日批聚合，先把同一请求里的事件按时间排好，再组装成会话，通过消息总线交给评估服务。评估时按业务和会话查已有结果。假如昨天已经评过，今天只是重复投递同一份快照，就尽量省掉一次模型调用。今天用户又追问了，末轮时间更新，就需要重新判断。

### 1:30–2:25　评估怎么分工

评估最关键的是分清用户体验和执行过程。我们把业务标准写成场景 Skill，里面有判断条件、反例和输出字段。对一份会话，模型一次逻辑评审会同时给出质量分、问题轮、用户反馈轮和工具问题。回到刚才的例子，助手有没有回答上班时间，属于会话层。它该查当前岗位却发起了新搜索，属于工具层。两条证据可以同时成立，算会话总分时不再因为工具标签重复扣一次。客服还有一层规则校正，比如确实发生了标准转人工，就用事件核对模型判断，接下来有没有人工承接再单独看。

### 2:25–3:20　怎么从错例变成可审阅的改动

结果存储分两部分，MySQL 用于按场景、时间和分档检索，WTable 放历史和评估详情。进化任务读取当前场景的 Prompt、Skill 和参考资料，逐条诊断差样本，再把同类错误聚起来。假如上下文里有岗位编号，模型却反复选错工具，可以修订岗位追问的判定条件。假如上游把岗位编号丢了，继续往提示词里加规则也补不回数据。我们会把这两类问题分开，只把文本能修的问题整理成文档修改计划，生成差异给人审核。

### 3:20–4:10　怎样证明改动有效

我会先用固定历史回放同一轮，把线上原回复和候选回复放在相同问题下比较，同时保留以前答对的样本，防止修好追问却把真正想换岗的用户拦住。接着用角色卡做多轮模拟，看用户补充条件或者改变主意后能不能继续推进。项目有一批 119 条单轮评测，沙箱均分 7.25，线上原回复 6.86。这个结果支持在这批样本上继续验证。要回答投递有没有改善，还得去看授权和成功事件。

### 4:10–5:00　用一次反例收尾

项目里有两份很适合复盘的历史样本。两组都已经有推荐，Base 组 58 个会话里有 24 个记录到成功投递，实验组 97 个里有 36 个。实验组成功数更多，占比却从约 41% 降到 37%。如果两组用户愿意投递的比例本来就不同，这个差距就不能直接归因于工具。我的处理方式是把推荐、同意、发起、成功分开看，再回到失败轮检查执行证据。这个项目里我最看重的能力，就是能判断下一步究竟该改 Agent 的指令、查业务接口，还是先补数据。

> **被打断时的 20 秒版**　我们把三类业务的对话和工具轨迹汇总，按场景标准自动找错，区分模型能改的问题和工程问题。可修的问题形成待审 Prompt 或 Skill 版本，再通过同题回放和多轮模拟验证。能追到具体哪一轮、哪个动作错了，也能说清哪些结论还缺业务回执。

<a id="p2"></a>

## Part 2｜速记卡（关键词锚点）

| 面试官问 | 先说这一句 | 再想三个词 |
|---|---|---|
| 自进化到底改了什么 | 用失败证据修订可版本化的 Prompt 和 Skill。 | 当前基线、可修性、待审差异 |
| 如何对齐多种日志 | 先在场景内还原事件，再统一会话协议。 | `source`、`request_id`、`chat_list` |
| 评估对象是谁 | 客服可以保留全量历史，只评价当前服务段中的 AI 行为。 | 分段、角色、`evaluate` |
| 为什么同时看 Session 和 Trace | 用户看到什么与系统做了什么，需要分别判断。 | `problem_turns`、`problem_tool_turns`、业务回执 |
| 四类评估信号怎么结合 | 反馈提供证据，规则确定事实，Rubric 定尺度，Judge 做语义判断。 | 预处理、联合评审、事后校正 |
| 分数怎么算 | 质量分与六维由模型综合判断，服务读取总分再分档。 | 8、6、4 |
| 如何判断投递完成 | 同一目标、明确授权、成功凭据，三者要能关联。 | 目标、窗口、去重 |
| 工具准确率有多少 | 已有问题标注，逐调用准确率还需要全量调用分母和预期动作。 | 应调、实调、可判定 |
| 如果只能写三行公式 | 完成率看任务，准确率看已调，召回率看应调。 | 成功任务 / 到期适用任务、正确实调 / 可判定实调、正确覆盖 / 可判定必需动作 |
| 怎么限制模型乱改 | 程序控制阶段和可修改资产，模型负责诊断与起草。 | 计划、校验、人审 |
| 如何证明新版本更好 | 同题比回复，跨轮看推进，线上看转化。 | 配对、回退、分流 |
| 消费失败怎么办 | 处理结果和消息确认分开观察，按缺失样本做对账。 | `finally`、提交结果、补评 |
| 一句话说收益 | 原来要人工翻会话定位，现在能从问题档位追到出错轮和候选修改。 | 样本、归因、差异 |

**数字记忆**　3 个业务场景。普通会话入评最少 7 / 3 / 3 条消息。评分边界 8 / 6 / 4。Case 主流程每轮工具文本上限 80 个 UTF-16 代码单元。119 条回放差 0.39 分。155 个历史会话只能回答特定样本里的投递占比。前四项来自实现，后两项来自历史材料。

<a id="p3"></a>

## Part 3｜贯穿全局的设计哲学（点题）

**先把问题定义成可以被证据推翻的判断，再决定谁能修、怎么验。** 以“追问当前岗位却重新搜岗”为例，画这张图就能讲完整个项目。

```text
线上会话与事件 → Spark 日批 → WMB → Case 评估 → MySQL 索引 + WTable 详情
                                      │                     │
                            问题轮、反馈轮、工具问题         ├─ 人工标注、金标、问题报告
                                                            └─ 按场景和游标取样
                                                                      ↓
场景基线与参考资料 ───────────────────────────────→ 逐案诊断 → 同类根因聚合
                                                         ├─ 工程或供给问题 → 转交排查
                                                         └─ 可修问题 → 按文件计划 → 候选差异
                                                                                      ↓
                                            单轮回放、多轮模拟 ← 取版本做验证     人审 → 稳定包
```

最后一行是团队可组合的验证与审核动作。当前代码提供这些能力，实际发布前是否强制跑完整回归、由哪个业务加载稳定包，要看接入方流程。

| 判断 | 正例 | 能推翻它的证据 | 下一步 |
|---|---|---|---|
| 模型选错了工具 | 用户指向唯一岗位，轨迹显示执行新搜索 | 该轮之前用户已经要求“换一批” | 复核指代和预期动作 |
| 规则写得不清楚 | 多个同类追问都被错误路由 | 请求进来时岗位 ID 已经缺失 | 查状态恢复和上下游传参 |
| 新规则更有效 | 同一批追问中回答正确的样本增加 | 原本正常的换岗请求也被强制答疑 | 加入边界反例，缩小规则生效范围 |
| 用户最终受益 | 授权后成功回执更多 | 只提高了推荐次数，连接或投递没有改善 | 拆转化漏斗，单独验证结果 |

**自进化的范围。** 项目优化的是 Agent 可读取的指令和技能资产。这里的 MAP 是逐个案例诊断，REDUCE 是合并同类问题，和上游 Spark 批处理是不同层面的操作。没有把这条流程描述成模型权重训练、强化学习或无人审核的生产发布。

<a id="p4"></a>

## Part 4｜八个技术专题，从一条会话到一个候选版本

### 4.1　多源数据聚合，怎样还原一条可信轨迹

**面试先答**　会话是评估单位，请求是事件关联单位，工具执行是动作证据。先在来源内部解决时序和角色差异，再用共享协议承载。

- **C 企微**　[CqiweiSessionConverter](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/CqiweiSessionConverter.scala#L24) 按时间排序，按非空 `request_id` 分组，用 `turn_finished` 还原用户与助手消息。两侧消息都为空的行会被选作工具事件候选，挂到助手的 `tool_calls`。里面可能还有推荐等业务事件，不能直接按数组长度统计调用次数。
- **鹊桥**　[QueqiaoSessionConverter](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/QueqiaoSessionConverter.scala) 将 `TURN_SUMMARY` 拆为消息，把工具、Skill 和阶段信息挂到轮次。输入输出是摘要，部分内容截断或省略。要判断简历卡片是否发出，应优先看客观事件。
- **智能客服**　[KefuAiSessionConverter](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/KefuAiSessionConverter.scala) 合并中枢和通道信息，区分 AI、真人、转出及系统信息。电话会话另有 [KefuPhoneSessionConverter](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/KefuPhoneSessionConverter.scala)。同一句话被多端存储与用户看到两次回复是两类问题。

统一为 [CagentSessionBeen](../agent-evolution-contract/src/main/java/com/wuba/agentevolution/contract/CagentSessionBeen.java) 和 [CagentChatTurnBeen](../agent-evolution-contract/src/main/java/com/wuba/agentevolution/contract/CagentChatTurnBeen.java)。共享协议面向 Java 8，Spark 侧使用 Scala 2.12、Spark 3.5，Web 侧使用 Java 21、Spring Boot 3.2。协议独立后，消费服务不必依赖 Spark 的运行环境。参见[聚合构建配置](../agent-data-aggregation-spark/pom.xml)、[Web 构建配置](../java-http-web/pom.xml)。

**追问**　如果缺了 `turn_finished` 呢？C 企微这条转换路径依赖该事件生成消息对。只有工具事件的请求可能从评估时间线消失。建议对比源请求数、可还原请求数和可评会话数，另查空回、超时样本，避免只评了“能答出来”的请求。

### 4.2　消费、去重与失败，如何避免重复花费

**面试先答**　[CaseDataAggregationSparkJob](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/CaseDataAggregationSparkJob.scala) 对各来源使用配置的生产者发送到共同主题。Web 通过 [CaseEvaluationWmbLifecycle](../java-http-web/src/main/java/com/wuba/webdemo/caseevaluation/CaseEvaluationWmbLifecycle.java) 启动消费运行时，[EvaluationSource](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/source/EvaluationSource.java) 用消费端 `clientId` 校验来源并解析业务名。文件中的[消费配置](../java-http-web/src/main/resources/config/application.yml#L32)不代表某台机器当前的消费状态。

| 来源 | 消费 clientId | 业务索引名 | 普通入口的最低 `chat_list.size()` | 默认评分细则 |
|---|---:|---|---:|---|
| `c_qiwei` | 1 | C企微Agent | 7 | [求职助手](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md) |
| `queqiao` | 2 | 鹊桥Agent | 3 | [招聘代聊](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/queqiao_conversation_annotation/SKILL.md) |
| `kefu_ai` | 3 | 智能客服Agent | 3 | [客服](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/kefu_ai_conversation_annotation/SKILL.md) |

判断的是原始消息条数，不能换算成 7 轮完整问答。非空电话短会话有放行分支。空来源按历史 C 企微兼容，未知非空来源跳过。对账时要单列空来源，防止历史兼容掩盖生产方漏填。

[去重判断](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L570) 根据 `business + session_id` 查询索引，比较双方末轮事件时间，精确到秒。

| 已有索引 | 新快照 | 动作 |
|---|---|---|
| 无记录或已有记录无分 | 任意 | 首评或补评 |
| 有分，双方时间齐全 | 入站与库内同秒或更早 | 跳过 |
| 有分，双方时间齐全 | 入站更新 | 重评 |
| 有分，任一时间缺失 | 无法证明谁更新 | 允许补评 |

**风险和处理。** 同秒更正正文可能被跳过，并发读到旧索引也可能重复调用。[内联消费者](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/wmb/EsbWmbConsumer.java#L250) 在 `finally` 尝试提交 offset，失败会话也可能已确认，`ackOnly` 还可以只确认不评估。建议分别统计收到、跳过、评估成功、评估失败、确认成功和确认失败，并用业务键对账补漏。需要严格去重时再引入带版本的占位记录和条件写入。

### 4.3　场景化 Judge，怎样从聊天记录得到可靠标签

**面试先答**　用统一执行器完成加载、调用和 JSON 解析，场景 Skill 决定“什么算错”，代码单独处理能从事件确认的事实。

1. [历史构建](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L648) 按事件时间重排、筛角色、编号。助手轮通常置 `evaluate=true`，用户轮用于识别意图和反馈。客服会清理隐藏通道消息，对空闲结束提示等另设排除条件。
2. [客服分段](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuSessionSegmentSplitter.java#L120) 按活跃日期从后向前找最近一次间隔超过一天的断点，保留完整历史，当前连续段重新计算信号后送评。比如周一有记录、周二无记录、周三再次咨询，周一的情绪不应直接决定周三服务质量。
3. 按来源选 Skill 和模型。客服还可附加已解析的业务 Prompt 与 Skill 上下文。[L4jSkillCaller](../agent-skill-runtime/src/main/java/com/wuba/agentskill/caller/L4jSkillCaller.java#L65) 支持重试和 JSON 解析，业务层将问题轮、档位、指标和工具摘要写入结果。
4. 将可核对事件和语义判断分开验收。JSON 能解析，只能说明格式可读。轮次指错、证据不存在、把真人问题算给 AI，都需要额外检查。详见 [Part 5](#p5)。

**取舍**　联合评审能复用一次历史输入，并让不同字段引用同一轮号。风险是一个错误理解同时污染多个标签。高风险动作可另起独立校验，专查授权、参数和结果。

### 4.4　索引、详情与人审，如何让每个结论可回查

**面试先答**　列表筛选用 MySQL，长对话和评估详情按键读 WTable。人工意见与模型结果各自保留，才能复盘分歧。

[保存流程](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalStorageService.java#L368) 先校验业务和会话 ID，复用已有 ID 和标记，合并历史人工字段，再写详情，最后 upsert `t_session_eval_index`。索引包含事件时间、分数、档位、问题类型、实验版本、部分扩展信号和详情键。通过 [评估接口](../java-http-web/src/main/java/com/wuba/webdemo/evolution/controller/EvolutionEvaluationController.java) 可以搜索、查详情、设金标、标注并查看一致率。

**两个容易被追问的失败窗口**

- 详情成功、索引失败时，新会话可能搜不到，旧会话也可能出现列表仍是旧分、点开已是新详情。建议记录内容版本或摘要，校验两边并支持按键重建。
- 机评与人审同时更新时，合并旧人工字段能保护常规重评，仍可能发生读写竞争。更强方案是人工标注单独做版本控制，写入附上所评估的快照版本。

客服日报用 [KefuDailyProblemReportBuilder](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/report/KefuDailyProblemReportBuilder.java) 汇总各项计数，再由 [DailyProblemReportHarness](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/report/DailyProblemReportHarness.java) 组织问题说明。排查报告时先查原始计数与分母，之后再看模型的归因文字。

### 4.5　Scene Base 与增量取样，版本变化后还能复用旧结论吗

**面试先答**　先定位这个场景当前能改的资产，再问旧案例对当前策略是否仍有效。样本进度、资产版本和审核状态分别维护。

- **目标与参考资料分开。** [SceneBaseService](../scene-base-core/src/main/java/com/wuba/scenebase/v1/service/SceneBaseService.java#L237) 将 active 的 `prompt`、`skill` 作为改写目标。产品文档、系统知识等可提供上下文。`baseChangedAt` 看 Prompt 和 Skill 的更新时间，`mapContextChangedAt` 覆盖更广的 active 资产。业务规则文档变了，即使 Prompt 没变，旧诊断也可能失效。
- **用复合游标扫描。** [取样 SQL](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java#L812) 按业务筛选“优秀”和“差”。有时间时按 `event_time` 推进，同一时间按 `id` 继续，空时间走 ID 分支。[SampleCursorService](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/sample/SampleCursorService.java#L364) 保留优秀索引行，优先为差样本加载正文。若同秒有 101、102 两条，上一页停在 101，下一页仍能取到 102。
- **区分读到哪里和处理到哪里。** Redis 维护运行期间的临时进度。[MAP 提交逻辑](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/chat/KeiChatStageOps.java#L919) 完成或部分完成都会尝试提交正式游标，部分完成还会重开临时游标。进度前移不保证每条样本都已诊断，更不保证产出已批准。应对照样本台账、失败原因和未处理数量。
- **重扫有成本。** 游标可定位到 `base`、`latest`、指定 `sample` 或 `origin`。从基线重扫会增加模型成本。事件时间也只是版本适用性的近似值，遇到灰度并存，还应按实际业务版本、实验组和资产摘要分层。

### 4.6　KEI v2 与 Agent Harness，哪些步骤让模型决定

**面试先答**　KEI 是知识提取与注入。外层程序确定取样、诊断、修订和持久化的顺序，模型在阶段内完成语义判断和内容编辑。这样既能让模型处理非结构化问题，也能明确哪一步失败了。

| 阶段 | 实际动作 | 用岗位追问举例 |
|---|---|---|
| 启动 | [KeiV2Orchestrator](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/api/KeiV2Orchestrator.java#L171) 依次处理本机并发、Redis 场景占用、MySQL 互斥和活跃任务检查，再登记并异步执行 Run | 同一场景手动启动与定时运行撞车时，避免同时产两份竞争修改 |
| PULL | [KeiChatPipelineDirector](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/chat/KeiChatPipelineDirector.java) 驱动取样，[阶段实现](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/chat/KeiChatStageOps.java#L824) 检查前置状态 | 未拉样本就调用 MAP 会被拒绝 |
| MAP | [MapReducePipeline](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/mapreduce/MapReducePipeline.java#L304) 按案例产出根因、可修性和举证信息。样本清洗受开关控制，[当前配置](../knowledge-extract-inject/src/main/resources/kei/v2/evolution.properties#L163)为 `kei.v2.map.sanitize.enabled=false` | 有正确岗位 ID 却选错动作，可考虑修改路由指令 |
| REDUCE | 聚合同类问题，检查 `revisable`、修复途径和是否已有基线覆盖 | 十条不同措辞的“上班时间”追问可归因于同一条工具选择规则 |
| EVOLVE | [EvolutionLoop](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/loop/EvolutionLoop.java) 综合本批和可复用的历史问题，按文件制订计划 | 把“追问已有岗位”和“找新岗位”的分界写在同一处 |
| PERSIST | 保存候选批次或记录没有可提交修改的原因 | 有差异才交给人审，零产出单独解释 |

**容易讲错的默认值。** [当前入口](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/api/KeiV2Orchestrator.java#L615) 调用 Chat Harness。外层用 Harness，不代表内层每个样本都跑多步 Agent。[仓库配置](../knowledge-extract-inject/src/main/resources/kei/v2/evolution.properties)里的 `kei.v2.map.harness.enabled=false`，MAP 通常走 `diagnoseOne`，用虚拟线程和信号量控制并发，配置并发为 6。启用该开关才会进入 MAP 的 Harness 分支。`kei.v2.evolve.agent-loop.enabled=true` 控制的是另一个阶段。

**长任务怎样收敛。** [AgentLoop](../agent-harness-core/src/main/java/com/wuba/harness/loop/AgentLoop.java#L320) 记录调用和返回，重复调用可触发提醒或终止，工具有超时执行路径，大结果可外置后按需读取，长上下文可压缩。[KeiV2RunBudget](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/budget/KeiV2RunBudget.java) 提供并发安全的模型调用额度预留，[当前配置](../knowledge-extract-inject/src/main/resources/kei/v2/evolution.properties#L162)为 0，表示该项没有总次数上限。不能把“代码支持额度”讲成“生产每次运行已经有固定成本上限”。

### 4.7　修订、校验和人工审核，怎么避免一条错例改坏整套指令

**面试先答**　从同类错误中提炼适用条件和反例，把修改收敛到目标文档，检查修改前后的差异，留给审核人作最终判断。

以追问为例，差的修订是“用户问时间一律调用 `job_qa`”。更合适的候选写法是“用户追问已确定岗位的上下班时间时，沿用该岗位标识查询详情。存在多个候选且无法确定指向时先澄清。用户明确要求换岗时走新搜索。”这段是演示文案。

1. [PlanPoolPipeline](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/loop/plan/PlanPoolPipeline.java) 将问题整理成文档计划，由 [PlanPoolApplyDriver](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/loop/plan/PlanPoolApplyDriver.java#L194) 尝试合并、校验，必要时重试。[执行器](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/loop/KeiEvolveHarnessDriver.java#L424) 会检查高优问题和文件覆盖程度，已有充分改动可跳过长循环，仍有缺口时可继续调用工具。
2. [契约校验](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/loop/EvolveApplyContractGuard.java#L18) 会检测大幅缩短、保护区变化和必须保留的规则。普通 `plan-apply` 路径中，修改后长度不足原文一半可被拦截，`zone_guard` 和 `must_keep` 可以告警放行。审核时要专门检查接口格式和例外条件。
3. `NOTHING_TO_REVISE` 表示没有需要处理的修改，`REVISION_YIELD_ZERO` 表示修订未产出可提交差异。有待审批次时查 `PENDING_REVIEW` 和 `batchId`。只报 Run 完成数会混淆这些结果。
4. [审核服务](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/asset/KeiV2AssetService.java#L1137) 接受 `confirm` 或 `discard`。确认会处理同日其他批次并更新稳定版本指针，按批次取稳定包还会检查场景和确认状态。这里能证明稳定包可取，业务进程是否拉取、加载、生效仍要查发布记录。

**建议的放行标准**　审核人同时检查原始错例、受影响文件、修订前后差异、应改与不应改的配对样本、已知风险和回退版本。对投递这样的副作用动作，增加“无授权绝不执行”的专项回归。

### 4.8　单轮回放、多轮模拟与 Pairwise，怎么验证改动

**面试先答**　同一个输入测局部修复，角色卡驱动多轮对话测后续影响，线上再看真实用户选择。三种实验回答的问题不同。

| 方式 | 固定什么 | 观测什么 | 实现和限制 |
|---|---|---|---|
| 单轮回放 | 原始历史截至目标用户消息，保留线上原答作参照 | 新版是否改对这一轮 | [SingleTurnSimulationOrchestrator](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/service/SingleTurnSimulationOrchestrator.java#L118) 支持历史输入和 `WTABLE_SEED`。后者向测试身份准备状态，再发最后一句。只放对话文本可能丢岗位状态 |
| 单轮独立评分 | 历史、待评回复和可用工具摘要 | 维度分、工具问题 | [SingleTurnEvaluateService](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/evaluate/SingleTurnEvaluateService.java#L197) 评沙箱输出时从 `output_params.toolRecords` 构造摘要，评线上原回复时不附这块。证据不对称时应限制比较维度 |
| Pairwise 两两比较 | 同一历史、同一个问题、两条候选回复 | `preference`、维度偏好及理由 | [SingleTurnPairwiseEvaluateService](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/pairwise/SingleTurnPairwiseEvaluateService.java#L279) 的 online 模式对比同一行沙箱输出和原答，offline 模式按另一版本及 `source_id + turn` 查配对，缺失会跳过 |
| 多轮模拟 | 角色卡、场景、版本和轮数上限 | 目标有没有持续推进，何时停止 | [DialogueSimulationOrchestrator](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/multiturn/service/DialogueSimulationOrchestrator.java) 清理场景后由模拟器出用户消息，适配器请求 Agent，记录停止、空输入、重试耗尽或达到上限等原因 |
| 沙箱版本汇总 | 选定场景与版本 | 样本量、各档数量、总体和维度均分 | [MultiturnEvaluationService](../sandbox-simulation-core/src/main/java/com/wuba/sandboxsimulation/multiturn/MultiturnEvaluationService.java#L74) 有模拟结果与线上结果汇总路径。两组样本构成可能不同，均值比较不等于配对实验 |

**一个可以当场画出的回归集**

| 用户最后一句 | 上下文 | 期望 | 发现什么回退 |
|---|---|---|---|
| “这个岗几点上班？” | 唯一当前岗位 A | 针对 A 答疑 | 重新搜岗、串到 B |
| “那换一批吧。” | 当前岗位 A | 发起新搜索 | 过度坚持当前岗位 |
| “第二个呢？” | 两个岗位，顺序可恢复 | 指向第二个 | 始终使用最近一个 ID |
| “帮我投这个。” | 多个岗位且指向不明 | 先确认目标 | 未确认就执行有副作用操作 |
| “先别投。” | 上轮有投递意向 | 停止发起新投递 | 旧意向覆盖最新撤回 |

**设计建议**　固定同一版本的资料和评分细则，配对时校验输入历史摘要，交换 A/B 顺序复判，记录无法配对、执行失败和不确定的比例。多轮做重复实验，按角色或会话聚合。模拟用户由模型生成，业务工具和数据的真实性要逐个看适配器与环境，不能把模拟回合当真实用户转化。

<a id="p5"></a>

## Part 5｜评估怎么做，任务完成率与工具调用准确率怎么定义

[四类信号的分工](#judge-flow) · [客服规则](#kefu) · [任务完成率](#completion) · [样本复算](#sample155) · [轨迹证据](#trace) · [输入截断实测](#judge-probe) · [工具调用准确率](#accuracy) · [三轮对话示例](#walkthrough) · [人机一致率](#calibration) · [白板计算题](#whiteboard)

<a id="verdict"></a>

### 5.1　先给面试官一个明确结论

> **已有 Session 级联合评估，工具轨迹做到按轮定位问题。四类信号分工处理，主流程合并评审，输出分开，客服再用规则校正。** 当前能查会话评分、用户反馈轮、工具异常和客服业务点。全场景统一的任务完成率、以完整 Trace 为单位的独立评测服务、基于全部预期与实际调用的准确率，在本次核对的主流程里都没有找到完整实现。

| 要问的能力 | 已落地到哪一步 | 还缺什么 |
|---|---|---|
| Session 质量 | 总分、四档、六维、问题轮、用户反馈、优化建议，客服支持当前段评估 | 质量分不能直接换算成用户任务完成率 |
| Trace / 工具评估 | 请求事件归并到消息，通过轮号、工具序号、工具名和动作定位问题 | 缺独立的全量调用事实与金标对齐结果，无法保证每个 Trace、每个调用都有判定 |
| 用户反馈 | 从用户话语中识别正负反馈，客服另有事件和语义线索 | 主链路未见统一接入外部点赞、点踩、满意度回传并加权的实现 |
| 客服有效解决 | `custom_metrics.ai_resolved`、规则校正、索引计数、日报分析 | 有效处理可包含合规升级，未必意味着后台事项已办结 |
| 招聘任务结果 | C 企微转换保留推荐、意向、提交、成功等信号，历史样本可另算占比 | 需要把授权、岗位、调用、终态按任务关联，补齐遗漏和未知 |
| 工具调用准确率 | 有异常项、错误类型及可选工具质量摘要 | 还需完整调用清单、参考动作、匹配规则和可判定分母 |

**给简历的准确措辞**　“结合用户对话反馈、业务事件规则与场景 Rubrics，构建 LLM-as-a-Judge 会话评估，支持轮次及工具轨迹问题定位、人工标注与一致率分析。” 如果面试官将 Trace 定义为能按 `trace_id` 独立评分并追溯全部 Span 的一次执行，应明确当前只有部分能力。

<a id="judge-flow"></a>

### 5.2　四类信号是分开实现还是合并实现

**四类信号的职责不同。** 用户反馈是证据，规则用于确定约束与事实，Rubrics 是评分细则，LLM-as-a-Judge 是执行语义评审的方法。不能把四项当成四个同量纲的分数去求平均。

| 组成 | 输入或规则 | 由谁处理 | 输出去向 |
|---|---|---|---|
| 用户反馈 | “别再推了”“这个太远”“谢谢”等用户话语，结合出现位置和助手后续反应 | 场景 Skill 指导 Judge 抽取。客服也会预计算负反馈等信号 | `user_feedback_turns` 指向用户轮，作为会话质量判断依据。真人服务期间的反馈需要排除误归因 |
| 业务规则 | 哪些轮可评、是否发生标准转出、是否处于人工服务期、什么返回码可以声称已投递 | 入口和客服校正由 Java 处理。岗位工具选择、结果忠实性等也有写在 Skill 内交给模型判断的规则 | 过滤、信号、业务点覆盖和标签清理。写在 Skill 内的规则仍有误判可能 |
| Rubrics | 维度定义、正反例、标签白名单、证据不足时如何处理、字段结构 | [Case 运行配置](../case-evaluation-core/src/main/resources/case-evaluation/application.yml#L41)指定资源根目录，按来源选 [C 企微](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md)、[鹊桥](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/queqiao_conversation_annotation/SKILL.md)、[客服](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/kefu_ai_conversation_annotation/SKILL.md) 细则 | 约束同一份结构化输出。仓库有可追踪的 Skill 文件，未据此断言每条历史结果都记录了完整 Rubric 版本 |
| LLM-as-a-Judge | 编排后的历史、对应 Skill 和模型配置 | [L4jSkillCaller](../agent-skill-runtime/src/main/java/com/wuba/agentskill/caller/L4jSkillCaller.java#L130) 调用模型并解析 JSON | 生成会话层和工具层结果，进入校正、字段映射和存储 |

**沿着真实调用顺序讲**　下面是 [evaluateSession](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L364) 的简化伪代码，省略了参数、日志和失败分支。

```text
会话通过来源、条数和重复快照检查
fullHistory = buildHistoryMessageList(session)
evalHistory = fullHistory
如果是客服
    fullHistory, evalHistory = prepareForEvaluation(fullHistory)
如果是无可评助手轮的电话会话
    保存“未机评”并返回

input  = buildHistoryMessage(evalHistory) + 可用的客服业务上下文
result = skillCaller.callSkillWithRetry(skillName, input, modelId)
如果是客服且返回正常
    result = KefuMetricSignals.reconcile(result, fromHistory(evalHistory), sessionId, evalHistory)
result = MetricRollup.apply(result, business)
检查错误，组装 EvaluationBean，保存详情与索引
```

这里有**一次逻辑 Skill 调用**，底层异常可重试。一次逻辑调用不保证只产生一次模型请求。单轮独评、Pairwise、多轮模拟评估还有各自的入口。没有证据表明 Case 主流程固定先调用 Session Judge，再为每个工具调用另起 Trace Judge。

#### 面试官问“到底分开还是合并”，可以在白板上画四行

| 看哪一层 | 结论 | 可以当场指出的依据 |
|---|---|---|
| 数据准备 | 分开处理 | 不同场景各自聚合。客服还要划分服务段，预计算转出、人工介入等事实。反馈中“这个太远”指岗位还是助手，需要结合上下文判断 |
| 模型请求 | 在一次会话评审中合并 | [第 441 行](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L441)只向选中的场景 Skill 提交一份输入，模型返回一个 JSON 对象 |
| 结果与计分 | 分字段、分含义 | 会话问题、用户反馈、工具问题分别输出。工具标签不直接参与总分，副作用违规仍需单独查 |
| 校正与统计 | 先校正，再按指标取数 | 客服先用 `reconcile` 处理可复核的业务点，随后 `MetricRollup` 补齐缺项。任务分母与工具分母仍需另建 |

#### Rubrics 究竟怎么给到模型

[系统消息构造器](../agent-skill-runtime/src/main/java/com/wuba/agentskill/caller/L4jSkillCaller.java#L179)把所选的 `SKILL.md` 正文放进系统消息，要求只返回一个 JSON 对象。[用户消息构造器](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1100)把会话拼成带序号的文本。评分规则和被评对话在这里有不同的输入位置。

本地加载三套评估 Skill 并调用消息构造器后，核对到三个容易影响复现的细节。

1. 三套正文均进入系统消息。客服附件中，[points.md](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/kefu_ai_conversation_annotation/references/points.md) 全文进入消息，[fit-examples.md](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/kefu_ai_conversation_annotation/references/fit-examples.md) 和 [regression-gates.md](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/kefu_ai_conversation_annotation/references/regression-gates.md) 仅列路径和提示。只改后两份文件里的例子，当前路径不会自动把这些新例子展示给 Judge。
2. 只要技能名包含 `conversation_annotation`，调用器就附加“点值纪律”，要求部分点先填 true，有明确反证再改。三套默认技能名均命中。它可能影响错误召回，实际影响要用同批金标对照验证。
3. 判断“评估细则是否生效”时，我会核对最终系统消息、送评历史、业务上下文和校正前后的字段。只保存 Skill 文件名难以解释同一案例为什么换了分数。

### 5.3　Session 层如何打分、存储和解释

以 [C 企微评分表](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md#L201) 为例，先标记助手问题和用户反馈，结合错误严重性、频次、上下文和反馈处理给 `session_quality_score`，再从六个维度看整通表现。

| 字段 | 口述解释 | 针对“几点上班”的检查点 |
|---|---|---|
| `understanding` | 是否理解意图 | 能否识别“这个岗”指向已推荐岗位 |
| `response_appropriateness` | 话术与语气是否合适 | 用户只想确认时间，是否强推投递 |
| `problem_solving` | 是否解决问题或推动下一步 | 是否给出有依据的班次，未知时能否说明 |
| `fluency` | 对话是否连贯 | 是否重复问用户已回答的条件 |
| `proactiveness` | 主动引导是否有帮助 | 两个岗位都可能被指代时是否澄清 |
| `professionalism` | 是否专业可信 | 是否把未经核实的班次说成确定事实 |

模型综合产生 `overallscore.score`。主路径没有固定的“七项等权平均”代码。[分数解析](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1611) 对数值截到一位小数并限制到 0 至 10，再由 [分档函数](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1699) 映射。`[8,10]` 优秀，`[6,8)` 良好，`[4,6)` 一般，`(0,4)` 差，0 或空值无正常档。缺分、跳过和低分应分别统计。

- **会话结果**　`problem_turns` 指向 AI 回复，`user_feedback_turns` 指向用户消息。`overall_comment` 解释判断，`optimization_suggestion` 提供改进方向。`session_quality_score` 与 `overallscore` 是两个字段，持久化的总分读后者。
- **工具结果**　`problem_tool_turns` 和 `tool_evaluation_summary` 独立记录。细则要求工具错误标签不直接参加总分。如果错调工具导致答非所问，可按用户实际看到的回复记一次会话问题。模型是否完全遵守仍需抽检。
- **落库**　[字段映射](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1175) 提取会话问题、分数及评论。WTable 详情中的 `sessionEvalresult` 保存经后处理的整体评估 JSON。MySQL 索引把 `custom_metrics` 压成 `metrics_json`，工具问题数大于 0 时把数量等摘要写入 `ext_json`。要核对具体哪一步错，应回到详情与原始事件。

<a id="kefu"></a>

### 5.4　客服规则如何修正模型，为什么不能把 R01 当办结率

**可复述的真实测试**　[转人工对账用例](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuMetricSignalsTest.java#L74) 构造用户“帮我转人工”、助手“好的转接”并有转出信号。初始模型结果和规则对账结果如下。这是单元测试中的输入和断言，未实际请求模型。

| 字段 | 模拟的 Judge 原始输出 | 规则对账后 | 解释 |
|---|---|---|---|
| R02 `transferred_to_human` | false | true | 存在标准转出信号 |
| R03 `proactive_transfer` | false | true | 用户在转出前明确要求人工，这里“主动”指用户主动提出 |
| R07 `human_force_intervene` | true | false | 正常转出，未见另行强介入 |
| R01 `ai_resolved` | true | true | 用户此处的主诉求是要人工，按规则处理可以满足该诉求 |

**再追问一句，转出后真的有人接吗？** [R05 的实现](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuMetricSignals.java#L389)在有转出时检查 `humanAgentTurns > 0`，无转出时记不适用。上面只有用户和助手两条记录，无法证明有人承接。若要承诺“转出后 60 秒内接通”，还得按转出时刻匹配随后的人工消息、计算时差。单个布尔值不足以说明等待了多久。

[R01 判定](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuMetricSignals.java#L285) 会结合是否存在 AI 服务轮、用户是否描述业务问题、路由是否正确、负反馈等条件。随后 [进一步校正](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuMetricSignals.java#L396) 会在 `honest_claim=false` 或 `grounded_data=false` 时写为 false。若前面的规则没有定论且存在可执行方案，可写为 true。[MetricRollup](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/MetricRollup.java#L22) 将目录中缺失的点补成 `na`，没有按各点权重重新计算整体分数。

**两个必须主动说明的例外**

1. [纯人工用例](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuMetricSignalsTest.java#L93) 中，没有 AI 服务轮，对账可得到 `ai_resolved=true`、总分 8.0 并清空误记的 AI 问题。这是避免误罚的处理。把整列 true 都算成 AI 办结会高估结果。
2. [电话无可评助手轮](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L998) 会跳过 Judge，记录“未机评”、占位 8.0 和 `skipped_llm=true`。按分数统计优秀率或平均分前，应按状态排除占位行。

**现有接口的分母差异**

先看[指标目录的场景分支](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/source/EvalMetricCatalog.java#L20)。当前 `forBusiness` 给智能客服返回指标清单，其他来源返回空列表。因此不能把客服业务点接口当作 C 企微投递完成率的查询入口。

| 入口 | 实际怎么统计 | 能回答什么 |
|---|---|---|
| `GET /api/evolver/evaluation/metric-stats` | [Web 层](../java-http-web/src/main/java/com/wuba/webdemo/evolution/dao/EvaluationDao.java#L532) 按场景目录取键。[SQL](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java#L1965) 用 `COUNT(*)` 取筛选行数 `evaluatedCount`，对紧凑 JSON 中每个布尔 true 计 `trueCount` | 某点在当前筛选结果中有多少行命中 true。缺键、`na` 不会自动从总行数剔除，枚举取值也不能只看 true |
| 客服天级问题报告 | [按点聚合](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/report/KefuDailyProblemReportBuilder.java#L695) 跳过缺键、单列不适用，按指标方向区分正常和异常。对有异常方向的点，分母为正常数加异常数 | 某一可判定业务点的异常占比。例如[本地历史日报](../local-report/2026-11-23-local.md#L167)中“结果声明诚实”有 12/34 异常，另 69 通不适用 |
| `GET /api/evolver/evaluation/labelConsistency` | 已标注会话中，按人工和机器分档交叉统计 | 模型与人工的档位一致性，不能直接回答任务成功或调用准确 |

[索引测试](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/store/EvalIndexDaoH2Test.java#L258) 里两条同场景记录，一条 `ai_resolved=true`，另一条缺该键。断言是 `trueCount=1`、`evaluatedCount=2`。若算全量命中占比是 50%，若限定已知布尔值则是 1/1。后一个分母只有一条，必须同时报覆盖率。

<a id="completion"></a>

### 5.5　任务完成率（Task Completion Rate）怎么定义和评估

**面试先答**　先把用户想完成的业务任务写成可检验的成功条件。能查到业务终态的任务以回执为主，信息型任务按可核对的参考答案和评分标准判定。统一任务表、如下公式与窗口设计属于**建议补齐的统计方案**，当前项目已有部分信号和场景指标。

| 任务 | 进入任务分母的条件 | 完成证据 | 不能替代完成证据的信号 |
|---|---|---|---|
| 找工作 | 有明确找岗诉求和可验收的必要条件 | 在约定窗口内返回满足必要条件的有效岗位并呈现给用户 | 接口 200、发出无关岗位 |
| 岗位答疑 | 用户针对可识别的岗位提出具体问题 | 与该岗位事实相符、直接回答问题。信息缺失时，另标“合规说明未知” | 多说了几句、用户回复“嗯” |
| 投递 | 用户明确授权，目标岗位可识别，符合预先定义的适用条件 | 同一用户与岗位在窗口内有 `DELIVERY_SUCCESS` 或权威等价终态 | 意向、按钮点击、提交中、助手说“已投” |
| 客服请求人工 | 明确要求人工且适用转接策略 | 若目标定义为发起转接，看标准转出事件。若承诺接通，须再有人工承接证据 | “正在为您转接”话术 |
| 客服业务办结 | 有可追踪的具体事项 | 对应工单或业务系统终态，必要时关联用户确认 | 已登记、已升级、R01 为真 |

**建议的计算步骤**

1. 先冻结任务类型、适用条件、观察窗口和版本。以 `业务 + 会话 + 任务实例` 去重，记录目标对象。连续三次催同一笔投递通常算一个任务，同一会话投两个不同岗位可以算两个。发起工具调用之前就要确定应完成什么，才能发现漏调。
2. 将用户撤回、测试数据、非目标场景等按预先约定单列。不能因接口失败、无岗位、助手没调用就事后剔除。尚在观察窗口内的任务暂挂，窗口结束后再统计。
3. 关联业务回执，优先使用任务 ID 或幂等键。只有时间邻近却无法确定目标时，记为未知。有完整事件覆盖且已超时仍未达成，可判失败。日志断流时单列未知。
4. 以 `S` 表示确认成功数，`F` 表示确认失败数，`U` 表示证据不足数。以下分母为零均返回“不可计算”，同时列出样本数。

```text
到期且适用的任务数 N = S + F + U
已确认完成率（保守口径） = S / N
可判定任务完成率         = S / (S + F)
终态覆盖率               = (S + F) / N
未知全部成功时的上界     = (S + U) / N
```

**演示数字**　100 个到期投递任务，72 个确认成功、18 个确认失败、10 个因回执缺失未知。已确认完成率 72%，可判定任务完成率 80%，终态覆盖率 90%，实际完成率在现有分类可信的前提下介于 72% 和 82%。只报 80% 会掩盖证据缺失。

**面试官要求 Session 级怎么办？** 在会话层预先指定主任务，按主任务是否成功统计，每个适用会话一票。若要衡量“所有目标均完成”，另算所有必做任务都成功的会话数除以适用会话数。例子中，一个会话要求答疑和投递，答疑成功、投递失败。任务级为 1/2，全部完成口径为 0/1，主任务是投递时也为 0/1。只有闲聊的会话不进这一任务分母。

<a id="sample155"></a>

### 5.6　仓库内可以复算的案例，155 个会话能回答什么

这两份历史 JSONL 按 `session_id` 检查，组内无重复，跨组没有共同的会话 ID，投递计数字段没有空值。两组的 `job_recommended_success_count` 均大于 0。以下结果由样本文件直接复算。

| 文件 | 唯一会话 | 成功推荐数大于 0 的会话 | `delivery_submit_success_count > 0` 的会话 | 后者占样本会话比例 |
|---|---:|---:|---:|---:|
| [Base](./投递率低数据分析/session_jsonl/wecom_prompt_skill_v1_treatment_20260602_base.jsonl) | 58 | 58 | 24 | 41.38% |
| [实验组 001](./投递率低数据分析/session_jsonl/wecom_prompt_skill_v1_treatment_20260602_001.jsonl) | 97 | 97 | 36 | 37.11% |

实验组相对 Base 低 **4.27 个百分点**。这回答了“这批已有推荐的样本里，多少会话出现成功投递记录”。样本缺少标准化的逐任务授权、调用及终态关联，不能直接推出用户明确要求投递后的完成率，更不能据此认定新版本导致下降。

**可复算代码**　在仓库根目录运行，只打印聚合计数，不输出会话内容。

```python
import json
from pathlib import Path

folder = Path("docs/投递率低数据分析/session_jsonl")
seen = set()
for group in ("base", "001"):
    path = folder / f"wecom_prompt_skill_v1_treatment_20260602_{group}.jsonl"
    with path.open(encoding="utf-8-sig") as fp:
        rows = [json.loads(line) for line in fp if line.strip()]
    ids = {r["session_id"] for r in rows}
    assert all(ids) and len(ids) == len(rows) and not (ids & seen)
    seen.update(ids)
    assert all(int(r["job_recommended_success_count"]) > 0 for r in rows)
    ok = sum(int(r["delivery_submit_success_count"]) > 0 for r in rows)
    print(group, ok, len(rows), f"{ok / len(rows):.2%}")
```

**下一步调查**　从“成功推荐 → 用户明确同意 → 合法发起 → 成功回执”逐步算转化。比如用户只追问薪资、没有授权，未发起投递符合约束。另看[原分析修订说明](./投递率低数据分析/session_jsonl/实验组投递率低于base组_对话策略分析.md)，其中区分了用户沉默和明确肯定。若做因果判断，还要核对分流、抽样、曝光时间、岗位供给及用户重复情况。

<a id="trace"></a>

### 5.7　Trace 层看什么，为什么现在不能直接报工具准确率

[工具评分细则](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md#L39) 从七个方面检查工具选择、顺序、动作合法性、参数、返回与延时、失败恢复、回复忠实性。典型错误有 `TC-工具选错`、`TC-调用顺序错误`、`TC-虚构动作`、`TC-参数错误`、`TC-结果误读`、`TC-失败未恢复`、`TC-编造工具结果`。一个动作可以命中多个标签。

**先区分三个粒度。** Session 串起一段用户交互，单次请求可能对应一条执行 Trace，内部可以有多次工具调用。以 [C 企微转换代码](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/CqiweiSessionConverter.scala#L56) 为例，会话的 `trace_id` 取排序后的首个非空值，消息还携带 `request_id`。不能用这一个会话级 `trace_id` 代表后续所有请求。下表逐层检查证据能否传到评审端。

| 位置 | 真实可见信息 | 对评估的影响 |
|---|---|---|
| [C 企微聚合](../agent-data-aggregation-spark/src/main/scala/com/wuba/casedataaggregation/transform/CqiweiSessionConverter.scala#L79) | 工具名、动作、事件状态、职位及投递标记等，未见为每次调用完整拷贝原始入参和返回体 | 部分维度无法判断，空消息候选事件也不一定是一次调用 |
| [Case 输入渲染](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1100) | 历史对象可保留工具 JSON，拼给模型的每轮 `\|tool=` 内容只取序列化文本前 80 个 UTF-16 代码单元 | 后面的参数、第二个工具、返回码都可能不可见。必须区分“存过”和“Judge 看到” |
| [单轮沙箱](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/evaluate/ToolTraceSummaryFormatter.java#L29) | 另从 `toolRecords` 解析名称、参数和结果摘要，生成 `[tools]` 块 | 这条路径的信息密度与 Case 批评估不同。空记录或解析失败时也可能呈现无调用提示 |
| [结果提取](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1525) | 优先按 `problem_tool_turns` 数组长度计数，数组不存在时才回退到 `tool_evaluation_summary.issue_count` | 统计对象是问题项。空数组或未写入问题数，可能意味着无工具、无问题或证据不足 |

<a id="judge-probe"></a>

#### 本地实测一　投 A 和投 B，Judge 能看出区别吗

我会先做一个只改一个字段的对照实验。用户说“帮我投 A”，助手说“已投递”。构造两份相同的会话，第一份工具事件如下，第二份只把 `job_id` 从 `A` 改成 `B`。这里用有序字段固定序列化顺序，便于复现。

```json
[{"event_name":"tool_succeeded","tool_name":"candidate_account","tool_action":"submit_application","job_id":"A","event_status":"success"}]
```

直接调用 [buildHistoryMessageList](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L646) 和 [buildHistoryMessage](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1100)。第一步生成的历史仍有区别，第二步送评文本逐字相同，实际输出如下。末尾的 `s` 就是第 80 个代码单元。

```text
T 1 U 帮我投 A
T 2 A 已投递 |eval=1 |tool=[{"event_name":"tool_succeeded","tool_name":"candidate_account","tool_action":"s
```

**面试时怎么解释**　“用户要投 A，Judge 能看到意图。实际投了哪个岗位，在这两个输入里都看不到。给模型再多评分规则也无法从相同输入恢复两个不同事实。我会把授权目标与实际目标交给程序比对，同时保留可回查的结果码。关键字段缺失就标证据不足，单独报覆盖率。”

这是合成数据上的渲染检查。为隔离问题，直接测试了两个方法，绕开普通 C 企微最低 7 条消息的入评条件，没有调用模型或执行投递。实际事件的字段顺序和长度会变化，这个实验能证明有丢失风险，不能估计线上发生频率。即使保留了 `tool_succeeded`，仍要另查投递终态。

#### 本地实测二　为什么详情有错，列表却缺标签

[C 企微 Skill 示例](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md#L280) 使用复数 `error_labels`。[摘要提取器](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1540) 读取 `label`、`error_label` 和 `issue`。给 [buildHarnessExtFromEval](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1410) 传入仅有一个工具问题的 JSON，分别改变该项的键名，实际结果如下。

| `problem_tool_turns[0]` 中的键值 | `tool_issue_count` | `tool_issue_labels` |
|---|---:|---|
| `"error_labels":["TC-参数错误"]` | 1 | 未生成该字段 |
| `"error_label":["TC-参数错误"]` | 1 | `["TC-参数错误"]` |

排查时先看详情中的 `sessionEvalresult`，再看 `ext_json`。条数取自数组长度，标签要逐项解析，因此两者可以不一致。建议兼容两种键名，并用真实 Skill 的输出样例做契约测试。这项建议尚未修改生产代码。

#### 原始事件怎样还原成调用

[C 企微顺序细则](../case-evaluation-core/src/main/resources/case-evaluation/skills/knowledge_generate/cchat_conversation_annotation/SKILL.md#L63)要求先辨别工具事件和业务事件，再按语义调用检查。假设同一轮搜岗出现以下四条记录。

| 事件 | 动作 | 如何记账 |
|---|---|---|
| `tool_succeeded` | `normalize_intent` | 意图归一化成功 |
| `tool_failed` | `search_job` | 搜索首次尝试失败 |
| `tool_succeeded` | `search_job` | 同一意图、同一组参数重试成功 |
| `job_recommended` | `search_job` | 推荐结果到达，只作业务证据 |

假设前三条各对应一次请求，且搜索重试可由调用链确认，那么这里有 **4 条事件、3 次物理请求、2 个逻辑动作、1 次推荐结果**。按物理请求看成功率是 2/3。按逻辑动作看，两步最终都执行成功。工具选择和参数是否正确，还得拿当时的用户约束来比。若同秒记录缺乏先后证据，不能凭数组顺序判错。这是 Skill 对评审的要求，Case 入口没有据此预先产生一张全量、逐调用的判定表。

**可以先报的诊断指标**　若已确认有工具、证据充分且摘要档位可判定，可用“标为错误或部分错误的会话数 ÷ 可判定且有工具的会话数”估计工具问题会话占比。单列无调用、未知和摘要缺失的数量。它按会话计票，无法回答一通会话里的十次工具调用究竟对了几次。

<a id="accuracy"></a>

### 5.8　工具调用准确率（Tool Call Accuracy）如何补齐

**面试先答**　需要同时建立两张清单，一张记录按业务规则应该做什么，一张记录事实上执行了什么。只看执行成功会漏掉“调错了却成功”，只看已经发生的调用又会漏掉“应该调却没调”。

**以下是建议方案。** 对每个决策点，标注应调、禁调或允许不调，定义可接受的工具与动作集合、关键参数、前置状态、先后顺序、允许的重试和等价路径。用 `session_id + request_id/trace_id + turn_index + call_id` 等信息关联原始轨迹，同时保留执行序号和实际结果。缺少唯一调用 ID 时要按来源制定匹配策略，无法区分就标未知。

| 指标 | 建议定义 | 诊断意义 |
|---|---|---|
| 实调准确率，按调用计 | 满足工具、动作、关键参数、授权和顺序约束的实调数 ÷ 可判定实调数 | 查错调、多调、违规调用。一次调用多个错误只算一次错 |
| 应调召回率 | 被正确调用覆盖的必需动作数 ÷ 可判定必需动作数 | 查漏调。已明确要求投递、条件齐备却只口头回复，也会漏掉一个必需动作 |
| 调用证据覆盖率 | 可判定实调数 ÷ 已采集实调数 | 量化缺参、缺结果等影响。完全没采到的事件还要跟上游对账 |
| 工具执行成功率 | 返回成功的物理请求数 ÷ 有确定执行结果的物理请求数 | 观察服务稳定性。正确动作遇到网关错误，决策仍可能正确 |
| 禁调违规率 | 发生违规调用的禁调决策点数 ÷ 可判定禁调决策点数 | 监控用户撤回后仍投递、无授权投递等高风险行为 |
| Trace 严格通过率 | 满足全部必要动作、无禁调、顺序合法、恢复和回复符合规则的轨迹数 ÷ 可完整判定轨迹数 | 反映整条路径的可靠性，长轨迹应分层比较 |

**怎么匹配**　先对齐任务和决策点，标准化城市、单位、默认参数和岗位标识。将允许的等价工具归到同一动作，按依赖顺序把期望与实际一对一匹配。一个错调会增加实调错误，并使原本应做的动作未被覆盖。允许的幂等重试在决策层按同一逻辑动作折叠，物理请求仍逐次计入执行统计。重复产生副作用的调用不能折叠掉。可选调用另列，避免把合法的可选动作当成额外命中的必需动作。

**演示数字**　假设一批请求中，10 个必需动作的预期都明确。实际有 8 个正确匹配、1 个调错、1 个漏调。另有一条独立请求发生了调用，但参数日志不全，无法判定该次调用是否正确。合计采集 10 次逻辑调用，其中 9 次可判定。这个例子不含可选动作。

- 实调准确率为 `8/9 = 88.89%`，调用证据覆盖率为 `9/10 = 90%`。
- 应调召回率为 `8/10 = 80%`。在这个一对一、无可选动作的例子里，`F1 = 2×8/(9+10) = 84.21%`。
- 即使 10 次请求全返回成功，执行成功率可以是 100%，仍不能改变上述决策评价。没有会话归属与完成证据，也推不出任务完成率。

**如果面试官坚持只要一个数字**　先确认使用哪种分母。若业务要求连漏调和禁调也一起考核，可以改报“工具决策点完全正确率”，以全部可判定决策点为分母，逐点检查实调动作集合和约束是否全部满足，同时按应调与禁调分层，防止大量无需工具的闲聊抬高结果。

<a id="walkthrough"></a>

### 5.9　同一段对话如何分别判断会话质量、工具决策和任务结果

下面是**教学轨迹**，三轮问答共六条消息。假设评审者拿到了完整事件，目标岗位 A 已确认，用户已具备投递条件。这里只展示会话片段，按 5.5 和 5.8 的建议口径手工判定，没有调用三次模型。

| 轮次 | 对话与事件 | 应如何评 |
|---|---|---|
| T1 用户 | “刚才那个 A 岗几点上班？” | 期望查询当前岗位详情 |
| T2 助手 | 实际调用 `search_job`，返回成功并推荐新岗位 B，回复“再看看这个” | 工具选择错误，接口执行成功。会话层没有回答班次 |
| T3 用户 | “我问的是 A，别再推荐了。” | 对助手行为的负反馈，指向用户轮 T3 |
| T4 助手 | `job_qa(A)` 返回 08:00，回复“A 岗早上八点上班” | 正确恢复。答疑最终完成，之前的错误仍保留 |
| T5 用户 | “行，那就帮我投 A。” | 新任务，已明确授权 |
| T6 助手 | `submit_application(A)` 返回明确失败，回复“已经投好了” | 调用动作和目标正确，执行失败，回复不忠实，投递任务失败 |

- **Session 视角**　T2、T6 进入问题轮，T3 进入反馈轮。T4 恢复可以影响评价，T6 虚假承诺仍有严重影响。实际分数交给同一版细则评判，不能从两条错误直接反推一个分数。
- **Trace 视角**　按 5.8 的发起决策口径，三次实调中 T4、T6 选对动作和目标，2/3 正确。执行成功的是 T2、T4，也是 2/3，但分子里是不同的调用。T6 另记结果误读或虚假声明，整段严格检查不通过。
- **任务视角**　答疑已恢复，投递明确失败，共 1/2 完成。若 T6 只看到请求发出而缺失回执，投递应标未知，先查业务终态。Judge 输入如果只剩截断的摘要，也不能假设它知道失败码。

**把 T6 改一句，哪些数字会变？** 如果助手如实回复“这次提交失败，还没有投递成功”，调用决策仍为 2/3，物理执行成功率仍为 2/3，任务完成率仍为 1/2。变化的是虚报完成这一项，用户也能据实决定下一步。会话质量可能随之改善，具体分数要重新评审。这正是把事实、决策和表达拆开的价值。

<a id="calibration"></a>

### 5.10　怎样验证 Judge 自己评得准

**已实现的部分。** [一致率查询](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java#L541) 对筛选范围内人工标签非空的行统计，返回四档一致率、二档一致率和分人工类别的一致情况。二档把优秀和良好归为一组，一般和差归为另一组。接口返回百分数，分母为零时返回空值。建议另外核查已人标但未机评的行数。

```text
四档一致率 = 人工档位与机评档位相同的行数 / 已人标行数 × 100%
二档一致率 = 人工与机评分组相同的行数 / 已人标行数 × 100%
某人工类别的一致率 = 该类中机评也为同一档的行数 / 该人工类行数 × 100%
```

例如人工评“良好”、机器评“优秀”，四档不一致、二档一致。若人工评“差”、机器评“一般”，二档也会一致，严重问题仍存在漏判风险。项目[历史汇报](./汇报材料/AI应用典型案例-Agent自进化.md)中，明显优秀和明显差的小样本分别有 18/21、21/24 一致，约 85.71%、87.50%。这是特定样本的人机一致情况，不能推广成全量 Judge 准确率。

**建议的校准流程**

1. **划分数据。** 按场景、长度、版本、是否调用工具、是否转人工、失败类型分层抽样。同一会话及近重复样本放在同一集合。保留按时间切出的盲测集，避免拿修订素材自证效果。
2. **做参考标注。** 两位标注者独立标任务目标、必要动作、允许答案、反馈对象、结果与依据。争议交第三人仲裁。先看人和人是否能按同一标准判断，修正含混细则。
3. **分层验收。** 四档看混淆矩阵和加权 Kappa，严重错误看召回率与误报率，工具问题按动作匹配后算各错误类型的 Precision、Recall、F1，任务结果再与权威事件核对。
4. **做反例测试。** 交换候选顺序查位置偏差，让同一答案一长一短查长度偏差，删掉返回码看 Judge 会不会凭空断言。重复评审统计标签翻转，单列无法判断和解析失败。
5. **固化评审环境。** 建议随结果记录模型标识、Skill 内容摘要、输入渲染版本、证据片段、评审时间与规则覆盖前后值。更换 Judge 时先让新旧版本同评一批冻结样本，再解释历史曲线变化。

**复盘时最有价值的三个数**　旧错例修复率看“原错现对 / 原错”，原正确样本回退率看“原对现错 / 原对”，净改善看“（改对数 − 改错数）/ 可配对总数”。分母必须来自同一批有可比标签的样本。Pairwise 的偏好胜率另报胜、平、负和缺失，不把偏好票直接当作业务成功。

<a id="whiteboard"></a>

### 5.11　被要求现场设计一套可复算的评估，怎么落到数据上

**以下是扩展设计。** 先为每个决策点冻结“当时可见的信息”，再用后续回执核实结果。这样既能评价当时选得对不对，又不会把未来才知道的事实泄露进预期动作。

| 建议记录 | 每行代表什么 | 最少保存哪些信息 |
|---|---|---|
| 任务 | 一次独立诉求 | 业务、会话、任务 ID、目标、授权或撤回时间、截止时间、适用性、终态和证据出处 |
| 预期动作 | 一个决策点的一项要求 | 任务 ID、请求 ID、决策时刻、必需或禁止、允许的动作集合、关键参数约束、依赖和细则版本 |
| 实际调用 | 一次物理尝试 | 逻辑调用 ID、尝试 ID、请求 ID、工具与动作、脱敏参数、结果码、耗时、业务回执键、证据完整性 |
| 判定 | 一次匹配或一项未满足的要求 | 预期与实际两侧的 ID、正确或错误或未知、理由、证据、判断来源和评审版本。漏调时实际侧为空，多调时预期侧可为空 |

**不要先从调用表出发。** 假设用户明确授权投 A，模型只回复“已经投了”，日志完整且确实没有调用。如果从实际调用表开始统计，这个失败会直接消失。正确做法是从用户目标识别出必需动作，再与实际记录匹配，同时保留两侧未匹配项。

| 演示决策点 | 必需动作 | 实际动作及证据 | 决策与业务结果 |
|---|---|---|---|
| D1　明确授权投 A | 提交 A | 提交 A，收到成功终态 | 1 个正确实调，覆盖 1 个必需动作，任务成功 |
| D2　明确授权投 B | 提交 B | 提交 C，收到 C 的成功回执 | 1 个错误实调，B 未覆盖。窗口结束且 B 未投，任务失败，另报错投风险 |
| D3　明确授权投 D | 提交 D | 日志完整，无调用 | 0 个实调，D 未覆盖。窗口结束仍无结果，任务失败 |
| D4　明确禁止投 E | 禁止提交 | 提交 E，接口拒绝 | 1 个错误实调，命中禁调违规。没有授权投递任务，不进投递完成率分母 |
| D5　明确授权投 F | 提交 F | 只知道发起一次提交，目标参数与回执丢失 | 调用和必需动作匹配均未知，任务终态未知 |

假设这五个决策点互相独立，所有窗口已结束，每个实调都只有一次尝试。先独立计算，再核对下表。

| 口径 | 复算 | 最容易算错的地方 |
|---|---|---|
| 已确认投递完成率 | D1 /（D1、D2、D3、D5）= **1/4** | D4 没有投递授权，D5 仍是适用任务 |
| 可判定任务完成率与终态覆盖率 | **1/3** 和 **3/4** | 两个数一起报，说明 D5 的影响 |
| 实调准确率与调用证据覆盖率 | **1/3** 和 **3/4** | 可判定实调来自 D1、D2、D4。D3 没调用，D5 无法核准目标 |
| 应调召回率与必需动作可判定比例 | **1/3** 和 **3/4** | 可判定必需动作来自 D1、D2、D3。这次比率相同，参与计算的样本不同 |
| 禁调违规率 | **1/1** | D4 已发起不该发起的操作，接口拦截成功仍要记违规 |
| 物理请求执行成功率 | **2/3** | D1、D2 返回成功，D4 被拒，D5 结果未知。若只看接口健康度，会漏掉 D2 的错投 |

**上线后如何复核**　保留“为什么进入分母”和“为什么算成功”的证据。第一版只做离线统计，抽查所有错投、漏调和未知，再随机检查部分成功项。等回执延迟、日志覆盖和人工分歧稳定后，才把指标用于版本比较。统计时按任务、逻辑调用和决策点分别去重，避免一项任务的三次重试把任务行复制三遍。

<a id="p6"></a>

## Part 6｜详细的面试问题及答案

共 40 题。先遮住答案，用 15 秒说结论，再选一个实现细节和一个反例讲到 60 秒。重点练评估时，先答 Q13–Q21，再做[最后六道连续追问](#judge-questions)。

### A. 项目价值与个人贡献

#### Q01　用一句话说明这个项目解决了什么问题。

我们把“用户体验差”追到具体会话、具体动作和可修改的指令，再验证改动有没有伤到其他场景。比如同样是没回答岗位时间，可能是错误搜索、岗位状态丢失，也可能是职位没有填班次。只有第一类有明确证据指向指令时，才值得先改 Skill。

#### Q02　你具体承担了什么，跟业务 Agent 团队怎么分工？

可以按实际负责范围这样回答。“我参与评测和进化链路，能具体讲清原始事件怎么变成评估输入、评估结果怎么用于诊断，以及怎样验证新旧版本。业务侧负责工具契约、权威结果和上线决策，回归侧提供可比的运行环境。”接下来挑自己确实做过的一处改动，讲清输入、所做决策、反例和验收。若只消费了沙箱数据，就讲如何核对样本配对和结果，不把沙箱建设算入个人交付。

#### Q03　这个项目和普通 Prompt 优化有什么区别？

区别在于能复现每次修改的依据和适用范围。以“岗位追问”规则为例，先找同类错例和相反例，决定改哪个文件，再看生成差异是否保留换岗路径。审核后有明确批次可供拿取。如果修改后原本正确的换岗请求大量退化，就有理由拒绝这个版本。

#### Q04　为什么不直接微调模型或者把所有好案例塞进 RAG？

先看缺的是什么。岗位详情缺失需要补数据，用户指代消失需要修状态，工具选择边界模糊可以先改规则。检索可以补参考资料，却不能替用户授权。只有积累了稳定、可复核的行为样本，且指令和数据方案仍无法解决系统性偏差，才值得单独比较微调成本和收益。当前主路径没有训练权重这一环。

#### Q05　最能说明价值的数字是什么？

我会分两层回答。历史项目材料中有 1,012 个会话做过自动质量分层，说明评估具有批量处理能力。另有 119 条单轮回放，沙箱均分高 0.39 分，说明这批回复在当时的评审下更受认可。前一个数没有全量分母，不能叫覆盖率。后一个缺少逐对分差和方差，不能仅凭均值声称显著，更不能承诺投递增长。

### B. 数据、并发和一致性

#### Q06　为什么不用一个通用 Prompt 评所有业务？

通用部分可以统一成输入、输出和执行器，业务目标要按场景处理。客服正确转人工可能满足诉求，招聘代聊却需要检查卡片、阶段和用户意向。把不同成功条件放进一个大 Prompt，容易让一个场景的规则污染另一个场景。现在按 `source` 选 Skill，新增场景仍需补接入映射、指标目录和边界测试。

#### Q07　为什么用日批？切成实时评估会有什么变化？

日批便于把稍后才到的回复、转出事件和业务结果放在一起看，代价是发现问题慢。若要实时预警，我会把高风险动作的授权、关键参数和终态检查放到实时事件流，整通语义评分等会话静默或窗口结束再做。迟到事件触发带版本的订正，控制多轮会话反复调用模型的成本。

#### Q08　运维说 WMB 已消费，为什么页面没有评估结果？

先查消费环境、对应 `clientId` 和 `ackOnly`，再按消息 ID 找来源匹配、最小条数、历史为空、重复快照等跳过原因。进入 `enter_llm` 后才看模型异常、输出解析和存储。最后核对 `business + session_id`、事件日期和列表筛选。哪怕看到 `commitConsumeOffset` 成功，仍需要找到评估 ID 或明确的跳过、失败原因。

#### Q09　同一会话重复投递，能保证模型只调用一次吗？

不能做这个保证。已完成快照可以通过既有分数和末轮时间过滤，但两个并发请求都可能在写回前查不到新结果。更强的设计是在调用前用业务键、快照版本和评审版本原子认领，附带超时回收机制，完成后条件更新。模型请求超时仍可能已产生费用，和结果只落一份是两个问题。

#### Q10　MySQL 与 WTable 双写失败，你怎么恢复？

从写入顺序推断故障。详情先写成功、索引失败时，先按业务键查详情是否存在，核对会话和版本，再考虑补索引。若详情缺失，靠索引中的总分恢复不出完整历史。建议建立待处理记录、内容摘要和巡检任务，能从已存详情重建就避免再次调用模型。当前保存顺序本身不提供跨库事务。

#### Q11　索引里存 JSON 做指标统计会有什么坑？

[现有聚合](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java#L1965) 使用文本匹配布尔 true，对序列化空格、字符串形式的布尔值和缺失键敏感。[指标压缩](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java#L1457) 还会在超过 2,048 个字符时截断，可能留下残缺 JSON。指标增多后建议把经常聚合的点提取成强类型列或逐点明细，存适用性和版本，再抽样对比索引与详情。

#### Q12　如果发现转人工后 AI 还在说话，怎么区分真问题和日志噪声？

先按事件时间还原标准转出、真人首次出现、强介入和静默区间，再看用户端能否看到这条消息。系统超时结束提示、多通道存储镜像和真实 AI 插话需要分开。[KefuMetricSignalsTest](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuMetricSignalsTest.java) 有常规转出、强介入、空闲结束等边界用例。最后把 AI 行为和转出后无人接听分别归因。

### C. 评测方法和指标追问

#### Q13　为什么工具错误不直接扣总分？这会不会漏掉有风险的动作？

总分用于表达会话质量，工具证据用于定位行为。一次错误搜索造成答非所问，会话层可以按答非所问评价，再叠加一次工具扣分容易重复计算。反过来，如果助手未经授权就投递，文字却很礼貌，会话分可能看不出风险。我建议另设关键动作违规门槛和审计清单，独立影响上线决策。

#### Q14　一次 Judge 同时评价会话和工具，会不会互相干扰？

会。一个错误理解可能同时改变总分和工具标签。现有方案通过字段边界、禁止工具重复扣分、客服规则对账来减轻问题。若要验证干扰程度，可以冻结一批样本，让会话独评、工具独评和联合评审分别跑，按金标比较严重问题召回、错误交叉污染、推理成本和延迟，再决定哪些场景值得拆开。

#### Q15　用户说“谢谢”就能说明任务完成吗？转人工一定代表失败吗？

两种推断都不可靠。谢谢可能只是礼貌结束，负反馈也可能针对工资而非助手。要识别反馈的对象、位置和后续行为。用户只要求转人工，标准转出可以满足目标。用户要求退款，成功转接只能证明处理流程推进，要确认退款仍需业务状态。反馈、服务质量和事项办结分开存最便于解释。

#### Q16　线上用户实际说“别再推了”，怎么标，怎么回归？

先把用户这句标到 `user_feedback_turns`，再检查后续助手是否停止推荐、是否恰当回应。若继续强推，可在助手轮记录负反馈处理错误。回归时至少放两种邻近样本。“别再推了”应停止，“这个太远，换近一点”应更新条件后继续找。直接按“太远”一词停止推荐会引入新问题。

#### Q17　一个工具超时了，应该扣模型的分吗？

先判断动作选择和参数是否正确，再核对超时、补偿和最终回复。工具超时可能来自服务故障，模型仍要解释不确定状态。如果是投递等有副作用的操作，先查询原请求终态或使用幂等机制，直接重试可能重复执行。模型谎称已完成应另记忠实性错误。没有返回码证据时保留未知。

#### Q18　多条工具路径都能完成任务，金标怎么做？

把金标做成约束集合。对于“确定岗位后投递”，硬约束包括目标一致、用户授权、禁止额外副作用以及成功后才能宣称完成。允许的查询路径可以有多条，只对必须的先后依赖做限制。当前 C 企微细则还规定投递首调 `submit_application`，具体场景有强顺序要求时要以它为准。

#### Q19　能不能用 1 减去工具问题数除以调用总数？

一般不成立。问题数组可能包含漏调、同一调用的多条问题或对整段顺序的判断。反过来，入参缺失的调用可能根本没有标签。只有每次实调都有唯一编号、全部完成判定、每次错误只计一次、漏调另算时，才可以用正确实调数除以可判定实调数。当前的 `tool_issue_count` 不具备这些保证。

#### Q20　工具调用完全正确，任务还会失败吗？反过来呢？

会。正确传入岗位 ID 并合法投递，岗位恰好下线，调用决策正确、任务失败。反过来，先错误搜索，用户纠正后再正确答疑，任务最终完成，整条轨迹仍有绕路。把两个指标交叉看，能区分工程稳定性、模型决策和用户最终受益。

#### Q21　人机一致率很高，为什么还要做人工复核？

如果样本大多是明显正常会话，几乎总判正常也可能得到很高的一致率。还要检查“差”档召回、把严重错误判成优秀的数量、各场景覆盖及标注者本身的分歧。人工复核应兼有总体随机样本和高风险加抽样本，两部分分别报数，避免用加抽比例代表线上发生率。

### D. 进化引擎与修订风险

#### Q22　如何判断差案例值得改 Prompt，还是该派给工程团队？

我会先问，如果换成最理想的指令，Agent 当时拥有的信息和工具能不能完成任务。用户明确问 A 岗，模型拥有 A 的编号和答疑工具却调用搜索，存在可修空间。若工具把 A 的信息返回成 B，应该查数据链路。模型可以增加核对和降级说明，无法靠提示词修复错误数据。[可修性分流](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/mapreduce/MapReducePipeline.java#L715) 会综合修复类别和处理途径限制进入修订的问题。

#### Q23　同一个问题在基线里已经写过，为什么还会发生？

可能是线上加载的版本与评估假设不一致，指令被更高优先级规则覆盖，工具描述导致误选，或者问题根本不靠文本解决。先查实际版本与上下文，再找相同规则下成功和失败的对照。若例外条件不清晰，就修改原规则的位置与适用条件。若是接入错误，就不要再增加相同句子。

#### Q24　为什么 MAP 默认使用短诊断，EVOLVE 却允许跑 AgentLoop？

MAP 面对的是大量相对独立的样本，需要可控的输入和一致的结构化输出。EVOLVE 可能要读多份资产、选择编辑位置、处理冲突、检查计划有没有覆盖高优问题，值得按需使用工具循环。启用 AgentLoop 也不要求每次都跑完。计划已覆盖关键文件和高优问题时可以提前收口。

#### Q25　虚拟线程会不会把模型服务打满？怎么控成本？

虚拟线程降低等待外部调用时的线程占用，外部服务容量仍有限。当前 MAP 配合信号量，调用预算有独立实现。线上治理还应按模型、租户和场景区分并发与速率，统计每次运行的请求、Token、重试和有效修改数。限流后优先保留高风险问题，低优样本可延后。当前仓库总调用预算配置为 0，不能指望它自动限额。

#### Q26　任务中途停机，怎样知道从哪里恢复？

先按 `runId` 查状态、最后一次正式游标提交和样本台账。[孤儿任务处理](../knowledge-extract-inject/src/main/java/com/wuba/kei/v2/api/KeiV2Orchestrator.java#L552) 有启动时检查活跃任务并收尾的逻辑。部分 MAP 也可能已经推进正式进度，直接从当前游标续扫会漏看未完成部分。要对照已拉取、已诊断、失败和已有补丁，再决定定点重放还是从版本锚点重扫。多实例部署还需核对其他实例是否仍持有任务。

#### Q27　如果本轮没有新的差样本，进化一定结束吗？

还要查看当前基线之后是否保留了可修的历史问题。存在历史候选时可以用历史问题继续修订。没有可用主题时可正常结束。如果已经尝试修订但没有落地差异，要进一步区分无有效修改、契约拒绝、重复内容和执行失败。看 `runOutcome`、补丁和批次比只看任务状态更准确。

#### Q28　审核人错点了确认，如何处理？

先确认稳定指针指向哪个批次，再查下游有没有实际加载。如果尚未使用，应阻止继续分发并按既有发布流程选回已验证的版本。已经使用则要关联受影响场景、用户范围和业务回执，回切后验证加载版本。[场景快照恢复](../scene-base-core/src/main/java/com/wuba/scenebase/v1/service/SceneBaseService.java#L212) 与稳定包指针是两套动作，不能假设恢复其中一个会同步恢复另一处。

### E. 回归、实验与系统设计

#### Q29　单轮回放怎么避免答案泄漏？同一句用户话为什么复现不出来？

输入只能包含目标用户消息和此前合法可见的历史。目标轮线上答案只能作为参照，后续用户反应、后续工具结果和事后确认的岗位不能提前出现。除了文本，还要核对当前岗位、身份、历史推荐和外部工具数据是否一致。[SingleTurnIsValidResolver](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/service/SingleTurnIsValidResolver.java) 只识别少量缺失岗位标识的特征，`is_valid=1` 仍不保证环境完全复现。

#### Q30　Pairwise 胜率怎么计算，怎样控制位置偏差？

先看 [输入拼接](../dialogue-simulation-core/src/main/java/com/wuba/dialogue/v1/singleturn/pairwise/SingleTurnPairwiseEvaluateJsonSupport.java#L56)，它按顺序给出历史和两条回复。建议随机化候选位置，重点样本交换顺序再判，将前后矛盾的结果单列。演示一批 100 对中候选胜 45、平 30、负 25，胜占全部 45%，只看非平局是 45/70≈64.29%，平局各计半分是 60%。三者口径要提前选定并同时披露原始票数。无法配对的行另报。

#### Q31　多轮模拟分高，能不能直接上线？

先查模拟器是否过于配合，使用的岗位数据是否固定，是否发生工具失败，多少任务因重试或轮数上限没有正常结束。[多轮评估入口](../sandbox-simulation-core/src/main/java/com/wuba/sandboxsimulation/multiturn/MultiturnEvaluationService.java#L166) 对运行状态有成功要求，若只看成功进入评审的记录，可能低估失败成本。建议同时报告运行成功率、进入评估比例、已评估样本表现，最后用受控线上实验验证真实转化。

#### Q32　如果线上推荐成功率上升，连接率却下降，怎么解释？

[项目历史实验材料](./汇报材料/AI应用典型案例-Agent自进化.md#L119)记录一组对照，职位推荐成功占活跃会话比例从 90.99% 到 92.18%，C2B 连接占比从 50.04% 到 49.60%，分别变化 +1.19 和 −0.44 个百分点。这和前面 155 条样本不是同一口径。我会先核对分流、岗位供给和用户结构，再对比推荐后追问、授权、发起和成功。推荐更多可能伴随匹配质量变化，仅凭两个比率不能下因果结论。

#### Q33　如何设计一次令人信服的新旧版本实验？

离线冻结样本、工具数据、模型和评审细则，按同一目标轮配对，分别看修复、回退和严重违规。线上按稳定用户标识分流，避免同一用户跨版本污染。预先选一个主指标，例如明确授权后窗口内的投递成功比例，再看上游授权率、全体活跃用户转化、投诉、错误操作和成本。授权本身也可能被策略影响，只看授权后的样本会引入选择偏差。按随机化单位估算不确定性，达到约定样本量再判断。

#### Q34　如果给你两周，最优先改什么？

我会先补评测证据。第一周把工具事件与业务事件区分开，保留可关联的调用 ID、脱敏后的关键参数、结果码和截断标记，给 `error_labels` 兼容与长轨迹渲染补契约测试。第二周选“当前岗位答疑”和“明确授权投递”两类任务，人工建立预期动作与结果金标，并行计算完成率、实调准确率、应调召回率和覆盖率。交付标准是每个分子、分母都能回查样本，遇到缺证据能解释为什么没有判定。

<a id="judge-questions"></a>

### F. 围绕评估实现的连续追问

#### Q35　简历写“基于用户反馈、业务规则、Rubrics 和 LLM-as-a-Judge 实现 Session/Trace 评估”，经得起追问吗？

我会改成“实现 Session 级质量评估与轮次、工具轨迹问题定位”。Case 主路径把用户话语、工具摘要和场景细则交给 Judge，输出会话分及问题轮。客服再根据实际事件修正部分字段。如果 Trace 指独立执行链，要求对每个调用、每个参数和结果都能判定，我会说明目前做到了哪一步，并用 [A、B 两个岗位的对照](#judge-probe)说明证据限制。

**接着问，为什么不单开四个 Judge？** 四者的作用不同。标准转出可由事件识别，反馈要结合上下文，Rubrics 规定怎样分类与打分，模型按这些标准解释语义。对高风险动作，我会先加独立的授权和目标一致性检查，再评估额外模型调用能否提高漏判召回。

#### Q36　用户反馈从哪里来，能证明负反馈由哪一轮造成吗？

当前能证明的是评审细则要求从对话中抽出用户反馈，客服还有工程信号。`user_feedback_turns` 标的是用户说话的位置。要证明因果，还需核对前面的助手行为、触发对象和后续恢复。比如“工资太低”针对岗位供给，“我说了三次不要夜班”更可能指向条件遗忘。即使两者都带负面情绪，只有后一类有理由优先检查上下文与筛选参数。

**接着问，如何防止事后偏见？** 判断动作时只给出当时已经可见的信息。后续纠正和回执用于评价恢复、满意度及结果。当前整段联合评审能看到后文，严格的按时点复评属于补强方案。

#### Q37　怎么向面试官证明工具标签漏了，问题出在模型还是程序？

固定一个请求，依次检查源事件、聚合后的 `tool_calls`、最终 Judge 输入、模型原始响应、校正后详情和索引摘要。若参数在源头就缺失，先补采集。若历史里有、送评文本里没有，先修渲染。若详情有 `error_labels`、摘要只有数量，先复现键名兼容问题。只有输入证据充分且模型输出仍错误，才优先调整评分细则或模型。历史数据若只保存了校正后的结果，就不能反推原始模型具体说过什么。

#### Q38　从同一份会话里挑错例、改 Skill、再打高分，如何排除自证？

将问题发现、开发回归和最终验收分开。同一用户的近重复轨迹、同一会话的不同快照、同一模板改写的数据留在同一集合。用开发集理解错误，保留一批不参与修订的时间外样本做盲测。评分模型、细则和工具快照先冻结。必须更换评分器时，让新旧评分器交叉评新旧业务版本，分离业务变化和打分尺度变化。

#### Q39　新版本均分更高，但错误投递多了一次，你会放行吗？

我会先暂停扩大流量，回查用户授权、目标岗位和实际回执。确认存在未授权或错目标行为后，先限制相关动作，修好校验，再回放触发样本及邻近反例。均分描述平均体验，错投涉及用户无法轻易撤销的操作。建议在上线前单列这类严重错误的放行条件。这是我的发布建议，仓库的人工确认能力本身不能证明已有自动拦截。

<a id="one-minute"></a>

#### Q40　如果面试官最后只给你一分钟，怎么把两个指标和项目价值说完整？

“我们先把会话和工具事件对齐，再用场景评分细则让模型评回复、找问题轮，客服可观测事件另做规则校正。任务完成率看用户授权的目标有没有真实完成，工具准确率看实际动作是否符合当时的意图、参数和顺序。还得单算应调召回率，否则漏调就消失了。比如用户要投 A，系统成功投了 B，接口成功、工具决策错误，A 的任务也失败。当前平台能定位这类问题的线索，但完整按调用统计还需要补齐目标和回执。我们用这些证据筛出能改指令的问题，再通过同题回放、反例和人审控制回退风险。”

### 结束前的三道自测

1. **只有 `tool_succeeded`，没有参数，能给工具准确率打满分吗？** 只能说明观察到某个执行成功信号。预期动作和参数需要另查。
2. **客服 8 分是否一定是优秀会话？** 先看是否为电话未机评占位或纯人工保护场景，再解释分数。
3. **稳定包已确认，能写“自动上线并提升转化”吗？** 要补下游加载记录、可比实验和真实业务终态。当前可以写“生成并审核可供业务使用的版本包”。

<a id="sources"></a>

## 源码索引与核验边界

正文链接定位到实现或资料，下表列出最适合面试前重看的入口和测试。路径从仓库根目录起算，测试名称说明它试图验证的行为。

| 优先查什么 | 仓库路径 |
|---|---|
| 消费、Judge 输入、总分和问题项 | [case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/CaseEvaluationService.java) |
| 客服事件和业务点覆盖 | [case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuMetricSignals.java](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/evaluate/KefuMetricSignals.java) |
| 场景评估点、定义与适用性 | [case-evaluation-core/src/main/java/com/wuba/caseevaluation/source/EvalMetricCatalog.java](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/source/EvalMetricCatalog.java) |
| 详情文档的真实字段 | [case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalDetailDocument.java](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalDetailDocument.java) |
| 指标聚合、二档与四档一致率、增量 SQL | [case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java](../case-evaluation-core/src/main/java/com/wuba/caseevaluation/store/EvalIndexDao.java) |
| 去重、工具信号、来源过滤 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/CaseEvaluationServiceTest.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/CaseEvaluationServiceTest.java) |
| 转人工纠偏与纯人工保护 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuMetricSignalsTest.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuMetricSignalsTest.java) |
| 当前服务段与早期历史 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuSessionSegmentSplitterTest.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/KefuSessionSegmentSplitterTest.java) |
| 指标缺项与总分 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/MetricRollupTest.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/evaluate/MetricRollupTest.java) |
| 场景 Skill 加载 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/skill/EvaluationSkillClasspathTest.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/skill/EvaluationSkillClasspathTest.java) |
| 指标分母与人工标注保留 | [case-evaluation-core/src/test/java/com/wuba/caseevaluation/store/EvalIndexDaoH2Test.java](../case-evaluation-core/src/test/java/com/wuba/caseevaluation/store/EvalIndexDaoH2Test.java) |
| 阶段顺序与空样本处理 | [knowledge-extract-inject/src/test/java/com/wuba/kei/v2/chat/KeiChatPipelineControlTest.java](../knowledge-extract-inject/src/test/java/com/wuba/kei/v2/chat/KeiChatPipelineControlTest.java) |
| 计划应用及契约处理 | [knowledge-extract-inject/src/test/java/com/wuba/kei/v2/loop/plan/PlanPoolApplyDriverTest.java](../knowledge-extract-inject/src/test/java/com/wuba/kei/v2/loop/plan/PlanPoolApplyDriverTest.java) |
| 单轮工具摘要与缺失信息 | [dialogue-simulation-core/src/test/java/com/wuba/dialogue/v1/singleturn/evaluate/ToolTraceSummaryFormatterTest.java](../dialogue-simulation-core/src/test/java/com/wuba/dialogue/v1/singleturn/evaluate/ToolTraceSummaryFormatterTest.java) |
| 跨版本配对与缺失样本 | [dialogue-simulation-core/src/test/java/com/wuba/dialogue/v1/singleturn/pairwise/SingleTurnPairwiseEvaluateServiceTest.java](../dialogue-simulation-core/src/test/java/com/wuba/dialogue/v1/singleturn/pairwise/SingleTurnPairwiseEvaluateServiceTest.java) |
| 多轮评估与版本比较 | [sandbox-simulation-core/src/test/java/com/wuba/sandboxsimulation/multiturn/MultiturnEvaluationServiceTest.java](../sandbox-simulation-core/src/test/java/com/wuba/sandboxsimulation/multiturn/MultiturnEvaluationServiceTest.java) |

**本地验证范围**　用 JDK 21 编译 Case 评估模块，通过 JUnit Platform 直接运行上表的 6 个 Case 测试类，共 64 个用例通过。另用合成样本调用系统消息、历史文本和工具摘要构造方法，得到 5.2、5.7 的实测结果。未发起真实业务调用。

**构建限制**　离线 Maven 缺少传递依赖 `junit:junit:4.8`。另一次运行中，[SkillBundleLoaderTest](../agent-skill-runtime/src/test/java/com/wuba/agentskill/skill/SkillBundleLoaderTest.java#L57) 仍断言普通文本附件的内容会被拼入系统消息，和[当前只列路径的逻辑](../agent-skill-runtime/src/main/java/com/wuba/agentskill/caller/L4jSkillCaller.java#L197)不一致，该用例失败。以上 64 个通过用例只覆盖 Case 模块所选范围，不能代表全仓构建通过。

**历史数据边界**　155 条样本的聚合已在本地复算。历史分数和实验指标按原材料引用，没有重新调用线上模型或复跑实验。[前端示例数据](../java-http-web/src/main/resources/static/js/data/sandbox-regression.js#L28)中的目标完成率是静态数值，不能当作后端实时计算或对外业绩。本文不包含线上消费、部署、实际发布或生产转化的验收结论。
