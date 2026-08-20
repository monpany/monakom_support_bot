from models.guide import Guide

GUIDES = [
    Guide(
        id="pos-basic",
        title="POS Basic Troubleshooting",
        content="Check the power cable, restart the terminal, and verify the receipt printer is connected.",
        tags=["pos", "startup", "printer"],
        category="pos",
    ),
    Guide(
        id="wifi-reset",
        title="Wi-Fi Reset Guide",
        content="Restart the router, reconnect the device, and make sure the network is visible before retrying.",
        tags=["wifi", "network"],
        category="wifi",
    ),
]
