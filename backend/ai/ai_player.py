"""
AI Player implementation using Strategy Pattern.
Follows SOLID principles for extensible AI behavior.
"""
from typing import Tuple, List
from backend.game.player import Player
from .strategy import AIStrategy
from .llm_strategy import LLMStrategy
from .random_strategy import RandomStrategy
from .minimax_strategy import MinimaxStrategy
from .llm_client import LLMClient


class AIPlayer(Player):
    """
    AI player that uses different strategies for decision making.
    
    Strategy Pattern: Allows switching between different AI algorithms
    Open/Closed Principle: Open for extension (new strategies), closed for modification
    """
    
    def __init__(self, name: str, symbol: str, strategy: AIStrategy):
        """
        Initialize AI player with a strategy.
        
        Args:
            name: Player name
            symbol: Player symbol ('O' typically)
            strategy: AI strategy to use for decision making
        """
        super().__init__(name, symbol)
        self.strategy = strategy
    
    def get_move(self, board_state: List[List[str]]) -> Tuple[int, int]:
        """
        Get move from AI using current strategy.
        
        Args:
            board_state: 3x3 list representing current board state
            
        Returns:
            Tuple of (row, col) representing the chosen move
        """
        return self.strategy.get_move(board_state)
    
    def set_strategy(self, strategy: AIStrategy) -> None:
        """
        Change the AI strategy at runtime.
        
        Args:
            strategy: New strategy to use
        """
        self.strategy = strategy
    
    def get_strategy_name(self) -> str:
        """Get the name of the current strategy."""
        return self.strategy.get_strategy_name()
    
    def analyze_position(self, board_state: List[List[str]]) -> dict:
        """
        Analyze the current board position.
        
        Args:
            board_state: Current board state
            
        Returns:
            Dictionary with position analysis
        """
        empty_cells = [(r, c) for r in range(3) for c in range(3) if board_state[r][c] == ' ']
        move_count = 9 - len(empty_cells)
        
        return {
            'strategy': self.get_strategy_name(),
            'empty_cells': empty_cells,
            'move_count': move_count,
            'recommended_move': self.get_move(board_state)
        }
    
    @classmethod
    def create_llm_player(cls, name: str, symbol: str, llm_client: LLMClient) -> 'AIPlayer':
        """
        Factory method to create AI player with LLM strategy.
        
        Args:
            name: Player name
            symbol: Player symbol
            llm_client: LLM client for strategy
            
        Returns:
            AIPlayer with LLM strategy
        """
        strategy = LLMStrategy()
        return cls(name, symbol, strategy)
    
    @classmethod
    def create_minimax_player(cls, name: str, symbol: str, max_depth: int = 9) -> 'AIPlayer':
        """
        Factory method to create AI player with Minimax strategy.
        
        Args:
            name: Player name
            symbol: Player symbol
            max_depth: Maximum search depth for minimax
            
        Returns:
            AIPlayer with Minimax strategy
        """
        strategy = MinimaxStrategy(max_depth)
        return cls(name, symbol, strategy)
    
    @classmethod
    def create_random_player(cls, name: str, symbol: str) -> 'AIPlayer':
        """
        Factory method to create AI player with Random strategy.
        
        Args:
            name: Player name
            symbol: Player symbol
            
        Returns:
            AIPlayer with Random strategy
        """
        strategy = RandomStrategy()
        return cls(name, symbol, strategy)