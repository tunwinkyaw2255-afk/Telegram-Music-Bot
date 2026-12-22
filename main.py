
import os
import asyncio
import logging

from pyrogram import Client, filters, idle
from pyrogram.types import BotCommand

logging.basicConfig(level=logging.INFO)

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_TOKEN = os.environ["BOT_TOKEN"]

app = Client(
    "MusicBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

COMMANDS = [
    BotCommand("start", "Start Music Bot"),
    BotCommand("play", "Play a song"),
    BotCommand("pause", "Pause music"),
    BotCommand("resume", "Resume music"),
    BotCommand("skip", "Skip song"),
    BotCommand("stop", "Stop music"),
    BotCommand("queue", "Show queue"),
    BotCommand("volume", "Set volume"),
    BotCommand("song", "Current song"),
    BotCommand("help", "Show commands"),
]

@app.on_message(filters.command("start"))
async def start(_, message):
    await message.reply_text(
        "🎵 Welcome to Music Bot!\n"
        "Use /play followed by a song name."
    )

@app.on_message(filters.command("help"))
async def help_command(_, message):
    await message.reply_text(
        "🎵 MUSIC BOT COMMANDS\n\n"
        "/play - Play song\n"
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
    await app.set_bot_commands(COMMANDS)

    logging.info("Music Bot is Online!")

    await idle()
    await app.stop()

if __name__ == "__main__":
    asyncio.run(main())
