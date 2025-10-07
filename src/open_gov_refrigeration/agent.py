from __future__ import annotations

import os
from typing import Optional

from openai import OpenAI

from .psychro import humidity_ratio, enthalpy_kj_per_kg, dewpoint_c
from .envelope import UALoad, ua_watts, infiltration_cfm_from_ach, infiltration_sensible_btu_per_hr
from .coil import CoilAirState, coil_load_kw
from .compressor import CompressorInputs, screen_compressor


class RefrigerationAgent:
    """
    AI agent for refrigeration engineering calculations using OpenAI API.
    This agent can assist with various refrigeration calculations and provide guidance.
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "OpenAI API key required. Set OPENAI_API_KEY environment variable or pass api_key parameter."
            )
        self.client = OpenAI(api_key=self.api_key)
        self.model = "gpt-4o"

    def calculate_psychrometrics(self, T_c: float, RH: float) -> dict[str, float]:
        """Calculate psychrometric properties."""
        w = humidity_ratio(T_c, RH)
        h = enthalpy_kj_per_kg(T_c, w)
        Tdp = dewpoint_c(T_c, RH)
        return {"w": w, "h": h, "Tdp": Tdp}

    def calculate_envelope_load(
        self, U_wall: float, A_wall: float, U_roof: float, A_roof: float, Tin: float, Tout: float
    ) -> dict[str, float]:
        """Calculate envelope heat loads."""
        deltaT = Tout - Tin
        Qw = ua_watts(UALoad(U_wall, A_wall, deltaT))
        Qr = ua_watts(UALoad(U_roof, A_roof, deltaT))
        return {"Q_wall_W": Qw, "Q_roof_W": Qr, "Q_total_W": Qw + Qr}

    def calculate_infiltration(
        self, ACH: float, volume_ft3: float, Tin_F: float, Tout_F: float
    ) -> dict[str, float]:
        """Calculate infiltration loads."""
        cfm = infiltration_cfm_from_ach(ACH, volume_ft3)
        Qs = infiltration_sensible_btu_per_hr(cfm, Tout_F, Tin_F)
        return {"cfm": cfm, "sensible_btu_per_hr": Qs}

    def calculate_coil_load(
        self, Tin: float, RHin: float, Tout: float, RHout: float, m_air: float
    ) -> dict[str, float]:
        """Calculate coil loads."""
        res = coil_load_kw(CoilAirState(Tin, RHin), CoilAirState(Tout, RHout), m_air)
        return {
            "sensible_kw": res.sensible_kw,
            "latent_kw": res.latent_kw,
            "total_kw": res.total_kw,
            "SHR": res.SHR,
        }

    def calculate_compressor(
        self, Q_evap_kW: float, T_evap_C: float, T_cond_C: float, refrigerant: str = "NH3"
    ) -> dict[str, float]:
        """Calculate compressor parameters."""
        inp = CompressorInputs(
            Q_evap_kW=Q_evap_kW,
            T_evap_C=T_evap_C,
            T_cond_C=T_cond_C,
            refrigerant=refrigerant,
        )
        res = screen_compressor(inp)
        return {"m_dot_kg_s": res.m_dot_kg_s, "COP": res.COP, "power_kW": res.power_kW}

    def ask_agent(self, question: str, context: Optional[dict] = None) -> str:
        """
        Ask the AI agent a question about refrigeration engineering.
        Optionally provide context from previous calculations.
        """
        system_prompt = """You are an expert refrigeration engineer specializing in industrial 
refrigeration systems, particularly ammonia and CO2 systems. You provide guidance on:
- ASHRAE 15/34/90.1 standards
- IIAR 2/5/6/7 standards
- IMC/IFC and NFPA codes
- Machinery room design and ventilation
- Refrigeration load calculations
- Compressor and system sizing
- Safety and code compliance

Always emphasize that screening calculations are not substitutes for code-compliant design 
and that qualified engineers must perform detailed design and follow all applicable codes."""

        user_message = question
        if context:
            user_message = f"Context from previous calculations:\n{context}\n\nQuestion: {question}"

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.7,
                max_tokens=1000,
            )
            return response.choices[0].message.content or "No response generated."
        except Exception as e:
            return f"Error calling OpenAI API: {str(e)}"

    def generate_report(self, project_data: dict) -> str:
        """Generate a refrigeration design report based on project data."""
        prompt = f"""Generate a professional refrigeration engineering report based on this data:

{project_data}

Include:
1. Executive summary
2. Load calculations summary
3. Equipment sizing recommendations
4. Code compliance notes (ASHRAE, IIAR, IMC/IFC)
5. Safety considerations
6. Next steps for detailed design

Keep it concise and professional."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional refrigeration engineer creating a Basis of Design report.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.5,
                max_tokens=2000,
            )
            return response.choices[0].message.content or "No report generated."
        except Exception as e:
            return f"Error generating report: {str(e)}"
