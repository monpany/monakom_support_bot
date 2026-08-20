from telegram import InlineKeyboardMarkup

from .base_view import BaseView
from utils.constants import CallbackData


class PrinterView(BaseView):
    def show_menu_text(self) -> str:
        return "Printer Support — choose an issue:"

    def show_menu_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([
            [("Printer not printing", CallbackData.PRINTER_DETAIL_PREFIX + "not_printing")],
            [("Paper jam", CallbackData.PRINTER_DETAIL_PREFIX + "jam")],
            [("Out of ink/toner", CallbackData.PRINTER_DETAIL_PREFIX + "ink")],
            [("⬅ Back", CallbackData.HOME)],
        ])

    def show_detail(self, key: str) -> str:
        details = {
            "not_printing": "Not printing: check the power and USB/network cable, then restart the printer.",
            "jam": "Paper jam: open the tray, gently remove the stuck paper, then close and retry.",
            "ink": "Out of ink/toner: replace the cartridge, then run a test page.",
        }
        return details.get(key, "Sorry, I don't have info on that yet.")

    def back_keyboard(self) -> InlineKeyboardMarkup:
        return self.build_keyboard([[("⬅ Back to Printer menu", CallbackData.PRINTER)]])