import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np


def summarize(path):
    with np.load(path, allow_pickle=False) as log:
        t, poses, fallen = (log[k] for k in ("times", "qpos_hist", "fallen"))
    if (t.ndim != 1 or len(t) < 2 or poses.shape != (len(t), 36)
            or fallen.shape != t.shape or fallen.dtype.kind != "b"):
        raise ValueError("Unexpected rollout shape, flag type or number of frames")
    if not np.isfinite(t).all() or not np.isfinite(poses).all() or (np.diff(t) <= 0).any():
        raise ValueError("Non-finite data or non-monotonic time")
    displacement = poses[:, :2].astype(float) - poses[0, :2].astype(float)
    return dict(frames=len(t), duration_s=round(float(t[-1] - t[0]), 3),
                final_xy_displacement_m=round(float(np.linalg.norm(displacement[-1])), 3),
                fallen_frames=int(fallen.sum()),
                first_fallen_s=round(float(t[fallen][0]), 3) if fallen.any() else None)


def smoke(project):
    project = project.resolve()
    with tempfile.TemporaryDirectory(prefix="g1-smoke-") as folder:
        p = Path(folder)
        for module, args in [
            ("src.retarget.synthetic_dance", ["--out-dir", str(p), "--duration", "3"]),
            ("src.env.mujoco_eval", ["--motion", str(p / "test_groove_g1.npz"),
                                    "--zero-policy", "--output", str(p / "baseline.npz")]),
        ]:
            subprocess.run([sys.executable, "-B", "-m", module, *args], cwd=project, check=True)
        summary = summarize(p / "baseline.npz")
        if summary["frames"] != 151 or abs(summary["duration_s"] - 3) > 0.02:
            raise ValueError(f"Expected 151 samples over three seconds, got {summary}")
        return {"smoke_pass": True, **summary}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    modes = parser.add_subparsers(dest="mode", required=True)
    s = modes.add_parser("smoke")
    s.add_argument("project", type=Path)
    c = modes.add_parser("compare")
    c.add_argument("v4", type=Path)
    c.add_argument("v5", type=Path)
    a = parser.parse_args()
    result = smoke(a.project) if a.mode == "smoke" else {"v4": summarize(a.v4), "v5": summarize(a.v5)}
    print(json.dumps(result, ensure_ascii=False, indent=2))

