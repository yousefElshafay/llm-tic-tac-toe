"""
Minimax AI strategy implementation.
Implements minimax algorithm for optimal tic-tac-toe play.
"""
from typing import Tuple, List
from .strategy import AIStrategy


class MinimaxStrategy(AIStrategy):
    """
    Minimax AI strategy for optimal play.
    
    Single Responsibility: Minimax algorithm implementation only
    """
    
    def __init__(self, max_depth: int = 9):
        """Initialize minimax strategy."""
        self.max_depth = max_depth
        self.ai_symbol = 'O'
        self.human_symbol = 'X'
    
    def get_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """Get the best move using minimax algorithm."""
        _, best_move = self._minimax(board_state, 0, True)
        return best_move if best_move else (0, 0)
    
    def get_strategy_name(self) -> str:
        """Get strategy name."""
        return "Minimax Strategy"
    
    def _minimax(self, board: List[List[str]], depth: int, is_maximizing: bool) -> Tuple[int, Tuple[int, int] | None]:
        """
        Minimax algorithm implementation.
        
        Args:
            board: Current board state
            depth: Current search depth
            is_maximizing: True if maximizing player (AI), False if minimizing (human)
            
        Returns:
            Tuple of (score, best_move)
        """
        # Check terminal states
        winner = self._check_winner(board)
        if winner == self.ai_symbol:
            return 10 - depth, None
        elif winner == self.human_symbol:
            return depth - 10, None
        elif self._is_board_full(board):
            return 0, None
        
        if depth >= self.max_depth:
            return 0, None
        
        best_move = None
        
        if is_maximizing:
            max_eval = float('-inf')
            for row in range(3):
                for col in range(3):
                    if board[row][col] == ' ':
                        board[row][col] = self.ai_symbol
                        eval_score, _ = self._minimax(board, depth + 1, False)
                        board[row][col] = ' '  # Undo move
                        
                        if eval_score > max_eval:
                            max_eval = eval_score
                            best_move = (row, col)
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for row in range(3):
                for col in range(3):
                    if board[row][col] == ' ':
                        board[row][col] = self.human_symbol
                        eval_score, _ = self._minimax(board, depth + 1, True)
                        board[row][col] = ' '  # Undo move
                        
                        if eval_score < min_eval:
                            min_eval = eval_score
                            best_move = (row, col)
            return min_eval, best_move
    
    def _check_winner(self, board: List[List[str]]) -> str | None:
        """Check if there's a winner on the board."""
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] != ' ':
                return row[0]
        
        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != ' ':
                return board[0][col]
        
        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != ' ':
            return board[0][0]
        
        if board[0][2] == board[1][1] == board[2][0] != ' ':
            return board[0][2]
        
        return None
    
    def _is_board_full(self, board: List[List[str]]) -> bool:
        """Check if the board is completely filled."""
        return all(cell != ' ' for row in board for cell in row)