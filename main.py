import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from utils.config import config
from utils.scheduler import StreamScheduler
from bot.handlers import router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Get port from environment (required by Render)
PORT = int(os.environ.get('PORT', 8000))

async def main():
    """Main function to run the bot"""
    try:
        # Initialize bot and dispatcher
        bot = Bot(
            token=config.telegram_bot_token,
            default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
        )
        dp = Dispatcher()
        
        # Include handlers
        dp.include_router(router)
        
        # Initialize scheduler
        scheduler = StreamScheduler(bot, check_interval=300)  # 5 minutes
        
        # Start scheduler in background
        scheduler_task = asyncio.create_task(scheduler.start())
        
        logger.info("🚀 Starting Twitch notification bot...")
        logger.info(f"📺 Monitoring streamer: {config.twitch_streamer_login}")
        logger.info(f"📢 Channel ID: {config.telegram_channel_id}")
        logger.info(f"💬 Chat ID: {config.telegram_chat_id}")
        
        # For Render: Start a simple HTTP server alongside the bot
        from aiohttp import web, web_runner
        
        async def health_check(request):
            return web.Response(text="Bot is running!")
        
        app = web.Application()
        app.router.add_get('/', health_check)
        
        runner = web_runner.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, '0.0.0.0', PORT)
        await site.start()
        
        logger.info(f"🌐 HTTP server started on port {PORT}")
        
        # Start polling
        try:
            await dp.start_polling(bot)
        finally:
            # Cleanup
            scheduler.stop()
            scheduler_task.cancel()
            try:
                await scheduler_task
            except asyncio.CancelledError:
                pass
            await runner.cleanup()
            await bot.session.close()
            
    except Exception as e:
        logger.error(f"❌ Error starting bot: {e}")
        raise

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("🛑 Bot stopped by user")
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
