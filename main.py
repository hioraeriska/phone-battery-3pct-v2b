"""Last words from a phone battery at three percent."""


def battery_line() -> str:
    opening = "Tell Jonah the 2:47 a.m. flashlight hunt for his keys"
    middle = "which were in his hand, cost us everything."
    closing = "I'm at 3%. The keys send regards."
    return f"{opening}, {middle} {closing}"


if __name__ == "__main__":
    print(battery_line())
