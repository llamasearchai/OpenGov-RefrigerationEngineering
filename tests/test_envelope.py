from __future__ import annotations

import pytest

from open_gov_refrigeration.envelope import UALoad, ua_watts, infiltration_cfm_from_ach, infiltration_sensible_btu_per_hr, ProductLoad, product_load_kw


def test_envelope_and_product() -> None:
    """Test basic envelope and product calculations."""
    Qw = ua_watts(UALoad(0.3, 200.0, 30.0))
    assert Qw > 0.0
    cfm = infiltration_cfm_from_ach(1.0, 10000.0)
    Qs = infiltration_sensible_btu_per_hr(cfm, 90.0, 35.0)
    assert cfm > 0.0 and Qs > 0.0
    kW = product_load_kw(ProductLoad(1000.0, 3.6, 20.0))
    assert kW > 0.0


def test_infiltration_invalid_ach() -> None:
    """Test infiltration with invalid ACH raises error."""
    with pytest.raises(ValueError, match="ACH >=0 and volume > 0"):
        infiltration_cfm_from_ach(-1.0, 10000.0)


def test_infiltration_invalid_volume() -> None:
    """Test infiltration with invalid volume raises error."""
    with pytest.raises(ValueError, match="ACH >=0 and volume > 0"):
        infiltration_cfm_from_ach(1.0, 0.0)


def test_product_with_freezing() -> None:
    """Test product load with freezing component."""
    kW = product_load_kw(ProductLoad(1000.0, 3.6, 20.0, freezing_load_kj=150000.0))
    assert kW > 0.0
    # Should be higher than without freezing
    kW_no_freeze = product_load_kw(ProductLoad(1000.0, 3.6, 20.0))
    assert kW > kW_no_freeze