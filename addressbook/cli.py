from .models import AddressBook
from .commands import Command, parse_command, to_dashed
from .handlers import (
    add_contact, change_contact, show_phone, show_all,
    add_birthday, show_birthday, show_nearest_birthdays
)
from .storage import AddressBookStorage
from .constants import STORAGE_PATH

def main() -> None:
    storage = AddressBookStorage(STORAGE_PATH)
    book: AddressBook = storage.load_or_new()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command ")
        try:
            command, *args = parse_command(user_input)
        except Exception as e:
            print(str(e))
            continue

        if command in {Command.CLOSE.name, Command.EXIT.name}:
            storage.save(book)
            print("Bye!")
            break
        elif command == Command.ADD.name:
            print(add_contact(args, book))
        elif command == Command.PHONE.name:
            print(show_phone(args, book))
        elif command == Command.CHANGE.name:
            print(change_contact(args, book))
        elif command == Command.ALL.name:
            print(show_all(book))
        elif command == to_dashed(Command.ADD_BIRTHDAY.name):
            print(add_birthday(args, book))
        elif command == Command.BIRTHDAYS.name:
            print(show_nearest_birthdays(book))
        elif command == to_dashed(Command.SHOW_BIRTHDAY.name):
            print(show_birthday(args, book))
        elif command == Command.HELLO.name:
            print("How can I help you?")
        else:
            available = ", ".join(c.name.lower() for c in Command)
            print("Unknown command. Available: " + available)