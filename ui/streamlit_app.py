"""
Streamlit application entry point for the Tic-Tac-Toe game.
Simplified to bootstrap the main game page.
"""

import os
import sys
from ui.pages.game_page import GamePage

# Add parent directory to Python path for imports
if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))



def main():
    """Main Streamlit application entry point"""
    game_page = GamePage()
    game_page.render()

if __name__ == "__main__":
    main()