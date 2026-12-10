"""Verify SolidCraft's print-oriented and assembled STL exports."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

from verify import foot_sections, heights, intersection_volume, reloaded


def verify(directory):
    sizes = {"tray": [234, 160, 23.5], "cradle": [74, 74, 57.1],
             "seat_blank": [63.25, 56.906, 4]}
    mesh = {name: reloaded(directory / "assembled" / f"{name}.stl", size)
            for name, size in sizes.items()}
    parts = {}
    for name, size in sizes.items():
        path = directory / f"{name}.stl"
        laid = reloaded(path, size)
        np.testing.assert_allclose(laid.bounds[0, 2], 0, atol=0.001)
        np.testing.assert_allclose(laid.volume, mesh[name].volume, rtol=0.001)
        parts[name] = {
            "sha256": sha256(path.read_bytes()).hexdigest(),
            "print_extents_mm": laid.extents.tolist(),
            "volume_mm3": round(float(laid.volume), 3),
        }

    tray, cradle, seat = (mesh[name] for name in sizes)
    for x, y, floor in ((43, 51, 8.3), (120, 45, 7), (102, 116, 7),
                        (181, 106, 8), (39.5, 131, 10.2)):
        np.testing.assert_allclose(heights(tray, x, y), [0, floor], atol=0.02)

    np.testing.assert_allclose(heights(cradle, 43, 17)[-1], 26.5, atol=0.02)
    np.testing.assert_allclose(heights(cradle, 43, 85)[-1], 65.5, atol=0.02)
    for x, y in ((73.5, 51), (12.5, 51), (43, 81.5)):
        np.testing.assert_allclose(heights(cradle, x, y)[-1], 55.5, atol=0.02)
        np.testing.assert_allclose(heights(seat, x, y), [55.5, 59.5], atol=0.02)

    overlaps = {}
    for name, parent, mate in (("cradle_in_tray", tray, cradle), ("seat_in_cradle", cradle, seat)):
        samples = {}
        for lift in (0, 0.2, 1.5, 6, 12):
            lifted = mate.copy().apply_translation([0, 0, lift])
            samples[str(lift)] = round(intersection_volume(parent, lifted), 4)
        assert max(samples.values()) < 0.01, (name, samples)
        overlaps[name] = samples

    source = Path(__file__).with_name("layout-a-v2.sc")
    return {
        "native_source_sha256": sha256(source.read_bytes()).hexdigest(),
        "print_meshes": parts,
        "front_edge": "y=0, with the cradle at x=43 when viewed from the front",
        "foot_recess_diameter_mm": 16.4,
        "foot_recess_depth_mm": 2.2,
        "feet": foot_sections(tray, 16.4),
        "assembly_overlap_mm3_by_vertical_lift_mm": overlaps,
        "known_mesh_warning": "Two tray faces retained a 21.27° minimum triangle angle.",
        "physical_validation": "Tool fit, pad adhesion and loading are pending.",
    }


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    output = json.dumps(verify(directory), indent=2) + "\n"
    (directory / "verification.json").write_text(output)
    print(output, end="")
