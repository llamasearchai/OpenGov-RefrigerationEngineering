from __future__ import annotations

import os
import pytest

from open_gov_refrigeration.agent import RefrigerationAgent


def test_agent_calculations() -> None:
    """Test agent calculation methods without requiring API key."""
    # These tests don't require an API key since they use the underlying calculation methods
    if not os.getenv("OPENAI_API_KEY"):
        pytest.skip("OPENAI_API_KEY not set")
    
    agent = RefrigerationAgent()
    
    # Test psychrometrics
    result = agent.calculate_psychrometrics(25.0, 0.5)
    assert "w" in result
    assert "h" in result
    assert "Tdp" in result
    assert result["w"] > 0.0
    
    # Test envelope
    result = agent.calculate_envelope_load(0.3, 200.0, 0.2, 100.0, -10.0, 35.0)
    assert "Q_total_W" in result
    assert result["Q_total_W"] > 0.0
    
    # Test coil
    result = agent.calculate_coil_load(25.0, 0.5, 10.0, 0.9, 2.5)
    assert "total_kw" in result
    assert result["total_kw"] > 0.0
    
    # Test compressor
    result = agent.calculate_compressor(100.0, -10.0, 35.0)
    assert "COP" in result
    assert result["COP"] > 0.0


def test_agent_initialization_without_key() -> None:
    """Test that agent raises error when no API key is provided."""
    original_key = os.environ.get("OPENAI_API_KEY")
    if original_key:
        del os.environ["OPENAI_API_KEY"]
    
    with pytest.raises(ValueError, match="OpenAI API key required"):
        RefrigerationAgent()
    
    if original_key:
        os.environ["OPENAI_API_KEY"] = original_key
