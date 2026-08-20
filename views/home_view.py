from telegram import InlineKeyboardMarkup

from .base_view import BaseView
from utils.constants import CallbackData


class HomeView(BaseView):
    def show_home(self) -> str:
        return (
            "Welcome to Monakom Support POS\n"
            "Choose a topic to get help."
        )

    def show_topic_menu(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([
            [("🖥 POS", CallbackData.POS), ("📶 Wi-Fi", CallbackData.WIFI)],
            [("🖨 Printer", CallbackData.PRINTER), ("📊 Report", CallbackData.REPORT)],
        ])