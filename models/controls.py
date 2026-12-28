"""Control loops, interlocks, and a batch schedule for the plant.

Setpoints come from the design documents. Alarm bands and durations are design
assumptions to be tuned during commissioning.
"""

from __future__ import annotations

LOOPS = (
    {"loop": "leach temperature", "setpoint": 50.0, "unit": "°C", "band": 3.0, "trip": 65.0, "action": "cut heater"},
    {"loop": "cerium anode potential", "setpoint": 1.62, "unit": "V vs SHE", "band": 0.02, "trip": 1.70, "action": "reduce current"},
    {"loop": "cerium precipitation pH", "setpoint": 4.8, "unit": "pH", "band": 0.1, "trip": 5.2, "action": "stop base dosing"},
    {"loop": "europium cathode potential", "setpoint": -0.55, "unit": "V vs SHE", "band": 0.05, "trip": -0.70, "action": "reduce current"},
    {"loop": "iron polish pH", "setpoint": 5.0, "unit": "pH", "band": 0.1, "trip": 5.5, "action": "stop base dosing"},
    {"loop": "alkali crack temperature", "setpoint": 140.0, "unit": "°C", "band": 5.0, "trip": 160.0, "action": "cut heater"},
    {"loop": "calciner temperature", "setpoint": 900.0, "unit": "°C", "band": 10.0, "trip": 950.0, "action": "cut heater"},
    {"loop": "afterburner temperature", "setpoint": 800.0, "unit": "°C", "band": 20.0, "trip": 750.0, "action": "stop calciner feed"},
    {"loop": "reduction furnace temperature", "setpoint": 850.0, "unit": "°C", "band": 10.0, "trip": 900.0, "action": "cut heater"},
    {"loop": "mercury retort temperature", "setpoint": 700.0, "unit": "°C", "band": 15.0, "trip": 760.0, "action": "cut heater"},
    {"loop": "distillation retort temperature", "setpoint": 1350.0, "unit": "°C", "band": 20.0, "trip": 1450.0, "action": "cut heater"},
)

INTERLOCKS = (
    "Cerium and europium cells cannot be energized unless the scrubber fan is running.",
    "The europium cell cannot be energized until the headspace is purged with inert gas.",
    "The calciner cannot heat above 200 °C until the afterburner is at temperature.",
    "The reduction and distillation furnaces cannot heat until the vessel is evacuated and backfilled.",
    "The mercury retort cannot heat until the condenser is cold and the exhaust is flowing.",
    "Mixer-settler feed pumps stop if the settler interface leaves its band.",
    "Acid dosing stops on high tank level.",
)


def check(loop_name: str, value: float) -> str:
    loop = next(row for row in LOOPS if row["loop"] == loop_name)
    low_trip = loop["trip"] < loop["setpoint"]
    if (value <= loop["trip"]) if low_trip else (value >= loop["trip"]):
        return "trip"
    if abs(value - loop["setpoint"]) > loop["band"]:
        return "alarm"
    return "ok"


def schedule(cerium_h: float, stages: int, banks: int = 16, cycles: int = 200,
             minutes_per_contact: float = 10.0) -> dict:
    steps = [
        ("crush and mill", 4.0),
        ("leach", 4.0),
        ("filter", 1.0),
        ("impurity rejection", 2.0),
        ("cerium cell", cerium_h),
        ("cascade", stages * cycles / banks * minutes_per_contact / 60.0),
        ("oxalate precipitation", 2.0),
        ("calcination", 8.0),
    ]
    clock = 0.0
    rows = []
    for name, hours in steps:
        rows.append({"step": name, "start_h": clock, "hours": hours})
        clock += hours
    return {"banks": banks, "cycles": cycles, "steps": rows, "total_h": clock}
