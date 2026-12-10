"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 Solo · DoHuyKien (2A202603216)
Includes 3 starter rules (R_DAY, R_SIZE, R_PTS) + 5 custom rules
(R_EGO_GHOST, R_GROUND_GHOST, R_YAW_PCA, R_CENTER_SHIFT, R_OVERLAP) = 8 rules.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def local_coords(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls, tol=0.15):
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2.0


def _cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2.0 + 1.0:
        return 0.0
    inter = _clip(_corners(a), _corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    denom = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / denom if denom > 1e-9 else 0.0


# --- Starter rules (3) ---

def rule_day(box, ctx):
    """R_DAY -> E2: bottom-to-ground gap exceeds 0.30 m."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2.0
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.30 else []


def rule_size(box, ctx):
    """R_SIZE -> E3: dimensions outside Table 4.3 tolerance (v1 / DX-04 Don A:
    +/-5% for Car/Truck/Bus and +/-10% for Pedestrian/Cyclist within <=30 m; +/-15% for 30-50 m)."""
    dist = math.hypot(box["x"], box["y"])
    if dist <= 30.0:
        tol = 0.05 if box["cls"] in ("Car", "Truck", "Bus") else 0.10
    else:
        tol = 0.15
    bounds = ctx.size_range(box["cls"], tol=tol)
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    """R_PTS -> E6: fewer than 5 LiDAR points inside cuboid."""
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# --- Custom rules added in T4 Sprint Script (5) ---

def rule_ego_ghost(box, ctx):
    """R_EGO_GHOST -> E6: cuboid center within 2.8 m of ego LiDAR origin (self-detection)."""
    return ["E6"] if math.hypot(box["x"], box["y"]) < 2.8 else []


def rule_ground_ghost(box, ctx):
    """R_GROUND_GHOST -> E6: >=85% points on ground (<=ground+0.20m) or vertical span <0.30m."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    z_span = float(pts[:, 2].max() - pts[:, 2].min())
    if z_span < 0.30:
        return ["E6"]
    ground = ctx.ground_z(box)
    if ground is not None:
        g_ratio = float(np.mean(pts[:, 2] <= ground + 0.20))
        if g_ratio >= 0.85:
            return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """R_YAW_PCA -> E1: elongated vehicle yaw deviates >30 deg from above-ground PCA major axis."""
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    pts = ctx.points_in_box(box)
    above = pts[pts[:, 2] > ground + 0.25]
    if len(above) < 25:
        return []
    cov = np.cov(above[:, :2].T)
    vals, vecs = np.linalg.eigh(cov)
    if vals[0] <= 1e-6 or (vals[1] / vals[0]) < 3.5:
        return []
    major = vecs[:, 1]
    pca_yaw = math.atan2(float(major[1]), float(major[0]))
    diff = abs((pca_yaw - box["yaw"] + math.pi / 2.0) % math.pi - math.pi / 2.0)
    return ["E1"] if math.degrees(diff) > 30.0 else []


def rule_center_shift(box, ctx):
    """R_CENTER_SHIFT -> E7: dense body-height point halo outside Car/Truck/Bus (>45% & >=45 pts)."""
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    u, v = ctx.local_coords(box)
    z = ctx.points[:, 2]
    above = (z > ground + 0.35) & (z <= box["z"] + box["h"] / 2.0 + 0.15)
    m_in = above & (np.abs(u) <= box["l"] / 2.0) & (np.abs(v) <= box["w"] / 2.0)
    n_in = int(np.count_nonzero(m_in))
    if n_in < 25:
        return []
    m_ext = above & (np.abs(u) <= box["l"] / 2.0 + 0.50) & (np.abs(v) <= box["w"] / 2.0 + 0.35) & (~m_in)
    # Exclude points that actually belong to a neighboring cuboid
    if np.any(m_ext):
        for other in ctx.neighbors(box, 8.0):
            ou, ov = ctx.footprint(other)
            oz = np.abs(z - other["z"]) <= other["h"] / 2.0
            m_ext &= ~((ou <= other["l"] / 2.0 + 0.10) & (ov <= other["w"] / 2.0 + 0.10) & oz)
    n_ext = int(np.count_nonzero(m_ext))
    ext_ratio = n_ext / max(1, n_in)
    return ["E7"] if (ext_ratio > 0.45 and n_ext >= 45) else []


def rule_overlap(box, ctx):
    """R_OVERLAP -> E6: duplicate cuboids overlapping with BEV-IoU > 0.30 and vertical overlap."""
    b_lo, b_hi = box["z"] - box["h"] / 2.0, box["z"] + box["h"] / 2.0
    for other in ctx.neighbors(box, 6.0):
        o_lo, o_hi = other["z"] - other["h"] / 2.0, other["z"] + other["h"] / 2.0
        if min(b_hi, o_hi) <= max(b_lo, o_lo):
            continue
        if _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
