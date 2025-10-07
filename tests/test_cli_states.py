from __future__ import annotations

from typer.testing import CliRunner

from open_gov_refrigeration.cli import app

runner = CliRunner()


def test_cli_list_states() -> None:
    """Test list-states command."""
    result = runner.invoke(app, ["list-states"])
    assert result.exit_code == 0
    assert "California" in result.stdout
    assert "Indiana" in result.stdout
    assert "Ohio" in result.stdout


def test_cli_psychro() -> None:
    """Test psychro command."""
    result = runner.invoke(app, ["psychro", "--T", "25", "--RH", "0.5"])
    assert result.exit_code == 0
    assert "kg/kg" in result.stdout
    assert "kJ/kg" in result.stdout


def test_cli_load_envelope() -> None:
    """Test load-envelope command."""
    result = runner.invoke(app, [
        "load-envelope",
        "--Uwall", "0.3",
        "--Awall", "200",
        "--Uroof", "0.2",
        "--Aroof", "100",
        "--Tin", "-10",
        "--Tout", "35"
    ])
    assert result.exit_code == 0
    assert "W" in result.stdout


def test_cli_load_infiltration() -> None:
    """Test load-infiltration command."""
    result = runner.invoke(app, [
        "load-infiltration",
        "--ACH", "1.0",
        "--vol", "10000",
        "--TinF", "35",
        "--ToutF", "90"
    ])
    assert result.exit_code == 0
    assert "CFM" in result.stdout
    assert "Btu/hr" in result.stdout


def test_cli_load_product() -> None:
    """Test load-product command."""
    result = runner.invoke(app, [
        "load-product",
        "--mass", "1000",
        "--cp", "3.6",
        "--dT", "20"
    ])
    assert result.exit_code == 0
    assert "kW" in result.stdout


def test_cli_coil_load() -> None:
    """Test coil-load command."""
    result = runner.invoke(app, [
        "coil-load",
        "--Tin", "25",
        "--RHin", "0.5",
        "--Tout", "10",
        "--RHout", "0.9",
        "--m", "2.5"
    ])
    assert result.exit_code == 0
    assert "Sensible" in result.stdout
    assert "Latent" in result.stdout
    assert "SHR" in result.stdout


def test_cli_line_drop() -> None:
    """Test line-drop command."""
    result = runner.invoke(app, [
        "line-drop",
        "--mdot", "0.5",
        "--rho", "5",
        "--mu", "1e-5",
        "--D", "0.05",
        "--L", "50"
    ])
    assert result.exit_code == 0
    assert "Pa" in result.stdout


def test_cli_compressor() -> None:
    """Test compressor command."""
    result = runner.invoke(app, [
        "compressor",
        "--Q", "100",
        "--Te", "-10",
        "--Tc", "35",
        "--ref", "NH3"
    ])
    assert result.exit_code == 0
    assert "COP" in result.stdout
    assert "Power" in result.stdout


def test_cli_relief_screen() -> None:
    """Test relief-screen command."""
    result = runner.invoke(app, [
        "relief-screen",
        "--A", "10"
    ])
    assert result.exit_code == 0
    assert "kg/s" in result.stdout


def test_cli_vent_room() -> None:
    """Test vent-room command."""
    result = runner.invoke(app, [
        "vent-room",
        "--L", "30",
        "--W", "20",
        "--H", "12"
    ])
    assert result.exit_code == 0
    assert "CFM" in result.stdout
    assert "cfm" in result.stdout


def test_cli_report_template() -> None:
    """Test report-template command."""
    import tempfile
    import os
    
    with tempfile.TemporaryDirectory() as tmpdir:
        output_file = os.path.join(tmpdir, "test_template.csv")
        result = runner.invoke(app, ["report-template", "--out", output_file])
        assert result.exit_code == 0
        assert os.path.exists(output_file)