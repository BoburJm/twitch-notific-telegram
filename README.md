# Twitch Telegram Notification Bot

A Python bot that monitors Twitch streamers and sends Russian notifications to Telegram channels and chats when they go live.

## Features

- 🔔 Real-time notifications when streamers go live
- 🇷🇺 Russian language messages with clickable buttons
- 📱 Sends to both Telegram channels and group chats
- 🖼️ Includes stream thumbnails, titles, and viewer counts
- 🚫 Prevents duplicate notifications
- ⚡ No API credentials needed - uses web scraping
- 🕐 Checks every 5 minutes

## Setup

### 1. Install Dependencies

```cmd
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the example environment file:
```cmd
copy .env.example .env
```

Edit `.env` with your credentials:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHANNEL_ID=@your_channel_username_or_id
TELEGRAM_CHAT_ID=-1001234567890
TWITCH_STREAMER_LOGIN=streamer_username
```

### 3. Getting Required Credentials

#### Telegram Bot Token
1. Message [@BotFather](https://t.me/BotFather) on Telegram
2. Use `/newbot` command
3. Follow instructions to create your bot
4. Copy the bot token

#### Telegram Channel/Chat IDs
- **Channel**: Use `@username` format or numerical ID
- **Chat**: Use numerical ID (starts with `-100`)
- **Tip**: Forward a message from the chat to [@userinfobot](https://t.me/userinfobot) to get the ID

### 4. Run the Bot

```cmd
py main.py
```

## Usage

The bot runs continuously and automatically checks for stream status every 5 minutes.

### Available Commands

- `/status` - Check current stream status
- `/help` - Show available commands

### Notification Format

When a stream goes live, the bot sends:
```
🔴 **streamer_name** is now LIVE!

**Stream Title Here**

🎮 Playing: Game Name
👥 Viewers: 1,234

🔗 Watch now: https://twitch.tv/streamer_name
```

## Project Structure

```
twitch_bot/
├── main.py              # Entry point
├── bot/
│   ├── __init__.py
│   ├── handlers.py      # Telegram command handlers
│   └── notifier.py      # Notification sender
├── twitch/
│   ├── __init__.py
│   ├── api.py          # Twitch API client
│   └── state.py        # Stream state manager
├── utils/
│   ├── config.py       # Configuration loader
│   └── scheduler.py    # Periodic checker
├── .env                # Environment variables
├── requirements.txt    # Dependencies
└── README.md          # This file
```

## Deployment

### Railway
1. Connect your GitHub repo
2. Add environment variables in Railway dashboard
3. Deploy automatically

### Render
1. Create new Web Service
2. Connect repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python main.py`
5. Add environment variables

### Heroku
```cmd
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
heroku config:set TELEGRAM_BOT_TOKEN=your_token
# ... set other env vars
git push heroku main
```

## Troubleshooting

### Common Issues

1. **"Missing required environment variables"**
   - Check your `.env` file exists and has all required variables

2. **"Unauthorized" errors**
   - Verify your bot token is correct
   - Ensure bot is added to channel/chat with admin permissions

3. **"Stream not detected"**
   - Verify streamer username is correct (case-sensitive)
   - Check Twitch API credentials

4. **Notifications not sending**
   - Verify channel/chat IDs are correct
   - Ensure bot has permission to send messages and photos

### Debug Mode

Add logging to see detailed information:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## API Rate Limits

- Twitch API: 800 requests per minute
- Telegram Bot API: 30 messages per second
- Bot checks every 5 minutes by default (safe for rate limits)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request
