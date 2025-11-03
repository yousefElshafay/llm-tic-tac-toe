"""
Game Manager module for coordinating game flow between specialized components.
Follows single responsibility principle and separation of concerns.
"""

from typing import Optional, Tuple, List, Dict, Any
from .state_manager import GameStateManager
from .move_validator import MoveValidator
from .win_checker import WinChecker
from .ai_manager import AIManager
from .player import HumanPlayer
from backend.ai.llm_client import LLMClient


class GameManager:
    """
    Coordinates game flow between specialized components.
    
    Single Responsibility: Game flow coordination only
    """
    
    def __init__(self):
        """Initialize game manager with specialized components."""
        # Specialized components
        self.state_manager = GameStateManager()
        self.move_validator = MoveValidator()
        self.win_checker = WinChecker()
        self.ai_manager = AIManager()
        
        
        # Players
        self.player_x = HumanPlayer("Human", 'X')
    
    def initialize_ai_player(self, llm_client: Optional[LLMClient] = None) -> None:
        """Initialize the AI player."""
        # here switch on ai strategy type if needed
      
        self.ai_manager.initialize_ai_player(llm_client)
    
    def reset_game(self) -> None:
        """Reset the game to initial state."""
        self.state_manager.initialize_game_state()
    
    def make_move(self, row: int, col: int, player_symbol: Optional[str] = None) -> Dict[str, Any]:
        """
        Make a move on the board.
        
        Coordinates between validation, state update, and win checking.
        """
        if player_symbol is None:
            player_symbol = self.state_manager.current_player_symbol
        
        # Validate move
        is_valid, message = self.move_validator.validate_move_request(
            row, col, 
            self.state_manager.board_state,
            self.state_manager.game_over,
            player_symbol,
            self.state_manager.current_player_symbol
        )
        
        if not is_valid:
            return {
                'success': False,
                'message': message,
                'game_state': self.state_manager.get_full_state()
            }
        
        # Make the move
        self.state_manager.make_board_move(row, col, player_symbol)
        
        # Check for game end
        game_ended, winner = self.win_checker.check_game_end(self.state_manager.board_state)
        if game_ended:
            self.state_manager.set_game_over(winner)
        else:
            # Switch players
            self.state_manager.switch_player()
        
        return {
            'success': True,
            'message': 'Move made successfully',
            'game_state': self.state_manager.get_full_state()
        }
    
    def execute_ai_move(self) -> Dict[str, Any]:
        """Execute the AI's move automatically."""
        if self.state_manager.current_player_symbol != 'O':
            return {
                'success': False,
                'message': 'Not AI\'s turn',
                'game_state': self.state_manager.get_full_state()
            }
        
        # Set AI thinking state
        self.state_manager.set_ai_thinking()
        
        print("AI is calculating its move...")
        # Get AI move
        row, col = self.ai_manager.get_ai_move(self.state_manager.board_state)
        return self.make_move(row, col, 'O')
    
    def get_game_state(self) -> Dict[str, Any]:
        """
        Get the current game state as a dictionary.
        
        Returns:
            Dictionary containing all relevant game state information
        """
        return self.state_manager.get_full_state()
    
    def get_ai_thinking_state(self):
        """Get the AI thinking state enum value."""
        return self.state_manager.AI_THINKING
    
    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """Get list of empty cell coordinates (public interface)."""
        return self.state_manager.get_empty_cells()
    
    def is_valid_move(self, row: int, col: int) -> bool:
        """Check if a move is valid (public interface)."""
        return self.move_validator.is_valid_move(row, col, self.state_manager.board_state)
    
    def get_winner(self) -> Optional[str]:
        """Get the current winner."""
        return self.state_manager.winner
    
    def is_game_over(self) -> bool:
        """Check if the game is over."""
        return self.state_manager.game_over
    
    def get_current_player(self) -> str:
        """Get the current player symbol."""
        return self.state_manager.current_player_symbol
    
    def get_move_count(self) -> int:
        """Get the number of moves made."""
        return self.state_manager.move_count
