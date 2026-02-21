"""Address book management system.

This module implements a contact management system with classes for
storing and managing contacts with their phone numbers.
"""

from collections import UserDict
import pickle


DATA_FILE = "addressbook.pkl"


class Field:
    """Base class for contact record fields."""

    def __init__(self, value: str) -> None:
        self._value: str = ""
        self.value = value

    @property
    def value(self) -> str:
        return self._value

    @value.setter
    def value(self, new_value: str) -> None:
        self._value = new_value

    def __str__(self) -> str:
        return str(self._value)


class Name(Field):
    """Class for storing contact name. Required field."""


class Phone(Field):
    """Class for storing phone number with validation (10 digits)."""

    @Field.value.setter
    def value(self, new_value: str) -> None:
        if not new_value.isdigit() or len(new_value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits")
        self._value = new_value


class Record:
    """Class for storing contact information."""

    def __init__(self, name: str) -> None:
        self.name = Name(name)
        self.phones: list[Phone] = []

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        for phone in self.phones:
            if phone.value == old_phone:
                phone.value = new_phone
                return
        raise ValueError(f"Phone number {old_phone} not found")

    def find_phone(self, phone: str) -> Phone | None:
        for item in self.phones:
            if item.value == phone:
                return item
        return None

    def __str__(self) -> str:
        phones_str = "; ".join(phone.value for phone in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict[str, Record]):
    """Class for storing records and managing them."""

    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str) -> None:
        if name in self.data:
            del self.data[name]


def save_data(book: AddressBook, filename: str = DATA_FILE) -> None:
    """Save AddressBook to file using pickle."""
    with open(filename, "wb") as file:
        pickle.dump(book, file)


def load_data(filename: str = DATA_FILE) -> AddressBook:
    """Load AddressBook from file using pickle."""
    try:
        with open(filename, "rb") as file:
            loaded = pickle.load(file)
            if isinstance(loaded, AddressBook):
                return loaded
    except FileNotFoundError:
        pass
    return AddressBook()


def main() -> None:
    """Simple console demo with persistent storage."""
    book = load_data()

    try:
        print("Address book loaded.")
        while True:
            command = input("Command (add, all, exit): ").strip().lower()

            if command == "add":
                name = input("Name: ").strip()
                phone = input("Phone (10 digits): ").strip()

                if not name:
                    print("Name is required")
                    continue

                record = book.find(name)
                if record is None:
                    record = Record(name)
                    book.add_record(record)

                try:
                    record.add_phone(phone)
                    print("Contact saved")
                except ValueError as error:
                    print(error)

            elif command == "all":
                if not book.data:
                    print("Address book is empty")
                else:
                    for record in book.data.values():
                        print(record)

            elif command == "exit":
                print("Good bye!")
                break

            else:
                print("Unknown command")

    finally:
        save_data(book)
        print("Address book saved")


if __name__ == "__main__":
    main()
