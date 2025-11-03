import datetime
from typing import Any


class Logger:
    """
    A simple logger class that prints messages to the terminal with different log levels.
    """
    
    def __init__(self, name: str = "Logger"):
        """
        Initialize the logger with an optional name.
        
        Args:
            name (str): Name of the logger instance
        """
        self.name = name
    
    def _format_message(self, level: str, message: Any) -> str:
        """
        Format a log message with timestamp, level, and logger name.
        
        Args:
            level (str): Log level (INFO, WARNING, ERROR)
            message (Any): Message to log
            
        Returns:
            str: Formatted log message
        """
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"[{timestamp}] [{level}] [{self.name}] {message}"
    
    def info(self, message: Any) -> None:
        """
        Log an informational message.
        
        Args:
            message (Any): Message to log
        """
        formatted_message = self._format_message("INFO", message)
        print(f"\033[32m{formatted_message}\033[0m")  # Green text
    
    def warning(self, message: Any) -> None:
        """
        Log a warning message.
        
        Args:
            message (Any): Message to log
        """
        formatted_message = self._format_message("WARNING", message)
        print(f"\033[33m{formatted_message}\033[0m")  # Yellow text
    
    def error(self, message: Any) -> None:
        """
        Log an error message.
        
        Args:
            message (Any): Message to log
        """
        formatted_message = self._format_message("ERROR", message)
        print(f"\033[31m{formatted_message}\033[0m")  # Red text


# Create a default logger instance for convenience
default_logger = Logger("DefaultLogger")

# Convenience functions for quick logging
def log_info(message: Any) -> None:
    """Log an info message using the default logger."""
    default_logger.info(message)

def log_warning(message: Any) -> None:
    """Log a warning message using the default logger."""
    default_logger.warning(message)

def log_error(message: Any) -> None:
    """Log an error message using the default logger."""
    default_logger.error(message)


# Example usage
if __name__ == "__main__":
    # Using the Logger class
    logger = Logger("GameLogger")
    logger.info("Game started successfully")
    logger.warning("Player took longer than expected")
    logger.error("Invalid move attempted")
    
    print()  # Empty line for separation
    
    # Using convenience functions
    log_info("This is an info message")
    log_warning("This is a warning message")
    log_error("This is an error message")
