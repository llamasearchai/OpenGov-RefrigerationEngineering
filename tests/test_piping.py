from __future__ import annotations

import pytest

from open_gov_refrigeration.piping import LineDropInputs, line_pressure_drop


def test_line_drop_positive() -> None:
    """Test basic line pressure drop calculation."""
    res = line_pressure_drop(LineDropInputs(mass_flow_kg_s=0.5, rho_kg_m3=5.0, mu_Pa_s=1e-5, D_m=0.05, L_m=50.0, f=0.02, K_minor=2.0))
    assert res.dp_Pa > 0.0
    assert res.v_mps > 0.0
    assert res.Re > 0.0


def test_line_drop_invalid_diameter() -> None:
    """Test line drop with invalid diameter raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        line_pressure_drop(LineDropInputs(mass_flow_kg_s=0.5, rho_kg_m3=5.0, mu_Pa_s=1e-5, D_m=0.0, L_m=50.0))


def test_line_drop_invalid_density() -> None:
    """Test line drop with invalid density raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        line_pressure_drop(LineDropInputs(mass_flow_kg_s=0.5, rho_kg_m3=0.0, mu_Pa_s=1e-5, D_m=0.05, L_m=50.0))


def test_line_drop_invalid_viscosity() -> None:
    """Test line drop with invalid viscosity raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        line_pressure_drop(LineDropInputs(mass_flow_kg_s=0.5, rho_kg_m3=5.0, mu_Pa_s=0.0, D_m=0.05, L_m=50.0))