from telegram import Update
from telegram.ext import ContextTypes

from views.printer_view import PrinterView
from utils.constants import CallbackData

printer_view = PrinterView()


async def show_printer_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        printer_view.show_menu_text(),
        reply_markup=printer_view.show_menu_keyboard(),
    )


async def show_printer_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    key = query.data.replace(CallbackData.PRINTER_DETAIL_PREFIX, "")
    await query.edit_message_text(
        printer_view.show_detail(key),
        reply_markup=printer_view.back_keyboard(),
    )