"""Check the reprint against the original ballast base and crop a fit sample."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import trimesh

from verify import heights, intersection_volume, reloaded
from verify_v3 import axial_gauge, samples


def verify(directory, bore=16.4, engagement=5, sample_marks=0):
    assembled = directory / "assembled"
    shoe_path = assembled / "existing-ballast-base.stl"
    bin_path = directory / "Knock bin - post sockets.stl"
    shoe = reloaded(shoe_path, [120, 130, 24]).apply_translation([318, 80, 0])
    old = reloaded(assembled / "original-bin.stl", [120, 130, 99.6])
    bin_size = [120, 130, 99.6 + engagement]
    new = reloaded(assembled / "new-bin.stl", bin_size)
    printed = reloaded(bin_path, bin_size)
    np.testing.assert_allclose(printed.bounds[0, 2], 0, atol=.002)
    np.testing.assert_allclose(printed.volume, new.volume, rtol=.001)

    protected = trimesh.creation.box(extents=[160, 180, 140]).apply_translation([318, 80, 90.41])
    old_upper = trimesh.boolean.intersection([old, protected], engine="manifold")
    new_upper = trimesh.boolean.intersection([new, protected], engine="manifold")
    np.testing.assert_allclose(new_upper.bounds, old_upper.bounds, atol=.04)
    np.testing.assert_allclose(new_upper.volume, old_upper.volume, rtol=.001)
    preserved_overlap = intersection_volume(old_upper, new_upper)
    assert preserved_overlap > old_upper.volume * .998

    lift = samples(shoe, new, [0, .5, *range(1, 9), 12, 24])
    for x in (276, 360):
        for y in (33, 127):
            np.testing.assert_allclose(heights(shoe, x, y)[-1], 20.4, atol=.02)
            np.testing.assert_allclose(heights(new, x, y)[0], 20.4, atol=.02)

    # Measure the front-left bore above the tapered entrance, across the solid sides.
    segments = trimesh.intersections.mesh_plane(new, [0, 0, 1], [276, 33, 19])
    a, b = segments[:, 0], segments[:, 1]
    y = 33.01
    crosses = ((a[:, 1] - y) * (b[:, 1] - y) < 0)
    a, b = a[crosses], b[crosses]
    x = a[:, 0] + (y - a[:, 1]) * (b[:, 0] - a[:, 0]) / (b[:, 1] - a[:, 1])
    measured_bore = float(min(x[x > 276]) - max(x[x < 276]))
    np.testing.assert_allclose(measured_bore, bore, atol=.04)

    ballast = trimesh.creation.box(extents=[72, 80, 15]).apply_translation([318, 80, 11.5])
    assert intersection_volume(new, ballast) < .01
    dowel = axial_gauge(25, 140, [318, 70, 96])
    for offset in (0, 30, 60, 100, 130):
        placed = dowel.copy().apply_translation([offset, 0, 0])
        assert intersection_volume(new, placed) < .01

    crop_height = engagement + 3.4
    crop = trimesh.creation.box(extents=[28, 28, crop_height]).apply_translation([276, 33, 23.4 - crop_height / 2])
    sample = trimesh.boolean.intersection([new, crop], engine="manifold")
    if sample_marks:
        offsets = {1: (0,), 2: (-2.4, 2.4)}[sample_marks]
        dimples = [trimesh.creation.cylinder(radius=1, height=1.2, sections=36)
                   .apply_translation([276 + x, 33, 23.4]) for x in offsets]
        sample = trimesh.boolean.difference([sample, *dimples], engine="manifold")
        for offset in offsets:
            np.testing.assert_allclose(heights(sample, 276 + offset, 33)[-1], 22.8, atol=.02)
    assert sample.is_volume and len(sample.split(only_watertight=False)) == 1
    assert intersection_volume(sample, shoe) < .01
    sample.apply_translation([-276, -33, -sample.bounds[0, 2]])
    sample.export(directory / "Post socket fit sample.stl")

    return {
        "printed_ballast_base_mesh_sha256": sha256(shoe_path.read_bytes()).hexdigest(),
        "revised_bin_mesh_sha256": sha256(bin_path.read_bytes()).hexdigest(),
        "socket_bore_nominal_mm": bore,
        "socket_bore_measured_mm": round(measured_bore, 3),
        "socket_wall_mm": round((23 - bore) / 2, 3),
        "socket_engagement_mm": engagement,
        "nominal_radial_clearance_mm": round((bore - 16) / 2, 3),
        "sample_mark_count": sample_marks,
        "bin_lift_overlap_mm3_by_height": lift,
        "protected_bin_upper_overlap_fraction": min(1.0, round(preserved_overlap / old_upper.volume, 6)),
        "ballast_clearance_mm": [72, 80, 15],
        "dowel_clearance_test": "Passed at five axial positions",
        "limits": "The sample uses the real corner geometry. Printed fit, pull-off force and retention under impacts require a physical test.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--bore", type=float, default=16.4)
    parser.add_argument("--engagement", type=float, default=5)
    parser.add_argument("--sample-marks", type=int, choices=(0, 1, 2), default=0)
    args = parser.parse_args()
    report = verify(args.directory, bore=args.bore, engagement=args.engagement, sample_marks=args.sample_marks)
    (args.directory / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)
