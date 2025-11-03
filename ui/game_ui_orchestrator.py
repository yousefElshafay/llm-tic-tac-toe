"""
Game UI Orchestrator - Coordinates all game UI components
Focused on orchestrating between UI components and session management
This is the main UI controller that lives at the root UI level
"""

import streamlit as st
from .components.game_session_manager import GameSessionManager
from .components.game_board import GameBoard
from .components.game_status import GameStatus
from .components.game_controls import GameControls
from .ui_config import UIConfig


class GameUI:
    """Main UI orchestrator - coordinates all game UI components"""
    
    def __init__(self):
        self.config = UIConfig()
        self.session_manager = GameSessionManager()
        self.board = GameBoard(self.config)
        self.status = GameStatus(self.config)
        self.controls = GameControls(self.config)
    
    @property
    def game_state(self):
        """Expose game state for sidebar"""
        return self.session_manager.game_state
    
    def render_game_status(self) -> None:
        """Render game status component"""
        self.status.render(
            self.session_manager.game_state,
            self.session_manager.execute_ai_move
        )
    
    def render_board(self) -> None:
        """Render game board component"""
        def handle_cell_click(row: int, col: int) -> None:
            if self.session_manager.make_player_move(row, col):
                st.rerun()
        
        self.board.render(
            self.session_manager.game_state,
            handle_cell_click,
            self.session_manager.game_id
        )
    
    def render_game_controls(self) -> None:
        """Render game controls component"""
        self.controls.render(
            self.session_manager.game_state,
            self.session_manager.reset_game
        )