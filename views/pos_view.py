from telegram import InlineKeyboardMarkup

from .base_view import BaseView
from utils.constants import CallbackData


class PosView(BaseView):
    def show_menu_text(self) -> str:
        return "POS Support — choose an issue:"

    def show_menu_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([
            [("How to open POS", CallbackData.POS_DETAIL_PREFIX + "open")],
            [("How to close POS", CallbackData.POS_DETAIL_PREFIX + "close")],
            [("POS not responding", CallbackData.POS_DETAIL_PREFIX + "frozen")],
            [("⬅ Back", CallbackData.HOME)],
        ])

    def show_detail(self, key: str) -> str:
        details = {
            "open": "To open POS: turn on the terminal, then log in with your staff PIN.",
            "close": "To close POS: go to Menu > End Shift, then confirm the cash count.",
            "frozen": "If POS is not responding: restart the terminal. If it persists, contact support.",
        }
        return details.get(key, "Sorry, I don't have info on that yet.")

    def back_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([[("⬅ Back to POS menu", CallbackData.POS)]])