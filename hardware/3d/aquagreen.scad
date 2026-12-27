// AquaGreen: overhead camera arm and bench clamp
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Carries a webcam on its 1/4 inch thread above the measurement tray. The 20 mm mast is bought tube.
include <oasis_lib.scad>
part = "all";  // "all" or one of: mast-foot, camera-arm
module rr2d(w, d, r) { hull() for (x = [r, w - r], y = [r, d - r]) translate([x, y]) circle(r = r); }
// Revision 3: the 8 mm plate keeps its outline and bed face but has pockets in its top (4 mm floor),
// with ribs from the mast boss to the corners and the screw bosses; the mast boss tapers from 32 to
// 27 mm. Mast bore, set screw and bench-screw holes are unchanged.
module mast_foot() {
  c = [25, 30]; screws = [[55, 12], [55, 48]];
  difference() {
    union() {
      difference() {
        rbox_soft(70, 60, 8, 6, top=1);
        translate([0, 0, 4]) linear_extrude(height = 5) offset(r = 2) offset(r = -2) difference() {
          translate([3, 3]) rr2d(64, 54, 4);
          translate(c) circle(r = 17);
          for (p = screws) translate(p) circle(r = 7);
          for (q = concat([[0, 0], [70, 0], [0, 60], [70, 60]], screws))   // ribs, 4 mm wide
            hull() { translate(c) circle(r = 2); translate(q) circle(r = 2); }
        }
      }
      translate([c[0], c[1], 0]) cylinder(d1 = 32, d2 = 27, h = 40);
    }
    translate([25, 30, 4]) cylinder(d=20.4, h=50);
    for (p=screws) translate([p[0], p[1], 0]) hole(5.5, 30);
    translate([25, 30, 24]) rotate([0,90,0]) cylinder(d=4.3, h=30);
  }
}
// Revision 3: shared library clamp (rounded tab); the bar gets rounded ends, a bed chamfer and
// four lightening slots between the camera holes and the clamp (2.6 mm side rails stay).
module camera_arm() {
  rod_clamp(20, w=22);
  translate([-162, -8, 0]) difference() {
    hull() {
      translate([0.6, 0.6, 0]) linear_extrude(height = 0.6) rr2d(150.5 - 0.6, 16 - 1.2, 3.4);
      translate([0, 0, 0.6]) linear_extrude(height = 7.4) rr2d(150.5 + 3, 16, 4);
    }
    translate([162, 8, -1]) cylinder(d = 20.3, h = 26);           // keep the bar out of the mast bore
    for (x=[10:14:60]) translate([x, 8, 4]) hole(6.6);
    for (i = [0:3]) translate([62 + i * 18.5, 2.6, -1]) linear_extrude(height = 10) rr2d(15, 10.8, 4);
  }
}

mat_scale() if (part == "mast-foot") mast_foot();
mat_scale() if (part == "camera-arm") camera_arm();
mat_scale() if (part == "all") {
  translate([0, 0, 0]) mast_foot();
  translate([170, 90, 0]) camera_arm();
}
