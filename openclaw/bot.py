"""
Open Claw Telegram Bot - Main Bot Module
"""
import logging
import os
from typing import Optional

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from .config import BotConfig
from .monitoring import HealthCheck, ResourceMonitor
from .safety import RateLimiter, SafetyGuard

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class OpenClawBot:
    def __init__(self):
        # Load environment variables
        load_dotenv()
        
        # Initialize configuration
        self.config = BotConfig()
        
        # Initialize safety components
        self.safety_guard = SafetyGuard()
        self.rate_limiter = RateLimiter()
        
        # Initialize monitoring
        self.health_check = HealthCheck()
        self.resource_monitor = ResourceMonitor()
        
        # Initialize bot application
        self.app: Optional[Application] = None

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /start command"""
        await self.rate_limiter.check(update.effective_user.id)
        await update.message.reply_text(
            "Welcome to Open Claw! I'm here to help you with various tasks."
        )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /help command"""
        await self.rate_limiter.check(update.effective_user.id)
        help_text = """
Available commands:
/start - Start the bot
/help - Show this help message
/health - Check bot health status
        """
        await update.message.reply_text(help_text)

    async def health_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /health command"""
        await self.rate_limiter.check(update.effective_user.id)
        health_status = await self.health_check.get_status()
        await update.message.reply_text(f"Bot health status:\n{health_status}")

    def setup(self) -> None:
        """Set up the bot with all necessary handlers"""
        self.app = Application.builder().token(self.config.telegram_token).build()

        # Add command handlers
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("health", self.health_command))

        # Add error handler
        self.app.add_error_handler(self.safety_guard.error_handler)

        # Start monitoring
        self.resource_monitor.start()
        self.health_check.start()

    async def shutdown(self) -> None:
        """Gracefully shutdown the bot"""
        if self.app:
            await self.app.shutdown()
        self.resource_monitor.stop()
        self.health_check.stop()
        logger.info("Bot has been shut down gracefully")

    def run(self) -> None:
        """Run the bot"""
        try:
            self.setup()
            logger.info("Bot is starting...")
            self.app.run_polling(allowed_updates=Update.ALL_TYPES)
        except Exception as e:
            logger.error(f"Error running bot: {e}")
            raise
        finally:
            import asyncio
            asyncio.run(self.shutdown())