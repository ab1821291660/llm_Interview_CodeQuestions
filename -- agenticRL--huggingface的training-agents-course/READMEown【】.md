



知乎：：https://www.zhihu.com/pin/2113774894349545617?native=1&scene=share&share_code=N98lFDVX91XV&utm_psn=2118637803877709342
课程带图片：：https://huggingface.co/learn/training-agents-course/unit4/advanced
git：：https://github.com/huggingface/training-agents-course
mopd-trl：：https://huggingface.co/blog/sergiopaniego/mopd-trl
                from datasets import interleave_datasets, load_dataset
                from trl.experimental.async_distillation import AsyncDistillationConfig, AsyncDistillationTrainer
                
                dataset = load_dataset("BytedTsinghua-SIA/Open-MOPD-Data", data_files="rl_prompt_mix/train.parquet", split="train")
                dataset = dataset.select_columns(["prompt", "domain"]).rename_column("domain", "teacher_id").shuffle(seed=42)
                # About half the prompts are instruction following, so sample math, code and IF 40/40/20
                dataset = interleave_datasets(
                    [dataset.filter(lambda row, d=domain: row["teacher_id"] == d) for domain in ("math", "code", "if")],
                    probabilities=[0.4, 0.4, 0.2],
                    seed=42,
                )
                
                config = AsyncDistillationConfig(
                    teacher_server_urls={
                        "math": "http://localhost:8001",
                        "code": "http://localhost:8002",
                        "if": "http://localhost:8003",
                    },
                    beta=1.0,  # reverse KL against the routed teacher
                    teacher_top_k=1,  # with beta=1.0 only the sampled token's teacher logprob is used
                    max_completion_length=16384,
                    vllm_server_timeout=3600,
                )
                trainer = AsyncDistillationTrainer(
                    model="BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT",
                    args=config,
                    train_dataset=dataset,
                )
                trainer.train()


Unit	Topic	What you’ll learn
Unit 0	Welcome	Course overview, onboarding, setup
Unit 1	Foundations	What it means to train an agent, how to read a trace, how to evaluate an agent
Unit 2	SFT on agent traces	Teaching a model by copying traces from a stronger one
Unit 3	Distillation	Learning from a teacher’s tokens or probabilities
Unit 4	RL with GRPO	Learning from a score on the model’s own answers
----
Unit 5	RL environments	Learning from acting in an environment over several turns, on data-analysis tasks
Unit 6	Harnesses and scale	Training asynchronously, one sandbox per rollout, and training through a real agent’s harness
----
Unit 7	Final project	Train Qwen3.5-2B on the data-analysis tasks with any method from the course and submit it for the Final certificate
📚 课程主要内容： 
🔹 Unit 0：课程介绍与环境配置 
🔹 Unit 1：Agent 训练基础，如何评估 Agent 的能力
🔹 Unit 2：SFT 监督微调，让小模型学习优秀 Agent 的执行轨迹 
🔹 Unit 3：Distillation（知识蒸馏），让小模型学习大模型 
🔹 Unit 4：Reinforcement Learning（强化学习），使用 GRPO 优化 Agent 
----单元2至5分别用不同的信号训练代理，
----第六单元改变训练的运行方式。
------第1至第4单元使用Qwen3-1.7B解决run_Python的Python问题，
------第5和第6单元使用Qwen3.5-2B回答有关数据文件的问题。
🔹 Unit 5：多轮交互环境中的强化学习：：	在数据分析任务中，通过多次在环境中行动来学习
🔹 Unit 6：Agent Harness 与大规模训练 ：：异步利用和扩展培训，每次推出一个沙箱，并通过真实代理的利用进行培训
----
🔹 Unit 7：最终实战项目，训练自己的 Agent 模型：：使用课程中的任何方法对Qwen3.5-2B进行数据分析任务的培训，并提交最终证书




##===================================##===================================
##===================================##===================================
##===================================##===================================
[![Training Agents](brand/readme-banner-1280x400.png)](https://huggingface.co/learn/training-agents-course)

# Training Agents

The Training Agents course teaches how language models are post-trained (supervised fine-tuning, distillation and reinforcement learning), using a coding agent as the running example in Units 1 to 4. Later units train a data-analysis agent in an RL environment and cover training through agent harnesses.

Every exercise is a script that runs on [Hugging Face Jobs](https://huggingface.co/docs/hub/jobs), so you don't need a GPU of your own. Doing all of them, with their evaluations, costs about $21 to $22.50.

- **Read the course:** [hf.co/learn/training-agents-course](https://huggingface.co/learn/training-agents-course)
- **Sign up:** follow the [course organization](https://huggingface.co/training-agents-course) on the Hub

Units 0 to 4 are out now, Units 5 to 7 are coming soon.

| Unit | Topic | Description |
| ---- | ----- | ----------- |
| 0 | Welcome | Onboarding and setup |
| 1 | Foundations | What it means to train an agent, traces, evaluation |
| 2 | SFT on agent traces | Learning from a stronger model's traces |
| 3 | Distillation | Learning from a teacher's tokens or probabilities |
| 4 | RL with GRPO | Learning from a score on the model's own answers |
| 5 | RL environments | Learning from acting in an environment, on data-analysis tasks |
| 6 | Harnesses and scale | Training through a real agent harness, async RL |
| 7 | Final project | Training the best data-analysis agent you can, for the Final certificate |

## Prerequisites

- Familiarity with LLMs. Fine-tuning experience helps but isn't required (see the [LLM Course](https://huggingface.co/learn/llm-course))
- Python and the command line
- A Hugging Face account ([hf.co/join](https://hf.co/join))

## Repository layout

- `units/en/`: course pages (`.mdx`) and `_toctree.yml`
- `scripts/unitN/`: the scripts each hands-on runs on HF Jobs, with pinned versions
- `tests/`: checks that the copies of shared code in the scripts stay identical
- `.github/workflows/`: documentation build with [doc-builder](https://github.com/huggingface/doc-builder), and the tests on every pull request

## Preview locally

```bash
pip install hf-doc-builder watchdog
doc-builder preview training-agents-course units/en --not_python_module
```

## Contributing

- Found a bug? Open an issue.
- Want to improve content? Submit a PR.
- Want to add a unit? Open an issue first to discuss it.

## Instructors

- [Sergio Paniego](https://huggingface.co/sergiopaniego), Hugging Face
- [Ben Burtenshaw](https://huggingface.co/burtenshaw), Hugging Face

## Citing the course

```bibtex
@misc{training-agents-course,
  author = {Paniego, Sergio and Burtenshaw, Ben},
  title = {Training Agents},
  year = {2026},
  howpublished = {\url{https://github.com/huggingface/training-agents-course}},
  note = {GitHub repository},
}
```
