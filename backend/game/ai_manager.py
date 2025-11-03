"""
AI Manager - handles AI player management and coordination.
Single Responsibility: Manages AI player lifecycle and provides interface to game system.
"""
from typing import Tuple, Optional, List
from backend.ai.ai_player import AIPlayer
from backend.ai.llm_client import LLMClient

class AIManager:
    """
    Manages AI player instance and provides interface for game coordination.
    
    Single Responsibility: AI player management only
    Dependency Inversion: Depends on AIPlayer abstraction
    """
    
    def __init__(self):
        """Initialize AI manager."""
        self.ai_player: Optional[AIPlayer] = None
    
    def initialize_ai_player(self, llm_client: Optional[LLMClient] = None, strategy_type: str = "llm") -> None:
        """
        Initialize the AI player with specified strategy.
        
        Args:
            llm_client: Optional LLM client for LLM strategy
            strategy_type: Type of strategy ("llm", "minimax", "random")
        """
        try:
            if strategy_type == "llm" and llm_client:
                print("Initializing AI with LLM strategy.")
                self.ai_player = AIPlayer.create_llm_player("AI Assistant", 'O', llm_client)
            elif strategy_type == "minimax":
                print("Initializing AI with Minimax strategy.")
                self.ai_player = AIPlayer.create_minimax_player("AI Minimax", 'O')
            else:  # Default to random for fallback

                print("Initializing AI with random strategy as fallback.")
                self.ai_player = AIPlayer.create_random_player("AI Random", 'O')
                
            print(f"AI Player initialized with {self.ai_player.get_strategy_name()}")
        except Exception as e:
            print(f"Failed to initialize AI player: {e}")
            # Fallback to random strategy
            self.ai_player = AIPlayer.create_random_player("AI Fallback", 'O')
    
    def get_ai_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """
        Get the AI's next move.
        
        Args:
            board_state: Current board state
            
        Returns:
            Tuple of (row, col) for the AI's move
        """
        if not self.ai_player:
            # Initialize with random strategy as fallback
            self.initialize_ai_player(strategy_type="llm")
        
        try:
            return self.ai_player.get_move(board_state)
        except Exception as e:
            print(f"AI move failed: {e}")
            return self._get_emergency_move(board_state)
    
    def change_ai_strategy(self, strategy_type: str, llm_client: Optional[LLMClient] = None) -> None:
        """
        Change AI strategy at runtime.
        
        Args:
            strategy_type: New strategy type ("llm", "minimax", "random")
            llm_client: Optional LLM client for LLM strategy
        """
        self.initialize_ai_player(llm_client, strategy_type)
    
    def get_ai_analysis(self, board_state: List[List[str]]) -> dict:
        """
        Get AI analysis of current position.
        
        Args:
            board_state: Current board state
            
        Returns:
            Dictionary with AI analysis
        """
        if not self.ai_player:
            return {"error": "AI player not initialized"}
        
        try:
            return self.ai_player.analyze_position(board_state)
        except Exception as e:
            return {"error": f"Analysis failed: {e}"}
    
    def get_strategy_name(self) -> str:
        """Get the current AI strategy name."""
        if not self.ai_player:
            return "No AI Player"
        return self.ai_player.get_strategy_name()
    
    def _get_emergency_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """Get an emergency move when all else fails."""
        for row in range(3):
            for col in range(3):
                if board_state[row][col] == ' ':
                    return (row, col)
        return (0, 0)  # Should never happen