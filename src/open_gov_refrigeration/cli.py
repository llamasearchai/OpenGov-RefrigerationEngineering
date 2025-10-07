from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme

from .states import list_states
from .psychro import humidity_ratio, enthalpy_kj_per_kg, dewpoint_c
from .envelope import UALoad, ua_watts, infiltration_cfm_from_ach, infiltration_sensible_btu_per_hr, ProductLoad, product_load_kw
from .coil import CoilAirState, coil_load_kw
from .piping import LineDropInputs, line_pressure_drop
from .compressor import CompressorInputs, screen_compressor
from .relief import ReliefScreenInputs, relief_screen
from .vent import Room, machinery_room_vent_cfm
from .reports import write_bod_template

app = typer.Typer(help="OpenGov-RefrigerationEngineering: Screening toolkit for refrigeration/process cooling (CA/IN/OH).")
console = Console(theme=Theme({"info": "cyan", "error": "red", "success": "green"}))


@app.command("list-states")
def cmd_list_states() -> None:
    lines = [f"{p.code}: {p.name} — Agencies: {', '.join(p.agencies)}. {p.notes}" for p in list_states()]
    console.print(Panel("\n".join(lines), title="Supported States"))


@app.command("psychro")
def cmd_psychro(
    T_c: float = typer.Option(..., "--T", help="Air temperature (C)"),
    RH: float = typer.Option(..., "--RH", help="Relative humidity (0..1)"),
) -> None:
    w = humidity_ratio(T_c, RH)
    h = enthalpy_kj_per_kg(T_c, w)
    Tdp = dewpoint_c(T_c, RH)
    console.print(Panel(f"w = {w:.5f} kg/kg\nh = {h:.2f} kJ/kg\nT_dp = {Tdp:.2f} C", title="Psychrometrics"))


@app.command("load-envelope")
def cmd_load_envelope(
    U_wall: float = typer.Option(..., "--Uwall", help="W/m^2-K"),
    A_wall: float = typer.Option(..., "--Awall", help="m^2"),
    U_roof: float = typer.Option(..., "--Uroof"),
    A_roof: float = typer.Option(..., "--Aroof"),
    Tin: float = typer.Option(..., "--Tin", help="C"),
    Tout: float = typer.Option(..., "--Tout", help="C"),
) -> None:
    Qw = ua_watts(UALoad(U_wall, A_wall, Tout - Tin))
    Qr = ua_watts(UALoad(U_roof, A_roof, Tout - Tin))
    console.print(Panel(f"Wall UA load = {Qw:.1f} W\nRoof UA load = {Qr:.1f} W\nTotal = {Qw+Qr:.1f} W", title="Envelope Load"))


@app.command("load-infiltration")
def cmd_load_infiltration(
    ACH: float = typer.Option(..., "--ACH"),
    volume_ft3: float = typer.Option(..., "--vol"),
    Tin_F: float = typer.Option(..., "--TinF"),
    Tout_F: float = typer.Option(..., "--ToutF"),
) -> None:
    cfm = infiltration_cfm_from_ach(ACH, volume_ft3)
    Qs = infiltration_sensible_btu_per_hr(cfm, Tout_F, Tin_F)
    console.print(Panel(f"CFM ≈ {cfm:.1f}\nSensible load ≈ {Qs:.0f} Btu/hr", title="Infiltration Load"))


@app.command("load-product")
def cmd_load_product(
    mass_kg: float = typer.Option(..., "--mass"),
    cp: float = typer.Option(..., "--cp", help="kJ/kg-K"),
    dT: float = typer.Option(..., "--dT", help="K"),
    freeze_kJ: float = typer.Option(0.0, "--freeze", help="kJ"),
) -> None:
    kW = product_load_kw(ProductLoad(mass_kg=mass_kg, cp_kj_per_kgK=cp, deltaT_K=dT, freezing_load_kj=freeze_kJ))
    console.print(Panel(f"Product/process load ≈ {kW:.2f} kW", title="Product Load"))


@app.command("coil-load")
def cmd_coil_load(
    Tin: float = typer.Option(..., "--Tin", help="Entering air C"),
    RHin: float = typer.Option(..., "--RHin", help="0..1"),
    Tout: float = typer.Option(..., "--Tout", help="Leaving air C"),
    RHout: float = typer.Option(..., "--RHout", help="0..1"),
    m_air: float = typer.Option(..., "--m", help="Air mass flow (kg/s)"),
) -> None:
    res = coil_load_kw(CoilAirState(Tin, RHin), CoilAirState(Tout, RHout), m_air)
    console.print(Panel(f"Sensible = {res.sensible_kw:.2f} kW\nLatent = {res.latent_kw:.2f} kW\nTotal = {res.total_kw:.2f} kW\nSHR = {res.SHR:.2f}", title="Coil Load"))


@app.command("line-drop")
def cmd_line_drop(
    m_dot: float = typer.Option(..., "--mdot", help="Mass flow (kg/s)"),
    rho: float = typer.Option(..., "--rho", help="Density (kg/m^3)"),
    mu: float = typer.Option(..., "--mu", help="Viscosity (Pa·s)"),
    D: float = typer.Option(..., "--D", help="Pipe ID (m)"),
    L: float = typer.Option(..., "--L", help="Length (m)"),
    f: float = typer.Option(0.02, "--f"),
    K: float = typer.Option(0.0, "--K"),
) -> None:
    res = line_pressure_drop(LineDropInputs(mass_flow_kg_s=m_dot, rho_kg_m3=rho, mu_Pa_s=mu, D_m=D, L_m=L, f=f, K_minor=K))
    console.print(Panel(f"Δp ≈ {res.dp_Pa:.0f} Pa\nv ≈ {res.v_mps:.2f} m/s\nRe ≈ {res.Re:.0f}", title="Line Pressure Drop"))


@app.command("compressor")
def cmd_compressor(
    Q_kW: float = typer.Option(..., "--Q", help="Evaporator load (kW)"),
    Te: float = typer.Option(..., "--Te", help="Evap temp (C)"),
    Tc: float = typer.Option(..., "--Tc", help="Cond temp (C)"),
    ref: str = typer.Option("NH3", "--ref", help="NH3|CO2|HFC"),
    eta: float = typer.Option(0.4, "--eta", help="Carnot efficiency factor"),
) -> None:
    res = screen_compressor(CompressorInputs(Q_evap_kW=Q_kW, T_evap_C=Te, T_cond_C=Tc, refrigerant=ref, eta_carnot=eta))
    console.print(Panel(f"m_dot ≈ {res.m_dot_kg_s:.4f} kg/s\nCOP ≈ {res.COP:.2f}\nPower ≈ {res.power_kW:.2f} kW", title="Compressor Screening"))


@app.command("relief-screen")
def cmd_relief_screen(
    A: float = typer.Option(..., "--A", help="Wetted area (m^2)"),
    q: float = typer.Option(55.0, "--q", help="Heat flux (kW/m^2)"),
    hfg: float = typer.Option(1300.0, "--hfg", help="Latent heat (kJ/kg)"),
) -> None:
    res = relief_screen(ReliefScreenInputs(wetted_area_m2=A, heat_flux_kW_m2=q, h_fg_kJ_kg=hfg))
    console.print(Panel(f"m_dot (screening) ≈ {res.m_dot_kg_s:.3f} kg/s\nNote: {res.notes}", title="Relief Screening"))


@app.command("vent-room")
def cmd_vent_room(
    L: float = typer.Option(..., "--L", help="Length (ft)"),
    W: float = typer.Option(..., "--W", help="Width (ft)"),
    H: float = typer.Option(..., "--H", help="Height (ft)"),
    ach: float = typer.Option(30.0, "--ach"),
    area_cfm: float = typer.Option(1.0, "--acfmaf", help="Area rule cfm/ft^2"),
) -> None:
    res = machinery_room_vent_cfm(Room(L, W, H), ach=ach, area_cfm_per_ft2=area_cfm)
    console.print(Panel(f"CFM(ACH) ≈ {res.cfm_ach:.0f}\nCFM(area) ≈ {res.cfm_area:.0f}\nRequired ≈ {res.cfm_required:.0f} cfm", title="Machinery Room Ventilation"))


@app.command("report-template")
def cmd_report_template(out: Path = typer.Option(Path("refrigeration_bod_template.csv"), "--out")) -> None:
    write_bod_template(out)
    console.print(Panel(f"Wrote BOD template to {out}", title="Report Template"))


if __name__ == "__main__":
    app()
