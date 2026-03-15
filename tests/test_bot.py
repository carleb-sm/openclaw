"""
Tests for Open Claw bot functionality
"""
import os
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

from telegram import Update
from telegram.ext import ContextTypes

from openclaw import OpenClawBot, SafetyGuard

class TestOpenClawBot(unittest.TestCase):
    def setUp(self):
        """Set up test environment"""
        # Mock environment variables
        os.environ["TELEGRAM_TOKEN"] = "test_token"
        self.bot = OpenClawBot()
    
    @patch("telegram.ext.Application")
    async def test_start_command(self, mock_app):
        """Test the /start command"""
        # Mock update and context
        update = MagicMock(spec=Update)
        context = MagicMock(spec=ContextTypes.DEFAULT_TYPE)
        
        # Mock message
        update.message.reply_text = AsyncMock()
        update.effective_user.id = 12345
        
        # Execute command
        await self.bot.start_command(update, context)
        
        # Verify response
        update.message.reply_text.assert_called_once()
        
    @patch("telegram.ext.Application")
    async def test_health_command(self, mock_app):
        """Test the /health command"""
        update = MagicMock(spec=Update)
        context = MagicMock(spec=ContextTypes.DEFAULT_TYPE)
        
        update.message.reply_text = AsyncMock()
        update.effective_user.id = 12345
        
        await self.bot.health_command(update, context)
        update.message.reply_text.assert_called_once()

class TestSafetyGuard(unittest.TestCase):
    def setUp(self):
        """Set up test environment"""
        self.safety = SafetyGuard()
    
    def test_validate_message(self):
        """Test message validation"""
        # Test valid message
        self.assertTrue(
            self.safety.validate_message("Hello, world!")
        )
        
        # Test message too long
        long_message = "x" * 5000
        self.assertFalse(
            self.safety.validate_message(long_message)
        )

if __name__ == "__main__":
    unittest.main()