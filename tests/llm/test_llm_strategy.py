import sys
import os

# Add the project root directory to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, project_root)

from backend.game.game_manager import GameManager
from backend.ai.llm_client import LLMClient
from backend.utils.Logger import Logger

def test_llm_game():
    """Test a game with LLM AI using GameManager."""
    logger = Logger("GameTest")
    
    # Initialize game manager
    game_manager = GameManager()
    
    # Initialize LLM client and AI player
    llm_client = LLMClient()
    game_manager.initialize_ai_player(llm_client)
    
    logger.info("Starting LLM vs Human test game with GameManager")
    
    # Reset game to ensure clean state
    game_manager.reset_game()
    
    moves = 0
    max_moves = 9
    
    while not game_manager.is_game_over() and moves < max_moves:
        logger.info(f"\n--- Move {moves + 1} ---")
        
        game_state = game_manager.get_game_state()
        current_player = game_state['current_player']
        logger.info(f"Current player: {current_player}")

        # Print current board
        board = game_state['board_state']
        board_display = format_board_for_display(board)
        logger.info(f"Current board:\n{board_display}")
        
        if current_player == 'X':
            # Human move (simulated for testing)
            logger.info("Simulating human move...")
            
            # Find first empty cell and make a move
            empty_cells = game_manager.get_empty_cells()
            if empty_cells:
                row, col = empty_cells[0]  # Take first available spot
                result = game_manager.make_move(row, col)
                
                if result['success']:
                    logger.info(f"Human played at ({row}, {col})")
                else:
                    logger.error(f"Human move failed: {result['message']}")
            
        else:
            # AI move
            logger.info("AI is thinking...")
            result = game_manager.execute_ai_move()
            
            if result['success']:
                logger.info("AI made its move")
                # Find where AI played by comparing board states
                new_board = result['game_state']['board_state']
                ai_move = find_last_move(board, new_board, 'O')
                if ai_move:
                    logger.info(f"AI played at {ai_move}")
            else:
                logger.error(f"AI move failed: {result['message']}")
        
        moves += 1
    
    # Final result
    logger.info(f"\n--- Game Over ---")
    final_state = game_manager.get_game_state()
    final_board_display = format_board_for_display(final_state['board_state'])
    logger.info(f"Final board:\n{final_board_display}")
    
    winner = game_manager.get_winner()
    if winner:
        logger.info(f"Winner: {winner}")
    else:
        logger.info("Game ended in a tie")

def format_board_for_display(board):
    """Format the board for display in logs."""
    display = "   0   1   2\n"
    for i, row in enumerate(board):
        row_str = f"{i}  "
        for j, cell in enumerate(row):
            symbol = cell if cell != ' ' else '.'
            row_str += f"{symbol}"
            if j < 2:
                row_str += " | "
        display += row_str + "\n"
        if i < 2:
            display += "  -----------\n"
    return display

def find_last_move(old_board, new_board, player_symbol):
    """Find where the last move was made by comparing boards."""
    for i in range(3):
        for j in range(3):
            if old_board[i][j] != new_board[i][j] and new_board[i][j] == player_symbol:
                return (i, j)
    return None

if __name__ == "__main__":
    test_llm_game()