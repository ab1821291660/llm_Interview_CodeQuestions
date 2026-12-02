"""OPD (On-Policy Distillation) Loss task."""

TASK = {
    "title": "OPD (On-Policy Distillation) Loss",
    "title_zh": "OPD（同策略蒸馏）损失",
    "difficulty": "Hard",
    "description_en": "Implement the OPD (On-Policy Distillation) reverse-KL loss.\n\nOPD distills one or more teacher policies into a student policy on student-generated data. The objective uses reverse KL from the student to each frozen teacher, supports weighted teachers and masked tokens, and applies temperature scaling.\n\n**Signature:** `opd_loss(student_logits, teacher_logits, teacher_weights=None, mask=None, temperature=1.0) -> Tensor`\n\n**Parameters:**\n- `student_logits` — student logits with shape `(..., V)`\n- `teacher_logits` — one teacher with shape `(..., V)`, or multiple teachers with shape `(T, ..., V)`\n- `teacher_weights` — optional normalized teacher weights with shape `(T,)`\n- `mask` — optional token mask with shape `(...)`; 1 includes a token and 0 ignores it\n- `temperature` — softmax temperature used for distillation\n\n**Returns:** scalar reverse-KL loss\n\n**Constraints:**\n- Compute `KL(pi_student || pi_teacher)` for every teacher\n- Treat teacher logits as frozen targets\n- Normalize supplied teacher weights\n- Average only unmasked tokens when a mask is supplied\n- Multiply the final loss by `temperature ** 2`",
    "description_zh": "实现 OPD（同策略蒸馏）的反向 KL 损失。\n\nOPD 在学生策略生成的数据上，将一个或多个教师策略蒸馏到学生策略中。目标函数计算学生到各个冻结教师的反向 KL，支持教师加权、token 掩码和温度缩放。\n\n**签名:** `opd_loss(student_logits, teacher_logits, teacher_weights=None, mask=None, temperature=1.0) -> Tensor`\n\n**参数:**\n- `student_logits` — 学生模型 logits，形状为 `(..., V)`\n- `teacher_logits` — 单教师形状为 `(..., V)`，多教师形状为 `(T, ..., V)`\n- `teacher_weights` — 可选的教师权重，形状为 `(T,)`，函数内部归一化\n- `mask` — 可选的 token 掩码，形状为 `(...)`；1 表示计入，0 表示忽略\n- `temperature` — 蒸馏使用的 softmax 温度\n\n**返回:** 标量反向 KL 损失\n\n**约束:**\n- 对每个教师计算 `KL(pi_student || pi_teacher)`\n- 教师 logits 必须作为冻结目标\n- 对传入的教师权重做归一化\n- 提供掩码时只平均未被掩码的 token\n- 最终损失乘以 `temperature ** 2`",
    "function_name": "opd_loss",
    "hint": (
        "Compute reverse KL from the student to each teacher: "
        "KL(pi_student || pi_teacher) = sum_v p_student(v) * "
        "(log p_student(v) - log p_teacher(v)). Average teacher KLs with "
        "teacher_weights, apply mask over tokens if provided, and multiply by "
        "temperature ** 2."
    ),
    "hint_zh": (
        "计算学生到每个教师的反向 KL："
        "KL(pi_student || pi_teacher) = sum_v p_student(v) * "
        "(log p_student(v) - log p_teacher(v))。使用 teacher_weights 对教师 KL 加权，"
        "按需应用 token 掩码，最后乘以 temperature ** 2。"
    ),
    "tests": [
        {
            "name": "Basic shape & type",
            "code": "\n"
            "import torch\n"
            "from torch import Tensor\n"
            "student_logits = torch.randn(2, 3, 5, requires_grad=True)\n"
            "teacher_logits = torch.randn(2, 3, 5)\n"
            "loss = {fn}(student_logits, teacher_logits)\n"
            "assert isinstance(loss, Tensor) and loss.dim() == 0, 'Loss must be a scalar Tensor'\n"
        },
        {
            "name": "Zero when student matches teacher",
            "code": "\n"
            "import torch\n"
            "torch.manual_seed(0)\n"
            "student_logits = torch.randn(2, 3, 4, requires_grad=True)\n"
            "teacher_logits = student_logits.detach().clone()\n"
            "loss = {fn}(student_logits, teacher_logits)\n"
            "assert torch.allclose(loss, torch.tensor(0.0), atol=1e-6), f'Expected near-zero loss, got {loss.item():.8f}'\n"
        },
        {
            "name": "Numeric check vs single-teacher reverse KL",
            "code": "\n"
            "import torch\n"
            "import torch.nn.functional as F\n"
            "student_logits = torch.tensor([[[2.0, 0.0, -1.0], [0.5, 1.0, -0.5]]])\n"
            "teacher_logits = torch.tensor([[[1.0, 1.5, -0.5], [0.0, 2.0, -1.0]]])\n"
            "student_logits = student_logits.requires_grad_()\n"
            "loss = {fn}(student_logits, teacher_logits)\n"
            "s_logp = F.log_softmax(student_logits, dim=-1)\n"
            "t_logp = F.log_softmax(teacher_logits, dim=-1)\n"
            "expected = (s_logp.exp() * (s_logp - t_logp)).sum(dim=-1).mean()\n"
            "assert torch.allclose(loss, expected, atol=1e-6), f'{loss.item():.6f} vs {expected.item():.6f}'\n"
        },
        {
            "name": "Multi-teacher weighted reverse KL",
            "code": "\n"
            "import torch\n"
            "import torch.nn.functional as F\n"
            "student_logits = torch.tensor([[[1.0, 0.0], [0.0, 1.0]]], requires_grad=True)\n"
            "teacher_logits = torch.stack([\n"
            "    torch.tensor([[[2.0, -1.0], [1.0, 0.0]]]),\n"
            "    torch.tensor([[[-1.0, 2.0], [0.0, 1.0]]]),\n"
            "])\n"
            "weights = torch.tensor([0.25, 0.75])\n"
            "loss = {fn}(student_logits, teacher_logits, teacher_weights=weights)\n"
            "s_logp = F.log_softmax(student_logits, dim=-1)\n"
            "s_prob = s_logp.exp()\n"
            "t_logp = F.log_softmax(teacher_logits, dim=-1)\n"
            "kl = (s_prob.unsqueeze(0) * (s_logp.unsqueeze(0) - t_logp)).sum(dim=-1)\n"
            "expected = (weights.view(-1, 1, 1) * kl).sum(dim=0).mean()\n"
            "assert torch.allclose(loss, expected, atol=1e-6), f'{loss.item():.6f} vs {expected.item():.6f}'\n"
        },
        {
            "name": "Mask ignores padded tokens",
            "code": "\n"
            "import torch\n"
            "import torch.nn.functional as F\n"
            "student_logits = torch.tensor([[[2.0, 0.0], [0.0, 2.0], [1.0, 1.0]]], requires_grad=True)\n"
            "teacher_logits = torch.tensor([[[0.0, 2.0], [0.0, 2.0], [100.0, -100.0]]])\n"
            "mask = torch.tensor([[1.0, 1.0, 0.0]])\n"
            "loss = {fn}(student_logits, teacher_logits, mask=mask)\n"
            "s_logp = F.log_softmax(student_logits, dim=-1)\n"
            "t_logp = F.log_softmax(teacher_logits, dim=-1)\n"
            "per_token = (s_logp.exp() * (s_logp - t_logp)).sum(dim=-1)\n"
            "expected = (per_token * mask).sum() / mask.sum()\n"
            "assert torch.allclose(loss, expected, atol=1e-6), 'Masked positions should not affect the loss'\n"
        },
        {
            "name": "Gradient flows only through student logits",
            "code": "\n"
            "import torch\n"
            "student_logits = torch.randn(2, 3, 4, requires_grad=True)\n"
            "teacher_logits = torch.randn(2, 3, 4, requires_grad=True)\n"
            "loss = {fn}(student_logits, teacher_logits)\n"
            "loss.backward()\n"
            "assert student_logits.grad is not None, 'Student logits should receive gradients'\n"
            "assert teacher_logits.grad is None, 'Teacher logits should be treated as frozen targets'\n"
        },
        {
            "name": "Temperature scaling",
            "code": "\n"
            "import torch\n"
            "import torch.nn.functional as F\n"
            "student_logits = torch.tensor([[[2.0, 0.0, -1.0]]], requires_grad=True)\n"
            "teacher_logits = torch.tensor([[[0.0, 1.0, -1.0]]])\n"
            "temperature = 2.0\n"
            "loss = {fn}(student_logits, teacher_logits, temperature=temperature)\n"
            "s_logp = F.log_softmax(student_logits / temperature, dim=-1)\n"
            "t_logp = F.log_softmax(teacher_logits / temperature, dim=-1)\n"
            "expected = (s_logp.exp() * (s_logp - t_logp)).sum(dim=-1).mean() * (temperature ** 2)\n"
            "assert torch.allclose(loss, expected, atol=1e-6), f'{loss.item():.6f} vs {expected.item():.6f}'\n"
        },
    ],
    "solution": '''def opd_loss(student_logits: Tensor,
             teacher_logits: Tensor,
             teacher_weights: Tensor | None = None,
             mask: Tensor | None = None,
             temperature: float = 1.0) -> Tensor:
    """On-Policy Distillation (OPD) reverse-KL loss.

    student_logits: (..., V) logits from the student policy
    teacher_logits: (..., V) for one teacher, or (T, ..., V) for T teachers
    teacher_weights: optional (T,) weights, normalized internally
    mask: optional (...) token mask, where 1 = include and 0 = ignore
    temperature: softmax temperature used for distillation
    returns: scalar loss (Tensor)
    """
    if teacher_logits.dim() == student_logits.dim():
        teacher_logits = teacher_logits.unsqueeze(0)
    elif teacher_logits.dim() != student_logits.dim() + 1:
        raise ValueError('teacher_logits must have shape (..., V) or (T, ..., V)')

    teacher_logits = teacher_logits.detach()
    t = float(temperature)

    student_logp = F.log_softmax(student_logits / t, dim=-1)
    student_prob = student_logp.exp()
    teacher_logp = F.log_softmax(teacher_logits / t, dim=-1)

    per_teacher_kl = (
        student_prob.unsqueeze(0) * (student_logp.unsqueeze(0) - teacher_logp)
    ).sum(dim=-1)

    num_teachers = per_teacher_kl.shape[0]
    if teacher_weights is None:
        weights = torch.full(
            (num_teachers,),
            1.0 / num_teachers,
            dtype=per_teacher_kl.dtype,
            device=per_teacher_kl.device,
        )
    else:
        weights = teacher_weights.to(dtype=per_teacher_kl.dtype, device=per_teacher_kl.device)
        weights = weights / weights.sum()

    view_shape = (num_teachers,) + (1,) * (per_teacher_kl.dim() - 1)
    per_token_kl = (weights.view(view_shape) * per_teacher_kl).sum(dim=0)

    if mask is not None:
        mask = mask.to(dtype=per_token_kl.dtype, device=per_token_kl.device)
        loss = (per_token_kl * mask).sum() / mask.sum().clamp_min(1.0)
    else:
        loss = per_token_kl.mean()

    return loss * (t ** 2)''',
    "demo": """student_logits = torch.tensor([[[2.0, 0.0, -1.0], [0.5, 1.0, -0.5]]])
teacher_logits = torch.tensor([[[1.0, 1.5, -0.5], [0.0, 2.0, -1.0]]])
print('Loss:', opd_loss(student_logits, teacher_logits).item())""",
}

# Executable implementation copied from TASK metadata.
import torch
import torch.nn.functional as F
from torch import Tensor


def opd_loss(student_logits: Tensor,
             teacher_logits: Tensor,
             teacher_weights: Tensor | None = None,
             mask: Tensor | None = None,
             temperature: float = 1.0) -> Tensor:
    """On-Policy Distillation (OPD) reverse-KL loss.

    student_logits: (..., V) logits from the student policy
    teacher_logits: (..., V) for one teacher, or (T, ..., V) for T teachers
    teacher_weights: optional (T,) weights, normalized internally
    mask: optional (...) token mask, where 1 = include and 0 = ignore
    temperature: softmax temperature used for distillation
    returns: scalar loss (Tensor)
    """
    if teacher_logits.dim() == student_logits.dim():
        teacher_logits = teacher_logits.unsqueeze(0)
    elif teacher_logits.dim() != student_logits.dim() + 1:
        raise ValueError('teacher_logits must have shape (..., V) or (T, ..., V)')


    t = float(temperature)
    student_logp = F.log_softmax(student_logits / t, dim=-1)
    student_prob = student_logp.exp()
    teacher_logits = teacher_logits.detach()
    teacher_logp = F.log_softmax(teacher_logits / t, dim=-1)


    per_teacher_kl = (
        student_prob.unsqueeze(0) * (student_logp.unsqueeze(0) - teacher_logp)
    ).sum(dim=-1)
    num_teachers = per_teacher_kl.shape[0]
    if teacher_weights is None:
        weights = torch.full(
            (num_teachers,),
            1.0 / num_teachers,
            dtype=per_teacher_kl.dtype,
            device=per_teacher_kl.device,
        )
    else:
        weights = teacher_weights.to(dtype=per_teacher_kl.dtype, device=per_teacher_kl.device)
        weights = weights / weights.sum()
    view_shape = (num_teachers,) + (1,) * (per_teacher_kl.dim() - 1)
    per_token_kl = (weights.view(view_shape) * per_teacher_kl).sum(dim=0)


    if mask is not None:
        mask = mask.to(dtype=per_token_kl.dtype, device=per_token_kl.device)
        loss = (per_token_kl * mask).sum() / mask.sum().clamp_min(1.0)
    else:
        loss = per_token_kl.mean()
    return loss * (t ** 2)


if __name__ == "__main__":
    student_logits = torch.tensor([[[2.0, 0.0, -1.0], [0.5, 1.0, -0.5]]])
    teacher_logits = torch.tensor([[[1.0, 1.5, -0.5], [0.0, 2.0, -1.0]]])
    print('Loss:', opd_loss(student_logits, teacher_logits).item())

