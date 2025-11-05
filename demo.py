# demo.py - Demo script for Library Management System

from operations import *


def print_section(title):
    """Print a section header."""
    print(f"\n{'=' * 50}")
    print(f"{title}")
    print('=' * 50)


def main():
    print("MINI LIBRARY MANAGEMENT SYSTEM - DEMO")

    # ===== ADD BOOKS =====
    print_section("1. ADDING BOOKS")
    success, msg = add_book("978-0-544-27344-6", "The Hobbit", "J.R.R. Tolkien", "Fiction", 5)
    print(msg)

    success, msg = add_book("978-0-06-112008-4", "1984", "George Orwell", "Fiction", 3)
    print(msg)

    success, msg = add_book("978-0-553-29335-0", "Dune", "Frank Herbert", "Sci-Fi", 4)
    print(msg)

    success, msg = add_book("978-0-7432-7356-5", "A Brief History of Time", "Stephen Hawking", "Non-Fiction", 2)
    print(msg)

    # Try adding duplicate
    success, msg = add_book("978-0-544-27344-6", "Duplicate Book", "Author", "Fiction", 1)
    print(f"[EXPECTED FAIL] {msg}")

    # ===== ADD MEMBERS =====
    print_section("2. ADDING MEMBERS")
    success, msg = add_member("M001", "Alice Johnson", "alice@email.com")
    print(msg)

    success, msg = add_member("M002", "Bob Smith", "bob@email.com")
    print(msg)

    success, msg = add_member("M003", "Carol Davis", "carol@email.com")
    print(msg)

    # Try adding duplicate
    success, msg = add_member("M001", "Duplicate Member", "dup@email.com")
    print(f"[EXPECTED FAIL] {msg}")

    # ===== SEARCH BOOKS =====
    print_section("3. SEARCHING BOOKS")
    results = search_books("tolkien")
    print(f"Search 'tolkien': Found {len(results)} book(s)")
    for book in results:
        print(f"  - {book['title']} by {book['author']}")

    results = search_books("time")
    print(f"\nSearch 'time': Found {len(results)} book(s)")
    for book in results:
        print(f"  - {book['title']} by {book['author']}")

    # ===== BORROW BOOKS =====
    print_section("4. BORROWING BOOKS")
    success, msg = borrow_book("M001", "978-0-544-27344-6")
    print(f"Alice borrows The Hobbit: {msg}")

    success, msg = borrow_book("M001", "978-0-06-112008-4")
    print(f"Alice borrows 1984: {msg}")

    success, msg = borrow_book("M001", "978-0-553-29335-0")
    print(f"Alice borrows Dune: {msg}")

    # Try borrowing 4th book (should fail - limit is 3)
    success, msg = borrow_book("M001", "978-0-7432-7356-5")
    print(f"[EXPECTED FAIL] Alice tries to borrow 4th book: {msg}")

    success, msg = borrow_book("M002", "978-0-544-27344-6")
    print(f"\nBob borrows The Hobbit: {msg}")

    # ===== DISPLAY MEMBER INFO =====
    print_section("5. MEMBER INFORMATION")
    alice = get_member("M001")
    print(f"Member: {alice['name']} ({alice['email']})")
    print(f"Borrowed books: {len(alice['borrowed_books'])} book(s)")
    for isbn in alice['borrowed_books']:
        print(f"  - ISBN: {isbn} ({books[isbn]['title']})")

    # ===== RETURN BOOKS =====
    print_section("6. RETURNING BOOKS")
    success, msg = return_book("M001", "978-0-06-112008-4")
    print(f"Alice returns 1984: {msg}")

    alice = get_member("M001")
    print(f"Alice now has {len(alice['borrowed_books'])} borrowed book(s)")

    # ===== UPDATE OPERATIONS =====
    print_section("7. UPDATE OPERATIONS")
    success, msg = update_book("978-0-553-29335-0", total_copies=6)
    print(f"Update Dune copies to 6: {msg}")

    success, msg = update_member("M002", email="bob.smith@newemail.com")
    print(f"Update Bob's email: {msg}")

    # ===== DELETE OPERATIONS =====
    print_section("8. DELETE OPERATIONS")
    # Try deleting book with borrowed copies
    success, msg = delete_book("978-0-544-27344-6")
    print(f"[EXPECTED FAIL] Try to delete The Hobbit (borrowed): {msg}")

    # Try deleting member with borrowed books
    success, msg = delete_member("M001")
    print(f"[EXPECTED FAIL] Try to delete Alice (has borrowed books): {msg}")

    # Delete member with no borrowed books
    success, msg = delete_member("M003")
    print(f"Delete Carol (no borrowed books): {msg}")

    # ===== FINAL SUMMARY =====
    print_section("9. FINAL SYSTEM STATUS")
    all_books = get_all_books()
    print(f"Total Books: {len(all_books)}")
    for book in all_books:
        print(f"  - {book['title']}: {book['available_copies']}/{book['total_copies']} available")

    all_members = get_all_members()
    print(f"\nTotal Members: {len(all_members)}")
    for member in all_members:
        print(f"  - {member['name']}: {len(member['borrowed_books'])} borrowed book(s)")

    print("\n" + "=" * 50)
    print("DEMO COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if __name__ == "__main__":
    main()
