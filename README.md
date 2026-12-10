# G1 看视频学跳舞 · 仿真

![G1 舞蹈仿真封面](docs/assets/cover.png)

将单目舞蹈视频转换为动作参考，让宇树 G1 在 MuJoCo 里跟着跳。首版约 1.22 秒触发倒地判定；在晚期策略中加入位置和朝向反馈后，起跳点到末帧的水平距离由 **1.33 m**（v4）降至 **0.17 m**（v5）。两个晚期版本均完成同一段约 15 秒仿真，均未触发倒地判定。本项目未上真机。

**视频 → GVHMR 姿态 → GMR 重定向 → Colab 策略训练 → MuJoCo 本地验证**

- [验证入口](#验证入口) · [指标定义](docs/METRICS.md) · [发布与许可清单](THIRD_PARTY.md)
- `scripts/`：可执行冒烟检查和存量指标复算；`docs/assets/`：首页封面；`THIRD_PARTY.md`：哪些不随包分发。

## 验证入口

这是仓库设计与预发布验证包，并非可脱离原项目重训的仓库镜像。验证使用有授权的本地项目检出及其中已配置的 Python 环境和 G1 模型。用含 MuJoCo、NumPy 的 Python 运行；实测环境为 Python 3.11、MuJoCo 4.1.0、NumPy 2.4.6。

```text
python scripts/check.py smoke "<原项目目录>"
python scripts/check.py compare "<v4 rollout.npz>" "<v5 rollout.npz>"
```

冒烟检查生成 3 秒合成动作，运行零残差基线并检查有限数值、时间单调和输出帧数；倒地不等于链路失败。它不使用音乐或视频，不覆盖原项目。指标复算读取已有仿真数据，不需要重新训练。参见 [发布准备](docs/RELEASE.md)。

