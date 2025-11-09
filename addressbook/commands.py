import re
from enum import Enum
from typing import Tuple

class Command(Enum):
    HELLO = 1
    ADD = 2
    CHANGE = 3
    PHONE = 4
    ALL = 5
    ADD_BIRTHDAY = 6
    SHOW_BIRTHDAY = 7
    BIRTHDAYS = 8
    CLOSE = 9
    EXIT = 10

def to_dashed(text: str) -> str:
    return text.strip().upper().replace("_", "-").replace(" ", "-")

def parse_command(user_input: str) -> Tuple[str, ...]:
    user_input = user_input.strip()
    cmd, *args = user_input.split()
    cmd = cmd.strip().upper()
    return (cmd, *args)
