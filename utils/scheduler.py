import asyncio
import os
import httpx
from aiogram import Bot
from twitch.scraper import twitch_scraper
from twitch.state import stream_state
from bot.notifier import send_stream_notification
from utils.config import config
from datetime import datetime

class StreamScheduler:
    """Scheduler for periodic Twitch stream checks"""
    
    def __init__(self, bot: Bot, check_interval: int = 300):  # 5 minutes default
        self.bot = bot
        self.check_interval = check_interval
        self.is_running = False
    
    async def keep_alive(self):
        """Ping self to prevent Render from sleeping"""
        render_url = os.getenv('RENDER_EXTERNAL_URL')
        if render_url:
            try:
                async with httpx.AsyncClient() as client:
                    await client.get(render_url, timeout=10)
                print("💓 Keep-alive ping sent")
            except Exception as e:
                print(f"⚠️ Keep-alive failed: {e}")

    async def check_stream_status(self):
        """Check if streamer is live and send notification if needed"""
        try:
            print(f"🔍 Checking stream status for {config.twitch_streamer_login} at {datetime.now()}")
            
            is_live, stream_data = await twitch_scraper.is_stream_live(config.twitch_streamer_login)
            
            if stream_state.should_notify(is_live, stream_data):
                print(f"🚀 Sending notification - {config.twitch_streamer_login} just went live!")
                await send_stream_notification(self.bot, stream_data)
            elif is_live:
                print(f"✅ {config.twitch_streamer_login} is still live (no notification needed)")
            else:
                print(f"⚫ {config.twitch_streamer_login} is offline")
            
            # Keep alive ping every check
            await self.keep_alive()
                
        except Exception as e:
            print(f"❌ Error during stream check: {e}")
    
    async def start(self):
        """Start the periodic stream checking"""
        self.is_running = True
        print(f"🕐 Starting stream scheduler (checking every {self.check_interval} seconds)")
        
        while self.is_running:
            await self.check_stream_status()
            await asyncio.sleep(self.check_interval)
    
    def stop(self):
        """Stop the scheduler"""
        self.is_running = False
        print("🛑 Stream scheduler stopped")
