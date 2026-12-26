# ZPHire unified-c47-v1 训练数据说明

## 数据量

| 类别 | 条数 | 来源 |
| --- | ---: | --- |
| **训练集** | **1142** | 1027 真实双审 + 83 截断依据通过 + 32 合成 mock |
| **验证集** | **107** | 95 原样 + 10 v2 修复 + 2 v3 修复（**零 known_flaw**） |

## 训练集构成

| source_kind | 条数 | 说明 |
| --- | ---: | --- |
| `real_dual_reviewed` | 1027 | 原始生产对话，作者标注+独立复核双审通过 |
| `real_truncated_evidence_accepted` | 83 | 长上下文样本经确定性截断至 32K，依据复核确认截断后输入仍支撑目标行为 |
| `synthetic_mock` | 32 | 合成身份+隔离 mock 制作的缺失分支候选（交付/回执/去重/告知等），作者标注通过 |

> ⚠️ 合成 mock 不代表真实来源缺口已解决。交付正例的真实来源仍为 0。

## 场景分布与配比

| 场景 | n | 权重 | 有效占比 |
| --- | ---: | ---: | ---: |
| reply | 586 | ×0.85 | 45.9% |
| job_tools | 195 | ×1.0 | 18.0% |
| candidate_profile_tools | 164 | ×1.0 | 15.1% |
| read_skill | 82 | ×0.25 | 1.9% |
| job_qa_knowledge | 50 | ×1.0 | 4.6% |
| **current_job_eligibility_check** | **13** | **×5.0** | **6.0%** |
| **set_active_job** | **10** | **×5.0** | **4.6%** |
| delivery_authorized (synthetic) | 4 | ×1.0 | 0.4% |
| delivery_receipt_fail/success (synthetic) | 8 | ×1.0 | 0.7% |
| eligibility_fail/check (synthetic) | 8 | ×1.0 | 0.7% |
| paid_training/cert (synthetic) | 8 | ×1.0 | 0.7% |
| 其他（含新增单条分支） | 14 | ×1.0 | ~0.4% |

## 训练配置

```
tokenizer: Qwen/Qwen3-30B-A3B@ad44e777bcd18fa416d9da3bd8f70d33ebb85d39
context_budget: 32768
output_reserve: 1024
loss: 只监督 completion；system/user/tool/历史 assistant 全部 -100
sampling: 按行内 scene_weight 加权
```

## 验证集使用

107 条全部参与评分（零 known_flaw，v3 修复替代了原 2 条问题参考）。

```python
# 评分时不需要过滤
for row in validation_data:
    score(row)  # 全部有效
```

## 已知限制

1. **交付正例真实来源 = 0**：4 条 delivery_authorized 全部来自合成 mock
2. **选岗正例仅 10 条**（全部为真实来源，无合成增量）
3. **截断样本训练-部署差异**：83 条截断样本训练时 system 缺少部分政策段，但生产运行时使用完整 system
4. **合成 mock 的 system prompt 是精简版**（非完整生产规则），仅覆盖核心行为约束

## 文件结构

```
package/
├── manifest.json
├── prepared/
│   ├── train.unified.jsonl       ← 1142 行
│   └── validation.references.jsonl ← 107 行
├── metadata/summary.json
├── controls/verify_package.py
└── 统一包说明.txt
```

## 校验

```bash
tar xzf zphire-sft-unified-c47.tar.gz
python3 package/controls/verify_package.py
# {"data_integrity": "verified", "train": 1142, "validation": 107}
```

SHA256 归档: `a41f0fa6d2d2270b2d451e3b7d3c6efb815f51ff8e0bd4e69b530012ddf96113`
