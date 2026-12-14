"""Recheck P1's numerical evidence on 01–04, without modifying files or CVAT."""
import argparse
from pathlib import Path
from statistics import median

import numpy as np
import yaml
from PIL import Image

import fusion_checks_l2 as fc
from day27_geometry import cuboid_corners, project_points, velo_to_cam


def edge_support(ctx, cam, tid):
    """Frame zero only. Compare projected edges to local contrast and shifted controls."""
    path = ctx["dir"] / "cameras" / cam / "000000.jpg"
    with Image.open(path) as image:
        gray = np.array(image.convert("L"), dtype=float)
    box = ctx["tracks"][tid][0]
    extrinsic = velo_to_cam(ctx["calib"]["cam_to_velo_by_frame"][cam][0])
    corners, front = project_points(cuboid_corners(box), ctx["calib"]["intrinsic"][cam], extrinsic)
    if not front.all():
        return None
    h, w = gray.shape
    if (corners < 24).any() or (corners >= [w - 24, h - 24]).any():
        return None
    samples = []
    for i, start in enumerate(corners):
        for bit in (1, 2, 4):
            j = i ^ bit
            if j > i:
                length = int(np.linalg.norm(start - corners[j]))
                samples.extend(np.linspace(start, corners[j], max(length, 2)))
    x, y = np.rint(samples).astype(int).T
    def score(dx, dy):
        pixels = np.array([gray[y+dy+a, x+dx+b]
                           for a in range(-2, 3) for b in range(-2, 3)])
        return float(100 * np.mean(np.ptp(pixels, axis=0) >= 30))
    return score(0, 0), median(score(dx, dy) for dx, dy in ((-20, 0),(20, 0),(0, -20),(0, 20)))


def calibration_steps(ctx):
    for cam, mounts in ctx["calib"]["cam_to_velo_by_frame"].items():
        rotations = np.asarray(mounts)[:, :3, :3]
        for i, (a, b) in enumerate(zip(rotations, rotations[1:]), 1):
            if not np.allclose(a, b):
                cosine = (np.trace(b @ a.T) - 1) / 2
                print(cam, "rotation step at", i, round(float(np.degrees(np.arccos(np.clip(cosine, -1, 1)))), 3))


def compare_length(ctx):
    rows = ctx["tracks"][3]
    reference = median(r["l"] for r in rows[:3])
    print("seq01 track 3: frame, length_m, points, points_at_reference_length, extra")
    for row in rows:
        frame = row["frame"]
        if frame < 9:
            continue
        cloud = fc.read_pcd_xyz(ctx["dir"] / f"lidar/{frame:06d}.pcd")
        cloud = cloud[cloud[:, 2] > row["z"] - row["h"] / 2 + 0.2]
        observed = fc.points_in_box(cloud, row)
        control = fc.points_in_box(cloud, {**row, "l": reference})
        print(frame, round(row["l"], 3), observed, control, observed - control)


def signatures(contexts, **change):
    result = []
    for ctx in contexts:
        # Vary only thresholds evaluated after loading tracks and residuals.
        trial = {**ctx, "th": {**ctx["th"], **change}}
        for name in trial["th"]["rules_on"]:
            for flag in fc.RULES[name](trial):
                result.append(tuple(flag[k] for k in
                                    ("seq", "rule", "cam", "track_id", "frame_from", "frame_to")))
    return sorted(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--t1", action="store_true", help="Measure edges on the three T1 images at frame 0 only")
    args = parser.parse_args()
    th = yaml.safe_load(Path("ket-qua/thresholds.yaml").read_text(encoding="utf-8-sig"))
    contexts = [fc.load_context(f"data/sequence_{i:02d}", th) for i in range(1, 5)]
    if args.t1:
        for cam in sorted(contexts[0]["calib"]["intrinsic"]):
            for tid in (2, 7):
                scores = edge_support(contexts[0], cam, tid)
                print(cam, tid, "edge/control (%)", [round(v, 1) for v in scores] if scores else "cropped")
    calibration_steps(contexts[0])
    compare_length(contexts[0])
    for ctx in contexts:
        fc.support_counts(ctx)
    baseline = signatures(contexts)
    print("Baseline:", len(baseline), "flags")
    for key, trials in {
        "moving_px": [4, 5, 6, 7, 8],
        "calib_min_frames": [2, 4],
        "size_cv": [0.04, 0.06],
        "yaw_jump_deg": [100, 140],
        "v_max_car_ms": [40, 60],
        "no_support_frames": [2, 4],
        "point_drop_ratio": [0.4, 0.6],
    }.items():
        for value in trials:
            flags = signatures(contexts, **{key: value})
            print(key, value, len(flags), "unchanged" if flags == baseline else "changed",
                  [f for f in flags if f[1] == "moving_only"] if key == "moving_px" else "")


if __name__ == "__main__":
    main()
