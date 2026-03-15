"""
Main entry point for Open Claw
"""
import logging
import sys

from openclaw import OpenClawBot

def main():
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('openclaw.log')
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("Starting Open Claw bot...")
    
    try:
        # Create and run bot
        bot = OpenClawBot()
        bot.run()
    except KeyboardInterrupt:
        logger.info("Shutting down bot...")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()