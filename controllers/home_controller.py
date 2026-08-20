from telegram import Update
from telegram.ext import ContextTypes

from views.home_view import HomeView

home_view = HomeView()


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        home_view.show_home(),
        reply_markup=home_view.show_topic_menu(),
    )


async def show_home_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Used when user taps 'Back' from a sub-menu — edits the existing message."""
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        home_view.show_home(),
        reply_markup=home_view.show_topic_menu(),
    )