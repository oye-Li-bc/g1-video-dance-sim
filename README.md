# 视频 → 人形机器人

**一个一起复现、比较和修正人形机器人动作的公开社区。** 从视频里的姿态，到机器人脚下的接触，每次解决一个能验证的小问题。没有真机也能加入。

- **[参与讨论](https://github.com/oye-Li-bc/g1-video-dance-sim/discussions)** · 交流方法和卡点
- **[报告问题](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/new/choose)** · 分享能复现的失败或对照实验
- **[做第一个任务](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/1)** · 用合成数据验证位移，不用真机

![动作模仿流程：视频参考 → 提取人体姿态 → 人形机器人仿真](docs/assets/community-hero.svg)

## 从你卡住的地方加入

- **看不清动作**：人物遮挡、关节抖动。用同一段视频比较姿态提取结果。
- **动作映射后失真**：脚滑、穿地或姿态变形。发一个最小失败片段，标出接触帧和坐标系。
- **能跟动作却站不稳**：摔倒、转向或漂移。固定参考动作，只改一个条件，比较倒地帧和末帧位移。

想先交流想法，去 [Discussions](https://github.com/oye-Li-bc/g1-video-dance-sim/discussions)；已经有复现或对照结果，开 [Issue](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/new/choose)。不确定做什么，可以先领 [合成数据样例 #1](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/1)，不用下载机器人模型。其他待做方向在[路线图](docs/ROADMAP.md)。

## 案例 01 · 宇树 G1 跳舞仿真

一段约 15 秒的参考舞蹈。第一版在约 **1.22 秒**触发倒地判定；后续 v4、v5 都跳完全段。加入位置和朝向反馈后，**末帧离各自起点的水平距离从 1.33 米降到 0.17 米**。这是两次仿真回放的首末帧位移，不是全程最大偏差，也不是实机成绩。

[看案例画面](docs/assets/cover.png)　·　[看指标怎么算](docs/METRICS.md)

<details>
<summary>本地验证命令与素材边界</summary>

```bash
python scripts/check.py compare "<v4 rollout.npz>" "<v5 rollout.npz>"
python scripts/check.py smoke "<兼容的本地项目目录>"
```

第一条需要 NumPy 和已有回放；第二条需要可合法取得的本地项目、模型与 MuJoCo 环境。冒烟测试只检验流程能否跑通，不要求基线站稳。当前仓库不提供训练工程、原始轨迹、权重、模型网格或媒体。

</details>

## 贡献 / Contribute

讨论用中文或英文都可以。提 PR 前，先看[贡献指南](CONTRIBUTING.md)，标清复现条件、数据来源和变更前后的结果。

**English:** A community for reproducible video-to-humanoid motion, from pose extraction and retargeting to contact, balance, and simulation. Start with the [first issue](https://github.com/oye-Li-bc/g1-video-dance-sim/issues/1) or bring a failure case to [Discussions](https://github.com/oye-Li-bc/g1-video-dance-sim/discussions). No real robot is needed.

代码尚未指定开源许可。公开可见不等于授权复用或分发，见[许可和第三方素材边界](THIRD_PARTY.md)。
