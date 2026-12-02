"""Auto-discovery registry for task definitions."""

from __future__ import annotations
import importlib.util
from pathlib import Path
import sys
from typing import Any

DIFFICULTY_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
TASKS: dict[str, dict[str, Any]] = {}



_pkg_dir = Path(__file__).parent
for _path in sorted(_pkg_dir.rglob("*.py")):##使用 Path.rglob("*.py")递归扫描所有分类子目录，通过文件路径动态加载题目模块。
    if _path.name.startswith("_"):##忽略_registry.py、__init__.py 等内部文件
        continue

    _task_id = _path.stem
    if _task_id in TASKS:##增加重复任务 ID 检测
        raise ValueError(f"Duplicate task id {_task_id!r}: {_path}")

    _module_name = f"{__package__}._task_{_task_id}"
    _spec = importlib.util.spec_from_file_location(_module_name, _path)
    if _spec is None or _spec.loader is None:
        raise ImportError(f"Cannot load task module from {_path}")
    _mod = importlib.util.module_from_spec(_spec)
    sys.modules[_module_name] = _mod
    try:
        _spec.loader.exec_module(_mod)
    except Exception:
        sys.modules.pop(_module_name, None)
        raise

    if hasattr(_mod, "TASK"):
        TASKS[_task_id] = _mod.TASK##以文件名作为任务 ID


def list_tasks() -> list[tuple[str, dict[str, Any]]]:
    return sorted(
        TASKS.items(),
        key=lambda t: DIFFICULTY_ORDER.get(t[1]["difficulty"], 9),
    )
##76==难度统计：Easy=18，Medium=34，Hard=24；
##list_tasks() 返回的任务 ID 与目录中的 76 个题目文件完全一致。按函数返回顺序分组如下：


def get_task(task_id: str) -> dict[str, Any] | None:
    return TASKS.get(task_id)##得到TASK中的全部dict内容


