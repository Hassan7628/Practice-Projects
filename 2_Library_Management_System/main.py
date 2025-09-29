from datetime import date, timedelta
from library import Library, Book, Member

lib = Library()


def print_menu():
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. List Overdue Books")
    print("6. Show Library Status")
    print("0. Exit")
    print("========================")


while True:
    print_menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        title = input("Book Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        copies = int(input("Total copies: "))
        book = Book(title, author, isbn, copies)
        lib.add_book(book)

    elif choice == "2":
        member_id = int(input("Member ID: "))
        name = input("Member Name: ")
        member = Member(member_id, name)
        lib.register_member(member)

    elif choice == "3":
        member_id = int(input("Member ID: "))
        isbn = input("Book ISBN: ")
        days = int(input("Borrow days (default 14): ") or 14)
        lib.borrow_book(member_id, isbn, days)

    elif choice == "4":
        member_id = int(input("Member ID: "))
        isbn = input("Book ISBN: ")
        lib.return_book(member_id, isbn)

    elif choice == "5":
        lib.list_overdue_books()

    elif choice == "6":
        print("\n--- Library Status ---")
        for book in lib._books.values():
            print(
                f"{book.title} — {book.available_copies}/{book.total_copies} available"
            )
        for member in lib._members.values():
            print(member)

    elif choice == "0":
        print("Exiting library system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
