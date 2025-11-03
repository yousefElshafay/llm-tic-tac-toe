"""
Game module initialization.
Exposes main game classes for easy importing.
"""

from .board import Board
from .player import Player, HumanPlayer
from .rules import GameRules

__all__ = ['Board', 'Player', 'HumanPlayer', 'GameRules']