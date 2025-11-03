"""
Sidebar UI component for game information and rules
Separated for better organization and reusability
"""

import streamlit as st
from typing import Dict, Any
from ..ui_config import UIConfig


class Sidebar:
    """Handles sidebar rendering with rules, stats, and tips"""
    
    def __init__(self):
        self.config = UIConfig()
    
    def render(self, game_state: Dict[str, Any]) -> None:
        """Render complete sidebar with all sections"""
        with st.sidebar:
            self._render_game_rules()
            self._render_game_stats(game_state)
            self._render_game_tips()
    
    def _render_game_rules(self) -> None:
        """Render game rules section"""
        st.header("📋 Game Rules")
        st.markdown("""
        **Objective:** Get 3 in a row!
        
        **How to Win:**
        - 3 X's or O's in a row
        - Horizontally, vertically, or diagonally
        
        **Players:**
        - You: ❌ (X) - Red
        - AI: ⭕ (O) - Blue
        
        **Turn Order:**
        - You always go first
        - Click any empty cell to move
        - AI responds automatically
        """)
    
    def _render_game_stats(self, game_state: Dict[str, Any]) -> None:
        """Render game statistics section"""
        st.header("🎮 Game Stats")
        if game_state['move_count'] > 0:
            progress = (game_state['move_count'] / 9) * 100
            st.progress(progress / 100, text=f"Board: {progress:.0f}% filled")
    
    def _render_game_tips(self) -> None:
        """Render strategy tips section"""
        st.header("💡 Tips")
        st.markdown("""
        - **Corner Strategy:** Start with corners
        - **Block Opponent:** Watch for AI's winning moves
        - **Center Control:** Middle cell is powerful
        - **Fork Creation:** Try to create multiple winning threats
        """)