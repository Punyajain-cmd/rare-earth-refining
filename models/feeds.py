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

# Spent fluorescent-lamp phosphor REO. Rounded design feed, sums to 1000 g.
LAMP_PHOSPHOR_REO_G = {
    "La": 40.0,
    "Ce": 67.0,
    "Eu": 51.0,
    "Tb": 45.0,
    "Y": 797.0,
}

# NiMH battery double-sulfate REO. Rounded design feed, sums to 1000 g.
NIMH_REO_G = {
    "La": 650.0,
    "Ce": 240.0,
    "Pr": 40.0,
    "Nd": 70.0,
}

# Spent glass-polishing powder REO. Rounded design feed, sums to 1000 g.
POLISHING_REO_G = {
    "La": 103.0,
    "Ce": 884.0,
    "Nd": 13.0,
}

# Grams in 1 kg of SmCo5 magnet scrap. Stoichiometric SmCo5 is about 34% Sm.
SMCO_G = {
    "Sm": 338.0,
    "Co": 662.0,
}

# Bauxite residue, mg/kg. Rounded design feed, not a sampled residue.
BAUXITE_RESIDUE_MG_KG = {
    "Sc": 100.0,
    "La": 110.0,
    "Ce": 400.0,
    "Nd": 100.0,
    "Y": 100.0,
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
