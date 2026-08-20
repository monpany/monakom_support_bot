import unittest

from app import build_home_screen, build_topic_screen


class HomeFlowTests(unittest.TestCase):
    def test_home_screen_has_start_message(self):
        home_screen = build_home_screen()
        text = home_screen.lower()
        self.assertIn("welcome", text)
        self.assertIn("start", text)

    def test_topic_screen_lists_choices(self):
        topic_screen = build_topic_screen()
        self.assertIn("POS", topic_screen)
        self.assertIn("Wi-Fi", topic_screen)
        self.assertIn("Printer", topic_screen)
        self.assertIn("Report", topic_screen)


if __name__ == "__main__":
    unittest.main()
