# Library Management System (OOP)

## Project Overview
Refactored a procedural library management system into an object-oriented design using Python classes.  
The system allows adding books and members, borrowing and returning books, and displaying library information.  
It demonstrates the use of OOP principles such as encapsulation, abstraction, and modularity.

## Project Structure
library-management-oop/
│
├── README.md                          # This file
│
├── procedural_version/
│   ├── library_procedural.py         # Original procedural code
│   └── test_procedural.py            # Comprehensive test suite
│
├── oop_solution/
│   ├── library_oop.py                # Student's OOP implementation (to create)
│   └── test_oop.py                   # Tests for OOP version (to create)


## Design Overview

### Book Class
- **Attributes:** id, title, author, total_copies, available_copies  
- **Methods:**  
  - borrow(): decrease available copies when a book is borrowed  
  - return_book(): increase available copies when a book is returned  
  - is_available(): check if the book can be borrowed  

### Member Class
- **Attributes:** id, name, email, borrowed_books  
- **Methods:**  
  - borrow(book): borrow a book if available  
  - return_book(book): return a borrowed book  
  - list_books(): display the books borrowed by the member  

### Library Class
- **Attributes:** books (dictionary), members (dictionary), transactions (list)  
- **Methods:**  
  - add_book(book): add a new book to the system  
  - add_member(member): add a new member to the system  
  - borrow_book(member_id, book_id): process borrowing  
  - return_book(member_id, book_id): process returning  
  - display_available_books(): show all available books  
  - display_member_books(member_id): show books borrowed by a specific member  
  - display_members(): display all members in the library  

## Testing
The file **test.py** includes both normal cases and edge cases.

### Basic Operations
- Adding books and members  
- Borrowing books  
- Returning books  
- Displaying available books and borrowed lists  

### Edge Cases
- Borrowing unavailable books  
- Exceeding borrowing limit (3 books per member)  
- Returning books that were not borrowed  
- Borrowing or returning using invalid book/member IDs  

## How to Run
To run the main code:
```bash
cd OOP-ASSIGNMENT-1
python library_oop.py 
```

To run the test file:
```bash
python test.py
```