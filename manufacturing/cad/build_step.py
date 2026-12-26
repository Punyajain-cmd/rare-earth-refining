"""Build editable STEP models for the 1 kg REO batch plant.

Units are millimetres. Each file is an assembly of named solids. Open the STEP
in any CAD system, or edit the dimensions in this script and rebuild.
"""

from __future__ import annotations

import json
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).resolve().parent
BASIS = json.loads((HERE.parent / "design_basis.json").read_text(encoding="utf-8"))
OUT = HERE / "step"


def box(dx, dy, dz, origin=(0, 0, 0)):
    solid = cq.Workplane("XY").box(dx, dy, dz, centered=(True, True, False))
    return solid.translate(origin)


def cyl(diameter, height, origin=(0, 0, 0), axis="Z"):
    solid = cq.Workplane("XY").circle(diameter / 2).extrude(height)
    if axis == "X":
        solid = solid.rotate((0, 0, 0), (0, 1, 0), 90)
    elif axis == "Y":
        solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)
    return solid.translate(origin)


def tube(od, id_, height, origin=(0, 0, 0), axis="Z"):
    solid = cq.Workplane("XY").circle(od / 2).circle(id_ / 2).extrude(height)
    if axis == "X":
        solid = solid.rotate((0, 0, 0), (0, 1, 0), 90)
    elif axis == "Y":
        solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)
    return solid.translate(origin)


def bolted_base(dx, dy, dz, origin=(0, 0, 0), hole=12.0, inset=18.0):
    """Base plate with four M10 clearance holes. Hole size is a design choice."""
    plate = box(dx, dy, dz, origin)
    z0 = origin[2] - 1.0
    for x in (-dx / 2 + inset, dx / 2 - inset):
        for y in (-dy / 2 + inset, dy / 2 - inset):
            plate = plate.cut(cyl(hole, dz + 2.0, (origin[0] + x, origin[1] + y, z0)))
    return plate


def add(assy, solid, name, color=(0.55, 0.58, 0.62)):
    assy.add(solid, name=name, color=cq.Color(*color))


def save(assy, filename):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / filename
    assy.save(str(path), exportType="STEP")
    return path


def jaw_crusher():
    gape = BASIS["comminution"]["crusher_gape_mm"]
    width = BASIS["comminution"]["crusher_width_mm"]
    assy = cq.Assembly(name="jaw_crusher")
    add(assy, bolted_base(520, 380, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(16, 340, 460, (-180, 0, 20)), "side_plate_left", (0.45, 0.48, 0.52))
    add(assy, box(16, 340, 460, (180, 0, 20)), "side_plate_right", (0.45, 0.48, 0.52))
    add(assy, box(28, width + 20, 300, (-70, 0, 80)), "fixed_jaw_liner", (0.62, 0.55, 0.32))
    add(assy, box(24, width + 10, 280, (40, 0, 90)), "swing_jaw_liner", (0.62, 0.55, 0.32))
    add(assy, box(50, width + 30, 300, (70, 0, 80)), "pitman", (0.40, 0.43, 0.48))
    add(assy, cyl(40, 400, (-200, 0, 430), axis="Y"), "eccentric_shaft", (0.25, 0.27, 0.30))
    add(assy, box(18, 80, 140, (130, 0, 160)), "toggle_plate", (0.70, 0.35, 0.25))
    add(assy, box(90, 70, 70, (200, 0, 200)), "gap_adjuster", (0.30, 0.32, 0.36))
    add(assy, cyl(220, 40, (-280, 0, 430), axis="Y"), "flywheel", (0.28, 0.30, 0.34))
    add(assy, box(160, 140, 120, (-280, 220, 20)), "motor", (0.20, 0.35, 0.55))
    add(assy, box(gape + 40, width + 40, 8, (-20, 0, 470)), "feed_hopper_lip", (0.50, 0.52, 0.55))
    return save(assy, "01_jaw_crusher.step")


def ball_mill():
    d = BASIS["comminution"]["mill_inside_diameter_m"] * 1000
    length = BASIS["comminution"]["mill_inside_length_m"] * 1000
    assy = cq.Assembly(name="ball_mill")
    shell = tube(d + 16, d, length, (-length / 2, 0, 220), axis="X")
    add(assy, shell, "shell", (0.50, 0.53, 0.56))
    add(assy, tube(d, d - 20, length - 20, (-(length - 20) / 2, 0, 220), axis="X"), "liner", (0.62, 0.55, 0.32))
    add(assy, cyl(d + 16, 16, (-length / 2 - 16, 0, 220), axis="X"), "head_feed", (0.42, 0.45, 0.48))
    add(assy, cyl(d + 16, 16, (length / 2, 0, 220), axis="X"), "head_discharge", (0.42, 0.45, 0.48))
    add(assy, cyl(70, 80, (-length / 2 - 96, 0, 220), axis="X"), "trunnion_feed", (0.30, 0.32, 0.35))
    add(assy, cyl(70, 80, (length / 2 + 16, 0, 220), axis="X"), "trunnion_discharge", (0.30, 0.32, 0.35))
    add(assy, box(40, 180, 200, (-length / 2 - 70, 0, 0)), "bearing_stand_feed", (0.35, 0.37, 0.40))
    add(assy, box(40, 180, 200, (length / 2 + 70, 0, 0)), "bearing_stand_discharge", (0.35, 0.37, 0.40))
    add(assy, cyl(180, 30, (length / 2 + 110, 0, 220), axis="X"), "girth_gear", (0.33, 0.36, 0.40))
    add(assy, box(140, 120, 110, (length / 2 + 40, 180, 40)), "motor", (0.20, 0.35, 0.55))
    add(assy, bolted_base(length + 280, 260, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "02_ball_mill.step")


def screen():
    aperture = BASIS["comminution"]["screen_aperture_um"]
    assy = cq.Assembly(name="vibrating_screen")
    add(assy, box(420, 280, 12, (0, 0, 180)), "deck_frame", (0.45, 0.48, 0.52))
    add(assy, box(380, 240, 2, (0, 0, 192)), f"mesh_{aperture}_um", (0.75, 0.75, 0.72))
    add(assy, box(16, 260, 80, (-190, 0, 100)), "spring_post_left", (0.35, 0.37, 0.40))
    add(assy, box(16, 260, 80, (190, 0, 100)), "spring_post_right", (0.35, 0.37, 0.40))
    add(assy, cyl(40, 300, (0, -150, 150), axis="Y"), "eccentric_shaft", (0.25, 0.27, 0.30))
    add(assy, box(100, 90, 80, (0, 200, 40)), "motor", (0.20, 0.35, 0.55))
    add(assy, bolted_base(460, 320, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(80, 200, 40, (200, 0, 120)), "oversize_chute", (0.50, 0.52, 0.55))
    return save(assy, "03_screen.step")


def flotation_cell(name, filename, scale=1.0):
    assy = cq.Assembly(name=name)
    d = 280 * scale
    h = 260 * scale
    add(assy, tube(d + 12, d, h, (0, 0, 20)), "tank", (0.55, 0.62, 0.70))
    add(assy, cyl(d + 12, 12, (0, 0, 8)), "floor", (0.45, 0.50, 0.55))
    add(assy, cyl(36, h - 30, (0, 0, 30)), "standpipe", (0.35, 0.38, 0.42))
    add(assy, cyl(90, 16, (0, 0, 40)), "impeller", (0.30, 0.45, 0.40))
    add(assy, cyl(16, 180, (0, 0, h)), "shaft", (0.25, 0.27, 0.30))
    add(assy, box(80, 70, 70, (0, 0, h + 170)), "motor", (0.20, 0.35, 0.55))
    add(assy, box(d + 40, 50, 30, (0, d / 2 + 10, h - 10)), "froth_launder", (0.50, 0.55, 0.60))
    add(assy, bolted_base(d + 80, d + 80, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, filename)


def dirty_tank():
    d = BASIS["vessels"]["dirty_tank_diameter_m"] * 1000
    h = BASIS["vessels"]["dirty_tank_straight_side_m"] * 1000
    assy = cq.Assembly(name="dirty_tank")
    add(assy, tube(d + 16, d, h, (0, 0, 20)), "steel_shell", (0.55, 0.57, 0.60))
    add(assy, tube(d, d - 8, h - 4, (0, 0, 24)), "ptfe_liner", (0.85, 0.86, 0.82))
    add(assy, cyl(d + 16, 16, (0, 0, 4)), "floor", (0.50, 0.52, 0.55))
    add(assy, cyl(d + 30, 12, (0, 0, 20 + h)), "lid", (0.48, 0.50, 0.54))
    add(assy, cyl(18, h + 80, (0, 0, 30)), "agitator_shaft", (0.25, 0.27, 0.30))
    add(assy, box(70, 12, 28, (0, 0, 50)), "impeller", (0.40, 0.55, 0.50))
    add(assy, box(80, 70, 70, (0, 0, h + 100)), "motor", (0.20, 0.35, 0.55))
    add(assy, cyl(16, h - 40, (70, 0, 40)), "immersion_heater", (0.70, 0.45, 0.25))
    add(assy, cyl(30, 40, (0, 0, 32 + h)), "vent_nozzle", (0.40, 0.42, 0.46))
    add(assy, bolted_base(d + 80, d + 80, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "06_dirty_tank.step")


def nutsche_filter():
    d = max(280.0, BASIS["vessels"]["filter_diameter_m"] * 1000)
    assy = cq.Assembly(name="nutsche_filter")
    add(assy, tube(d + 16, d, 220, (0, 0, 80)), "shell", (0.55, 0.57, 0.60))
    add(assy, tube(d, d - 8, 200, (0, 0, 90)), "ptfe_liner", (0.85, 0.86, 0.82))
    add(assy, cyl(d - 10, 8, (0, 0, 88)), "filter_plate", (0.70, 0.70, 0.68))
    add(assy, cyl(d + 30, 14, (0, 0, 300)), "lid", (0.48, 0.50, 0.54))
    add(assy, cyl(24, 50, (0, 0, 314)), "pressure_nozzle", (0.40, 0.42, 0.46))
    add(assy, cyl(24, 40, (0, 0, 40)), "filtrate_nozzle", (0.40, 0.42, 0.46))
    add(assy, box(40, 80, 120, (d / 2 + 10, 0, 80)), "cake_door", (0.42, 0.45, 0.48))
    add(assy, bolted_base(d + 60, d + 60, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(30, 30, 80, (-d / 2 - 20, 0, 0)), "leg_a", (0.35, 0.37, 0.40))
    add(assy, box(30, 30, 80, (d / 2 + 20, 0, 0)), "leg_b", (0.35, 0.37, 0.40))
    return save(assy, "07_nutsche_filter.step")


def scrubber():
    assy = cq.Assembly(name="scrubber")
    add(assy, tube(180, 160, 900, (0, 0, 40)), "shell", (0.55, 0.60, 0.62))
    add(assy, tube(160, 150, 860, (0, 0, 50)), "ptfe_liner", (0.85, 0.86, 0.82))
    add(assy, cyl(150, 500, (0, 0, 180)), "packing_zone", (0.70, 0.74, 0.70))
    add(assy, cyl(40, 30, (0, 0, 940)), "gas_outlet", (0.40, 0.42, 0.46))
    add(assy, cyl(40, 80, (110, 0, 80), axis="X"), "gas_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(20, 40, (0, 0, 860)), "spray_nozzle", (0.30, 0.45, 0.55))
    add(assy, bolted_base(220, 220, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(90, 70, 70, (160, 0, 20)), "circulation_pump", (0.20, 0.35, 0.55))
    return save(assy, "08_scrubber.step")


def cerium_cell():
    assy = cq.Assembly(name="cerium_cell")
    add(assy, box(280, 180, 12, (0, 0, 0)), "ptfe_floor", (0.85, 0.86, 0.82))
    add(assy, box(280, 12, 180, (0, -84, 12)), "wall_front", (0.80, 0.82, 0.78))
    add(assy, box(280, 12, 180, (0, 84, 12)), "wall_back", (0.80, 0.82, 0.78))
    add(assy, box(12, 180, 180, (-134, 0, 12)), "wall_left", (0.80, 0.82, 0.78))
    add(assy, box(12, 180, 180, (134, 0, 12)), "wall_right", (0.80, 0.82, 0.78))
    add(assy, box(4, 150, 150, (0, 0, 20)), "cation_membrane", (0.90, 0.85, 0.55))
    add(assy, box(3, 120, 140, (-60, 0, 30)), "anode_mmo_titanium", (0.55, 0.55, 0.60))
    add(assy, box(3, 120, 140, (60, 0, 30)), "cathode_titanium", (0.45, 0.48, 0.52))
    add(assy, cyl(8, 80, (-60, 0, 180)), "anode_post", (0.70, 0.55, 0.25))
    add(assy, cyl(8, 80, (60, 0, 180)), "cathode_post", (0.25, 0.27, 0.30))
    add(assy, cyl(10, 90, (-100, 50, 40)), "reference_electrode", (0.75, 0.75, 0.70))
    add(assy, cyl(16, 30, (100, 0, 192)), "gas_vent", (0.40, 0.42, 0.46))
    add(assy, box(300, 200, 12, (0, 0, 192)), "lid", (0.70, 0.72, 0.68))
    return save(assy, "09_cerium_cell.step")


def rectifier():
    assy = cq.Assembly(name="rectifier")
    add(assy, box(360, 240, 280, (0, 0, 20)), "cabinet", (0.35, 0.40, 0.48))
    add(assy, box(300, 180, 80, (0, 0, 40)), "transformer", (0.45, 0.35, 0.25))
    add(assy, box(200, 40, 16, (0, 0, 140)), "dc_bus_positive", (0.70, 0.25, 0.20))
    add(assy, box(200, 40, 16, (0, 50, 140)), "dc_bus_negative", (0.20, 0.25, 0.55))
    add(assy, box(70, 8, 40, (-80, -116, 200)), "ammeter", (0.15, 0.15, 0.16))
    add(assy, box(70, 8, 40, (20, -116, 200)), "voltmeter", (0.15, 0.15, 0.16))
    add(assy, bolted_base(400, 280, 16, (0, 0, 0)), "base", (0.30, 0.32, 0.35))
    return save(assy, "10_rectifier.step")


def mixer_settler():
    area = BASIS["separation"]["settler_area_m2"]
    settler_w = 200.0
    settler_l = max(280.0, area * 1e6 / settler_w)
    assy = cq.Assembly(name="mixer_settler")
    add(assy, box(160, 160, 8, (-settler_l / 2 - 90, 0, 40)), "mixer_floor", (0.75, 0.78, 0.74))
    add(assy, box(160, 8, 160, (-settler_l / 2 - 90, -76, 48)), "mixer_wall", (0.70, 0.74, 0.70))
    add(assy, box(8, 160, 160, (-settler_l / 2 - 166, 0, 48)), "mixer_end", (0.70, 0.74, 0.70))
    add(assy, cyl(12, 140, (-settler_l / 2 - 90, 0, 60)), "mixer_shaft", (0.25, 0.27, 0.30))
    add(assy, box(60, 10, 20, (-settler_l / 2 - 90, 0, 70)), "mixer_impeller", (0.30, 0.45, 0.40))
    add(assy, box(70, 60, 60, (-settler_l / 2 - 90, 0, 220)), "mixer_motor", (0.20, 0.35, 0.55))
    add(assy, box(settler_l, settler_w, 8, (0, 0, 40)), "settler_floor", (0.75, 0.78, 0.74))
    add(assy, box(settler_l, 8, 120, (0, -settler_w / 2, 48)), "settler_wall_front", (0.70, 0.74, 0.70))
    add(assy, box(settler_l, 8, 120, (0, settler_w / 2, 48)), "settler_wall_back", (0.70, 0.74, 0.70))
    add(assy, box(8, settler_w, 70, (settler_l / 2 - 40, 0, 48)), "weir", (0.55, 0.58, 0.50))
    add(assy, bolted_base(settler_l + 220, settler_w + 40, 16, (-40, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(70, 50, 50, (settler_l / 2 + 50, -40, 20)), "organic_pump", (0.20, 0.35, 0.55))
    add(assy, box(70, 50, 50, (settler_l / 2 + 50, 40, 20)), "aqueous_pump", (0.20, 0.40, 0.45))
    return save(assy, "11_mixer_settler.step")


def clean_tank():
    assy = cq.Assembly(name="clean_tank")
    d, h = 300.0, 320.0
    add(assy, tube(d + 10, d, h, (0, 0, 20)), "pvdf_shell", (0.80, 0.82, 0.78))
    add(assy, cyl(d + 10, 12, (0, 0, 8)), "floor", (0.72, 0.74, 0.70))
    add(assy, cyl(d + 24, 10, (0, 0, 20 + h)), "lid", (0.68, 0.70, 0.66))
    add(assy, cyl(16, h + 40, (0, 0, 30)), "agitator_shaft", (0.25, 0.27, 0.30))
    add(assy, box(80, 10, 24, (0, 0, 50)), "impeller", (0.30, 0.45, 0.40))
    add(assy, box(70, 60, 60, (0, 0, h + 80)), "motor", (0.20, 0.35, 0.55))
    add(assy, bolted_base(d + 60, d + 60, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "12_clean_tank.step")


def calciner():
    assy = cq.Assembly(name="calciner")
    add(assy, box(520, 420, 460, (0, 0, 40)), "steel_shell", (0.45, 0.47, 0.50))
    add(assy, box(400, 300, 320, (0, 0, 100)), "fiber_lining", (0.85, 0.82, 0.72))
    add(assy, box(280, 200, 20, (0, 0, 140)), "alumina_hearth", (0.90, 0.88, 0.82))
    add(assy, box(300, 16, 16, (0, -110, 300)), "heating_element_front", (0.55, 0.25, 0.20))
    add(assy, box(300, 16, 16, (0, 110, 300)), "heating_element_back", (0.55, 0.25, 0.20))
    add(assy, box(40, 280, 280, (-250, 0, 120)), "door", (0.40, 0.42, 0.45))
    add(assy, box(160, 140, 180, (340, 0, 200)), "afterburner", (0.50, 0.42, 0.38))
    add(assy, cyl(40, 80, (340, 0, 380)), "afterburner_stack", (0.40, 0.42, 0.46))
    add(assy, cyl(8, 120, (80, 0, 360)), "thermocouple", (0.70, 0.70, 0.65))
    add(assy, bolted_base(560, 460, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "13_calciner.step")


def icp_enclosure():
    assy = cq.Assembly(name="icp_enclosure")
    add(assy, bolted_base(640, 420, 20, (0, 0, 0)), "optical_bench", (0.30, 0.32, 0.35))
    add(assy, box(640, 16, 380, (0, -202, 20)), "enclosure_back", (0.40, 0.43, 0.48))
    add(assy, box(16, 420, 380, (-312, 0, 20)), "enclosure_left", (0.40, 0.43, 0.48))
    add(assy, box(16, 420, 380, (312, 0, 20)), "enclosure_right", (0.40, 0.43, 0.48))
    add(assy, cyl(28, 90, (-220, 0, 80)), "torch", (0.75, 0.78, 0.80))
    add(assy, cyl(40, 50, (-220, 0, 40)), "spray_chamber", (0.70, 0.74, 0.78))
    add(assy, box(80, 60, 40, (-220, 80, 30)), "peristaltic_pump", (0.20, 0.35, 0.55))
    add(assy, box(18, 40, 40, (-80, 0, 120)), "slit", (0.20, 0.20, 0.22))
    add(assy, box(50, 50, 8, (40, 0, 120)), "grating_mount", (0.55, 0.55, 0.58))
    add(assy, box(30, 80, 20, (180, 0, 120)), "detector_mount", (0.25, 0.28, 0.32))
    add(assy, box(120, 80, 60, (220, 120, 30)), "rf_generator_envelope", (0.35, 0.38, 0.45))
    return save(assy, "14_icp_enclosure.step")


def heat_treat_furnace():
    assy = cq.Assembly(name="heat_treat_furnace")
    add(assy, box(700, 560, 620, (0, 0, 40)), "steel_shell", (0.42, 0.44, 0.48))
    add(assy, box(520, 400, 440, (0, 0, 120)), "refractory", (0.78, 0.72, 0.62))
    add(assy, box(360, 260, 24, (0, 0, 180)), "hearth", (0.70, 0.66, 0.58))
    add(assy, box(40, 360, 360, (-340, 0, 160)), "door", (0.38, 0.40, 0.43))
    add(assy, box(400, 18, 18, (0, -150, 420)), "element_left", (0.55, 0.25, 0.20))
    add(assy, box(400, 18, 18, (0, 150, 420)), "element_right", (0.55, 0.25, 0.20))
    add(assy, cyl(8, 140, (100, 0, 500)), "thermocouple", (0.70, 0.70, 0.65))
    add(assy, bolted_base(740, 600, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "15_heat_treat_furnace.step")


def quench_tank():
    assy = cq.Assembly(name="quench_tank")
    add(assy, tube(520, 500, 420, (0, 0, 20)), "steel_tank", (0.45, 0.50, 0.55))
    add(assy, cyl(520, 16, (0, 0, 4)), "floor", (0.40, 0.44, 0.48))
    add(assy, cyl(30, 80, (180, 0, 200)), "agitator", (0.25, 0.40, 0.55))
    add(assy, box(80, 60, 60, (180, 0, 460)), "agitator_motor", (0.20, 0.35, 0.55))
    add(assy, bolted_base(560, 560, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    return save(assy, "16_quench_tank.step")


def dehydration_cell():
    """Kill-test cell for a candidate dehydration membrane. Not a proven pore."""
    assy = cq.Assembly(name="dehydration_cell")
    add(assy, bolted_base(360, 180, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(90, 90, 110, (-70, 0, 16)), "feed_chamber", (0.82, 0.84, 0.80))
    add(assy, box(90, 90, 110, (70, 0, 16)), "permeate_chamber", (0.82, 0.84, 0.80))
    add(assy, box(8, 100, 100, (0, 0, 24)), "membrane_clamp", (0.55, 0.58, 0.62))
    add(assy, box(2, 50, 50, (0, 0, 40)), "membrane_window", (0.90, 0.85, 0.55))
    add(assy, cyl(10, 30, (-70, 0, 126)), "feed_port", (0.40, 0.42, 0.46))
    add(assy, cyl(10, 30, (70, 0, 126)), "permeate_port", (0.40, 0.42, 0.46))
    add(assy, box(60, 46, 46, (-150, 0, 16)), "feed_pump", (0.20, 0.35, 0.55))
    add(assy, box(60, 46, 46, (150, 0, 16)), "permeate_pump", (0.20, 0.40, 0.45))
    add(assy, cyl(8, 40, (-70, 30, 70)), "feed_sample_port", (0.70, 0.72, 0.68))
    add(assy, cyl(8, 40, (70, 30, 70)), "permeate_sample_port", (0.70, 0.72, 0.68))
    return save(assy, "17_dehydration_cell.step")


def clay_exchange_column():
    """Packed clay bed for magnesium exchange. Height follows the 0.1% grade assumption."""
    assy = cq.Assembly(name="clay_exchange_column")
    add(assy, bolted_base(760, 760, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, tube(640, 600, 3000, (0, 0, 40)), "shell", (0.55, 0.60, 0.62))
    add(assy, cyl(590, 40, (0, 0, 80)), "support_plate", (0.70, 0.70, 0.68))
    add(assy, cyl(580, 2700, (0, 0, 120)), "clay_bed_envelope", (0.62, 0.55, 0.40))
    add(assy, cyl(40, 80, (0, 0, 3040)), "feed_nozzle", (0.40, 0.42, 0.46))
    add(assy, cyl(40, 60, (0, 0, 20)), "drain_nozzle", (0.40, 0.42, 0.46))
    add(assy, box(80, 60, 60, (380, 0, 40)), "feed_pump", (0.20, 0.35, 0.55))
    return save(assy, "18_clay_exchange_column.step")


def europium_cell():
    """Divided cathode cell under inert gas. Clay feed only."""
    assy = cq.Assembly(name="europium_cell")
    add(assy, bolted_base(320, 200, 12, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(260, 160, 10, (0, 0, 12)), "ptfe_floor", (0.85, 0.86, 0.82))
    add(assy, box(260, 10, 150, (0, -75, 22)), "wall_front", (0.80, 0.82, 0.78))
    add(assy, box(260, 10, 150, (0, 75, 22)), "wall_back", (0.80, 0.82, 0.78))
    add(assy, box(10, 160, 150, (-125, 0, 22)), "wall_left", (0.80, 0.82, 0.78))
    add(assy, box(10, 160, 150, (125, 0, 22)), "wall_right", (0.80, 0.82, 0.78))
    add(assy, box(4, 130, 120, (0, 0, 28)), "cation_membrane", (0.90, 0.85, 0.55))
    add(assy, box(3, 100, 110, (-55, 0, 36)), "anode_titanium", (0.50, 0.52, 0.56))
    add(assy, box(3, 100, 110, (55, 0, 36)), "cathode_titanium", (0.45, 0.48, 0.52))
    add(assy, cyl(10, 70, (55, 0, 172)), "cathode_post", (0.25, 0.27, 0.30))
    add(assy, cyl(10, 70, (-55, 0, 172)), "anode_post", (0.70, 0.55, 0.25))
    add(assy, cyl(8, 80, (90, 40, 40)), "reference_electrode", (0.75, 0.75, 0.70))
    add(assy, cyl(12, 40, (-90, 0, 172)), "inert_gas_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(12, 30, (90, 0, 172)), "gas_vent", (0.40, 0.42, 0.46))
    add(assy, box(280, 180, 10, (0, 0, 172)), "lid", (0.70, 0.72, 0.68))
    return save(assy, "19_europium_cell.step")


def kinetic_cell():
    """Timed contact cell. It measures whether selectivity changes with time."""
    assy = cq.Assembly(name="kinetic_cell")
    add(assy, bolted_base(280, 160, 12, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, tube(90, 80, 120, (-50, 0, 12)), "aqueous_chamber", (0.75, 0.78, 0.74))
    add(assy, tube(90, 80, 120, (50, 0, 12)), "organic_chamber", (0.70, 0.74, 0.70))
    add(assy, box(20, 20, 20, (0, 0, 50)), "contact_valve", (0.40, 0.42, 0.46))
    add(assy, cyl(10, 80, (-50, 0, 132)), "aqueous_shaft", (0.25, 0.27, 0.30))
    add(assy, cyl(10, 80, (50, 0, 132)), "organic_shaft", (0.25, 0.27, 0.30))
    add(assy, box(50, 40, 40, (-50, 0, 210)), "aqueous_motor", (0.20, 0.35, 0.55))
    add(assy, box(50, 40, 40, (50, 0, 210)), "organic_motor", (0.20, 0.35, 0.55))
    add(assy, cyl(8, 30, (-50, 30, 70)), "aqueous_sample", (0.70, 0.72, 0.68))
    add(assy, cyl(8, 30, (50, 30, 70)), "organic_sample", (0.70, 0.72, 0.68))
    return save(assy, "20_kinetic_cell.step")


def fluoride_dryer():
    """Oxide to anhydrous fluoride. Dry inert gas. Off-gas to the scrubber."""
    assy = cq.Assembly(name="fluoride_dryer")
    add(assy, bolted_base(480, 320, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(420, 260, 280, (0, 0, 16)), "shell", (0.45, 0.47, 0.50))
    add(assy, box(300, 160, 40, (0, 0, 80)), "nickel_boat", (0.62, 0.64, 0.60))
    add(assy, box(40, 200, 180, (-200, 0, 60)), "door", (0.40, 0.42, 0.45))
    add(assy, cyl(24, 60, (-160, 0, 296)), "gas_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(24, 60, (160, 0, 296)), "gas_outlet", (0.40, 0.42, 0.46))
    add(assy, cyl(8, 100, (80, 0, 250)), "thermocouple", (0.70, 0.70, 0.65))
    add(assy, box(180, 80, 80, (280, 0, 40)), "cold_trap", (0.55, 0.62, 0.70))
    return save(assy, "21_fluoride_dryer.step")


def reduction_furnace():
    """Calcium reduction of dry fluoride in a CaCl2 flux, under argon."""
    assy = cq.Assembly(name="reduction_furnace")
    add(assy, bolted_base(520, 400, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, box(460, 340, 420, (0, 0, 20)), "shell", (0.42, 0.44, 0.48))
    add(assy, box(320, 220, 280, (0, 0, 80)), "refractory", (0.78, 0.72, 0.62))
    add(assy, cyl(120, 160, (0, 0, 120)), "steel_crucible", (0.50, 0.52, 0.55))
    add(assy, box(36, 220, 220, (-220, 0, 100)), "door", (0.38, 0.40, 0.43))
    add(assy, cyl(20, 50, (-140, 0, 440)), "argon_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(20, 50, (140, 0, 440)), "argon_outlet", (0.40, 0.42, 0.46))
    add(assy, cyl(8, 120, (60, 0, 360)), "thermocouple", (0.70, 0.70, 0.65))
    add(assy, box(200, 16, 16, (0, -90, 300)), "element_front", (0.55, 0.25, 0.20))
    add(assy, box(200, 16, 16, (0, 90, 300)), "element_back", (0.55, 0.25, 0.20))
    return save(assy, "22_reduction_furnace.step")


def alkali_cracker():
    """Hot sodium-hydroxide cracker for monazite and xenotime. Nickel wetted parts."""
    assy = cq.Assembly(name="alkali_cracker")
    add(assy, bolted_base(420, 320, 16, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, tube(280, 250, 320, (0, 0, 16)), "nickel_shell", (0.62, 0.64, 0.60))
    add(assy, cyl(240, 12, (0, 0, 28)), "nickel_floor", (0.58, 0.60, 0.56))
    add(assy, cyl(16, 280, (0, 0, 40)), "agitator_shaft", (0.25, 0.27, 0.30))
    add(assy, box(70, 16, 8, (0, 0, 70)), "impeller", (0.45, 0.48, 0.52))
    add(assy, box(80, 70, 70, (0, 0, 340)), "motor", (0.20, 0.35, 0.55))
    add(assy, cyl(18, 40, (-90, 0, 336)), "caustic_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(18, 40, (90, 0, 336)), "vent", (0.40, 0.42, 0.46))
    add(assy, cyl(8, 140, (70, 40, 180)), "thermocouple", (0.70, 0.70, 0.65))
    add(assy, box(40, 80, 120, (-180, 0, 80)), "heater_jacket", (0.55, 0.28, 0.22))
    add(assy, cyl(250, 12, (0, 0, 336)), "lid", (0.70, 0.72, 0.68))
    return save(assy, "23_alkali_cracker.step")


def cold_trap():
    """Condenses ammonium fluoride and hydrogen fluoride ahead of the scrubber."""
    assy = cq.Assembly(name="cold_trap")
    add(assy, bolted_base(280, 180, 12, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, tube(140, 120, 220, (0, 0, 12)), "trap_shell", (0.55, 0.62, 0.70))
    add(assy, cyl(110, 16, (0, 0, 28)), "trap_floor", (0.50, 0.56, 0.64))
    add(assy, cyl(18, 40, (-40, 0, 232)), "gas_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(18, 40, (40, 0, 232)), "gas_outlet", (0.40, 0.42, 0.46))
    add(assy, cyl(12, 30, (0, 0, 12)), "drain", (0.40, 0.42, 0.46))
    add(assy, box(160, 140, 40, (0, 0, 12)), "coolant_jacket", (0.30, 0.42, 0.55))
    return save(assy, "24_cold_trap.step")


def clay_liquor_tank():
    """Holds one clay-exchange campaign and precipitates the rare-earth group."""
    assy = cq.Assembly(name="clay_liquor_tank")
    add(assy, bolted_base(900, 900, 20, (0, 0, 0)), "base", (0.35, 0.37, 0.40))
    add(assy, tube(820, 780, 900, (0, 0, 20)), "shell", (0.55, 0.60, 0.62))
    add(assy, cyl(760, 16, (0, 0, 36)), "floor", (0.50, 0.54, 0.56))
    add(assy, cyl(20, 820, (0, 0, 50)), "agitator_shaft", (0.25, 0.27, 0.30))
    add(assy, box(160, 24, 10, (0, 0, 120)), "impeller", (0.45, 0.48, 0.52))
    add(assy, box(90, 80, 80, (0, 0, 920)), "motor", (0.20, 0.35, 0.55))
    add(assy, cyl(30, 50, (-280, 0, 860)), "liquor_inlet", (0.40, 0.42, 0.46))
    add(assy, cyl(30, 40, (0, 0, 20)), "drain", (0.40, 0.42, 0.46))
    return save(assy, "25_clay_liquor_tank.step")


def main():
    written = [
        jaw_crusher(),
        ball_mill(),
        screen(),
        flotation_cell("rougher", "04_flotation_rougher.step", 1.0),
        flotation_cell("cleaner", "05_flotation_cleaner.step", 0.75),
        dirty_tank(),
        nutsche_filter(),
        scrubber(),
        cerium_cell(),
        rectifier(),
        mixer_settler(),
        clean_tank(),
        calciner(),
        icp_enclosure(),
        heat_treat_furnace(),
        quench_tank(),
        dehydration_cell(),
        clay_exchange_column(),
        europium_cell(),
        kinetic_cell(),
        fluoride_dryer(),
        reduction_furnace(),
        alkali_cracker(),
        cold_trap(),
        clay_liquor_tank(),
    ]
    probe = OUT / "_probe.step"
    if probe.exists():
        probe.unlink()
    for path in written:
        print(path.name, path.stat().st_size)


if __name__ == "__main__":
    main()
