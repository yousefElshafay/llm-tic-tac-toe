"""
Game Configuration - centralizes all game constants and settings.
Single Responsibility: Manages game configuration and constants.
"""


class GameConfig:
    """Centralized game configuration and constants."""
    
    # Player symbols
    PLAYER_X = 'X'
    PLAYER_O = 'O'
    EMPTY_CELL = ' '
    
    # Board settings
    BOARD_SIZE = 3
    
    # Game settings
    HUMAN_PLAYER = PLAYER_X
    AI_PLAYER = PLAYER_O
    
    @classmethod
    def get_opponent_symbol(cls, symbol: str) -> str:
        """Get the opponent's symbol."""
        return cls.PLAYER_O if symbol == cls.PLAYER_X else cls.PLAYER_X