"""
Main application launcher for the Tech-Tac-Toe Challenge.
Run this file with: streamlit run app.py
"""
import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

from ui.streamlit_app import main

if __name__ == "__main__":
    main()