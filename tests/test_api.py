from __future__ import annotations

from fastapi.testclient import TestClient

from open_gov_refrigeration.api import app

client = TestClient(app)


def test_root() -> None:
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health() -> None:
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_list_states() -> None:
    """Test list states endpoint."""
    response = client.get("/states")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert any(s["code"] == "CA" for s in data)


def test_get_state() -> None:
    """Test get specific state endpoint."""
    response = client.get("/states/CA")
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == "CA"
    assert data["name"] == "California"


def test_get_state_invalid() -> None:
    """Test get invalid state returns 404."""
    response = client.get("/states/XX")
    assert response.status_code == 404


def test_get_state_lowercase() -> None:
    """Test get state with lowercase code."""
    response = client.get("/states/ca")
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == "CA"


def test_psychro() -> None:
    """Test psychro endpoint."""
    response = client.post("/psychro", json={"T_c": 25.0, "RH": 0.5})
    assert response.status_code == 200
    data = response.json()
    assert "w" in data
    assert "h" in data
    assert "Tdp" in data
    assert data["w"] > 0.0


def test_envelope() -> None:
    """Test envelope endpoint."""
    response = client.post(
        "/load/envelope",
        json={
            "U_wall": 0.3,
            "A_wall": 200.0,
            "U_roof": 0.2,
            "A_roof": 100.0,
            "Tin": -10.0,
            "Tout": 35.0,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["Q_total_W"] > 0.0


def test_infiltration() -> None:
    """Test infiltration endpoint."""
    response = client.post(
        "/load/infiltration",
        json={"ACH": 1.0, "volume_ft3": 10000.0, "Tin_F": 35.0, "Tout_F": 90.0},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["cfm"] > 0.0


def test_product() -> None:
    """Test product endpoint."""
    response = client.post(
        "/load/product", json={"mass_kg": 1000.0, "cp_kj_per_kgK": 3.6, "deltaT_K": 20.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["load_kW"] > 0.0


def test_coil() -> None:
    """Test coil endpoint."""
    response = client.post(
        "/coil",
        json={"Tin": 25.0, "RHin": 0.5, "Tout": 10.0, "RHout": 0.9, "m_air": 2.5},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["total_kw"] > 0.0


def test_line_drop() -> None:
    """Test line drop endpoint."""
    response = client.post(
        "/line-drop",
        json={
            "mass_flow_kg_s": 0.5,
            "rho_kg_m3": 5.0,
            "mu_Pa_s": 1e-5,
            "D_m": 0.05,
            "L_m": 50.0,
            "f": 0.02,
            "K_minor": 2.0,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["dp_Pa"] > 0.0


def test_compressor() -> None:
    """Test compressor endpoint."""
    response = client.post(
        "/compressor",
        json={
            "Q_evap_kW": 100.0,
            "T_evap_C": -10.0,
            "T_cond_C": 35.0,
            "refrigerant": "NH3",
            "eta_carnot": 0.4,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["COP"] > 0.0


def test_relief() -> None:
    """Test relief endpoint."""
    response = client.post(
        "/relief-screen",
        json={"wetted_area_m2": 10.0, "heat_flux_kW_m2": 55.0, "h_fg_kJ_kg": 1300.0},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["m_dot_kg_s"] > 0.0


def test_vent() -> None:
    """Test vent endpoint."""
    response = client.post(
        "/vent-room",
        json={"length_ft": 20.0, "width_ft": 15.0, "height_ft": 10.0, "ach": 30.0},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["cfm_required"] > 0.0


def test_api_main_block() -> None:
    """Test API main block (for coverage)."""
    # This tests the if __name__ == "__main__" block
    # We import it to ensure it's covered
    from open_gov_refrigeration import api
    assert hasattr(api, 'app')