from .errors import input_error
from .models import AddressBook, Record

@input_error
def add_contact(args, book: AddressBook) -> str:
    if len(args) < 2:
        raise ValueError("Format: add <name> <phone>")
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    record.add_phone(phone)
    return message

@input_error
def change_contact(args, book: AddressBook) -> str:
    if len(args) < 3:
        raise ValueError("Format: change <name> <old_phone> <new_phone>")
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    ok = record.edit_phone(old_phone, new_phone)
    return "Contact updated." if ok else "Old phone not found."

@input_error
def show_phone(args, book: AddressBook) -> str:
    if not args:
        raise ValueError("Format: phone <name>")
    (name,) = args
    record = book.find(name)
    return "; ".join(p.value for p in record.phones) if record.phones else "No phones"

@input_error
def show_all(book: AddressBook) -> str:
    return str(book)

@input_error
def add_birthday(args, book: AddressBook) -> str:
    if len(args) < 2:
        raise ValueError("Format: add-birthday <name> <DD.MM.YYYY>")
    name, birthday, *_ = args
    record = book.find(name)
    record.add_birthday(birthday)
    return "Birthday added."

@input_error
def show_birthday(args, book: AddressBook) -> str:
    if not args:
        raise ValueError("Format: show-birthday <name>")
    name, *_ = args
    record = book.find(name)
    if record.birthday is None or record.birthday.value is None:
        return "No birthday set."
    from .constants import DATE_STR_PATTERN
    return record.birthday.value.strftime(DATE_STR_PATTERN)

def show_nearest_birthdays(book: AddressBook) -> str:
    items = book.get_upcoming_birthdays()
    if not items:
        return "No upcoming birthdays within 7 days."
    lines = [
        f"{i + 1}. {c.get('name', '—')} — {c.get('congratulation_date', '—')}"
        for i, c in enumerate(items)
    ]
    return "\n".join(lines)