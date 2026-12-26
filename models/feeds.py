"""Design feeds, grams of oxide per kilogram of mixed REO or per kilogram of magnet.

These are rounded compositions for flowsheet math, not assays of a named mine.
Yttrium is given a separation index of 67 because it follows holmium in
oxygen-donor extraction circuits, not because its atomic number is 67.
"""

from __future__ import annotations

SEPARATION_Z = {
    "La": 57,
    "Ce": 58,
    "Pr": 59,
    "Nd": 60,
    "Sm": 62,
    "Eu": 63,
    "Gd": 64,
    "Tb": 65,
    "Dy": 66,
    "Y": 67,
    "Ho": 67,
    "Er": 68,
    "Tm": 69,
    "Yb": 70,
    "Lu": 71,
}

# Mountain Pass-like bastnäsite REO. Sums to 1000 g.
BASTNASITE_REO_G = {
    "La": 332.0,
    "Ce": 491.0,
    "Pr": 43.0,
    "Nd": 120.0,
    "Sm": 8.0,
    "Eu": 1.0,
    "Gd": 2.0,
    "Y": 1.0,
    "Dy": 2.0,
}

# Ce-depleted ion-adsorption clay REO. Sums to 1000 g.
IONIC_CLAY_REO_G = {
    "La": 220.0,
    "Ce": 10.0,
    "Pr": 50.0,
    "Nd": 180.0,
    "Sm": 40.0,
    "Eu": 10.0,
    "Gd": 50.0,
    "Tb": 10.0,
    "Dy": 50.0,
    "Y": 310.0,
    "Ho": 10.0,
    "Er": 30.0,
    "Yb": 20.0,
    "Lu": 10.0,
}

# Ce-rich monazite REO. Sums to 1000 g. Rounded design feed, not a mine assay.
MONAZITE_REO_G = {
    "La": 240.0,
    "Ce": 470.0,
    "Pr": 50.0,
    "Nd": 170.0,
    "Sm": 25.0,
    "Eu": 2.0,
    "Gd": 15.0,
    "Y": 18.0,
    "Dy": 10.0,
}

# Y-rich xenotime REO. Sums to 1000 g. Rounded design feed, not a mine assay.
XENOTIME_REO_G = {
    "La": 30.0,
    "Ce": 40.0,
    "Nd": 60.0,
    "Sm": 35.0,
    "Gd": 40.0,
    "Tb": 15.0,
    "Dy": 70.0,
    "Y": 580.0,
    "Ho": 25.0,
    "Er": 50.0,
    "Yb": 40.0,
    "Lu": 15.0,
}

# Grams in 1 kg of sintered NdFeB magnet, not per kg REO.
MAGNET_G = {
    "Fe": 660.0,
    "Nd": 223.0,
    "Pr": 68.0,
    "Dy": 16.0,
    "Tb": 3.0,
    "B": 10.0,
    "Co": 20.0,
}
