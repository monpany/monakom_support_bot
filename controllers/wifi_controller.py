from telegram import Update
from telegram.ext import ContextTypes

from views.wifi_view import WifiView
from utils.constants import CallbackData

wifi_view = WifiView()


async def show_wifi_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        wifi_view.show_menu_text(),
        reply_markup=wifi_view.show_menu_keyboard(),
    )


async def show_wifi_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    key = query.data.replace(CallbackData.WIFI_DETAIL_PREFIX, "")
    await query.edit_message_text(
        wifi_view.show_detail(key),
        reply_markup=wifi_view.back_keyboard(),
    )