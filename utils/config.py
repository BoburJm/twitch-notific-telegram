import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for loading environment variables"""
    
    def __init__(self):
        self.telegram_bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.telegram_channel_id = os.getenv('TELEGRAM_CHANNEL_ID')
        self.telegram_chat_id = os.getenv('TELEGRAM_CHAT_ID')
        self.twitch_client_id = os.getenv('TWITCH_CLIENT_ID')
        self.twitch_client_secret = os.getenv('TWITCH_CLIENT_SECRET')
        self.twitch_streamer_login = os.getenv('TWITCH_STREAMER_LOGIN')
        
        self._validate_config()
    
    def _validate_config(self):
        """Validate that all required environment variables are set"""
        required_vars = [
            'telegram_bot_token', 'telegram_channel_id', 'telegram_chat_id',
            'twitch_streamer_login'
        ]
        
        missing_vars = [var for var in required_vars if not getattr(self, var)]
        
        if missing_vars:
            missing_upper = [var.upper() for var in missing_vars]
            raise ValueError(f"Missing required environment variables: {', '.join(missing_upper)}")

# Global config instance
config = Config()
