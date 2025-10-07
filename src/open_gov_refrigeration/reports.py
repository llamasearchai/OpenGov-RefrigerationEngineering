from __future__ import annotations

from pathlib import Path
import pandas as pd

def write_bod_template(path: Path) -> None:
    cols = [
        "project",
        "jurisdiction",
        "codes_standards",   # e.g., ASHRAE 15/34/90.1, IIAR 2/5/6/7, IMC/IFC/NFPA
        "facility_type",
        "room_setpoint_C",
        "outdoor_C",
        "U_wall_W_m2K",
        "U_roof_W_m2K",
        "area_wall_m2",
        "area_roof_m2",
        "infiltration_ACH",
        "volume_ft3",
        "product_mass_kg",
        "product_cp_kJ_per_kgK",
        "product_deltaT_K",
        "coil_airflow_kg_s",
        "coil_enter_T_C",
        "coil_enter_RH",
        "coil_leave_T_C",
        "coil_leave_RH",
        "refrigerant",
        "T_evap_C",
        "T_cond_C",
        "notes",
    ]
    pd.DataFrame(columns=cols).to_csv(path, index=False)
