from library_oop import Book, Member, Library

def test_library_system():
    lib = Library()

    # Add books
    lib.add_book(Book(1, "Python Crash Course", "Eric Matthes", 3))
    lib.add_book(Book(2, "Clean Code", "Robert Martin", 2))
    lib.add_book(Book(3, "The Pragmatic Programmer", "Hunt & Thomas", 1))
    lib.add_book(Book(4, "Design Patterns", "Gang of Four", 2))

    # Add members
    lib.add_member(Member(101, "Alice Smith", "alice@email.com"))
    lib.add_member(Member(102, "Bob Jones", "bob@email.com"))
    lib.add_member(Member(103, "Carol White", "carol@email.com"))

    # Borrow books
    lib.borrow_book(101, 1)
    lib.borrow_book(101, 2)
    lib.borrow_book(102, 1)

    # Show member’s borrowed books
    lib.display_member_books(101)
    lib.display_member_books(102)
    lib.display_member_books(103)

    # Return books
    lib.return_book(101, 1)
    lib.return_book(102, 1)

    # Show available books
    lib.display_available_books()

if __name__ == "__main__":
    test_library_system()