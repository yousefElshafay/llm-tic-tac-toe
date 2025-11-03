"""
Move Validator - handles all move validation logic.
Single Responsibility: Validates game moves and game state conditions.
"""
from typing import List, Tuple


class MoveValidator:
    """Validates game moves and game state conditions."""
    
    def __init__(self):
        """Initialize move validator."""
        self.EMPTY_CELL = ' '
    
    def is_valid_move(self, row: int, col: int, board_state: List[List[str]]) -> bool:
        """Check if a move is valid."""
        # Check bounds
        if not (0 <= row <= 2 and 0 <= col <= 2):
            return False
        
        # Check if cell is empty
        return board_state[row][col] == self.EMPTY_CELL
    
    def can_make_move(self, game_over: bool, player_symbol: str, current_player: str) -> Tuple[bool, str]:
        """Check if player can make a move."""
        if game_over:
            return False, "Game is already over"
        
        if player_symbol != current_player:
            return False, f"Not {player_symbol}'s turn"
        
        return True, "Valid"
    
    def validate_move_request(self, row: int, col: int, board_state: List[List[str]], 
                            game_over: bool, player_symbol: str, current_player: str) -> Tuple[bool, str]:
        """Complete move validation."""
        # Check game state
        can_move, message = self.can_make_move(game_over, player_symbol, current_player)
        if not can_move:
            return False, message
        
        # Check move validity
        if not self.is_valid_move(row, col, board_state):
            return False, "Invalid move: cell is already occupied or coordinates are out of bounds"
        
        return True, "Move is valid"