"""Check the measured-tool layout and a bottomless-portafilter fit envelope."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path

import numpy as np
import trimesh

from verify import heights, intersection_volume, reloaded
from verify_v3 import samples, shifted


def cylinder(diameter, height, position):
    return trimesh.creation.cylinder(radius=diameter / 2, height=height, sections=192).apply_translation(position)


def verify(directory, reinforced=False):
    sizes = {"tray": [250, 184, 23.5], "cradle": [80.2, 80.2, 62.5],
             "seat": [71.45, 65.98, 4], "leveler-basket": [68.4, 68.4, 14.7],
             "tamper-basket": [69.1, 69.1, 14.7]}
    if reinforced:
        sizes["leveler-basket"] = [70.8, 70.8, 14.7]
        sizes["tamper-basket"] = [71.5, 71.5, 14.7]
    shapes, hashes = {}, {}
    for name, size in sizes.items():
        path = directory / f"{name}.stl"
        assembled = reloaded(directory / "assembled" / path.name, size)
        bed = reloaded(path, size)
        np.testing.assert_allclose(bed.bounds[0, 2], 0, atol=.001)
        np.testing.assert_allclose(bed.volume, assembled.volume, rtol=.001)
        shapes[name] = assembled
        hashes[name] = sha256(path.read_bytes()).hexdigest()

    tray, cradle, seat, leveler, tamper = (shapes[name] for name in sizes)
    cx, cy = 45.25, 51
    gaps = [leveler.bounds[0, 0] - cradle.bounds[1, 0], tamper.bounds[0, 0] - leveler.bounds[1, 0]]
    np.testing.assert_allclose(gaps, [9.8, 8.6] if reinforced else [11, 11], atol=.07)
    for x, y, z in ((cx, 154, 10.2), (130.55, 51, 7), (210.3, 51, 7), (170.425, 129, 8)):
        np.testing.assert_allclose(heights(tray, x, y), [0, z], atol=.02)

    for gauge, fit in [
        (cylinder(63.2, 7, [130.55, 51, 17.42]), leveler),
        (cylinder(63.9, 11.3, [210.3, 51, 19.57]), tamper),
        (cylinder(95.4, 3, [170.425, 129, 9.52]), tray),
    ]:
        assert intersection_volume(fit, gauge) < .02
    for basket in (leveler, tamper):
        samples(tray, basket, [0, 1.5, 4.5, 12])
    samples(cradle, seat, [0, 1.5, 4.5, 12])
    twist_overlap = {}
    for angle in [0, 3, 10, 30, *range(60, 721, 30)]:
        turn = trimesh.transformations.rotation_matrix(math.radians(angle), [0, 0, 1], [cx, cy, 0])
        moved = cradle.copy().apply_transform(turn).apply_translation([0, 0, 4.5 * angle / 360])
        overlap = max(intersection_volume(target, moved) for target in (leveler, tamper, tray))
        assert overlap < .04, (angle, overlap)
        twist_overlap[str(angle)] = round(overlap, 5)

    # The measured head, plus conservative lug and handle envelopes.
    head = cylinder(71, 28.3, [cx, cy, 41.52 + 28.3 / 2])
    lugs = trimesh.creation.box(extents=[82, 30, 8]).apply_translation([cx, cy, 62.82])
    handle = trimesh.creation.cylinder(radius=16, height=126, sections=96)
    handle.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    handle.apply_translation([cx, -45, 46.82])
    contact = intersection_volume(seat, shifted(head, -.3))
    assert contact > 1, contact
    for part in (head, lugs, handle):
        samples(cradle, part, [0, 1, 6, 18, 30])
        assert intersection_volume(seat, part) < .02
    report = {
        "source_photos": {"IMG_0268.HEIC": "63.9 mm across the widest tamper flange",
                          "IMG_0269.HEIC": "71.0 mm across the round portafilter head",
                          "IMG_0263.HEIC": "82.0 mm across both portafilter lugs",
                          "IMG_0264.HEIC": "28.3 mm axial head height"},
        "print_mesh_sha256": hashes,
        "tray_mm": [250, 184],
        "front_gaps_mm": [round(float(g), 2) for g in gaps],
        "cradle_bore_mm": 72.2,
        "lug_relief_width_assumed_mm": 34,
        "seat_inner_opening_trial_mm": 59.5,
        "handle_width_assumed_mm": 32,
        "basket_bores_mm": [64.4, 65.1],
        "cradle_unscrew_overlap_mm3": twist_overlap,
        "seat_contact_overlap_mm3_at_0_3mm_down": round(contact, 3),
        "limits": "Portafilter underside and handle shapes are simplified gauges. Physical seating and stability are pending.",
    }
    if reinforced:
        # Sections just inside the cup wall avoid mixing the ledge with the wall.
        root_sections = {}
        for name, dx, dy in (("left", -1, 0), ("right", 1, 0), ("rear", 0, 1)):
            x, y = cx + dx * 35.6, cy + dy * 35.6
            bottom, top = heights(cradle, x, y)[-2:]
            np.testing.assert_allclose(top, 37.5, atol=.02)
            assert top - bottom > 7, (name, bottom, top)
            root_sections[name] = round(float(top - bottom), 2)
            for offset in (-6, 6):
                radius_along_support = math.sqrt(35.6**2 - offset**2)
                x = cx + dx * radius_along_support + dy * offset
                y = cy + dy * radius_along_support + dx * offset
                np.testing.assert_allclose(heights(cradle, x, y)[-1], 37.5, atol=.02)

        for basket, center_x, bore in ((leveler, 130.55, 64.4), (tamper, 210.3, 65.1)):
            for radius in (bore / 2 + .4, bore / 2 + 3.2 - .4):
                np.testing.assert_allclose(heights(basket, center_x - radius, cy)[-1], 21.55, atol=.08)
            np.testing.assert_allclose(heights(basket, center_x - bore / 2 - 1.6, cy)[-1], 22, atol=.02)
        report.update(seat_ledge_root_sections_mm=root_sections, basket_wall_mm=3.2, basket_round_mm=1.45)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--reinforced", action="store_true")
    args = parser.parse_args()
    directory = args.directory
    report = verify(directory, reinforced=args.reinforced)
    (directory / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print({key: report[key] for key in ("tray_mm", "front_gaps_mm", "cradle_bore_mm", "basket_bores_mm", "seat_contact_overlap_mm3_at_0_3mm_down")})
