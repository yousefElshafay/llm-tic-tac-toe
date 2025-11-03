"""
AI Strategy Factory for creating different AI strategies.
Follows Factory Pattern for strategy creation.
"""
from typing import Optional
from .strategy import AIStrategy
from .llm_strategy import LLMStrategy
from .random_strategy import RandomStrategy
from .minimax_strategy import MinimaxStrategy
from .llm_client import LLMClient


class StrategyFactory:
    """
    Factory for creating AI strategies.
    
    Factory Pattern: Centralizes strategy creation logic
    Single Responsibility: Strategy creation only
    """
    
    @staticmethod
    def create_strategy(strategy_type: str, **kwargs) -> AIStrategy:
        """
        Create AI strategy based on type.
        
        Args:
            strategy_type: Type of strategy to create
            **kwargs: Strategy-specific parameters
            
        Returns:
            AIStrategy instance
            
        Raises:
            ValueError: If strategy_type is not supported
        """
        strategy_type = strategy_type.lower()
        
        if strategy_type == "llm":
            llm_client = kwargs.get("llm_client")
            if not llm_client:
                raise ValueError("LLM strategy requires llm_client parameter")
            return LLMStrategy()
        
        elif strategy_type == "minimax":
            max_depth = kwargs.get("max_depth", 9)
            return MinimaxStrategy(max_depth)
        
        elif strategy_type == "random":
            return RandomStrategy()
        
        else:
            raise ValueError(f"Unsupported strategy type: {strategy_type}")
    
    @staticmethod
    def get_available_strategies() -> list[str]:
        """Get list of available strategy types."""
        return ["llm", "minimax", "random"]
    
    @staticmethod
    def create_llm_strategy(llm_client: LLMClient) -> LLMStrategy:
        """Convenience method to create LLM strategy."""
        return LLMStrategy()
    
    @staticmethod
    def create_minimax_strategy(max_depth: int = 9) -> MinimaxStrategy:
        """Convenience method to create Minimax strategy."""
        return MinimaxStrategy(max_depth)
    
    @staticmethod
    def create_random_strategy() -> RandomStrategy:
        """Convenience method to create Random strategy."""
        return RandomStrategy()