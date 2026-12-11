"""Verify the flat deck prototype against the existing floor-sleeve cradle."""
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

import numpy as np
import trimesh

from verify import heights, intersection_volume, reloaded
from verify_v3 import samples, shifted


def verify(directory):
    cradle_path = directory / "assembled/cradle.stl"
    print_path = directory / "Flat deck fit prototype.stl"
    cradle = reloaded(cradle_path, [80.2, 80.2, 62.5])
    deck = reloaded(directory / "assembled/solid-deck.stl", [72.3, 67.44, 25])
    laid = reloaded(print_path, deck.extents)
    np.testing.assert_allclose(laid.bounds[0, 2], 0, atol=.001)
    np.testing.assert_allclose(laid.volume, deck.volume, rtol=.001)

    cx, cy = 45.25, 51
    np.testing.assert_allclose(heights(deck, cx, cy), [16.5, 41.5], atol=.02)
    for radius in (15, 29.5, 32, 35):
        for angle in range(0, 360, 45):
            theta = math.radians(angle)
            x, y = cx + radius * math.cos(theta), cy + radius * math.sin(theta)
            clears_handle = y >= 19.8 or abs(x - cx) > 20.45
            clears_guide = y <= 85.1 or abs(x - cx) >= 4.2
            if clears_handle and clears_guide:
                np.testing.assert_allclose(heights(deck, x, y)[-1], 41.5, atol=.02)

    contact_faces = (deck.face_normals[:, 2] > .999) & (abs(deck.triangles_center[:, 2] - 41.5) < .002)
    bed_faces = (laid.face_normals[:, 2] < -.999) & (abs(laid.triangles_center[:, 2]) < .002)
    contact_area = float(deck.area_faces[contact_faces].sum())
    assert contact_area > 3700
    np.testing.assert_allclose(laid.area_faces[bed_faces].sum(), contact_area, rtol=.001)

    lift_overlap = samples(cradle, deck, range(0, 51))
    floor_contact = intersection_volume(cradle, shifted(deck, -.3))
    assert floor_contact > 250
    key_overlap = {}
    for angle in (-3, 3):
        transform = trimesh.transformations.rotation_matrix(math.radians(angle), [0, 0, 1], [cx, cy, 0])
        key_overlap[angle] = round(intersection_volume(cradle, deck.copy().apply_transform(transform)), 3)
    assert min(key_overlap.values()) > 12

    return {
        "cradle_mesh_sha256": sha256(cradle_path.read_bytes()).hexdigest(),
        "prototype_mesh_sha256": sha256(print_path.read_bytes()).hexdigest(),
        "seat_height_above_cradle_floor_mm": 25,
        "flat_deck_area_mm2": round(contact_area, 1),
        "max_lift_overlap_mm3": max(lift_overlap.values()),
        "floor_contact_overlap_mm3_at_0_3mm_down": round(floor_contact, 3),
        "key_blocked_turn_overlap_mm3": key_overlap,
        "limits": "The flat surface is for finding the actual contact points. Portafilter rim, basket and handle contact require a physical test.",
    }


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    report = verify(directory)
    (directory / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)
