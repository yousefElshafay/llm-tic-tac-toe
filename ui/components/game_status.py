"""
Game Status Component - Handles status messages and AI turn display
Focused on communicating current game state to user
"""

import streamlit as st
import time
from typing import Dict, Any, Callable
from ..ui_config import UIConfig


class GameStatus:
    """Handles game status display and AI turn communication"""
    
    def __init__(self, config: UIConfig):
        self.config = config
    
    def render(self, game_state: Dict[str, Any], 
              on_ai_move: Callable[[], bool]) -> None:
        """Display current game status"""
        if game_state['game_over']:
            self._render_game_over(game_state['winner'])
        elif game_state['is_player_turn']:
            st.info("🔴 **Your Turn** - Click an empty cell to place X")
        elif game_state['is_ai_turn']:
            self._handle_ai_turn(on_ai_move)
    
    def _render_game_over(self, winner: str) -> None:
        """Display game over message"""
        messages = {
            "Draw": ("🤝 **Game Draw!** Well played!", "success"),
            self.config.PLAYER_X: ("🎉 **You Win!** Congratulations!", "success"),
            self.config.PLAYER_O: ("🤖 **AI Wins!** Better luck next time!", "error")
        }
        
        message, msg_type = messages.get(winner, ("Game Over", "info"))
        getattr(st, msg_type)(message)
    
    def _handle_ai_turn(self, on_ai_move: Callable[[], bool]) -> None:
        """Handle AI turn with spinner and delay"""
        if 'ai_processing' not in st.session_state:
            st.session_state.ai_processing = True
            
            with st.spinner("🤖 AI is thinking..."):
                time.sleep(self.config.AI_THINKING_DELAY)
                if on_ai_move():
                    del st.session_state.ai_processing
                    st.rerun()
        else:
            st.info("🤖 **AI Turn** - Processing move...")