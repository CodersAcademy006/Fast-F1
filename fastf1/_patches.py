import pandas as pd

# --- Static Data / Golden Source ---
# TODO: Externalize this to fastf1/data/static/2025/drivers.json for cleaner separation
DRIVERS_2025 = {
    'VER': 'red_bull', 'TSU': 'red_bull',  # Assuming late 2025 grid
    'HAM': 'ferrari',  'LEC': 'ferrari',
    'RUS': 'mercedes', 'ANT': 'mercedes',
    'NOR': 'mclaren',  'PIA': 'mclaren',
    'ALO': 'aston_martin', 'STR': 'aston_martin',
    'GAS': 'alpine',   'DOO': 'alpine',
    'ALB': 'williams', 'SAI': 'williams',
    'HUL': 'sauber',   'BOR': 'sauber',
    'OCO': 'haas',     'BEA': 'haas',
    'LAW': 'rb',       'HAD': 'rb' 
}

def apply_patches(session):
    """
    Dispatcher: Checks session context and applies relevant patches.
    """
    key = (session.event.year, session.event.Location, session.name)
    
    # 1. FIX: Missing TeamID in Las Vegas 2025 FP1
    if key == (2025, 'Las Vegas', 'Practice 1'):
        _patch_missing_team_ids(session, DRIVERS_2025)

    # 2. FIX: Ghost 'HARD' Tyres in Qatar 2025 Sprint
    if key == (2025, 'Qatar', 'Sprint'):
        _patch_ghost_hard_tyres(session)

def _patch_missing_team_ids(session, driver_map):
    """
    Fills NaN TeamId in session.results using a static driver map.
    """
    if 'TeamId' not in session.results.columns:
        return

    # Create a Series mapping for speed
    map_series = session.results['Abbreviation'].map(driver_map)
    
    # Fill only missing values
    session.results['TeamId'] = session.results['TeamId'].fillna(map_series)

def _patch_ghost_hard_tyres(session):
    """
    Remaps erroneous 'HARD' compounds to 'MEDIUM' for Qatar Sprint.
    """
    if hasattr(session, 'laps'):
        mask = session.laps['Compound'] == 'HARD'
        if mask.any():
            session.laps.loc[mask, 'Compound'] = 'MEDIUM'