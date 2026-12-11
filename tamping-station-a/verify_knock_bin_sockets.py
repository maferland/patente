"""Check the reprint against the original ballast base and crop a fit sample."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np
import trimesh

from verify import heights, intersection_volume, reloaded
from verify_v3 import axial_gauge, samples


def verify(directory):
    assembled = directory / "assembled"
    shoe_path = assembled / "existing-ballast-base.stl"
    bin_path = directory / "Knock bin - post sockets.stl"
    shoe = reloaded(shoe_path, [120, 130, 24]).apply_translation([318, 80, 0])
    old = reloaded(assembled / "original-bin.stl", [120, 130, 99.6])
    new = reloaded(assembled / "new-bin.stl", [120, 130, 104.6])
    printed = reloaded(bin_path, [120, 130, 104.6])
    np.testing.assert_allclose(printed.bounds[0, 2], 0, atol=.002)
    np.testing.assert_allclose(printed.volume, new.volume, rtol=.001)

    protected = trimesh.creation.box(extents=[160, 180, 140]).apply_translation([318, 80, 90.41])
    old_upper = trimesh.boolean.intersection([old, protected], engine="manifold")
    new_upper = trimesh.boolean.intersection([new, protected], engine="manifold")
    np.testing.assert_allclose(new_upper.bounds, old_upper.bounds, atol=.04)
    np.testing.assert_allclose(new_upper.volume, old_upper.volume, rtol=.001)
    preserved_overlap = intersection_volume(old_upper, new_upper)
    assert preserved_overlap > old_upper.volume * .998

    lift = samples(shoe, new, [0, .5, 1, 2, 3, 4, 5, 6, 12, 24])
    for x in (276, 360):
        for y in (33, 127):
            np.testing.assert_allclose(heights(shoe, x, y)[-1], 20.4, atol=.02)
            np.testing.assert_allclose(heights(new, x, y)[0], 20.4, atol=.02)

    ballast = trimesh.creation.box(extents=[72, 80, 15]).apply_translation([318, 80, 11.5])
    assert intersection_volume(new, ballast) < .01
    dowel = axial_gauge(25, 140, [318, 70, 96])
    for offset in (0, 30, 60, 100, 130):
        placed = dowel.copy().apply_translation([offset, 0, 0])
        assert intersection_volume(new, placed) < .01

    crop = trimesh.creation.box(extents=[28, 28, 8.4]).apply_translation([276, 33, 19.2])
    sample = trimesh.boolean.intersection([new, crop], engine="manifold")
    assert sample.is_volume and len(sample.split(only_watertight=False)) == 1
    assert intersection_volume(sample, shoe) < .01
    sample.apply_translation([-276, -33, -sample.bounds[0, 2]])
    sample.export(directory / "Post socket fit sample.stl")

    return {
        "printed_ballast_base_mesh_sha256": sha256(shoe_path.read_bytes()).hexdigest(),
        "revised_bin_mesh_sha256": sha256(bin_path.read_bytes()).hexdigest(),
        "socket_bore_nominal_mm": 16.4,
        "socket_wall_mm": 3.3,
        "socket_engagement_mm": 5,
        "nominal_radial_clearance_mm": .2,
        "bin_lift_overlap_mm3_by_height": lift,
        "protected_bin_upper_overlap_fraction": min(1.0, round(preserved_overlap / old_upper.volume, 6)),
        "ballast_clearance_mm": [72, 80, 15],
        "dowel_clearance_test": "Passed at five axial positions",
        "limits": "The sample uses the real corner geometry. Printed fit, pull-off force and retention under impacts require a physical test.",
    }


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    report = verify(directory)
    (directory / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)
