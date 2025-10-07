from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .states import list_states, get_state
from .psychro import humidity_ratio, enthalpy_kj_per_kg, dewpoint_c
from .envelope import UALoad, ua_watts, infiltration_cfm_from_ach, infiltration_sensible_btu_per_hr, ProductLoad, product_load_kw
from .coil import CoilAirState, coil_load_kw
from .piping import LineDropInputs, line_pressure_drop
from .compressor import CompressorInputs, screen_compressor
from .relief import ReliefScreenInputs, relief_screen
from .vent import Room, machinery_room_vent_cfm

app = FastAPI(
    title="OpenGov-RefrigerationEngineering API",
    description="Screening toolkit for refrigeration/process cooling (CA/IN/OH focus)",
    version="0.1.0",
)


class PsychroRequest(BaseModel):
    T_c: float = Field(..., description="Air temperature (C)")
    RH: float = Field(..., description="Relative humidity (0..1)")


class PsychroResponse(BaseModel):
    w: float = Field(..., description="Humidity ratio (kg/kg)")
    h: float = Field(..., description="Enthalpy (kJ/kg)")
    Tdp: float = Field(..., description="Dew point (C)")


class EnvelopeRequest(BaseModel):
    U_wall: float = Field(..., description="Wall U-value (W/m^2-K)")
    A_wall: float = Field(..., description="Wall area (m^2)")
    U_roof: float = Field(..., description="Roof U-value (W/m^2-K)")
    A_roof: float = Field(..., description="Roof area (m^2)")
    Tin: float = Field(..., description="Indoor temp (C)")
    Tout: float = Field(..., description="Outdoor temp (C)")


class EnvelopeResponse(BaseModel):
    Q_wall_W: float
    Q_roof_W: float
    Q_total_W: float


class InfiltrationRequest(BaseModel):
    ACH: float = Field(..., description="Air changes per hour")
    volume_ft3: float = Field(..., description="Room volume (ft^3)")
    Tin_F: float = Field(..., description="Indoor temp (F)")
    Tout_F: float = Field(..., description="Outdoor temp (F)")


class InfiltrationResponse(BaseModel):
    cfm: float
    sensible_btu_per_hr: float


class ProductRequest(BaseModel):
    mass_kg: float
    cp_kj_per_kgK: float
    deltaT_K: float
    freezing_load_kj: float = 0.0


class ProductResponse(BaseModel):
    load_kW: float


class CoilRequest(BaseModel):
    Tin: float = Field(..., description="Entering air temp (C)")
    RHin: float = Field(..., description="Entering RH (0..1)")
    Tout: float = Field(..., description="Leaving air temp (C)")
    RHout: float = Field(..., description="Leaving RH (0..1)")
    m_air: float = Field(..., description="Air mass flow (kg/s)")


class CoilResponse(BaseModel):
    sensible_kw: float
    latent_kw: float
    total_kw: float
    SHR: float


class LineDropRequest(BaseModel):
    mass_flow_kg_s: float
    rho_kg_m3: float
    mu_Pa_s: float
    D_m: float
    L_m: float
    f: float = 0.02
    K_minor: float = 0.0


class LineDropResponse(BaseModel):
    dp_Pa: float
    v_mps: float
    Re: float


class CompressorRequest(BaseModel):
    Q_evap_kW: float
    T_evap_C: float
    T_cond_C: float
    refrigerant: str = "NH3"
    eta_carnot: float = 0.4


class CompressorResponse(BaseModel):
    m_dot_kg_s: float
    COP: float
    power_kW: float


class ReliefRequest(BaseModel):
    wetted_area_m2: float
    heat_flux_kW_m2: float = 55.0
    h_fg_kJ_kg: float = 1300.0


class ReliefResponse(BaseModel):
    m_dot_kg_s: float
    notes: str


class VentRequest(BaseModel):
    length_ft: float
    width_ft: float
    height_ft: float
    ach: float = 30.0
    area_cfm_per_ft2: float = 1.0


class VentResponse(BaseModel):
    cfm_ach: float
    cfm_area: float
    cfm_required: float


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "OpenGov-RefrigerationEngineering API",
        "version": "0.1.0",
        "docs": "/docs",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.get("/states")
def get_states() -> list[dict[str, str]]:
    return [
        {
            "code": p.code,
            "name": p.name,
            "agencies": ", ".join(p.agencies),
            "notes": p.notes,
        }
        for p in list_states()
    ]


@app.get("/states/{code}")
def get_state_detail(code: str) -> dict[str, str]:
    try:
        p = get_state(code.upper())  # type: ignore
        return {
            "code": p.code,
            "name": p.name,
            "agencies": ", ".join(p.agencies),
            "notes": p.notes,
        }
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/psychro", response_model=PsychroResponse)
def calc_psychro(req: PsychroRequest) -> PsychroResponse:
    w = humidity_ratio(req.T_c, req.RH)
    h = enthalpy_kj_per_kg(req.T_c, w)
    Tdp = dewpoint_c(req.T_c, req.RH)
    return PsychroResponse(w=w, h=h, Tdp=Tdp)


@app.post("/load/envelope", response_model=EnvelopeResponse)
def calc_envelope(req: EnvelopeRequest) -> EnvelopeResponse:
    deltaT = req.Tout - req.Tin
    Qw = ua_watts(UALoad(req.U_wall, req.A_wall, deltaT))
    Qr = ua_watts(UALoad(req.U_roof, req.A_roof, deltaT))
    return EnvelopeResponse(Q_wall_W=Qw, Q_roof_W=Qr, Q_total_W=Qw + Qr)


@app.post("/load/infiltration", response_model=InfiltrationResponse)
def calc_infiltration(req: InfiltrationRequest) -> InfiltrationResponse:
    cfm = infiltration_cfm_from_ach(req.ACH, req.volume_ft3)
    Qs = infiltration_sensible_btu_per_hr(cfm, req.Tout_F, req.Tin_F)
    return InfiltrationResponse(cfm=cfm, sensible_btu_per_hr=Qs)


@app.post("/load/product", response_model=ProductResponse)
def calc_product(req: ProductRequest) -> ProductResponse:
    kW = product_load_kw(
        ProductLoad(
            mass_kg=req.mass_kg,
            cp_kj_per_kgK=req.cp_kj_per_kgK,
            deltaT_K=req.deltaT_K,
            freezing_load_kj=req.freezing_load_kj,
        )
    )
    return ProductResponse(load_kW=kW)


@app.post("/coil", response_model=CoilResponse)
def calc_coil(req: CoilRequest) -> CoilResponse:
    res = coil_load_kw(
        CoilAirState(req.Tin, req.RHin), CoilAirState(req.Tout, req.RHout), req.m_air
    )
    return CoilResponse(
        sensible_kw=res.sensible_kw,
        latent_kw=res.latent_kw,
        total_kw=res.total_kw,
        SHR=res.SHR,
    )


@app.post("/line-drop", response_model=LineDropResponse)
def calc_line_drop(req: LineDropRequest) -> LineDropResponse:
    inp = LineDropInputs(
        mass_flow_kg_s=req.mass_flow_kg_s,
        rho_kg_m3=req.rho_kg_m3,
        mu_Pa_s=req.mu_Pa_s,
        D_m=req.D_m,
        L_m=req.L_m,
        f=req.f,
        K_minor=req.K_minor,
    )
    res = line_pressure_drop(inp)
    return LineDropResponse(dp_Pa=res.dp_Pa, v_mps=res.v_mps, Re=res.Re)


@app.post("/compressor", response_model=CompressorResponse)
def calc_compressor(req: CompressorRequest) -> CompressorResponse:
    inp = CompressorInputs(
        Q_evap_kW=req.Q_evap_kW,
        T_evap_C=req.T_evap_C,
        T_cond_C=req.T_cond_C,
        refrigerant=req.refrigerant,
        eta_carnot=req.eta_carnot,
    )
    res = screen_compressor(inp)
    return CompressorResponse(m_dot_kg_s=res.m_dot_kg_s, COP=res.COP, power_kW=res.power_kW)


@app.post("/relief-screen", response_model=ReliefResponse)
def calc_relief(req: ReliefRequest) -> ReliefResponse:
    inp = ReliefScreenInputs(
        wetted_area_m2=req.wetted_area_m2,
        heat_flux_kW_m2=req.heat_flux_kW_m2,
        h_fg_kJ_kg=req.h_fg_kJ_kg,
    )
    res = relief_screen(inp)
    return ReliefResponse(m_dot_kg_s=res.m_dot_kg_s, notes=res.notes)


@app.post("/vent-room", response_model=VentResponse)
def calc_vent(req: VentRequest) -> VentResponse:
    room = Room(req.length_ft, req.width_ft, req.height_ft)
    res = machinery_room_vent_cfm(room, ach=req.ach, area_cfm_per_ft2=req.area_cfm_per_ft2)
    return VentResponse(cfm_ach=res.cfm_ach, cfm_area=res.cfm_area, cfm_required=res.cfm_required)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
