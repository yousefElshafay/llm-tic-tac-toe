"""
Game Controls Component - Handles game controls and statistics
Focused on user actions and game metrics display
"""

import streamlit as st
from typing import Dict, Any, Callable
from ..ui_config import UIConfig


class GameControls:
    """Handles game control buttons and statistics display"""
    
    def __init__(self, config: UIConfig):
        self.config = config
    
    def render(self, game_state: Dict[str, Any], 
              on_new_game: Callable[[], None]) -> None:
        """Render game controls and statistics"""
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if st.button("🔄 **New Game**", type="primary", use_container_width=True):
                on_new_game()
                st.rerun()
        
        with col2:
            st.metric("Moves Made", game_state['move_count'])
        
        with col3:
            status = "Finished" if game_state['game_over'] else (
                "Your Turn" if game_state['is_player_turn'] else "AI Turn"
            )
            st.metric("Game Status", status)