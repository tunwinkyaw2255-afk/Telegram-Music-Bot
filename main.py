
import os
import asyncio
import logging

from pyrogram import Client, filters, idle
from pyrogram.types import BotCommand
from pytgcalls import PyTgCalls

logging.basicConfig(level=logging.INFO)

API_ID = int(os.environ[38214597])
API_HASH = os.environ[02de98b52b764e3161e1e30b34391e50]
BOT_TOKEN = os.environ[9146145885:AAHpFUPDZUnCv1osrEsDKimsMN3N6fUOpoM]

app = Client(
    "MusicBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

calls = PyTgCalls(app)

@app.on_message(filters.command("start"))
async def start(_, message):
    await message.reply_text(
        "🎵 Music Bot Online!\n\n"
        "Use /play song name"
    )

@app.on_message(filters.command("help"))
async def help_command(_, message):
    await message.reply_text(
        "🎵 MUSIC COMMANDS\n\n"
        "/play - Play music\n"
        "/pause - Pause\n"
        "/resume - Resume\n"
        "/skip - Skip\n"
        "/stop - Stop\n"
        "/queue - Queue\n"
        "/volume - Volume\n"
        "/song - Current song"
    )

async def main():
    await app.start()
    await calls.start()

    commands = [
        BotCommand("start", "Start bot"),
        BotCommand("play", "Play music"),
        BotCommand("pause", "Pause music"),
        BotCommand("resume", "Resume music"),
        BotCommand("skip", "Skip song"),
        BotCommand("stop", "Stop music"),
        BotCommand("queue", "Show queue"),
        BotCommand("volume", "Set volume"),
        BotCommand("song", "Current song"),
        BotCommand("help", "Help"),
    ]

    await app.set_bot_commands(commands)

    print("🎵 Music Bot Started!")

    await idle()

    await calls.stop()
    await app.stop()

if __name__ == "__main__":
    asyncio.run(main())
