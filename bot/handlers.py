from aiogram import Router, types
from aiogram.filters import Command
from twitch.state import stream_state
from utils.config import config

router = Router()

@router.message(Command("status"))
async def status_command(message: types.Message):
    """Show current stream status"""
    status = stream_state.get_current_status()
    
    if status['is_live']:
        response = (
            f"🔴 *{config.twitch_streamer_login}* сейчас в эфире!\n\n"
            f"Стрим начался: {status['last_notification']}\n"
        )
        if status['current_stream']:
            response += f"Название: {status['current_stream']['title']}\n"
            response += f"Игра: {status['current_stream']['game_name']}\n"
            response += f"Зрителей: {status['current_stream']['viewer_count']}"
    else:
        response = f"⚫ *{config.twitch_streamer_login}* сейчас не в эфире."
    
    await message.answer(response, parse_mode="Markdown")

@router.message(Command("help"))
async def help_command(message: types.Message):
    """Show available commands"""
    help_text = (
        "🤖 *Бот уведомлений Twitch*\n\n"
        "Доступные команды:\n"
        "/status - Проверить статус стрима\n"
        "/help - Показать это сообщение\n\n"
        f"Отслеживаем: *{config.twitch_streamer_login}*\n"
        "Уведомления отправляются автоматически когда стример начинает стрим!"
    )
    await message.answer(help_text, parse_mode="Markdown")

@router.message(Command("start"))
async def help_command(message: types.Message):
    """Show available commands"""
    help_text = (
        "🤖 *Бот уведомлений Twitch*\n\n"
        "/help - Помощь\n\n"
        f"Отслеживаем: *{config.twitch_streamer_login}*\n"
        "Уведомления отправляются автоматически когда стример начинает стрим!"
    )
    await message.answer(help_text, parse_mode="Markdown")