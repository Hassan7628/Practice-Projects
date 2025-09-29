class LibraryItem:
    """Base class for all items in the library."""

    def __init__(self, title, author, isbn: int):
        self._title = title
        self._author = author
        self._isbn = isbn

    def __str__(self):
        return f"\n{self._title} by {self._author}: ISBN: {self._isbn}"

    def __repr__(self):
        return f"\nLibraryItem(title={self._title!r}, author={self._author!r}, isbn={self._isbn!r})"

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        self._author = value

    @property
    def isbn(self):
        return self._isbn  # No setter for ISBN to keep it immutable


class Book(LibraryItem):
    """Subclass of LibraryItem for keeping book details and availability."""

    def __init__(self, title: str, author: str, isbn: str, total_copies: int):
        super().__init__(title, author, isbn)
        self._total_copies = total_copies
        self._available_copies = total_copies

    def __len__(self):
        """Return number of available copies."""
        return self._available_copies

    @property
    def total_copies(self) -> int:
        return self._total_copies

    @property
    def available_copies(self) -> int:
        return self._available_copies

    def borrow_copy(self, quantity: int = 1):
        """Borrow a given number of copies if available."""
        if quantity <= 0:
            raise ValueError("\nQuantity must be positive")
        if self._available_copies < quantity:
            raise ValueError(f"\nNot enough copies of '{self.title}' available")

        self._available_copies -= quantity
        print(
            f"\n{quantity} copies of '{self.title}' borrowed. Available: {self._available_copies}"
        )

    def return_copy(self, quantity: int = 1):
        """Return a given number of copies, up to total_copies."""
        if quantity <= 0:
            raise ValueError("\nQuantity must be positive")

        self._available_copies += quantity
        if self._available_copies > self._total_copies:
            self._available_copies = self._total_copies

        print(
            f"\n{quantity} copies of '{self.title}' returned. Available: {self._available_copies}"
        )

    @classmethod
    def from_dict(cls, d: dict):
        """Create a Book instance from a dictionary."""
        return cls(d["title"], d["author"], d["isbn"], d["total_copies"])


from datetime import date


class Member:
    """Represents a library member and their borrowed books."""

    def __init__(self, member_id: int, name: str):
        self._member_id = member_id
        self._name = name
        self._borrowed: dict[str, date] = {}  # isbn -> due_date

    def __str__(self):
        return (
            f"Member: {self._name} (ID: {self._member_id}) — {len(self)} books borrowed"
        )

    def __len__(self):
        return len(self._borrowed)

    @property
    def member_id(self):
        return self._member_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    def borrow(self, isbn: str, due_date: date):
        """Record that this member borrowed a book until the given due date."""
        self._borrowed[isbn] = due_date
        print(f"{self._name} borrowed {isbn} until {due_date}")

    def return_book(self, isbn: str):
        """Return a borrowed book."""
        if isbn not in self._borrowed:
            raise ValueError(f"Book {isbn} not currently borrowed")
        self._borrowed.pop(isbn)
        print(f"{self._name} returned {isbn}")

    def overdue_books(self):
        """Return a list of overdue ISBNs."""
        today = date.today()
        return [isbn for isbn, due_date in self._borrowed.items() if due_date < today]

    @property
    def borrowed_books(self):
        """Return a copy of the borrowed dict (isbn -> due_date)."""
        return dict(self._borrowed)


from datetime import datetime, timedelta


class Library:
    """Manages books and members in the library."""

    def __init__(self):
        self._books = {}  # isbn -> Book
        self._members = {}  # member_id -> Member

    def add_book(self, book):
        """Add a book to the catalog."""
        self._books[book.isbn] = book
        print(f"\nBook Added: {book}")

    def register_member(self, member):
        """Register a new library member."""
        self._members[member.member_id] = member
        print(f"\nMember registered: {member}")

    def borrow_book(self, member_id, isbn, days=14):
        """Allow a member to borrow a book for given days."""
        if member_id not in self._members:
            print(f"\nMember with ID {member_id} not found!")
            return
        if isbn not in self._books:
            print(f"\nBook with ISBN {isbn} not found!")
            return

        member = self._members[member_id]
        book = self._books[isbn]

        try:
            book.borrow_copy()
            due_date = datetime.now().date() + timedelta(days=days)
            member.borrow(isbn, due_date)
            print(f"\n{member.name} borrowed '{book.title}' until {due_date}")
        except ValueError as e:
            print(e)

    def return_book(self, member_id, isbn):
        """Allow a member to return a borrowed book."""
        if member_id not in self._members:
            print(f"\nMember with ID {member_id} not found!")
            return
        if isbn not in self._books:
            print(f"\nBook with ISBN {isbn} not found!")
            return

        member = self._members[member_id]
        book = self._books[isbn]

        try:
            member.return_book(isbn)
            book.return_copy()
            print(f"\n{member.name} returned '{book.title}'")
        except ValueError as e:
            print(e)

    def list_overdue_books(self):
        """Return list of overdue books for all members."""
        print("\nChecking overdue books...")
        for member in self._members.values():
            overdue = member.overdue_books()
            if overdue:
                print(f"\nMember {member.name} has overdue: {overdue}")
