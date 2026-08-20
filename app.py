import os
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

from controllers.home_controller import start_command, show_home_menu
from controllers.pos_controller import show_pos_menu, show_pos_detail
from controllers.wifi_controller import show_wifi_menu, show_wifi_detail
from controllers.printer_controller import show_printer_menu, show_printer_detail
from controllers.report_controller import show_report_menu, show_report_detail
from utils.constants import CallbackData

load_dotenv()


def main():
    token = os.getenv("BOT_TOKEN")
    app = Application.builder().token(token).build()

    # /start
    app.add_handler(CommandHandler("start", start_command))

    # Main menu navigation
    app.add_handler(CallbackQueryHandler(show_home_menu, pattern=f"^{CallbackData.HOME}$"))
    app.add_handler(CallbackQueryHandler(show_pos_menu, pattern=f"^{CallbackData.POS}$"))
    app.add_handler(CallbackQueryHandler(show_wifi_menu, pattern=f"^{CallbackData.WIFI}$"))
    app.add_handler(CallbackQueryHandler(show_printer_menu, pattern=f"^{CallbackData.PRINTER}$"))
    app.add_handler(CallbackQueryHandler(show_report_menu, pattern=f"^{CallbackData.REPORT}$"))

    # Sub-menu detail taps
    app.add_handler(CallbackQueryHandler(show_pos_detail, pattern=f"^{CallbackData.POS_DETAIL_PREFIX}"))
    app.add_handler(CallbackQueryHandler(show_wifi_detail, pattern=f"^{CallbackData.WIFI_DETAIL_PREFIX}"))
    app.add_handler(CallbackQueryHandler(show_printer_detail, pattern=f"^{CallbackData.PRINTER_DETAIL_PREFIX}"))
    app.add_handler(CallbackQueryHandler(show_report_detail, pattern=f"^{CallbackData.REPORT_DETAIL_PREFIX}"))

    app.run_polling()


if __name__ == "__main__":
    main()