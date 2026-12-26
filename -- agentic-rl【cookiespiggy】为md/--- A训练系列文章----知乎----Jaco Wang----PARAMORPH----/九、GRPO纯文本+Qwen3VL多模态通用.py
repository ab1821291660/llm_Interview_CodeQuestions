



# url::https://zhuanlan.zhihu.com/p/2087981632183715019 ----


# -*- coding: utf-8 -*-
# GRPO 完整损失计算代码（与本文案例 1:1 对齐，含维度 Shape 跟踪）
# 任务场景：batch_size=2 个 prompt，每个 prompt 生成 sample_size=2 条回答，总样本数 N=4 ##===================================##===================================##===================================
import math
# ===================== 1. 超参数配置（与教程完全一致） =====================
batch_size = 2       # 批次 Prompt 数量 B=2
sample_size = 2      # 单 Prompt 生成样本数 K=2
kl_weight = 0.1      # KL 惩罚系数 beta
advantage_clip = 2   # 优势值裁剪阈值 正负 c
eps = 1e-8           # 防止除 0、log(0) 的极小值
# ===================== 2. 模型输出与真值标签（教程案例固定值） =====================
# 模型生成结果：shape=[4] 总 4 条生成样本
gen_texts = ["2", "3", "5", "4"]
# 对应每条样本的真实标签：shape=[4]
gt_texts  = ["2", "2", "4", "4"]
# 策略与参考模型对生成 token 的概率（已过 softmax，非 logits）：shape=[4]
policy_probs = [0.8, 0.2, 0.1, 0.9]
ref_probs    = [0.7, 0.3, 0.2, 0.8]




# ===================== 3. 规则奖励计算（二值奖励） =====================
# 规则：生成与标签一致=1.0，错误=0.0
rewards = []
for gen, gt in zip(gen_texts, gt_texts):
    rewards.append(1.0 if gen == gt else 0.0)
# rewards = [1.0, 0.0, 0.0, 1.0]
# ===================== 4. 组内归一化优势计算（GRPO 核心，替代 Critic） =====================
# 分组规则：按 prompt 分组，每组 K=2 个样本，组内归一化得到相对优势
advantages = []
for i in range(batch_size):
    # 截取当前 prompt 对应的一组奖励，group_r.shape=[2]
    group_r = rewards[i * sample_size : (i + 1) * sample_size]
    # 组内均值
    mu = sum(group_r) / sample_size
    # 组内标准差，除以 K 为有偏估计
    sigma = (sum([(r - mu) ** 2 for r in group_r]) / sample_size) ** 0.5
    # 均值标准差归一化，得到相对优势
    group_adv = [(r - mu) / (sigma + eps) for r in group_r]
    # 优势值裁剪，抑制极端梯度
    group_adv = [max(min(a, advantage_clip), -advantage_clip) for a in group_adv]
    advantages.extend(group_adv)
# advantages = [1.0, -1.0, -1.0, 1.0]


# ===================== 5. 逐样本 KL 散度计算（约束模型更新幅度） =====================
# 单 token 输出简化为二元分布，KL 恒非负 ##===================================
# 两项都要算：p·log(p/q) 加 (1-p)·log((1-p)/(1-q)) ##===================================
kl_list = []
for p, q in zip(policy_probs, ref_probs):
    kl = p * math.log((p + eps) / (q + eps)) + (1 - p) * math.log(
        (1 - p + eps) / (1 - q + eps)
    )
    kl_list.append(kl)
# kl_list 约为 [0.0257, 0.0257, 0.0367, 0.0367]
kl_mean = sum(kl_list) / len(kl_list)        # 约 0.0312


# ===================== 6. GRPO 策略损失计算 =====================
# 损失公式：policy_loss = -mean(Advantage * log_prob)
policy_loss = 0.0
for adv, prob in zip(advantages, policy_probs):
    # 加权负对数似然：优势为正推高概率，优势为负压低概率 ##===================================##===================================##===================================
    policy_loss -= adv * math.log(prob + eps)
policy_loss = policy_loss / len(advantages)##4=B*K #约-0.8959

# ===================== 7. 总损失汇总 =====================
# 总损失 = 策略梯度损失 + KL 正则惩罚项
total_loss = policy_loss    + kl_weight * kl_mean   #约-0.8928 ##===================================##===================================##===================================

print("rewards    :", rewards)##4=B*K
print("advantages :", advantages)##4=B*K
print(f"kl_mean     = {kl_mean:.6f}")
print(f"policy_loss = {policy_loss:.6f}")
print(f"total_loss  = {total_loss:.6f}")




GRPO纯文本+多模态通用，但Qwen3-VL 在奖励设计、参数更新策略上还有几个原理层面的差异，同时有几个训练要点需要单独说明。
3.1 核心原理差异
① 奖励函数的多模态拆解
纯文本 GRPO 的奖励通常聚焦「答案正确性 + 格式合规」两个维度。
Qwen3-VL 多模态场景下，奖励需额外引入「视觉感知正确性」这一维度：模型是否真正引用了图像中的具体区域、空间位置、对象属性，而非仅凭文本先验蒙对。例如视觉问答任务的奖励可拆解为「答案正确 + 格式合规 + 引用图中具体区域」三项加权，第三项是多模态 GRPO 独有的对齐信号。
② 【VLM模型冻结】视觉编码层与融合层的梯度策略
Qwen3-VL 的强化微调通常不会全量微调所有参数。
视觉编码器（SigLIP-2，详见第八篇）已经过大规模多语言图文对比预训练与掩码预测训练，视觉特征本身已充分对齐，全量微调反而容易破坏已学到的视觉表征，因此训练时通常将视觉层冻结或仅解冻最后几个 Block。
GRPO 更新的主体是 LLM 主干。
Merger 融合层是图文对齐的核心桥梁，可训练参数占比小、训练效率高，通常也参与训练。通过强化 Merger，能让视觉 Token 与文本 Token 的对齐进一步贴合奖励信号，实现真正的「视觉感知加文本表达」双对齐。


3.2 超参数核心作用说明
sample_size（K 值）：K 越大，组内样本差异越丰富，优势计算越精准，但显存开销线性增加，多模态模型微调建议 K 取 4 到 8，K=2 时一旦组内得分相同就会出现零优势。
kl_weight：权重过大会压制模型学习能力，权重过小易训练崩塌。


3.3 常见训练问题与解决方案
训练后期模型容易输出重复、空洞文本：KL惩罚强度不足，模型大幅偏离预训练语言分布。可适当调大 kl_weight，约束模型不要偏离基准模型太远。
梯度爆炸、损失出现异常值：组内全部回答奖励分数一致，标准差等于 0，，，，归一化计算异常。在组归一化分母添加极小值 epsilon，推荐设置 1e-8，防止除零。
多模态场景图文对齐效果退化：图像主干网络参数更新幅度过大，图像编码能力被破坏。可给视觉 backbone 使用更小学习率，或冻结部分视觉层。
训练全程 loss 几乎无变化：二值奖励场景下，同一 prompt 产出的 K 条回答全部答对 / 全部答错，组内所有优势值恒等于 0，无法贡献梯度。可以细化奖励打分粒度，或者增大每组生成样本数量 K。


4. 全文回顾
回到开篇的问题：Qwen3-VL架构强、看得准，但怎么让它「答得更好、更贴合人类意图」？答案就是把 SFT 模型送进 GRPO 强化微调流程。
与PPO相比，，GRPO删掉Critic，在可验证任务上配合规则奖励时-也可以省掉 RM，仅靠 Actor 与 Ref 完成强化对齐，是当前多模态大模型强化微调的常用选择。
GRPO 训练全流程可以串成一条闭环：
先按 prompt 批量生成 K 个响应，
并用规则函数或 RM 打分；
再按 prompt 分组做组内归一化算出相对优势值，替代 PPO 的 Critic；
同步从 Actor 与冻结 Ref 提取生成概率算 KL 惩罚，约束更新幅度；
最后用策略梯度损失加 KL 损失做反向传播，只更新 Actor、Ref 冻结不参与。多轮迭代后模型在保留预训练能力的前提下逐步贴合奖励信号，回答更精炼、逻辑更严谨。



