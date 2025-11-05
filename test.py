# tests.py - Unit tests for Library Management System

from operations import *


def setUp(self):
    """Reset data structures before each test."""
    books.clear()
    members.clear()


def test_add_book_success(self):
    """Test adding a book successfully."""
    success, msg = add_book("978-1234567890", "Test Book", "Test Author", "Fiction", 5)
    self.assertTrue(success)
    self.assertIn("978-1234567890", books)
    self.assertEqual(books["978-1234567890"]["title"], "Test Book")


def test_add_book_duplicate_isbn(self):
    """Test that duplicate ISBN is rejected."""
    add_book("978-1234567890", "Book 1", "Author 1", "Fiction", 3)
    success, msg = add_book("978-1234567890", "Book 2", "Author 2", "Fiction", 2)
    self.assertFalse(success)
    self.assertIn("already exists", msg)


def test_add_book_invalid_genre(self):
    """Test that invalid genre is rejected."""
    success, msg = add_book("978-1234567890", "Test Book", "Test Author", "Romance", 5)
    self.assertFalse(success)
    self.assertIn("Invalid genre", msg)


def test_borrow_book_no_copies(self):
    """Test borrowing when no copies are available."""
    add_book("978-1234567890", "Popular Book", "Author", "Fiction", 1)
    add_member("M001", "Alice", "alice@email.com")
    add_member("M002", "Bob", "bob@email.com")

    # Alice borrows the only copy
    borrow_book("M001", "978-1234567890")

    # Bob tries to borrow but no copies left
    success, msg = borrow_book("M002", "978-1234567890")
    self.assertFalse(success)
    self.assertIn("No copies available", msg)


def test_borrow_limit_three_books(self):
    """Test that members cannot borrow more than 3 books."""
    add_book("978-0000000001", "Book 1", "Author", "Fiction", 5)
    add_book("978-0000000002", "Book 2", "Author", "Fiction", 5)
    add_book("978-0000000003", "Book 3", "Author", "Fiction", 5)
    add_book("978-0000000004", "Book 4", "Author", "Fiction", 5)
    add_member("M001", "Alice", "alice@email.com")

    # Borrow 3 books
    borrow_book("M001", "978-0000000001")
    borrow_book("M001", "978-0000000002")
    borrow_book("M001", "978-0000000003")

    # Try to borrow 4th book
    success, msg = borrow_book("M001", "978-0000000004")
    self.assertFalse(success)
    self.assertIn("limit reached", msg)


def test_return_book_success(self):
    """Test returning a borrowed book."""
    add_book("978-1234567890", "Test Book", "Author", "Fiction", 2)
    add_member("M001", "Alice", "alice@email.com")

    borrow_book("M001", "978-1234567890")
    self.assertEqual(books["978-1234567890"]["available_copies"], 1)

    success, msg = return_book("M001", "978-1234567890")
    self.assertTrue(success)
    self.assertEqual(books["978-1234567890"]["available_copies"], 2)


def test_delete_book_with_borrowed_copies(self):
    """Test that book with borrowed copies cannot be deleted."""
    add_book("978-1234567890", "Test Book", "Author", "Fiction", 2)
    add_member("M001", "Alice", "alice@email.com")

    borrow_book("M001", "978-1234567890")

    success, msg = delete_book("978-1234567890")
    self.assertFalse(success)
    self.assertIn("Cannot delete", msg)


def test_search_books_by_title(self):
    """Test searching books by title."""
    add_book("978-0000000001", "Python Programming", "John Doe", "Non-Fiction", 3)
    add_book("978-0000000002", "Learning Python", "Jane Smith", "Non-Fiction", 2)
    add_book("978-0000000003", "Java Basics", "Bob Johnson", "Non-Fiction", 1)

    results = search_books("python")
    self.assertEqual(len(results), 2)


def test_add_member_duplicate_id(self):
    """Test that duplicate member ID is rejected."""
    add_member("M001", "Alice", "alice@email.com")
    success, msg = add_member("M001", "Bob", "bob@email.com")
    self.assertFalse(success)
    self.assertIn("already exists", msg)


def test_update_member_success(self):
    """Test updating member details."""
    add_member("M001", "Alice", "alice@email.com")
    success, msg = update_member("M001", name="Alice Johnson", email="alice.j@email.com")
    self.assertTrue(success)

    member = get_member("M001")
    self.assertEqual(member["name"], "Alice Johnson")
    self.assertEqual(member["email"], "alice.j@email.com")
