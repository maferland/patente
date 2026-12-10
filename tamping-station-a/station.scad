// Layout A. The front edge is +Y. Dimensions in millimetres.
part = "tray";

tray_size = [234, 160];
tray_corner = 23;
tray_height = 14;
deck_z = 11.5;
cradle_xy = [43, 109];
tamper_xy = [120, 115];
leveler_xy = [102, 44];
wdt_xy = [181, 54];
screen_xy = [39.5, 29];
tool_well_d = 60.5;
wdt_base_d = 76;
foot_pad_d = 16;
foot_diametral_clearance = 0.4;
foot_depth = 2.2;
foot_inset = 19;

cradle_h = 54;
cradle_body_d = 74;
cradle_bore_d = 64;
handle_width = 38;
handle_sill_z = 15;
plug_d = 58;
plug_flat = 25;
plug_h = 3.1;
plug_radial_clearance = 0.5;
plug_bottom_clearance = 0.1;
seat_shelf_z = 44;
seat_radial_clearance = 0.375;
seat_opening_d = 60.5;
seat_height = 4;

eps = 0.02;
$fn = 96;

module rounded_rectangle(size, corner) {
    translate(size / 2)
        offset(r = corner)
            square(size - [2 * corner, 2 * corner], center = true);
}

module tray_outline(inset = 0) {
    translate([inset, inset])
        rounded_rectangle(tray_size - [2 * inset, 2 * inset], tray_corner - inset);
}

module tray_slice(z, inset) {
    translate([0, 0, z])
        linear_extrude(eps)
            tray_outline(inset);
}

module tray_slab() {
    union() {
        hull() {
            tray_slice(0, 1.2);
            tray_slice(1.2, 0);
        }
        hull() {
            tray_slice(1.2, 0);
            tray_slice(tray_height - 0.9, 0);
        }
        hull() {
            tray_slice(tray_height - 0.9, 0);
            tray_slice(tray_height - eps, 0.9);
        }
    }
}

module keyed_disk(d, flat, h) {
    intersection() {
        cylinder(d = d, h = h);
        translate([-d / 2, -d / 2, -eps])
            cube([d, d / 2 + flat, h + 2 * eps]);
    }
}

module well(xy, diameter, floor_z, finger_offset, finger_d) {
    translate([xy.x, xy.y, floor_z])
        cylinder(d = diameter, h = tray_height);
    translate([xy.x, xy.y, deck_z - 0.65])
        cylinder(d1 = diameter, d2 = diameter + 1.3, h = 0.65 + eps);
    translate([xy.x, xy.y + finger_offset, floor_z + 0.5])
        cylinder(d = finger_d, h = tray_height);
}

module foot_pockets() {
    d = foot_pad_d + foot_diametral_clearance;
    for (x = [foot_inset, tray_size.x - foot_inset],
         y = [foot_inset, tray_size.y - foot_inset])
        translate([x, y, -eps]) {
            cylinder(d = d, h = foot_depth + eps);
            cylinder(d1 = d + 0.7, d2 = d, h = 0.35 + eps);
        }
}

module screen_rack() {
    length = 69;
    depth = 16;
    height = 12;
    translate([screen_xy.x, screen_xy.y, deck_z - 0.45])
        linear_extrude(height + 0.45)
            translate([-length / 2, -depth / 2])
                rounded_rectangle([length, depth], 3);
}

module screen_slot() {
    translate([screen_xy.x, screen_xy.y, deck_z - 1.3]) {
        linear_extrude(17)
            offset(r = 1.6)
                square([58.3, eps], center = true);
        // The front scallop brings a fingertip to either face of the disc.
        translate([0, 7, 8])
            cylinder(d = 16, h = 7);
    }
}

module tray() {
    difference() {
        union() {
            difference() {
                tray_slab();
                translate([0, 0, deck_z])
                    linear_extrude(tray_height)
                        tray_outline(3.3);
            }
            screen_rack();
        }
        well(tamper_xy, tool_well_d, 7, 29, 16);
        well(leveler_xy, tool_well_d, 7, 29, 16);
        well(wdt_xy, wdt_base_d, 8, 37, 16);
        translate([cradle_xy.x, cradle_xy.y, deck_z - plug_h - plug_bottom_clearance])
            keyed_disk(plug_d + 2 * plug_radial_clearance,
                       plug_flat + plug_radial_clearance, tray_height);
        screen_slot();
        foot_pockets();
    }
}

module ribbed_outer() {
    intersection() {
        linear_extrude(cradle_h)
            union() {
                circle(d = cradle_body_d);
                for (angle = [0 : 5 : 355])
                    rotate(angle)
                        translate([cradle_body_d / 2 - 0.25, 0])
                            circle(d = 1.25, $fn = 16);
            }
        rotate_extrude()
            polygon([
                [0, 0],
                [cradle_body_d / 2 + 0.6, 0],
                [cradle_body_d / 2 + 0.6, cradle_h - 2],
                [cradle_body_d / 2 - 0.4, cradle_h],
                [0, cradle_h]
            ]);
    }
}

module handle_notch() {
    radius = 4;
    rotate([90, 0, 0])
        translate([0, 0, -cradle_body_d])
            linear_extrude(cradle_body_d + 1)
                hull()
                    for (x = [-handle_width / 2 + radius, handle_width / 2 - radius],
                         z = [handle_sill_z + radius, cradle_h + radius])
                        translate([x, z])
                            circle(r = radius, $fn = 32);
}

module seat_shelves() {
    for (angle = [0, 180, 270])
        rotate(angle)
            rotate([90, 0, 0])
                linear_extrude(9, center = true)
                    polygon([
                        [cradle_bore_d / 2 + 1, seat_shelf_z - 3.4],
                        [cradle_bore_d / 2 - 2.6, seat_shelf_z],
                        [cradle_bore_d / 2 + 1, seat_shelf_z]
                    ]);
}

module cradle() {
    difference() {
        union() {
            difference() {
                ribbed_outer();
                translate([0, 0, 5 - eps])
                    cylinder(d1 = cradle_bore_d - 2.4, d2 = cradle_bore_d, h = 1.25);
                translate([0, 0, 6.25 - 2 * eps])
                    cylinder(d = cradle_bore_d, h = cradle_h);
            }
            seat_shelves();
            translate([0, 0, -plug_h])
                keyed_disk(plug_d, plug_flat, plug_h + eps);
        }
        handle_notch();
    }
}

module seat_blank() {
    difference() {
        cylinder(d = cradle_bore_d - 2 * seat_radial_clearance, h = seat_height);
        translate([0, 0, -eps])
            cylinder(d = seat_opening_d, h = seat_height + 2 * eps);
        translate([-handle_width / 2, 0, -eps])
            cube([handle_width, cradle_bore_d, seat_height + 2 * eps]);
    }
}

if (part == "tray")
    tray();
else if (part == "cradle")
    translate([0, 0, plug_h])
        cradle();
else if (part == "seat_blank")
    seat_blank();
else
    assert(false, str("Unknown part: ", part));
