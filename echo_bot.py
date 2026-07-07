"""
Milestone 1: Telegram echo bot.

The point of this file isn't the echoing — it's to prove the control channel works.
Every future skill will send its drafts and approval prompts through this same Telegram
bot, so if messages flow both directions here, the foundation for the whole
human-in-the-loop design is in place.
"""

import logging
import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Read BOT_TOKEN (and later, other secrets) from a local .env file into os.environ.
# Keeping secrets in .env means they never end up in git — .gitignore excludes .env.
load_dotenv()

logging.basicConfig(
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    level=logging.INFO,
)
# httpx logs one line per HTTP call the bot makes to Telegram; quiet it down.
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger("assistant.echo")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handler for the /start command — Telegram's convention for a bot's first message."""
    user = update.effective_user
    await update.message.reply_text(
        f"Hi {user.first_name}! I'm your personal assistant (milestone 1: echo). "
        "Send me any message and I'll repeat it back."
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Repeat back whatever text message the user sent."""
    logger.info("echo from chat_id=%s: %s", update.effective_chat.id, update.message.text)
    await update.message.reply_text(update.message.text)


def main() -> None:
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise SystemExit(
            "BOT_TOKEN is not set. Copy .env.example to .env and paste in the "
            "token from @BotFather."
        )

    # Application is the top-level object from python-telegram-bot: it holds the
    # connection to Telegram, dispatches incoming updates to the right handlers,
    # and runs the event loop for us.
    app = Application.builder().token(token).build()

    # Handlers are matched in the order they're added.
    # CommandHandler fires only on /start.
    # MessageHandler(filters.TEXT & ~filters.COMMAND, ...) fires on any plain text
    # that isn't a command — that's what we echo.
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    logger.info("Bot is starting. Press Ctrl+C to stop.")
    # run_polling asks Telegram "any new messages?" in a loop. Simpler than webhooks
    # and doesn't need a public URL — perfect for local development.
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
