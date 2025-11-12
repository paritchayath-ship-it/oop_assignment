books = []
members = []
borrowed_books = []
class Book:
    def __init__(self,book_id, title, author, total_copies):
        self.id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def borrow(self):
        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False
class Member:
    def __init__(self,member_id, name, email):
        self.id = member_id
        self.name = name
        self.email = email
        self.borrowed_books = []

    def can_borrow(self):
        return len(self.borrowed_books) < 3

    def borrow_book(self, book):
        if not self.can_borrow():
            print("Error: Member has reached borrowing limit!")
            return False
        if not book.borrow():
            print("Error: No copies available!")
            return False
        self.borrowed_books.append(book.id)
        print(f"{self.name} borrowed '{book.title}'")
        return True

    def return_book(self, book):
        if book.id not in self.borrowed_books:
            print("Error: This member hasn't borrowed this book!")
            return False
        if book.return_book():
            self.borrowed_books.remove(book.id)
            print(f"{self.name} returned '{book.title}'")
            return True
        return False
    
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.borrowed_books = []

    def add_book(self, book):
        self.books[book.id] = book
        print(f"Book '{book.title}' added successfully!")

    def add_member(self, member):
        self.members[member.id] = member
        print(f"Member '{member.name}' registered successfully!")

    def borrow_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)

        if not member:
            print("Error: Member not found!")
            return False
        if not book:
            print("Error: Book not found!")
            return False

        if member.borrow_book(book):
            self.borrowed_books.append({
                'member_id': member_id,
                'book_id': book_id,
                'member_name': member.name,
                'book_title': book.title
            })
            return True
        return False

    def return_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)

        if not member or not book:
            print("Error: Member or book not found!")
            return False

        if member.return_book(book):
            for i, t in enumerate(self.borrowed_books):
                if t['member_id'] == member_id and t['book_id'] == book_id:
                    self.borrowed_books.pop(i)
                    break
            return True
        return False

    def display_available_books(self):
        print("\n=== Available Books ===")
        for book in self.books.values():
            if book.available_copies > 0:
                print(f"{book.title} by {book.author} - {book.available_copies} copies available")

    def display_member_books(self, member_id):
        member = self.members.get(member_id)
        if not member:
            print("Error: Member not found!")
            return
        print(f"\n=== Books borrowed by {member.name} ===")
        if not member.borrowed_books:
            print("No books currently borrowed")
        else:
            for book_id in member.borrowed_books:
                book = self.books.get(book_id)
                if book:
                    print(f"- {book.title} by {book.author}")