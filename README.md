# 让机器人学会视频里的动作

一个面向人形机器人动作模仿的公开协作仓库。带来一段会脚滑、会摔倒或跟不准的动作，我们一起把问题复现出来。

**[看演示](#demo)　·　[参与贡献](#contribute)**

![宇树 G1 在 MuJoCo 做抬臂和换重心动作，画面来自实际仿真回放](docs/assets/g1-mujoco-loop.gif)

<sub>首个案例 · 宇树 G1 · MuJoCo 仿真，未上真机。</sub>

## Demo

**同一段动作，从站不住到跳完。** 第一版约 1.22 秒倒地。后续两次约 15 秒的回放都没有触发倒地判定；加入位置与朝向反馈后，机器人末帧到各自起点的水平距离从 **1.33 米降到 0.17 米**。这不是全程最大漂移，也不是实机性能。

[测量方法](docs/METRICS.md) · [实验安排与待补案例](docs/ROADMAP.md)

## Contribute

- **第一次来？** [做入门任务 #1](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/1)：用合成数据验证位移，不需要真机或模型。
- **有个问题想一起看？** 去 [Discussions](https://github.com/oye-Li-bc/g1-video-dance-sim/discussions) 交流假设，或用 [Issue 表单](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/new/choose) 提交复现和实验对照。
- **想提交改动？** [贡献指南](CONTRIBUTING.md) 说明如何记录环境、输入和变更前后结果。欢迎中文或英文。

目前最想收集三类失败：视频里关节抖动或被遮挡、动作映射后脚滑或穿地、仿真能跟上舞姿却越跳越偏。

<details>
<summary>本地验证命令和素材范围</summary>

```bash
python scripts/check.py compare "<v4 rollout.npz>" "<v5 rollout.npz>"
python scripts/check.py smoke "<兼容的本地项目目录>"
```

前者需要 NumPy 和已有回放；后者需要可合法取得的本地项目、模型与 MuJoCo 环境。冒烟测试只验证流程，零残差基线未必站稳。仓库不提供训练工程、原始轨迹、权重、模型网格、原舞或音轨。

</details>

**English:** A public community for reproducible video-to-humanoid motion. Bring a failure case to [Discussions](https://github.com/oye-Li-bc/g1-video-dance-sim/discussions) or start with the [first issue](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/1). No real robot is needed.

代码尚未指定开源许可，见[许可和第三方素材边界](THIRD_PARTY.md)。
