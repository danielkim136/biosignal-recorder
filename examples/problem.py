"""Draw figures/problem.png: a small signal on a large electrode offset (synthetic data)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FS_HZ, LENGTH_S, OFFSET_MV, NOISE_UV, SPIKE_UV = 30_000, 0.1, 300.0, 5.0, 100.0


def trace() -> tuple[np.ndarray, np.ndarray]:
    """Return time in ms and a synthetic spike train in microvolts."""
    rng = np.random.default_rng(3)
    t = np.arange(int(FS_HZ * LENGTH_S)) / FS_HZ
    v = rng.normal(0, NOISE_UV, len(t))
    for start in (0.012, 0.031, 0.047, 0.068, 0.088):
        u = (t - start) / 2.2e-4
        v += SPIKE_UV * (-np.exp(-(u**2)) + 0.35 * np.exp(-(((u - 2.6) / 1.5) ** 2)))
    return t * 1e3, v


if __name__ == "__main__":
    t_ms, v_uv = trace()
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.4), constrained_layout=True)
    left.plot(t_ms, OFFSET_MV + v_uv / 1e3, color="#2a78d6", lw=1.5)
    left.set(ylim=(0, 400), ylabel="Electrode voltage (mV)", title="What the amplifier receives")
    right.plot(t_ms, v_uv, color="#111827", lw=0.9)
    right.set(ylim=(-130, 130), ylabel="Signal (µV)", title="The signal to recover")
    for ax in (left, right):
        ax.set(xlabel="Time (ms)", xlim=(0, 100))
        ax.spines[["top", "right"]].set_visible(False)
    out = Path(__file__).parents[1] / "figures" / "problem.png"
    fig.savefig(out, dpi=170)
