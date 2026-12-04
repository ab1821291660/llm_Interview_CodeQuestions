


## 🧭 题目导航

| 子目录 | 题目个数 | 单个题目 | 单个题目对应的链接（点击可跳转） |
|---|---:|---|---|
| 分词token | 1 | 字节对编码（BPE） | [bpe.py](codes/分词token/bpe.py) |
| 基础 | 9 | 实现 Dropout | [dropout.py](codes/基础/dropout.py) |
| 基础 | 9 | Embedding 层 | [embedding.py](codes/基础/embedding.py) |
| 基础 | 9 | GELU 激活函数 | [gelu.py](codes/基础/gelu.py) |
| 基础 | 9 | 简单线性层 | [linear.py](codes/基础/linear.py) |
| 基础 | 9 | 线性回归 | [linear_regression.py](codes/基础/linear_regression.py) |
| 基础 | 9 | 实现 ReLU | [relu.py](codes/基础/relu.py) |
| 基础 | 9 | 实现 Softmax | [softmax.py](codes/基础/softmax.py) |
| 基础 | 9 | SwiGLU 激活函数 | [swiglu.py](codes/基础/swiglu.py) |
| 基础 | 9 | Kaiming 初始化 | [weight_init.py](codes/基础/weight_init.py) |
| 归一化 | 3 | 实现 BatchNorm | [batchnorm.py](codes/归一化/batchnorm.py) |
| 归一化 | 3 | 实现 LayerNorm | [layernorm.py](codes/归一化/layernorm.py) |
| 归一化 | 3 | 实现 RMSNorm | [rmsnorm.py](codes/归一化/rmsnorm.py) |
| 注意力 | 10 | Softmax 注意力 | [attention.py](codes/注意力/attention.py) |
| 注意力 | 10 | 因果自注意力 | [causal_attention.py](codes/注意力/causal_attention.py) |
| 注意力 | 10 | 多头交叉注意力 | [cross_attention.py](codes/注意力/cross_attention.py) |
| 注意力 | 10 | 差分注意力 | [diff_attention.py](codes/注意力/diff_attention.py) |
| 注意力 | 10 | Flash Attention（分块） | [flash_attention.py](codes/注意力/flash_attention.py) |
| 注意力 | 10 | 分组查询注意力（GQA） | [gqa.py](codes/注意力/gqa.py) |
| 注意力 | 10 | 线性自注意力 | [linear_attention.py](codes/注意力/linear_attention.py) |
| 注意力 | 10 | 多头注意力 | [mha.py](codes/注意力/mha.py) |
| 注意力 | 10 | 多头潜在注意力（MLA） | [mla.py](codes/注意力/mla.py) |
| 注意力 | 10 | 滑动窗口注意力 | [sliding_window.py](codes/注意力/sliding_window.py) |
| 位置编码 | 4 | ALiBi 注意力 | [alibi.py](codes/位置编码/alibi.py) |
| 位置编码 | 4 | NTK-aware RoPE 缩放 | [ntk_rope.py](codes/位置编码/ntk_rope.py) |
| 位置编码 | 4 | 旋转位置编码（RoPE） | [rope.py](codes/位置编码/rope.py) |
| 位置编码 | 4 | 正弦位置编码 | [sinusoidal_pe.py](codes/位置编码/sinusoidal_pe.py) |
| 架构 | 9 | 二维卷积 | [conv2d.py](codes/架构/conv2d.py) |
| 架构 | 9 | 深度可分离卷积 | [depthwise_conv.py](codes/架构/depthwise_conv.py) |
| 架构 | 9 | GPT-2 Transformer Block | [gpt2_block.py](codes/架构/gpt2_block.py) |
| 架构 | 9 | 二维最大池化 | [max_pool2d.py](codes/架构/max_pool2d.py) |
| 架构 | 9 | SwiGLU MLP | [mlp.py](codes/架构/mlp.py) |
| 架构 | 9 | 混合专家（MoE） | [moe.py](codes/架构/moe.py) |
| 架构 | 9 | MoE 负载均衡损失 | [moe_load_balance.py](codes/架构/moe_load_balance.py) |
| 架构 | 9 | ViT Transformer Block | [vit_block.py](codes/架构/vit_block.py) |
| 架构 | 9 | ViT Patch Embedding | [vit_patch.py](codes/架构/vit_patch.py) |
| 训练 | 6 | 激活检查点 | [activation_checkpointing.py](codes/训练/activation_checkpointing.py) |
| 训练 | 6 | Adam 优化器 | [adam.py](codes/训练/adam.py) |
| 训练 | 6 | 余弦学习率调度（含预热） | [cosine_lr.py](codes/训练/cosine_lr.py) |
| 训练 | 6 | 梯度累积 | [gradient_accumulation.py](codes/训练/gradient_accumulation.py) |
| 训练 | 6 | 梯度范数裁剪 | [gradient_clipping.py](codes/训练/gradient_clipping.py) |
| 训练 | 6 | 混合精度训练步骤 | [mixed_precision.py](codes/训练/mixed_precision.py) |
| 分布式 | 3 | FSDP 训练步骤 | [fsdp_step.py](codes/分布式/fsdp_step.py) |
| 分布式 | 3 | 环形注意力 | [ring_attention.py](codes/分布式/ring_attention.py) |
| 分布式 | 3 | 张量并行 MLP | [tensor_parallel.py](codes/分布式/tensor_parallel.py) |
| sft适配 | 2 | LoRA（低秩适配） | [lora.py](codes/sft适配/lora.py) |
| sft适配 | 2 | QLoRA | [qlora.py](codes/sft适配/qlora.py) |
| RL对齐 | 5 | DPO 损失 | [dpo_loss.py](codes/RL对齐/dpo_loss.py) |
| RL对齐 | 5 | GRPO 损失 | [grpo_loss.py](codes/RL对齐/grpo_loss.py) |
| RL对齐 | 5 | PPO 损失 | [ppo_loss.py](codes/RL对齐/ppo_loss.py) |
| RL对齐 | 5 | OPD（同策略蒸馏）损失 | [opd_loss.py](codes/RL对齐/opd_loss.py) |
| RL对齐 | 5 | Bradley-Terry 奖励模型 | [reward_model.py](codes/RL对齐/reward_model.py) |
| 推理 | 6 | 束搜索解码 | [beam_search.py](codes/推理/beam_search.py) |
| 推理 | 6 | INT8 量化线性层 | [int8_quantization.py](codes/推理/int8_quantization.py) |
| 推理 | 6 | KV Cache 注意力 | [kv_cache.py](codes/推理/kv_cache.py) |
| 推理 | 6 | 分页注意力 | [paged_attention.py](codes/推理/paged_attention.py) |
| 推理 | 6 | 推测解码 | [speculative_decoding.py](codes/推理/speculative_decoding.py) |
| 推理 | 6 | Top-k / Top-p 采样 | [topk_sampling.py](codes/推理/topk_sampling.py) |
| 推理搜索 | 2 | 推理蒙特卡洛树搜索 | [mcts_search.py](codes/推理搜索/mcts_search.py) |
| 推理搜索 | 2 | 多 Token 预测 | [multi_token_prediction.py](codes/推理搜索/multi_token_prediction.py) |
| 损失 | 4 | 对比损失（InfoNCE） | [contrastive_loss.py](codes/损失/contrastive_loss.py) |
| 损失 | 4 | 交叉熵损失 | [cross_entropy.py](codes/损失/cross_entropy.py) |
| 损失 | 4 | Focal Loss | [focal_loss.py](codes/损失/focal_loss.py) |
| 损失 | 4 | 标签平滑损失 | [label_smoothing.py](codes/损失/label_smoothing.py) |
| 扩散与DiT | 4 | 自适应层归一化 Zero | [adaln_zero.py](codes/扩散与DiT/adaln_zero.py) |
| 扩散与DiT | 4 | DDIM 采样步骤 | [ddim_step.py](codes/扩散与DiT/ddim_step.py) |
| 扩散与DiT | 4 | 流匹配损失 | [flow_matching.py](codes/扩散与DiT/flow_matching.py) |
| 扩散与DiT | 4 | 扩散噪声调度 | [noise_schedule.py](codes/扩散与DiT/noise_schedule.py) |
| SSM | 1 | Mamba SSM 步骤 | [mamba_ssm.py](codes/SSM/mamba_ssm.py) |
| 图神经网络 | 8 | 图自编码器（GAE） | [gae.py](codes/图神经网络/gae.py) |
| 图神经网络 | 8 | GAT 层（图注意力） | [gat_layer.py](codes/图神经网络/gat_layer.py) |
| 图神经网络 | 8 | GCN 层（图卷积） | [gcn_layer.py](codes/图神经网络/gcn_layer.py) |
| 图神经网络 | 8 | GIN 层（图同构网络） | [gin_layer.py](codes/图神经网络/gin_layer.py) |
| 图神经网络 | 8 | 图读出（图级池化） | [graph_readout.py](codes/图神经网络/graph_readout.py) |
| 图神经网络 | 8 | GraphSAGE 层 | [graphsage_layer.py](codes/图神经网络/graphsage_layer.py) |
| 图神经网络 | 8 | 链接预测 | [link_prediction.py](codes/图神经网络/link_prediction.py) |
| 图神经网络 | 8 | MPNN 层（消息传递） | [mpnn_layer.py](codes/图神经网络/mpnn_layer.py) |


## 📋 题目一览
77 道题，按方向分组：

| 子目录   | 题目个数 | 题目                                                                                              |
|--------|------| ------------------------------------------------------------------------------------------------- |
| 分词token | 1    |BPE                                                                                              |
| 基础     | 9    |ReLU、Softmax、GELU、SwiGLU、Dropout、Embedding、Linear、Kaiming 初始化、线性回归                 |
| 归一化    | 3    |LayerNorm、BatchNorm、RMSNorm                                                                     |
| 注意力    | 10   |缩放点积、多头、因果、交叉、GQA、滑动窗口、线性、Flash、差分注意力、MLA                           |
| 位置编码   | 4    |正弦编码、RoPE、ALiBi、NTK-aware RoPE                                                             |
| 架构     | 9    |SwiGLU MLP、GPT-2 Block、ViT Patch、ViT Block、Conv2D、Max Pool、深度可分离卷积、MoE、MoE 负载均衡 |
| 训练     | 6    |Adam、余弦学习率、梯度裁剪、梯度累积、混合精度、激活检查点                                        |
| 分布式    | 3    |张量并行、FSDP、环形注意力                                                                        |
| sft适配  | 2    |LoRA、QLoRA                                                                                       |
| RL对齐   | 5    |DPO、GRPO、OPD、PPO、奖励模型                                  |
| 推理     | 6    |KV Cache、Top-k 采样、束搜索、推测解码、INT8 量化、分页注意力                                |
| 推理搜索   | 2    |MCTS、多 Token 预测                                                                               |
| 损失     | 4    |交叉熵、标签平滑、Focal Loss、对比损失                                 |
| 扩散与DiT | 4    |噪声调度、DDIM 步骤、流匹配、adaLN-Zero                                                           |
| SSM    | 1    |Mamba SSM                                                                                         |
| 图神经网络  | 8    |GCN、Graph Readout、GAT、GIN、MPNN、GraphSAGE、链接预测、图自编码器                               |



## 学习路径
不知道从哪下手？挑一条适合自己的：
| 路径                           | 题数 | 覆盖内容                                        |
| ------------------------------ | ---- | ----------------------------------------------- |
| **Transformer 内部机制** | 12   | 激活函数 → 归一化 → 注意力 → GPT-2 Block     |
| **注意力与位置编码**     | 13   | 所有注意力变体 + RoPE、ALiBi、NTK-RoPE          |
| **从零训练 GPT**         | 15   | Embedding → 架构 → 损失 → 优化器 → 训练技巧 |
| **推理与分布式**         | 9    | KV Cache、量化、采样、张量并行、FSDP            |
| **对齐**                | 5   | 奖励模型 → DPO → GRPO → OPD → PPO         |
| **推理搜索**             | 1    |  MCTS          |
| **ViT 全流程**           | 7    | 卷积 → Patch Embedding → ViT Block            |
| **扩散模型与 DiT**       | 5    | 噪声调度 → DDIM → 流匹配 → adaLN-Zero        |
| **LLM 前沿架构**         | 7    | GQA、差分注意力、MLA、MoE、多 Token 预测        |
| **图神经网络**           | 8    | GCN → GAT → GIN → MPNN → GraphSAGE → 链接预测 → GAE |
```
路径导航：
基础 ──→ Transformer 内部机制 ──→ 从零训练 GPT
                 │                        │
                 ▼                        ▼
        注意力与位置编码            推理与分布式
                 │                        │
                 ▼                        ▼
        LLM 前沿架构              对齐与推理搜索
                 │
          ┌──────┼──────┐
          ▼      ▼      ▼
     ViT 全流程  扩散   图神经网络
```


## 参考资料： 
https://github.com/whwangovo --知乎https://zhuanlan.zhihu.com/p/2025589689353028602 whwangovo王伟杭【llm的手撕算法题】

https://github.com/duoan/TorchCode --【新增opd仅1题】评测引擎（题目定义 + 测试执行并验证提交的代码）：基于duoan的TorchCode的torch_judge
https://github.com/duoan/neetcode-submissions/ --基础leecode
https://github.com/duoan/micro-trainer --分布式py----


---- https://github.com/Zchary1106/agent-interview-hub  【】300+Agent面试题带答案
---- https://github.com/km1994/AIGC-Interview-Book 【km1994的星球】




## prompt整合： 
1）基于表格，在llm_Interview_Questions中新建各个子目录，并将torch_judge/tasks下的相应文件copy到各个子目录下
2）统计各个子目录下的文件数，与表格中的题目个数进行对照，分析差异


改造llm_Interview_Questions/_registry.py中的文件读取方式，能获取全部的76个TASKS，并执行list_tasks函数返回结果
执行这个函数get_task(grpo_loss)，返回完整结果
llm_Interview_Questions/_registry.py能获取全部的76个TASKS,，并执行list_tasks函数返回结果,执行这个函数get_task(grpo_loss)，返回完整结果


1）对这76个.py文件进行改写。1）TASK内容不变，将TASK中的"solution"放到py文件函数中，"demo"放到if __name__ == "__main__":下当作测试文件
2）运行这76个改写的.py，统计测试通过率
        改写内容：
        TASK 字典原文保持不变。
        将 TASK["solution"] 复制为真实可执行的函数或类。
        将 TASK["demo"] 放入 if __name__ == "__main__":。
        为实现代码补充必要的 torch、Tensor、nn、F、math 导入。
        ddim_step、mcts_search 的 demo 原字符串存在换行转义错误，仅在可执行副本中修复，TASK 未修改。
检查项	结果	通过率
Python静态编译独立执行 76/76	100%
包含 demo 的文件	68/68	100%
无 demo、仅加载实现	8/8	100%
demo 覆盖率	68/76	89.47%
注册表加载	76/76	100%
        [图神经网络]没有 demo 的 8 个文件是：
        gae
        gat_layer
        gcn_layer
        gin_layer
        graphsage_layer
        graph_readout
        link_prediction
        mpnn_layer

在README.md中新增【题目导航】的表格，| 子目录   | 题目个数 | 单个题目   | 单个题目对应的连接-点击可跳转| 


在TorchCode目录下，tasks_desc对应41个task，solutions对应41个task的"solution"
1）将这41个task分别 归属到codes的子目录下(格式保持一致，task 解题solution 测试)，需要新增子目录的可新建并归属，但必须跳过与codes的子目录下重复的task题
2）列出这41个task的  归属到codes的子目录情况，"归属：归属到xx子目录下的/xx.py" 
"新增：新增到xx子目录下的/xx.py" 
重复跳过的格式为"重复跳过：与xx子目录下的/xx.py重复"
        `已完成：41 题中新增 1 题、重复跳过 40 题，无需新增子目录，也未覆盖已有题目。
        新增了 [opd_loss.py]，包含完整TASK、Notebook原解答、7个测试和可执行Demo
        bpe — 归属：归属到分词token子目录下的/bpe.py
        int8_quantization — 重复跳过：与推理子目录下的/int8_quantization.py重复
        dpo_loss — 重复跳过：与RL对齐子目录下的/dpo_loss.py重复
        grpo_loss — 重复跳过：与RL对齐子目录下的/grpo_loss.py重复
        ppo_loss — 重复跳过：与RL对齐子目录下的/ppo_loss.py重复
        linear_regression — 重复跳过：与基础子目录下的/linear_regression.py重复
        opd_loss — 新增：新增到RL对齐子目录下的/opd_loss.py
        校验结果：
        TorchCode 映射：41/41
        codes 静态编译：77/77
        注册表发现：77/77
        OPD Notebook 解答一致性：通过
        OPD 测试：7/7
        OPD Demo：执行通过
        其余重复的 40 个文件未改动`




