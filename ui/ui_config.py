"""
UI Configuration constants for the Tic-Tac-Toe game
Centralized configuration to avoid magic strings and easy maintenance
"""

from dataclasses import dataclass


@dataclass
class UIConfig:
    """UI configuration constants"""
    # Game symbols
    PLAYER_X: str = 'X'
    PLAYER_O: str = 'O'
    EMPTY_CELL: str = ' '
    
    # UI Elements
    EMPTY_EMOJI: str = "⬜"
    X_EMOJI: str = "❌"
    O_EMOJI: str = "⭕"
    
    # Timing
    AI_THINKING_DELAY: float = 1.5
    
    # Page settings
    PAGE_TITLE: str = "Tech-Tac-Toe Challenge"
    PAGE_ICON: str = "🎮"
    LAYOUT: str = "centered"
    SIDEBAR_STATE: str = "expanded"