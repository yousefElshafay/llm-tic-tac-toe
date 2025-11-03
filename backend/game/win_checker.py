"""
Win Checker - handles all win condition logic.
Single Responsibility: Checks for win conditions and game end states.
"""
from typing import List, Optional, Tuple


class WinChecker:
    """Checks for win conditions and game end states."""
    
    def __init__(self):
        """Initialize win checker."""
        self.EMPTY_CELL = ' '
    
    def check_winner(self, board_state: List[List[str]]) -> Optional[str]:
        """Check if there's a winner on the board."""
        # Check rows
        for row in board_state:
            if row[0] == row[1] == row[2] != self.EMPTY_CELL:
                return row[0]
        
        # Check columns
        for col in range(3):
            if board_state[0][col] == board_state[1][col] == board_state[2][col] != self.EMPTY_CELL:
                return board_state[0][col]
        
        # Check diagonals
        if board_state[0][0] == board_state[1][1] == board_state[2][2] != self.EMPTY_CELL:
            return board_state[0][0]
        
        if board_state[0][2] == board_state[1][1] == board_state[2][0] != self.EMPTY_CELL:
            return board_state[0][2]
        
        return None
    
    def is_board_full(self, board_state: List[List[str]]) -> bool:
        """Check if the board is completely filled."""
        return all(cell != self.EMPTY_CELL for row in board_state for cell in row)
    
    def check_game_end(self, board_state: List[List[str]]) -> Tuple[bool, Optional[str]]:
        """Check if game should end and return winner."""
        winner = self.check_winner(board_state)
        if winner:
            return True, winner
        
        if self.is_board_full(board_state):
            return True, "Draw"
        
        return False, None