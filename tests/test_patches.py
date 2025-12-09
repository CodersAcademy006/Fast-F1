"""
Unit tests for fastf1/_patches.py
"""
import pytest
import pandas as pd
from unittest.mock import MagicMock
from fastf1._patches import apply_patches

@pytest.fixture
def mock_session():
    """Fixture to create a mock session object."""
    session = MagicMock()
    session.event.year = 2025
    session.event.Location = 'Las Vegas'
    session.name = 'Practice 1'
    session.results = pd.DataFrame({
        'Abbreviation': ['VER', 'HAM', 'LEC'],
        'TeamId': [None, None, 'ferrari']
    })
    session.laps = pd.DataFrame({
        'Compound': ['HARD', 'MEDIUM', 'SOFT']
    })
    return session

def test_patch_missing_team_ids(mock_session):
    """Test patching missing TeamIDs."""
    apply_patches(mock_session)

    # Verify TeamId is patched correctly
    expected_team_ids = ['red_bull', 'ferrari', 'ferrari']
    assert mock_session.results['TeamId'].tolist() == expected_team_ids

def test_patch_ghost_hard_tyres():
    """Test remapping ghost HARD tyres."""
    session = MagicMock()
    session.event.year = 2025
    session.event.Location = 'Qatar'
    session.name = 'Sprint'
    session.laps = pd.DataFrame({
        'Compound': ['HARD', 'MEDIUM', 'HARD']
    })

    apply_patches(session)

    # Verify HARD compounds are remapped to MEDIUM
    expected_compounds = ['MEDIUM', 'MEDIUM', 'MEDIUM']
    assert session.laps['Compound'].tolist() == expected_compounds