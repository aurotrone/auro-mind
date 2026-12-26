class ToolError(Exception):
    """Raised when a tool encounters an error."""

    def __init__(self, message):
        self.message = message


class AuroMindError(Exception):
    """Base exception for all AuroMind errors"""


class TokenLimitExceeded(AuroMindError):
    """Exception raised when the token limit is exceeded"""
