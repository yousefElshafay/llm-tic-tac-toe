"""
AI Strategy interfaces and base classes.
Follows Strategy Pattern for different AI decision-making approaches.
"""
from abc import ABC, abstractmethod
from typing import Tuple, List


class AIStrategy(ABC):
    """
    Abstract base class for AI decision-making strategies.
    
    Strategy Pattern: Allows different AI algorithms to be used interchangeably.
    """
    
    @abstractmethod
    def get_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """
        Get the best move for the current board state.
        
        Args:
            board_state: 3x3 list representing current board state
            
        Returns:
            Tuple of (row, col) representing the chosen move
        """
        pass
    
    @abstractmethod
    def get_strategy_name(self) -> str:
        """Get the name of this strategy."""
        pass