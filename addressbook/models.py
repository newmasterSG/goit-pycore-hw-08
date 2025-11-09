import re
from datetime import date, datetime, timedelta
from typing import List, Dict
from collections import UserDict
from .constants import DATE_STR_PATTERN

class Field:
    def __init__(self, value):
        self.value = value
    def __str__(self):
        return "" if self.value is None else str(self.value)

class Name(Field):
    pass

class Phone(Field):
    MATCH_PATTERN = re.compile(r"^\d{10}$")
    def __init__(self, value: str):
        super().__init__(None)
        if value is not None:
            self.value = value
    @property
    def value(self) -> str:
        return self._value
    @value.setter
    def value(self, new_value: str) -> None:
        if new_value is None:
            self._value = None
            return
        if not isinstance(new_value, str):
            raise TypeError("The telephone number must be a string")
        if not self.MATCH_PATTERN.fullmatch(new_value):
            raise ValueError("The telephone number must contain exactly 10 digits")
        self._value = new_value

class Birthday(Field):
    def __init__(self, value: str):
        super().__init__(None)
        if value is not None:
            self.value = value
    @property
    def value(self) -> date | None:
        return self._value
    @value.setter
    def value(self, new_value: str):
        if new_value is None:
            self._value = None
            return
        if not isinstance(new_value, str):
            raise TypeError("The birthday date must be a string")
        try:
            d = datetime.strptime(new_value, DATE_STR_PATTERN).date()
        except ValueError as exc:
            raise ValueError("Invalid date format. Use DD.MM.YYYY") from exc
        self._value = d

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones: List[Phone] = []
        self.birthday: Birthday | None = None
    def add_phone(self, value: str) -> None:
        self.phones.append(Phone(value))
    def remove_phone(self, value: str) -> bool:
        phone = self.find_phone(value)
        if phone is None:
            return False
        self.phones.remove(phone)
        return True
    def edit_phone(self, old_value: str, new_value: str) -> bool:
        phone = self.find_phone(old_value)
        if phone is None:
            return False
        phone.value = new_value
        return True
    def find_phone(self, value: str) -> Phone | None:
        for phone in self.phones:
            if phone.value == value:
                return phone
        return None
    def add_birthday(self, value: str) -> None:
        self.birthday = Birthday(value)
    def __str__(self):
        phones = "; ".join(p.value for p in self.phones) if self.phones else "—"
        bday_val = self.birthday.value if self.birthday else None
        bday = bday_val.strftime(DATE_STR_PATTERN) if bday_val else "—"
        return f"Contact name: {self.name.value}, phones: {phones}, birthday: {bday}"

class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        key = record.name.value.strip().lower()
        self.data[key] = record
    def find(self, name: str) -> Record | None:
        norm = name.strip().lower()
        return self.data.get(norm)
    def delete(self, name: str) -> None:
        normalized_name = name.strip().lower()
        if normalized_name in self.data:
            del self.data[normalized_name]
    def get_upcoming_birthdays(self) -> List[Dict[str, str]]:
        result: List[Dict[str, str]] = []
        now = datetime.today().date()
        for _, value in self.data.items():
            if value.birthday is None or value.birthday.value is None:
                continue
            bday: date = value.birthday.value
            candidate = date(now.year, bday.month, bday.day)
            if candidate < now:
                candidate = date(now.year + 1, bday.month, bday.day)
            if candidate.weekday() == 5:
                adjusted = candidate + timedelta(days=2)
            elif candidate.weekday() == 6:
                adjusted = candidate + timedelta(days=1)
            else:
                adjusted = candidate
            diff_date = (candidate - now).days
            if 0 <= diff_date <= 7:
                result.append({
                    "name": value.name.value,
                    "congratulation_date": adjusted.strftime("%Y-%m-%d"),
                })
        return result
    def __str__(self):
        if not self.data:
            return "No contacts yet"
        return "\n".join(str(record) for record in self.data.values())