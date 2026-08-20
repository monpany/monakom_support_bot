from telegram import InlineKeyboardButton, InlineKeyboardMarkup


class BaseView:
    @staticmethod
    def build_keyboard(buttons: list[list[tuple[str, str]]]) -> InlineKeyboardMarkup:
        """
        buttons: list of rows, each row is a list of (label, callback_data) tuples.
        Example: [[("POS", "menu_pos")], [("Wi-Fi", "menu_wifi")]]
        """
        keyboard = [
            [InlineKeyboardButton(text=label, callback_data=data) for label, data in row]
            for row in buttons
        ]
        return InlineKeyboardMarkup(keyboard)