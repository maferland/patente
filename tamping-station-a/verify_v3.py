"""Check the print exports and the locking and lift-out interfaces of V3."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np
import trimesh

from verify import foot_sections, heights, intersection_volume, reloaded


def axial_gauge(diameter, length, center):
    gauge = trimesh.creation.cylinder(radius=diameter / 2, height=length, sections=96)
    gauge.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    return gauge.apply_translation(center)


def shifted(body, dz):
    return body.copy().apply_translation([0, 0, dz])


def samples(fixed, movable, displacements):
    volumes = {str(dz): round(intersection_volume(fixed, shifted(movable, dz)), 4)
               for dz in displacements}
    assert max(volumes.values()) < 0.01, volumes
    return volumes


def verify(directory):
    sizes = {
        "tray": [234, 160, 24.5],
        "cradle": [74, 89.5, 57.1],
        "seat_blank": [63.25, 56.91, 4],
        "knock_bin": [120, 130, 99.6],
        "ballast_shoe": [120, 130, 24],
    }
    parts = {}
    hashes = {}
    for name, size in sizes.items():
        part = reloaded(directory / "assembled" / f"{name}.stl", size)
        path = directory / f"{name}.stl"
        laid = reloaded(path, size)
        np.testing.assert_allclose(laid.bounds[0, 2], 0, atol=0.001)
        np.testing.assert_allclose(laid.volume, part.volume, rtol=0.001)
        parts[name] = part
        hashes[name] = sha256(path.read_bytes()).hexdigest()
    tray, cradle, seat, wet_bin, shoe = (parts[name] for name in sizes)

    lift_steps = [0, 0.2, 1.5, 6, 12, 24]
    unlocked = samples(tray, cradle, lift_steps)
    seat_lift = samples(cradle, seat, lift_steps)
    bin_lift = samples(shoe, wet_bin, lift_steps)
    pin = axial_gauge(4, 32, [46.1, 97.5, 19.3])
    for member in (tray, cradle):
        assert intersection_volume(pin, member) < 0.01
    assert intersection_volume(pin, shifted(cradle, 0.2)) < 0.01
    lock_contact = intersection_volume(pin, shifted(cradle, 0.6))
    assert lock_contact > 1, lock_contact
    # Slide the gauge from outside the left edge all the way through the last ear.
    for dx in (-66, -40, -25, -12, 0):
        sliding = pin.copy().apply_translation([dx, 0, 0])
        assert max(intersection_volume(sliding, body) for body in (tray, cradle)) < 0.01

    dowel = axial_gauge(25, 140, [302, 70, 96])
    dowel_seated = intersection_volume(wet_bin, dowel)
    assert dowel_seated < 0.01
    dowel_raised = intersection_volume(wet_bin, shifted(dowel, 1))
    assert dowel_raised > 1
    for dx in (0, 30, 60, 100, 130):
        assert intersection_volume(wet_bin, dowel.copy().apply_translation([dx, 0, 0])) < 0.01

    ballast = trimesh.creation.box(extents=[72, 80, 15]).apply_translation([302, 80, 11.5])
    assert max(intersection_volume(ballast, body) for body in (shoe, wet_bin)) < 0.01
    for x in (260, 344):
        for y in (33, 127):
            np.testing.assert_allclose(heights(shoe, x, y), [2.2, 20.4], atol=0.02)
            np.testing.assert_allclose(heights(wet_bin, x, y)[0], 20.4, atol=0.02)

    return {
        "print_stl_sha256": hashes,
        "tray_foot_pockets": foot_sections(tray, 16.4),
        "unlocked_cradle_lift_overlap_mm3": unlocked,
        "seat_insert_lift_overlap_mm3": seat_lift,
        "wet_bin_lift_overlap_mm3": bin_lift,
        "lock_pin_diameter_mm": 4,
        "lock_pin_hole_mm": 4.5,
        "lock_pin_overlap_mm3_at_0_6mm_cradle_lift": round(lock_contact, 3),
        "wooden_dowel_diameter_mm": 25,
        "wooden_dowel_bore_mm": 25.7,
        "dowel_overlap_mm3_at_1mm_upward_shift": round(dowel_raised, 3),
        "clear_ballast_envelope_mm": [72, 80, 15],
        "limits": "Clearance and collision samples only. Retention force and impact durability require a physical prototype.",
    }


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    output = json.dumps(verify(directory), indent=2) + "\n"
    (directory / "verification.json").write_text(output)
    print(output, end="")
