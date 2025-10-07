from __future__ import annotations

import pytest

from open_gov_refrigeration.states import list_states, get_state


def test_list_states() -> None:
    """Test listing all states."""
    states = list_states()
    assert len(states) == 3
    codes = [s.code for s in states]
    assert "CA" in codes
    assert "IN" in codes
    assert "OH" in codes


def test_get_state_california() -> None:
    """Test getting California state profile."""
    ca = get_state("CA")
    assert ca.code == "CA"
    assert ca.name == "California"
    assert "Cal/OSHA" in ca.agencies
    assert "IIAR" in ca.notes


def test_get_state_indiana() -> None:
    """Test getting Indiana state profile."""
    ind = get_state("IN")
    assert ind.code == "IN"
    assert ind.name == "Indiana"
    assert "IOSHA" in ind.agencies[0]


def test_get_state_ohio() -> None:
    """Test getting Ohio state profile."""
    oh = get_state("OH")
    assert oh.code == "OH"
    assert oh.name == "Ohio"
    assert "Ohio BBS" in oh.agencies


def test_get_state_invalid() -> None:
    """Test getting invalid state raises error."""
    with pytest.raises(KeyError, match="Unsupported state"):
        get_state("XX")
