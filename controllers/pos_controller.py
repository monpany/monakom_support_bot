from telegram import Update
from telegram.ext import ContextTypes

from views.pos_view import PosView
from utils.constants import CallbackData

pos_view = PosView()


async def show_pos_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        pos_view.show_menu_text(),
        reply_markup=pos_view.show_menu_keyboard(),
    )


async def show_pos_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    key = query.data.replace(CallbackData.POS_DETAIL_PREFIX, "")
    await query.edit_message_text(
        pos_view.show_detail(key),
        reply_markup=pos_view.back_keyboard(),
    )