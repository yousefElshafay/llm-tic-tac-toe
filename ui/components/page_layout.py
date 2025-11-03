"""
Page layout and configuration management
Handles Streamlit page setup and general layout components
"""

import streamlit as st
from ..ui_config import UIConfig


class PageLayout:
    """Handles page configuration and layout components"""
    
    def __init__(self):
        self.config = UIConfig()
    
    def configure_page(self) -> None:
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title=self.config.PAGE_TITLE,
            page_icon=self.config.PAGE_ICON,
            layout=self.config.LAYOUT,
            initial_sidebar_state=self.config.SIDEBAR_STATE
        )
    
    def render_header(self) -> None:
        """Render application header"""
        st.title("🎮 Tic-Tac-Toe Challenge")
        st.markdown("**AI-Powered Tic-Tac-Toe Game** | *Built for Deloitte Tech Challenge*")
    
    def render_footer(self) -> None:
        """Render application footer"""
        st.markdown("---")
        st.markdown(
            "*Developed with ❤️ using Streamlit | Following separation of concerns and single responsibility principles*",
            help="This application demonstrates proper architecture with GameManager handling game logic and UI handling display only"
        )