"""
Game UI Controller - Handles all Streamlit UI interactions
Separated from main app for better organization and testability
"""

import streamlit as st
import time
from typing import Dict, Any
from backend.game.game_manager import GameManager
from ui.ui_config import UIConfig


class GameUI:
    """Main UI controller for the Tic-Tac-Toe game"""
    
    def __init__(self):
        self.config = UIConfig()
        self._initialize_session_state()
    
    def _initialize_session_state(self) -> None:
        """Initialize session state with GameManager instance"""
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
    
    def reset_game(self) -> None:
        """Reset the game to initial state"""
        if 'game_manager' in st.session_state:
            self.game_manager.reset_game()
            st.session_state.game_id += 1
    
    def make_human_move(self, row: int, col: int) -> bool:
        """Make a human move using GameManager"""
        result = self.game_manager.make_move(row, col, self.config.PLAYER_X)
        if not result['success'] and 'message' in result:
            st.warning(result['message'])
        return result['success']
    
    def _get_cell_key(self, row: int, col: int, key_suffix: str = "") -> str:
        """Generate unique cell key"""
        game_id = st.session_state.game_id
        return f"cell_{row}_{col}_{game_id}_{key_suffix}"
    
    def render_cell(self, row: int, col: int, key_suffix: str = "") -> None:
        """Render a single cell of the game board"""
        game_state = self.game_state
        cell_value = game_state['board_state'][row][col]
        cell_key = self._get_cell_key(row, col, key_suffix)
        
        if cell_value == self.config.EMPTY_CELL:
            self._render_empty_cell(row, col, cell_key, game_state)
        else:
            self._render_occupied_cell(cell_value, cell_key)
    
    def _render_empty_cell(self, row: int, col: int, cell_key: str, game_state: Dict) -> None:
        """Render clickable empty cell"""
        can_click = (not game_state['game_over'] and 
                    game_state['is_player_turn'] and 
                    not game_state['is_ai_thinking'])
        
        if can_click:
            if st.button(self.config.EMPTY_EMOJI, key=cell_key, 
                        help=f"Place {self.config.PLAYER_X} here", 
                        use_container_width=True):
                if self.make_human_move(row, col):
                    st.rerun()
        else:
            st.button(self.config.EMPTY_EMOJI, key=cell_key, 
                     disabled=True, use_container_width=True)
    
    def _render_occupied_cell(self, cell_value: str, cell_key: str) -> None:
        """Render occupied cell with X or O"""
        display_value = self.config.X_EMOJI if cell_value == self.config.PLAYER_X else self.config.O_EMOJI
        st.button(display_value, key=cell_key, disabled=True, use_container_width=True)
    
    def render_board(self) -> None:
        """Render the complete game board"""
        st.markdown("### 🎯 Game Board")
        
        for row in range(3):
            cols = st.columns(3, gap="small")
            for col in range(3):
                with cols[col]:
                    self.render_cell(row, col, f"r{row}c{col}")
    
    def render_game_status(self) -> None:
        """Display current game status and handle AI moves"""
        game_state = self.game_state
        
        if game_state['game_over']:
            self._render_game_over_status(game_state['winner'])
        elif game_state['is_player_turn']:
            st.info("🔴 **Your Turn** - Click an empty cell to place X")
        elif game_state['is_ai_turn']:
            self._handle_ai_turn(game_state)
    
    def _render_game_over_status(self, winner: str) -> None:
        """Display game over message based on winner"""
        if winner == "Draw":
            st.success("🤝 **Game Draw!** Well played!")
        elif winner == self.config.PLAYER_X:
            st.success("🎉 **You Win!** Congratulations!")
        elif winner == self.config.PLAYER_O:
            st.error("🤖 **AI Wins!** Better luck next time!")
    
    def _handle_ai_turn(self, game_state: Dict) -> None:
        """Handle AI turn with proper UX"""
        if game_state['game_state_enum'] != self.game_manager.get_ai_thinking_state():
            with st.spinner("🤖 AI is thinking..."):
                time.sleep(self.config.AI_THINKING_DELAY)
                result = self.game_manager.execute_ai_move()
                if result['success']:
                    st.rerun()
        else:
            st.info("🤖 **AI Turn** - AI is making a move...")
    
    def render_game_controls(self) -> None:
        """Render game control buttons and statistics"""
        game_state = self.game_state
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if st.button("🔄 **New Game**", type="primary", use_container_width=True):
                self.reset_game()
                st.rerun()
        
        with col2:
            moves_made = game_state['move_count']
            st.metric("Moves Made", moves_made)
        
        with col3:
            if game_state['game_over']:
                st.metric("Game Status", "Finished")
            else:
                current_turn = "Your Turn" if game_state['is_player_turn'] else "AI Turn"
                st.metric("Current Turn", current_turn)