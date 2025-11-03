import os
import json
import boto3
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv("../../TT.20251028.env")

class LLMClient:
    """AWS Bedrock client for Claude model interactions."""
    
    def __init__(self):
        """Initialize Bedrock client with AWS credentials."""
        self.bedrock = boto3.client(
            service_name='bedrock-runtime',
            region_name=os.getenv('AWS_REGION'),
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
        )
        self.model_id = os.getenv('MODEL_ID')
    
    def generate_response(self, prompt: str, **kwargs) -> str:
        """Generate a response from Claude using Bedrock."""
        try:
            body = json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": kwargs.get('max_tokens', 1000),
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            })
            
            response = self.bedrock.invoke_model(
                body=body,
                modelId=self.model_id,
                accept='application/json',
                contentType='application/json'
            )
            
            response_body = json.loads(response.get('body').read())
            return response_body['content'][0]['text']
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return "Sorry, I couldn't generate a response."
    
    def analyze_board(self, board_state: str) -> Dict[str, Any]:
        """Analyze the current board state using Claude."""
        prompt = f"Analyze this tic-tac-toe board and suggest the best move for O:\n{board_state}"
        analysis = self.generate_response(prompt)
        return {"analysis": analysis}
    
    def suggest_move(self, board_state: str, ai_symbol: str) -> str:
        """Get move suggestion from Claude with strategic thinking."""
        opponent_symbol = 'X' if ai_symbol == 'O' else 'O'

     
        # Create a more strategic and detailed prompt
        prompt = f"""You are an expert tic-tac-toe player playing as {ai_symbol}. Your opponent is {opponent_symbol}.

        CURRENT BOARD STATE:
        {board_state}

        CRITICAL RULE: NEVER let your opponent win! Always check for blocking moves first!

        MANDATORY ANALYSIS ORDER:
        1. IMMEDIATE WIN CHECK: Can I win RIGHT NOW with {ai_symbol}? If YES, play that move!
        2. CRITICAL BLOCK CHECK: Can my opponent win on their NEXT turn with {opponent_symbol}? If YES, I MUST block them!
        3. STRATEGIC MOVES: Only after checking win/block, consider other moves

        WINNING PATTERNS TO CHECK:
        - Rows: (0,0)-(0,1)-(0,2), (1,0)-(1,1)-(1,2), (2,0)-(2,1)-(2,2)
        - Columns: (0,0)-(1,0)-(2,0), (0,1)-(1,1)-(2,1), (0,2)-(1,2)-(2,2)  
        - Diagonals: (0,0)-(1,1)-(2,2), (0,2)-(1,1)-(2,0)

        STEP-BY-STEP ANALYSIS:
        1. Look at each winning pattern - do I have 2 {ai_symbol}s and 1 empty? → WIN IMMEDIATELY
        2. Look at each winning pattern - does opponent have 2 {opponent_symbol}s and 1 empty? → BLOCK IMMEDIATELY
        3. If no immediate win/block needed, prioritize: Center(1,1) → Corners → Sides

        BLOCKING EXAMPLES:
        - If opponent has X-X-. in any row/column/diagonal, play in the empty spot!
        - If opponent has X-.-X in any row/column/diagonal, play in the middle!
        - If opponent has .-X-X in any row/column/diagonal, play in the first spot!

        BOARD REFERENCE:
        Position (0,0) | Position (0,1) | Position (0,2)
        Position (1,0) | Position (1,1) | Position (1,2)  
        Position (2,0) | Position (2,1) | Position (2,2)

        REMEMBER: Missing a block = instant loss! Always check ALL winning patterns for opponent threats!

        After analyzing, respond with ONLY "row,col" coordinates (example: "1,2").
        No explanation, just the coordinates."""
        
        print("Requesting move suggestion from LLM...")
        response = self.generate_response(prompt, max_tokens=10)
        print(f"LLM response: {response}")
        return response
    def format_board_for_llm(self, board: list) -> str:
        """Format the board state into a string for LLM input."""
        formatted_rows = []
        for row in board:
            formatted_row = ' | '.join(cell if cell != ' ' else '.' for cell in row)
            formatted_rows.append(formatted_row)
        return '\n'.join(formatted_rows)