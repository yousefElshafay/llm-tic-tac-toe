from typing import Tuple, Optional
from backend.ai.llm_client import LLMClient
from backend.utils.Logger import Logger
import random

class LLMStrategy:
    """Strategy that uses LLM (Claude) to make moves."""
    
    def __init__(self):
        self.ai_symbol = 'O'
        self.human_symbol = 'X'

        self.llm_client = LLMClient()
        self.logger = Logger("LLMStrategy")
    def get_strategy_name(self) -> str:
        """Get strategy name."""
        return "LLM Strategy"

    def get_move(self, board: list) -> Tuple[int, int]:
        """Get the best move using LLM analysis."""
        self.logger.info(f"LLM thinking for player {self.ai_symbol}...")
        
        # Format board for LLM
        formatted_board = self.llm_client.format_board_for_llm(board)
        self.logger.info(f"Board state:\n{formatted_board}")
        
        # Get LLM suggestion - note: suggest_move returns a string, need to parse it
        move_response = self.llm_client.suggest_move(formatted_board, self.ai_symbol)
        move = self._parse_move_response(move_response)
        
        self.logger.info(f"LLM suggested move: {move_response} parsed as {move}")
        
        if move and self._is_valid_move(board, move):
            self.logger.info(f"LLM suggests move: {move}")
            return move
        else:
            self.logger.warning("LLM move invalid or failed, falling back to random")
            return self._get_random_fallback(board)
    
    def _is_valid_move(self, board: list, move: Tuple[int, int]) -> bool:
        """Check if the suggested move is valid."""
        row, col = move
        try:
            return board[row][col] == ' '
        except IndexError:
            return False
    
    def _get_random_fallback(self, board: list) -> Tuple[int, int]:
        """Fallback to random move if LLM fails."""
        empty_cells = []
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    empty_cells.append((i, j))
        
        if empty_cells:
            return random.choice(empty_cells)
        else:
            # This shouldn't happen in a valid game state
            return (0, 0)

    def _parse_move_response(self, response: str) -> Optional[Tuple[int, int]]:
        """Parse the LLM response to extract row,col coordinates."""
        try:
            # Clean up the response
            response = response.strip()
            
            # Look for "row,col" pattern
            if ',' in response:
                parts = response.split(',')
                if len(parts) >= 2:
                    row = int(parts[0].strip())
                    col = int(parts[1].strip())
                    
                    # Validate bounds
                    if 0 <= row <= 2 and 0 <= col <= 2:
                        return (row, col)
            
            return None
        except (ValueError, IndexError) as e:
            self.logger.error(f"Failed to parse LLM response '{response}': {e}")
            return None
        return None