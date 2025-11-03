"""
Random AI strategy implementation.
Simple random move selection for fallback or testing.
"""
import random
from typing import Tuple, List
from .strategy import AIStrategy


class RandomStrategy(AIStrategy):
    """
    Simple random AI strategy.
    
    Single Responsibility: Random move generation only
    """
    
    def get_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """Get a random valid move."""
        print("RandomStrategy: Selecting a random move.")
        empty_cells = []
        for row in range(3):
            for col in range(3):
                if board_state[row][col] == ' ':
                    empty_cells.append((row, col))
        
        if empty_cells:
            return random.choice(empty_cells)
        return (0, 0)  # Fallback
    
    def get_strategy_name(self) -> str:
        """Get strategy name."""
        return "Random Strategy"