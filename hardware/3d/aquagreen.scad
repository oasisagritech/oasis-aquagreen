// AquaGreen: overhead camera arm and bench clamp
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Carries a webcam on its 1/4 inch thread above the measurement tray. The 20 mm mast is bought tube.
include <oasis_lib.scad>
part = "all";  // "all" or one of: mast-foot, camera-arm
module mast_foot() {
  difference() {
    union() { rbox(70, 60, 8, 6); translate([25, 30, 0]) cylinder(d=32, h=40); }
    translate([25, 30, 4]) cylinder(d=20.4, h=50);
    for (p=[[55,12],[55,48]]) translate([p[0], p[1], 0]) hole(5.5, 30);
    translate([25, 30, 24]) rotate([0,90,0]) cylinder(d=4.3, h=30);
  }
}
module camera_arm() {
  rod_clamp(20, w=22);
  translate([-162, -8, 0]) difference() {
    cube([150.5, 16, 8]);
    for (x=[10:14:60]) translate([x, 8, 4]) hole(6.6);
  }
}

if (part == "mast-foot") mast_foot();
if (part == "camera-arm") camera_arm();
if (part == "all") {
  translate([0, 0, 0]) mast_foot();
  translate([170, 90, 0]) camera_arm();
}
