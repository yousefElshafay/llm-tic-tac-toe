"""
Main game page orchestrator that handles all UI component coordination.
"""

import streamlit as st
from ui.components.page_layout import PageLayout
from ui.game_ui_orchestrator import GameUI
from ui.components.sidebar import Sidebar


class GamePage:
    """
    Main game page that orchestrates all UI components.
    Handles initialization and rendering flow for the Tic-Tac-Toe game.
    """
    
    def __init__(self):
        """Initialize all UI components"""
        self.page_layout = PageLayout()
        self.game_ui = GameUI()
        self.sidebar = Sidebar()
    
    def render(self):
        """Render the complete game page"""
        # Configure page
        self.page_layout.configure_page()
        
        # Render header
        self.page_layout.render_header()
        
        # Render sidebar
        self.sidebar.render(self.game_ui.game_state)
        
        # Main game area
        self._render_main_content()
        
        # Render footer
        self.page_layout.render_footer()
    
    def _render_main_content(self):
        """Render the main game content area"""
        self.game_ui.render_game_status()
        st.divider()
        self.game_ui.render_board()
        st.divider()
        self.game_ui.render_game_controls()