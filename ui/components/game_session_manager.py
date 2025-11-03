"""
Game Session Manager - Handles Streamlit session state management
Focused on coordinating between UI and GameManager
"""

import streamlit as st
from typing import Dict, Any
from backend.game.game_manager import GameManager
from ..ui_config import UIConfig


class GameSessionManager:
    """Manages game session state and GameManager coordination"""
    
    def __init__(self):
        self.config = UIConfig()
        self._initialize_session_state()
    
    def _initialize_session_state(self) -> None:
        """Initialize session state with GameManager"""
        if 'game_manager' not in st.session_state:
            st.session_state.game_manager = GameManager()
            st.session_state.game_manager.initialize_ai_player()
            st.session_state.game_id = 0
    
    @property
    def game_manager(self) -> GameManager:
        """Get current game manager instance"""
        return st.session_state.game_manager
    
    @property
    def game_state(self) -> Dict[str, Any]:
        """Get current game state"""
        return self.game_manager.get_game_state()
    
    @property
    def game_id(self) -> int:
        """Get current game ID for unique keys"""
        return st.session_state.game_id
    
    def reset_game(self) -> None:
        """Reset game and increment game ID"""
        self.game_manager.reset_game()
        st.session_state.game_id += 1
    
    def make_player_move(self, row: int, col: int) -> bool:
        """Execute player move through GameManager"""
        result = self.game_manager.make_move(row, col, self.config.PLAYER_X)
        if not result['success'] and 'message' in result:
            st.warning(result['message'])
        return result['success']
    
    def execute_ai_move(self) -> bool:
        """Execute AI move through GameManager"""
        result = self.game_manager.execute_ai_move()
        return result['success']