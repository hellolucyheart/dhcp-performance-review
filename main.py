"""Write the Wi-Fi router's excuse to /output/entry.txt.

Draft considered and rejected: a blinking-amber-light Morse-code joke.
It was concrete, but blinking lights are the example every entrant is
handed, so the line risked sounding like the brief. A behind-the-TV
commitment joke was warmer, yet less router-specific. The DHCP lease
version gives the router a petty bureaucratic motive that only a router
could have, and it saves the twist for the final three words.
"""

import os

EXCUSE = (
    "Sorry, I renewed every DHCP lease in the house except yours — "
    "consider it your performance review."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
