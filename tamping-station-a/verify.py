"""Check exported layout A parts. Run against the pinned requirements-cutlery.txt."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np
import trimesh


def reloaded(path, expected_size):
    mesh = trimesh.load_mesh(path)
    assert mesh.is_watertight and mesh.is_volume, path
    assert len(mesh.split(only_watertight=False)) == 1, path
    np.testing.assert_allclose(mesh.extents, expected_size, atol=0.06)
    return mesh


def heights(mesh, x, y):
    """Return vertical surface intersections without a spatial-index dependency."""
    triangles = mesh.triangles
    a = triangles[:, 0]
    u = triangles[:, 1] - a
    v = triangles[:, 2] - a
    determinant = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]
    keep = np.abs(determinant) > 1e-9
    d = determinant[keep]
    a, u, v = a[keep], u[keep], v[keep]
    x_relative, y_relative = x - a[:, 0], y - a[:, 1]
    s = (x_relative * v[:, 1] - y_relative * v[:, 0]) / d
    t = (u[:, 0] * y_relative - u[:, 1] * x_relative) / d
    hit = (s >= -1e-6) & (t >= -1e-6) & (s + t <= 1.000001)
    return np.unique(np.round((a[:, 2] + s * u[:, 2] + t * v[:, 2])[hit], 4))


def foot_sections(tray, diameter):
    feet = []
    for x in (19, 215):
        for y in (19, 141):
            depth, top = heights(tray, x, y)
            np.testing.assert_allclose([depth, top], [2.2, 11.5], atol=0.02)
            for angle in np.arange(0, 2 * np.pi, np.pi / 4):
                dx, dy = np.cos(angle), np.sin(angle)
                inside = diameter / 2 - 0.08
                outside = diameter / 2 + 0.38
                assert abs(heights(tray, x + inside * dx, y + inside * dy)[0] - depth) < 0.02
                assert abs(heights(tray, x + outside * dx, y + outside * dy)[0]) < 0.02
            feet.append({"center": [x, y], "backing_at_center": round(float(top - depth), 2)})
    return feet


def intersection_volume(left, right):
    intersection = trimesh.boolean.intersection([left, right], engine="manifold")
    # Coincident mating faces can produce a zero-thickness result.
    a, b, c = intersection.triangles.transpose(1, 0, 2)
    signed_volume = np.einsum("ij,ij->", a, np.cross(b, c)) / 6
    return abs(float(signed_volume))


def verify(directory, alternate_tray):
    assembly_parts = {
        name: directory / f"{name}.stl" for name in ("tray", "cradle", "seat_blank")
    }
    tray = reloaded(assembly_parts["tray"], [234, 160, 23.5])
    cradle = reloaded(assembly_parts["cradle"], [74.75, 74.75, 57.1])
    seat = reloaded(assembly_parts["seat_blank"], [63.25, 56.9, 4])
    feet = foot_sections(tray, 16.4)
    foot_sections(reloaded(alternate_tray, [234, 160, 23.5]), 18.4)

    for x, y, floor in ((43, 109, 8.3), (120, 115, 7), (102, 44, 7),
                        (181, 54, 8), (39.5, 29, 10.2)):
        np.testing.assert_allclose(heights(tray, x, y), [0, floor], atol=0.02)

    cradle.apply_translation([43, 109, 8.4])
    seat.apply_translation([43, 109, 55.5])
    assert max(heights(cradle, 43, 143)) < 26.52  # Front sill, in the handle exit.
    assert max(heights(cradle, 43, 75)) > 65.45  # Full height at the rear.
    for x, y in ((73.5, 109), (12.5, 109), (43, 78.5)):
        np.testing.assert_allclose(heights(cradle, x, y)[-1], 55.5, atol=0.02)
        np.testing.assert_allclose(heights(seat, x, y), [55.5, 59.5], atol=0.02)

    overlap = {}
    for name, parent, mate in (("cradle_in_tray", tray, cradle), ("seat_in_cradle", cradle, seat)):
        volumes = {}
        for lift in (0, 0.2, 1.5, 6, 12):
            lifted_mate = mate.copy().apply_translation([0, 0, lift])
            volumes[str(lift)] = round(intersection_volume(parent, lifted_mate), 4)
        assert max(volumes.values()) < 0.01, (name, volumes)
        overlap[name] = volumes

    return {
        "source_sha256": sha256(Path(__file__).with_name("station.scad").read_bytes()).hexdigest(),
        "layout_reference": {
            "file": "tamping-station-deep-left.svg",
            "sha256": "d0aa63532da595439af223620de29c2e87e70855e3dfdd46e5f6f6ed8811d1c6",
        },
        "parts": {name: {"sha256": sha256(path.read_bytes()).hexdigest()}
                  for name, path in assembly_parts.items()},
        "foot_recess_diameter": 16.4,
        "foot_recess_depth": 2.2,
        "feet": feet,
        "alternate_pad_diameter": 18,
        "alternate_recess_diameter": 18.4,
        "assembly_overlap_mm3_by_vertical_lift_mm": overlap,
        "nominal_model": "Millimetres. Tool fit, bridge quality and physical loading are pending.",
    }


if __name__ == "__main__":
    directory, alternate = map(Path, sys.argv[1:])
    report = verify(directory, alternate / "tray.stl")
    output = json.dumps(report, indent=2) + "\n"
    (directory / "verification.json").write_text(output)
    print(output, end="")
