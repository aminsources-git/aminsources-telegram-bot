from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardRemove,
    Update,
    ReplyKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    CallbackContext,
    ContextTypes,
)

# * bot token
token = "bot_token_here"

# * user id
TARGET_USER = "iamin_com"
TARGET_CHANNEL = "iAmin_com_channel"


# ? /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [["/Contact", "/About"], ["/start"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "Hello there! I'm Mohammad Amin Farshbaf.\n\nSelect an option: ",
        reply_markup=reply_markup,
    )


# # ? repiting messages
# async def echo(update: Update, context: CallbackContext) -> None:
#     await update.message.reply_text(update.message.text)


# # ? /keyboard command to show keyboard
# async def show_keyboard(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     keyboard = [["help"], ["about"], ["cancel"]]
#     reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
#     await update.message.reply_text("Select an Opiton", reply_markup=reply_markup)


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [
            InlineKeyboardButton("Channel", url=f"https://t.me/{TARGET_CHANNEL}"),
            InlineKeyboardButton("PV", url=f"https://t.me/{TARGET_USER}"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "I'm Mohammad Amin Farshbaf, Developer & Student\n\nThis is my personal Telegram bot. I can help you with any questions or requests.",
        reply_markup=reply_markup,
    )


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [
            InlineKeyboardButton("Channel", url=f"https://t.me/{TARGET_CHANNEL}"),
            InlineKeyboardButton("PV", url=f"https://t.me/{TARGET_USER}"),
            InlineKeyboardButton("Website", url="https://aminsources.github.io"),
            InlineKeyboardButton("Github", url="https://github.com/aminsources"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Feel free to ask any questions or need help. I'm here to help.",
        reply_markup=reply_markup,
    )


# ? main function
def main() -> None:
    # Create the Updater and pass the token to it
    application = Application.builder().token(token).build()

    # on command /start
    application.add_handler(CommandHandler("start", start))

    # on command /about
    application.add_handler(CommandHandler("about", about))

    # on command /contact
    application.add_handler(CommandHandler("contact", contact))

    # # on non-command messages
    # application.add_handler(MessageHandler(filters.TEXT, echo))

    # # on command /keyboard
    # application.add_handler(CommandHandler("keyboard", show_keyboard))

    # Start the Bot
    application.run_polling()


if __name__ == "__main__":
    main()
