"""
Game Board Component - Handles 3x3 grid rendering only
Focused on board display and cell interactions
"""

import streamlit as st
from typing import Dict, Any, Callable
from ..ui_config import UIConfig


class GameBoard:
    """Handles game board rendering and cell interactions"""
    
    def __init__(self, config: UIConfig):
        self.config = config
    
    def render(self, game_state: Dict[str, Any], 
              on_cell_click: Callable[[int, int], None],
              game_id: int) -> None:
        """Render the complete 3x3 game board"""
        st.markdown("### 🎯  Game Board")
        
        for row in range(3):
            cols = st.columns(3, gap="small")
            for col in range(3):
                with cols[col]:
                    self._render_cell(row, col, game_state, on_cell_click, game_id)
    
    def _render_cell(self, row: int, col: int, game_state: Dict[str, Any], 
                    on_cell_click: Callable[[int, int], None], game_id: int) -> None:
        """Render individual cell with click handling"""
        cell_value = game_state['board_state'][row][col]
        cell_key = f"cell_{row}_{col}_{game_id}"
        
        if cell_value == self.config.EMPTY_CELL:
            self._render_empty_cell(row, col, cell_key, game_state, on_cell_click)
        else:
            self._render_occupied_cell(cell_value, cell_key)
    
    def _render_empty_cell(self, row: int, col: int, cell_key: str, 
                          game_state: Dict[str, Any], 
                          on_cell_click: Callable[[int, int], None]) -> None:
        """Render clickable empty cell"""
        can_click = (not game_state['game_over'] and 
                    game_state['is_player_turn'] and 
                    not game_state['is_ai_thinking'])
        
        if can_click:
            if st.button(self.config.EMPTY_EMOJI, key=cell_key, 
                        help=f"Place {self.config.PLAYER_X} at row {row+1}, col {col+1}", 
                        use_container_width=True):
                on_cell_click(row, col)
        else:
            st.button(self.config.EMPTY_EMOJI, key=cell_key, 
                     disabled=True, use_container_width=True)
    
    def _render_occupied_cell(self, cell_value: str, cell_key: str) -> None:
        """Render occupied cell with X or O"""
        display_value = self.config.X_EMOJI if cell_value == self.config.PLAYER_X else self.config.O_EMOJI
        st.button(display_value, key=cell_key, disabled=True, use_container_width=True)