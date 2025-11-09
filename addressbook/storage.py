import os
import pickle
from .models import AddressBook

class AddressBookStorage:
    def __init__(self, path: str):
        self.path = path

    def load_or_new(self) -> AddressBook:
        if not os.path.exists(self.path):
            return AddressBook()
        try:
            with open(self.path, "rb") as f:
                book = pickle.load(f)
                return book if isinstance(book, AddressBook) else AddressBook()
        except Exception:
            return AddressBook()

    def save(self, book: AddressBook) -> None:
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "wb") as f:
            pickle.dump(book, f)