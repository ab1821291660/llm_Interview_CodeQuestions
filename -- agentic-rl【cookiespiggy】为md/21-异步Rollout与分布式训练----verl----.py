"""同步 vs 异步 Rollout 性能模拟"""
import asyncio
import time
# === 同步 Rollout ===
def sync_rollout(num_rollouts: int, gen_time: float = 0.5, tool_time: float = 2.0):
    """同步 Rollout：逐个执行，等待工具时 GPU 空闲"""
    total_time = 0
    for _ in range(num_rollouts):
        total_time += gen_time    # GPU 生成
        total_time += tool_time   # 等待工具（GPU 空闲！）
    return total_time


# === 异步 Rollout ===
async def async_single_rollout(gen_time: float = 0.5, tool_time: float = 2.0):
    """单个异步 Rollout"""
    await asyncio.sleep(gen_time)  # GPU 生成
    await asyncio.sleep(tool_time)  # 等待工具（其他 Rollout 可以利用 GPU）
    return True
async def async_rollout(num_rollouts: int, gen_time: float = 0.5, tool_time: float = 2.0):
    """异步 Rollout：并发执行，GPU 不等待"""
    tasks = [async_single_rollout(gen_time, tool_time) for _ in range(num_rollouts)]
    start = time.time()
    await asyncio.gather(*tasks)
    return time.time() - start


# 性能对比
num_rollouts = 8
sync_time = sync_rollout(num_rollouts)##===================================
async_time = asyncio.run(async_rollout(num_rollouts))##===================================
print(f"同步 Rollout ({num_rollouts} 条): {sync_time:.1f}s")
print(f"异步 Rollout ({num_rollouts} 条): {async_time:.1f}s")
print(f"加速比: {sync_time / async_time:.1f}x")
# 典型输出: 加速比 3-5x ##===================================

