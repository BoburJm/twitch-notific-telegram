import asyncio
from aiogram import Bot
from aiogram.types import InputFile, InlineKeyboardMarkup, InlineKeyboardButton
from typing import Dict
from utils.config import config
import httpx

async def send_stream_notification(bot: Bot, stream_data: Dict) -> None:
    """
    Send stream notification to both Telegram channel and chat
    """
    # Russian notification message
    message = (
        f"🔴 *{config.twitch_streamer_login}* сейчас в эфире!\n\n"
        f"*{stream_data['title']}*\n\n"
        f"🎮 Играет в: {stream_data['game_name']}\n"
        f"👥 Зрителей: {stream_data['viewer_count']}\n\n"
        f"🔗 Смотреть: {stream_data['stream_url']}"
    )
    
    # Inline keyboard with buttons
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎮 Смотреть стрим", 
                url=stream_data['stream_url']
            )
        ],
        [
            InlineKeyboardButton(
                text="📺 Канал на Twitch", 
                url=f"https://twitch.tv/{config.twitch_streamer_login}"
            ),
            InlineKeyboardButton(
                text="💬 Чат стрима", 
                url=f"https://twitch.tv/popout/{config.twitch_streamer_login}/chat"
            )
        ]
    ])
    
    try:
        # Download thumbnail image
        async with httpx.AsyncClient() as client:
            thumbnail_response = await client.get(stream_data['thumbnail_url'])
            thumbnail_response.raise_for_status()
            thumbnail_data = thumbnail_response.content
        
        # Send to channel
        if config.telegram_channel_id:
            try:
                await bot.send_photo(
                    chat_id=config.telegram_channel_id,
                    photo=InputFile.from_buffer(thumbnail_data, filename="thumbnail.jpg"),
                    caption=message,
                    parse_mode="Markdown",
                    reply_markup=keyboard
                )
                print(f"✅ Notification sent to channel: {config.telegram_channel_id}")
            except Exception as e:
                print(f"❌ Failed to send to channel: {e}")
        
        # Send to chat
        if config.telegram_chat_id:
            try:
                await bot.send_photo(
                    chat_id=config.telegram_chat_id,
                    photo=InputFile.from_buffer(thumbnail_data, filename="thumbnail.jpg"),
                    caption=message,
                    parse_mode="Markdown",
                    reply_markup=keyboard
                )
                print(f"✅ Notification sent to chat: {config.telegram_chat_id}")
            except Exception as e:
                print(f"❌ Failed to send to chat: {e}")
                
    except Exception as e:
        print(f"❌ Error sending notification: {e}")
        # Fallback: send text-only message
        try:
            if config.telegram_channel_id:
                await bot.send_message(
                    chat_id=config.telegram_channel_id,
                    text=message,
                    parse_mode="Markdown",
                    reply_markup=keyboard
                )
            if config.telegram_chat_id:
                await bot.send_message(
                    chat_id=config.telegram_chat_id,
                    text=message,
                    parse_mode="Markdown",
                    reply_markup=keyboard
                )
        except Exception as fallback_error:
            print(f"❌ Fallback message also failed: {fallback_error}")
