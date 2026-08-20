from telegram import InlineKeyboardMarkup

from .base_view import BaseView
from utils.constants import CallbackData


class WifiView(BaseView):
    def show_menu_text(self) -> str:
        return "Wi-Fi Support — choose an issue:"

    def show_menu_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([
            [("Can't connect", CallbackData.WIFI_DETAIL_PREFIX + "connect")],
            [("Wi-Fi is slow", CallbackData.WIFI_DETAIL_PREFIX + "slow")],
            [("Forgot password", CallbackData.WIFI_DETAIL_PREFIX + "password")],
            [("⬅ Back", CallbackData.HOME)],
        ])

    def show_detail(self, key: str) -> str:
        details = {
            "connect": "Can't connect: restart your router, then reconnect using the saved password.",
            "slow": "Slow Wi-Fi: check how many devices are connected and move closer to the router.",
            "password": "Forgot password: check the label on the router, or contact IT to reset it.",
        }
        return details.get(key, "Sorry, I don't have info on that yet.")

    def back_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([[("⬅ Back to Wi-Fi menu", CallbackData.WIFI)]])