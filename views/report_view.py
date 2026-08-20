from telegram import InlineKeyboardMarkup

from .base_view import BaseView
from utils.constants import CallbackData


class ReportView(BaseView):
    def show_menu_text(self) -> str:
        return "Report — choose an issue:"

    def show_menu_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([
            [("How to generate report", CallbackData.REPORT_DETAIL_PREFIX + "generate")],
            [("Report shows wrong data", CallbackData.REPORT_DETAIL_PREFIX + "wrong_data")],
            [("⬅ Back", CallbackData.HOME)],
        ])

    def show_detail(self, key: str) -> str:
        details = {
            "generate": "To generate a report: go to Menu > Reports, pick a date range, then tap Export.",
            "wrong_data": "Wrong data: make sure the correct branch/date range is selected, then refresh.",
        }
        return details.get(key, "Sorry, I don't have info on that yet.")

    def back_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([[("⬅ Back to Report menu", CallbackData.REPORT)]])