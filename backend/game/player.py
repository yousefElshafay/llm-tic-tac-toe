# Player abstractions
"""
Module containing player abstract classes and implementations.
"""

from abc import ABC, abstractmethod

class Player(ABC):
    """Abstract base class for all player types."""
    
    def __init__(self, name, symbol):
        """Initialize a player with name and symbol."""
        self.name = name
        self.symbol = symbol
    
    @abstractmethod
    def get_move(self, board):
        """Get the next move from this player."""
        pass

class HumanPlayer(Player):
    """Human player implementation."""
    
    def get_move(self, board):
        """Get move from human input."""
        pass