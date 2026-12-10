"""Verify the concealed screw motion and the lift-out knock box on exported STLs."""
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

import numpy as np
import trimesh

from verify import foot_sections, intersection_volume, reloaded
from verify_v3 import axial_gauge, samples, shifted


def verify(directory):
    sizes = {
        "tray": [234, 160, 23.5], "cradle": [74, 74, 62.5], "seat_blank": [63.25, 56.91, 4],
        "knock_bin": [120, 130, 99.6], "ballast_shoe": [120, 130, 24],
    }
    parts, hashes = {}, {}
    for name, size in sizes.items():
        part = reloaded(directory / "assembled" / f"{name}.stl", size)
        path = directory / f"{name}.stl"
        laid = reloaded(path, size)
        np.testing.assert_allclose(laid.bounds[0, 2], 0, atol=0.001)
        np.testing.assert_allclose(laid.volume, part.volume, rtol=0.001)
        hashes[name] = sha256(path.read_bytes()).hexdigest()
        parts[name] = part
    tray, cradle, seat, wet_bin, shoe = (parts[name] for name in sizes)

    lead = 4.5
    unscrew_path = [0, 0.75, 1.5, 3, 5, *range(10, 721, 10)]
    release = {}
    for angle in unscrew_path:
        lift = lead * angle / 360
        turn = trimesh.transformations.rotation_matrix(math.radians(angle), [0, 0, 1], [43, 51, 0])
        moved = cradle.copy().apply_transform(turn).apply_translation([0, 0, lift])
        release[str(angle)] = round(intersection_volume(tray, moved), 5)
    assert max(release.values()) < 0.04, {a: v for a, v in release.items() if v >= 0.04}

    straight_pull = intersection_volume(tray, shifted(cradle, 0.8))
    assert straight_pull > 3
    past_stop = trimesh.transformations.rotation_matrix(math.radians(-2), [0, 0, 1], [43, 51, 0])
    stop_obstruction = intersection_volume(tray, cradle.copy().apply_transform(past_stop))
    assert stop_obstruction > 0.5

    lift_steps = [0, 0.2, 1.5, 6, 12, 24]
    seat_lift = samples(cradle, seat, lift_steps)
    bin_lift = samples(shoe, wet_bin, lift_steps)
    dowel = axial_gauge(25, 140, [302, 70, 96])
    for dx in (0, 30, 60, 100, 130):
        assert intersection_volume(wet_bin, dowel.copy().apply_translation([dx, 0, 0])) < 0.01
    assert intersection_volume(wet_bin, shifted(dowel, 1)) > 1
    ballast = trimesh.creation.box(extents=[72, 80, 15]).apply_translation([302, 80, 11.5])
    assert max(intersection_volume(ballast, body) for body in (shoe, wet_bin)) < 0.01

    return {
        "print_stl_sha256": hashes,
        "tray_foot_pockets": foot_sections(tray, 16.4),
        "screw_pitch_and_lead_mm": lead,
        "unscrew_overlap_mm3_by_angle_degrees": release,
        "thread_overlap_mm3_from_0_8mm_straight_pull": round(straight_pull, 3),
        "stop_overlap_mm3_from_2_degrees_beyond_home": round(stop_obstruction, 3),
        "seat_insert_lift_overlap_mm3": seat_lift,
        "wet_bin_lift_overlap_mm3": bin_lift,
        "wooden_dowel_diameter_mm": 25,
        "wooden_dowel_bore_mm": 25.7,
        "clear_ballast_envelope_mm": [72, 80, 15],
        "mesh_notes": "SolidCraft reported small triangle angles near the screw. The reload tests require watertight solid bodies.",
        "limits": "Geometric checks only. Print fit, torque, wear, and impact durability require physical testing.",
    }


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    output = json.dumps(verify(directory), indent=2) + "\n"
    (directory / "verification.json").write_text(output)
    print(output, end="")
