import time
import torch

# ==================== 1. 点燃 RTX 3050 显卡体检 ====================
print("PyTorch 版本：", torch.__version__)
print("CUDA 是否可用：", torch.cuda.is_available())
if torch.cuda.is_available():
    print("当前显卡型号：", torch.cuda.get_device_name(0))

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("本次使用设备：", device)
print("-" * 40)

# ==================== 2. Tensor 必会 4 件套 ====================
# (1) 创建张量
a = torch.tensor([[1.0, 2.0, 3.0],
                  [4.0, 5.0, 6.0]])
print("矩阵 a：\n", a)
print("形状 shape：", a.shape, "| 数据类型 dtype：", a.dtype, "| 所在设备 device：", a.device)

# (2) 形状变换 reshape（总元素数 2×3 = 3×2 不变）
b = a.reshape(3, 2)
print("reshape 成 (3, 2)：\n", b)

# (3) 矩阵乘法 @（数学里就是 AB，(2,3) @ (3,2) -> (2,2)）
c = a @ b
print("矩阵乘法 a @ b：\n", c)

# (4) 广播机制（矩阵 + 一行向量，自动按行对齐相加）
bias = torch.tensor([10.0, 20.0])
print("广播加法 c + bias：\n", c + bias)
print("-" * 40)

# ==================== 3. CPU vs RTX 3050 GPU 矩阵乘法飙车 ====================
size = 3000  # 3000 × 3000 的大矩阵（900 万个浮点数！）

# CPU 测试
x_cpu = torch.randn(size, size)
y_cpu = torch.randn(size, size)
t0 = time.perf_counter()
_ = x_cpu @ y_cpu
t_cpu = time.perf_counter() - t0
print(f"🐢 CPU 计算 {size}×{size} 矩阵乘法耗时：{t_cpu * 1000:.2f} ms")

# GPU 测试（注意：GPU 是异步执行的，测速前后必须加 torch.cuda.synchronize() 等它算完！）
if torch.cuda.is_available():
    x_gpu = x_cpu.to(device)
    y_gpu = y_cpu.to(device)

    # 先热身 1 次（首次调用 GPU 需要初始化内核，不计入正式成绩）
    _ = x_gpu @ y_gpu
    torch.cuda.synchronize()

    t0 = time.perf_counter()
    _ = x_gpu @ y_gpu
    torch.cuda.synchronize()
    t_gpu = time.perf_counter() - t0

    print(f"🚀 RTX 3050 GPU 计算耗时：{t_gpu * 1000:.2f} ms")
    print(f"🔥 GPU 提速倍数：{t_cpu / t_gpu:.1f} 倍！")