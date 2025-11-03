"""
Game State Manager - handles all game state logic.
Single Responsibility: Manages board state, current player, and game status.
"""
from enum import Enum
from typing import Dict, Any, List, Tuple, Optional
from .game_config import GameConfig


class GameState(Enum):
    """Enumeration of possible game states."""
    WAITING_FOR_PLAYER = "waiting_for_player"
    WAITING_FOR_AI = "waiting_for_ai"
    GAME_OVER = "game_over"
    AI_THINKING = "ai_thinking"


class GameStateManager:
    """Manages game state and board state only."""
    
    def __init__(self):
        """Initialize game state."""
        self.initialize_game_state()
    
    def initialize_game_state(self) -> None:
        """Reset game to initial state."""
        self.board_state = [[GameConfig.EMPTY_CELL for _ in range(GameConfig.BOARD_SIZE)] for _ in range(GameConfig.BOARD_SIZE)]
        self.current_player_symbol = GameConfig.PLAYER_X
        self.game_state = GameState.WAITING_FOR_PLAYER
        self.move_count = 0
        self.winner = None
        self.game_over = False
    
    def make_board_move(self, row: int, col: int, symbol: str) -> None:
        """Update board with move."""
        self.board_state[row][col] = symbol
        self.move_count += 1
    
    def switch_player(self) -> None:
        """Switch to next player."""
        if self.current_player_symbol == GameConfig.PLAYER_X:
            self.current_player_symbol = GameConfig.PLAYER_O
            self.game_state = GameState.WAITING_FOR_AI
        else:
            self.current_player_symbol = GameConfig.PLAYER_X
            self.game_state = GameState.WAITING_FOR_PLAYER
    
    def set_game_over(self, winner: Optional[str] = None) -> None:
        """Set game over state."""
        self.game_over = True
        self.winner = winner
        self.game_state = GameState.GAME_OVER
    
    def set_ai_thinking(self) -> None:
        """Set AI thinking state."""
        self.game_state = GameState.AI_THINKING
    
    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """Get list of empty cell coordinates."""
        empty_cells = []
        for row in range(GameConfig.BOARD_SIZE):
            for col in range(GameConfig.BOARD_SIZE):
                if self.board_state[row][col] == GameConfig.EMPTY_CELL:
                    empty_cells.append((row, col))
        return empty_cells
    
    def get_full_state(self) -> Dict[str, Any]:
        """Get complete game state."""
        return {
            'board_state': [row[:] for row in self.board_state],
            'current_player': self.current_player_symbol,
            'game_over': self.game_over,
            'winner': self.winner,
            'move_count': self.move_count,
            'game_state_enum': self.game_state,
            'empty_cells': self.get_empty_cells(),
            'is_player_turn': self.current_player_symbol == GameConfig.PLAYER_X,
            'is_ai_turn': self.current_player_symbol == GameConfig.PLAYER_O,
            'is_ai_thinking': self.game_state == GameState.AI_THINKING
        }