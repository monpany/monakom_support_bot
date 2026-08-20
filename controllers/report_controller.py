from telegram import Update
from telegram.ext import ContextTypes

from views.report_view import ReportView
from utils.constants import CallbackData

report_view = ReportView()


async def show_report_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        report_view.show_menu_text(),
        reply_markup=report_view.show_menu_keyboard(),
    )


async def show_report_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    key = query.data.replace(CallbackData.REPORT_DETAIL_PREFIX, "")
    await query.edit_message_text(
        report_view.show_detail(key),
        reply_markup=report_view.back_keyboard(),
    )