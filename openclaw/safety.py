"""
Safety and security features for Open Claw
"""
import logging
import time
from collections import defaultdict
from typing import Dict, Tuple

from telegram import Update
from telegram.ext import ContextTypes

from .config import BotConfig

logger = logging.getLogger(__name__)

class RateLimiter:
    """Rate limiting implementation to prevent abuse"""
    
    def __init__(self):
        self.config = BotConfig()
        self.user_messages: Dict[int, list[float]] = defaultdict(list)
    
    async def check(self, user_id: int) -> bool:
        """
        Check if user has exceeded rate limits
        
        Args:
            user_id: Telegram user ID
            
        Returns:
            bool: True if within limits, False if exceeded
            
        Raises:
            RateLimitExceeded: If user has exceeded rate limits
        """
        current_time = time.time()
        user_times = self.user_messages[user_id]
        
        # Remove messages outside the current window
        window_start = current_time - self.config.rate_limit_period
        user_times = [t for t in user_times if t > window_start]
        
        # Update user messages
        self.user_messages[user_id] = user_times
        
        # Check if limit exceeded
        if len(user_times) >= self.config.rate_limit_messages:
            logger.warning(f"Rate limit exceeded for user {user_id}")
            raise RateLimitExceeded(
                f"Please wait {self.config.rate_limit_period} seconds before sending more messages"
            )
        
        # Add current message
        self.user_messages[user_id].append(current_time)
        return True

class SafetyGuard:
    """Core safety features and error handling"""
    
    def __init__(self):
        self.config = BotConfig()
    
    def validate_message(self, message: str) -> bool:
        """
        Validate message content for safety
        
        Args:
            message: Message text to validate
            
        Returns:
            bool: True if safe, False if rejected
        """
        if len(message) > self.config.max_message_length:
            logger.warning(f"Message exceeded length limit: {len(message)} chars")
            return False
            
        # Add additional content validation as needed
        return True
    
    async def error_handler(
        self,
        update: Update,
        context: ContextTypes.DEFAULT_TYPE
    ) -> None:
        """Handle errors in bot updates"""
        logger.error(
            f"Error handling update {update}",
            exc_info=context.error
        )
        
        # Notify user of error
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "Sorry, an error occurred while processing your request."
            )

class RateLimitExceeded(Exception):
    """Raised when a user exceeds rate limits"""
    pass