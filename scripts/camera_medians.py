"""Print Markdown tables for the practice set without overwriting reviewers' notes."""
import argparse
from pathlib import Path
from statistics import median

import yaml

from fusion_checks_l2 import DEFAULTS, load_context


def camera_row(ctx, cam, start, end):
    rows = [r for r in ctx["residuals"] if r["cam"] == cam and start <= r["frame"] <= end]
    cells = [ctx["seq"][-2:], cam, f"{start}–{end}"]
    for moving in (False, True):
        values = [r["px"] for r in rows if r["moving"] == moving]
        cells.extend([str(len(values)), f"{median(values):.2f}" if values else "—"])
    return "| " + " | ".join(cells) + " |"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--thresholds", type=Path, default=Path("ket-qua/thresholds.yaml"))
    args = parser.parse_args()
    th = {**DEFAULTS, **yaml.safe_load(args.thresholds.read_text(encoding="utf-8-sig"))}
    contexts = {i: load_context(args.data / f"sequence_{i:02d}", th) for i in range(1, 5)}
    header = ("| Seq | Camera | Frame | n đỗ | Đỗ (px) | n chạy | Chạy (px) |\n"
              "|---|---|---|---:|---:|---:|---:|")
    print(header)
    for ctx in contexts.values():
        for cam in sorted(ctx["calib"]["intrinsic"]):
            print(camera_row(ctx, cam, 0, 19))
    print("\n### Đối chiếu hai đoạn quanh mốc nghi vấn của lần chạy thử\n")
    print(header)
    for seq, cam, split in [(1, "cam03", 8), (3, "cam05", 10)]:
        print(camera_row(contexts[seq], cam, 0, split - 1))
        print(camera_row(contexts[seq], cam, split, 19))


if __name__ == "__main__":
    main()
