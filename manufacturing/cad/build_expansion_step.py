"""Build STEP models for the expansion machines, 26 onward.

Units are millimetres. Each file is an assembly of named solids. These are
fabrication layouts, not toleranced shop drawings. The original 25 models are
left untouched.
"""

from __future__ import annotations

import cadquery as cq

from build_step import add, bolted_base, box, cyl, save, tube

STEEL = (0.45, 0.48, 0.52)
DARK = (0.30, 0.32, 0.36)
BLUE = (0.20, 0.35, 0.55)
LINED = (0.82, 0.84, 0.86)
HOT = (0.62, 0.30, 0.22)
REFRACTORY = (0.78, 0.72, 0.62)
GREEN = (0.30, 0.55, 0.42)


def stirred_tank(assy, d, h, x=0.0, z=16.0, prefix="", color=LINED):
    add(assy, tube(d + 12, d, h, (x, 0, z)), prefix + "shell", color)
    add(assy, cyl(d, 10, (x, 0, z)), prefix + "floor", STEEL)
    add(assy, cyl(d + 12, 10, (x, 0, z + h)), prefix + "lid", STEEL)
    add(assy, cyl(14, h, (x, 0, z + 20)), prefix + "agitator_shaft", DARK)
    add(assy, box(d * 0.35, 14, 8, (x, 0, z + 50)), prefix + "impeller", DARK)
    add(assy, box(80, 80, 80, (x, 0, z + h + 10)), prefix + "motor", BLUE)
    add(assy, cyl(20, 40, (x - d * 0.3, 0, z + h + 10)), prefix + "inlet", STEEL)
    add(assy, cyl(20, 40, (x + d * 0.3, 0, z + h + 10)), prefix + "vent", STEEL)


def mixer_settler_bank():
    """Sixteen mixer-settler stages in one countercurrent bank."""
    assy = cq.Assembly(name="mixer_settler_bank")
    add(assy, bolted_base(2700, 520, 20), "skid", DARK)
    for i in range(16):
        x = -1200 + i * 160
        add(assy, box(150, 140, 200, (x, -150, 20)), f"mixer_{i + 1:02d}", LINED)
        add(assy, box(150, 300, 160, (x, 80, 20)), f"settler_{i + 1:02d}", (0.70, 0.76, 0.82))
        add(assy, cyl(50, 60, (x, -150, 220)), f"motor_{i + 1:02d}", BLUE)
    add(assy, cyl(24, 2600, (-1300, -240, 120), axis="X"), "aqueous_header", STEEL)
    add(assy, cyl(24, 2600, (-1300, 245, 120), axis="X"), "organic_header", HOT)
    return save(assy, "26_mixer_settler_bank.step")


def mercury_retort():
    """Heated retort that drives mercury off spent lamp phosphor."""
    assy = cq.Assembly(name="mercury_retort")
    add(assy, bolted_base(900, 500, 20), "base", DARK)
    add(assy, box(700, 420, 420, (0, 0, 20)), "furnace_shell", STEEL)
    add(assy, box(600, 320, 320, (0, 0, 70)), "refractory", REFRACTORY)
    add(assy, tube(220, 200, 800, (-400, 0, 230), axis="X"), "retort_tube", DARK)
    add(assy, cyl(260, 20, (-420, 0, 230), axis="X"), "charge_door", STEEL)
    add(assy, cyl(40, 120, (400, 0, 230), axis="X"), "vapor_outlet", STEEL)
    add(assy, cyl(10, 160, (0, 0, 400)), "thermocouple", (0.7, 0.7, 0.65))
    return save(assy, "27_mercury_retort.step")


def mercury_condenser():
    assy = cq.Assembly(name="mercury_condenser")
    add(assy, bolted_base(360, 300, 16), "base", DARK)
    add(assy, tube(180, 160, 600, (0, 0, 120)), "condenser_shell", BLUE)
    add(assy, tube(60, 50, 640, (0, 0, 100)), "vapor_tube", STEEL)
    add(assy, cyl(140, 100, (0, 0, 16)), "mercury_receiver", DARK)
    add(assy, cyl(20, 60, (90, 0, 200), axis="X"), "coolant_inlet", STEEL)
    add(assy, cyl(20, 60, (90, 0, 650), axis="X"), "coolant_outlet", STEEL)
    add(assy, cyl(120, 300, (0, 0, 740)), "sulfur_carbon_guard", DARK)
    return save(assy, "28_mercury_condenser.step")


def double_sulfate_tank():
    assy = cq.Assembly(name="double_sulfate_tank")
    add(assy, bolted_base(640, 640, 16), "base", DARK)
    stirred_tank(assy, 500, 520)
    add(assy, tube(540, 512, 300, (0, 0, 60)), "heating_jacket", HOT)
    add(assy, cyl(60, 120, (0, 180, 546)), "salt_hopper", STEEL)
    return save(assy, "29_double_sulfate_tank.step")


def acid_bake_kiln():
    assy = cq.Assembly(name="acid_bake_kiln")
    add(assy, bolted_base(800, 500, 20), "base", DARK)
    add(assy, box(700, 420, 400, (0, 0, 20)), "furnace_shell", STEEL)
    add(assy, box(600, 320, 300, (0, 0, 70)), "refractory", REFRACTORY)
    add(assy, box(400, 220, 60, (0, 0, 100)), "bake_tray", (0.6, 0.6, 0.55))
    add(assy, cyl(50, 200, (200, 0, 420)), "acid_fume_stack", STEEL)
    add(assy, box(20, 360, 340, (-360, 0, 50)), "door", DARK)
    return save(assy, "30_acid_bake_kiln.step")


def ion_exchange_column():
    assy = cq.Assembly(name="ion_exchange_column")
    add(assy, bolted_base(700, 360, 16), "base", DARK)
    for i, x in enumerate((-180, 180)):
        add(assy, tube(160, 150, 1000, (x, 0, 60)), f"column_{i + 1}", LINED)
        add(assy, cyl(150, 800, (x, 0, 100)), f"resin_bed_{i + 1}", (0.75, 0.6, 0.3))
        add(assy, cyl(180, 20, (x, 0, 1060)), f"top_flange_{i + 1}", STEEL)
        add(assy, cyl(180, 20, (x, 0, 40)), f"bottom_flange_{i + 1}", STEEL)
    add(assy, cyl(24, 360, (-180, 0, 1100), axis="X"), "crossover", STEEL)
    add(assy, box(100, 100, 100, (0, 120, 16)), "feed_pump", BLUE)
    return save(assy, "31_ion_exchange_column.step")


def distillation_retort():
    """Vacuum retort for lanthanothermic reduction-distillation."""
    assy = cq.Assembly(name="distillation_retort")
    add(assy, bolted_base(600, 600, 20), "base", DARK)
    add(assy, tube(460, 420, 700, (0, 0, 20)), "furnace_shell", STEEL)
    add(assy, tube(420, 220, 640, (0, 0, 50)), "refractory", REFRACTORY)
    add(assy, tube(180, 160, 1100, (0, 0, 80)), "retort", DARK)
    add(assy, tube(120, 110, 200, (0, 0, 150)), "tantalum_crucible", (0.4, 0.42, 0.5))
    add(assy, tube(150, 140, 250, (0, 0, 850)), "condenser_sleeve", (0.55, 0.6, 0.7))
    add(assy, cyl(220, 20, (0, 0, 1180)), "vacuum_flange", STEEL)
    add(assy, cyl(40, 120, (0, 0, 1200)), "vacuum_port", STEEL)
    return save(assy, "32_distillation_retort.step")


def vacuum_pump_set():
    assy = cq.Assembly(name="vacuum_pump_set")
    add(assy, bolted_base(800, 400, 16), "base", DARK)
    add(assy, box(300, 220, 240, (-200, 0, 16)), "roughing_pump", BLUE)
    add(assy, cyl(200, 400, (200, 0, 16)), "high_vacuum_pump", STEEL)
    add(assy, cyl(40, 300, (-50, 0, 150), axis="X"), "foreline", STEEL)
    add(assy, cyl(120, 200, (200, 0, 416)), "cold_baffle", BLUE)
    add(assy, box(60, 60, 80, (0, -140, 16)), "gauge", GREEN)
    return save(assy, "33_vacuum_pump_set.step")


def alloy_reduction_retort():
    """Retort for the magnesium intermediate-alloy reduction."""
    assy = cq.Assembly(name="alloy_reduction_retort")
    add(assy, bolted_base(600, 600, 20), "base", DARK)
    add(assy, tube(440, 400, 700, (0, 0, 20)), "furnace_shell", STEEL)
    add(assy, tube(300, 280, 900, (0, 0, 60)), "retort", DARK)
    add(assy, tube(240, 228, 400, (0, 0, 80)), "titanium_crucible", (0.6, 0.62, 0.66))
    add(assy, cyl(320, 20, (0, 0, 960)), "lid", STEEL)
    add(assy, cyl(140, 220, (0, 0, 980)), "feed_hopper", STEEL)
    add(assy, cyl(20, 60, (120, 0, 980)), "inert_gas_inlet", STEEL)
    return save(assy, "34_alloy_reduction_retort.step")


def arc_melter():
    assy = cq.Assembly(name="arc_melter")
    add(assy, bolted_base(900, 500, 20, (150, 0, 0)), "base", DARK)
    add(assy, cyl(400, 60, (0, 0, 20)), "water_cooled_copper_hearth", (0.72, 0.45, 0.3))
    add(assy, tube(400, 380, 300, (0, 0, 80)), "chamber", STEEL)
    add(assy, cyl(400, 20, (0, 0, 380)), "lid", STEEL)
    add(assy, cyl(16, 300, (0, 0, 200)), "tungsten_electrode", DARK)
    add(assy, cyl(80, 20, (0, -210, 220), axis="Y"), "viewport", (0.6, 0.8, 0.9))
    add(assy, box(250, 300, 350, (420, 0, 20)), "power_supply", BLUE)
    return save(assy, "35_arc_melter.step")


def dry_box():
    assy = cq.Assembly(name="dry_box")
    add(assy, box(1200, 700, 800, (0, 0, 0)), "stand", DARK)
    add(assy, box(1200, 700, 700, (0, 0, 800)), "enclosure", STEEL)
    add(assy, box(1100, 10, 600, (0, -355, 850)), "window", (0.6, 0.8, 0.9))
    add(assy, cyl(180, 30, (-250, -380, 1100), axis="Y"), "glove_port_left", DARK)
    add(assy, cyl(180, 30, (250, -380, 1100), axis="Y"), "glove_port_right", DARK)
    add(assy, cyl(300, 400, (600, 0, 1100), axis="X"), "antechamber", STEEL)
    add(assy, box(300, 300, 400, (-400, 0, 1500)), "gas_purifier", GREEN)
    return save(assy, "36_dry_box.step")


def neutralization_tank():
    assy = cq.Assembly(name="neutralization_tank")
    add(assy, bolted_base(800, 800, 16), "base", DARK)
    stirred_tank(assy, 650, 700)
    add(assy, cyl(200, 300, (0, 220, 726)), "lime_hopper", STEEL)
    add(assy, cyl(12, 400, (200, -150, 400)), "ph_probe", GREEN)
    return save(assy, "37_neutralization_tank.step")


def water_recycle_skid():
    assy = cq.Assembly(name="water_recycle_skid")
    add(assy, bolted_base(1400, 600, 20), "skid", DARK)
    add(assy, cyl(400, 800, (-450, 0, 20)), "feed_tank", LINED)
    add(assy, cyl(400, 800, (450, 0, 20)), "clean_water_tank", BLUE)
    add(assy, cyl(120, 500, (-250, -150, 300), axis="X"), "filter_housing_1", STEEL)
    add(assy, cyl(120, 500, (-250, 150, 300), axis="X"), "filter_housing_2", STEEL)
    add(assy, box(200, 200, 200, (0, 0, 20)), "pump", BLUE)
    return save(assy, "38_water_recycle_skid.step")


def control_cabinet():
    assy = cq.Assembly(name="control_cabinet")
    add(assy, box(800, 400, 100, (0, 0, 0)), "plinth", DARK)
    add(assy, box(800, 400, 1800, (0, 0, 100)), "cabinet", STEEL)
    add(assy, box(760, 10, 1760, (0, -205, 120)), "door", (0.6, 0.62, 0.66))
    add(assy, box(300, 10, 200, (0, -215, 1400)), "operator_panel", BLUE)
    add(assy, cyl(60, 40, (250, -250, 1200), axis="Y"), "emergency_stop", (0.8, 0.1, 0.1))
    add(assy, cyl(60, 200, (300, 0, 1900)), "stack_light", GREEN)
    return save(assy, "39_control_cabinet.step")


def product_packaging_station():
    assy = cq.Assembly(name="product_packaging_station")
    add(assy, box(1200, 700, 40, (0, 0, 860)), "bench", STEEL)
    for i, (x, y) in enumerate(((-560, -310), (560, -310), (-560, 310), (560, 310))):
        add(assy, box(50, 50, 860, (x, y, 0)), f"leg_{i + 1}", DARK)
    add(assy, box(1200, 700, 600, (0, 0, 900)), "dust_hood", LINED)
    add(assy, box(300, 300, 80, (-300, 0, 900)), "balance", DARK)
    add(assy, cyl(200, 250, (300, 0, 900)), "product_drum", GREEN)
    add(assy, cyl(150, 300, (0, 200, 1500)), "extraction_duct", STEEL)
    return save(assy, "40_product_packaging_station.step")


BUILDERS = (
    mixer_settler_bank, mercury_retort, mercury_condenser, double_sulfate_tank, acid_bake_kiln,
    ion_exchange_column, distillation_retort, vacuum_pump_set, alloy_reduction_retort, arc_melter,
    dry_box, neutralization_tank, water_recycle_skid, control_cabinet, product_packaging_station,
)


def main() -> None:
    for build in BUILDERS:
        path = build()
        print(path.name, path.stat().st_size)


if __name__ == "__main__":
    main()
