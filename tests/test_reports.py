from __future__ import annotations

import pytest
from pathlib import Path
import tempfile

from open_gov_refrigeration.reports import write_bod_template


def test_write_bod_template() -> None:
    """Test BOD template generation."""
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "test_bod.csv"
        write_bod_template(output_path)
        
        assert output_path.exists()
        
        # Read and verify content
        with open(output_path, 'r') as f:
            content = f.read()
            
        # Check for expected column headers
        assert "project" in content
        assert "jurisdiction" in content
        assert "codes_standards" in content
        assert "facility_type" in content
        assert "refrigerant" in content
        assert "T_evap_C" in content
        assert "T_cond_C" in content


def test_write_bod_template_custom_path() -> None:
    """Test BOD template with custom path."""
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "subdir" / "custom_bod.csv"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        write_bod_template(output_path)
        
        assert output_path.exists()
        assert output_path.stat().st_size > 0
