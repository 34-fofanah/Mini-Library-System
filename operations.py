# operations.py - Mini Library Management System

# Data Structures
books = {}
members = []
VALID_GENRES = ("Fiction", "Non-Fiction", "Sci-Fi")


# ===== BOOK FUNCTIONS =====

def add_book(isbn, title, author, genre, total_copies):
    """Add a book if ISBN is unique and genre is valid."""
    if isbn in books:
        return False, "Book with this ISBN already exists."
    if genre not in VALID_GENRES:
        return False, f"Invalid genre. Must be one of {VALID_GENRES}."
    if total_copies < 1:
        return False, "Total copies must be at least 1."

    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies,
        "available_copies": total_copies
    }
    return True, f"Book '{title}' added successfully."


def search_books(query):
    """Search books by title or author (case-insensitive)."""
    results = []
    query_lower = query.lower()
    for isbn, book in books.items():
        if query_lower in book["title"].lower() or query_lower in book["author"].lower():
            results.append({**book, "isbn": isbn})
    return results


def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    """Update book details. Cannot reduce total_copies below borrowed amount."""
    if isbn not in books:
        return False, "Book not found."

    book = books[isbn]

    if genre and genre not in VALID_GENRES:
        return False, f"Invalid genre. Must be one of {VALID_GENRES}."

    if total_copies is not None:
        borrowed = book["total_copies"] - book["available_copies"]
        if total_copies < borrowed:
            return False, f"Cannot reduce copies below {borrowed} (currently borrowed)."
        book["available_copies"] = total_copies - borrowed
        book["total_copies"] = total_copies

    if title:
        book["title"] = title
    if author:
        book["author"] = author
    if genre:
        book["genre"] = genre

    return True, "Book updated successfully."


def delete_book(isbn):
    """Delete a book if it has no borrowed copies."""
    if isbn not in books:
        return False, "Book not found."

    book = books[isbn]
    borrowed = book["total_copies"] - book["available_copies"]
    if borrowed > 0:
        return False, f"Cannot delete. {borrowed} copies are currently borrowed."

    del books[isbn]
    return True, "Book deleted successfully."


# ===== MEMBER FUNCTIONS =====

def add_member(member_id, name, email):
    """Add a member if ID is unique."""
    for member in members:
        if member["member_id"] == member_id:
            return False, "Member with this ID already exists."

    members.append({
        "member_id": member_id,
        "name": name,
        "email": email,
        "borrowed_books": []
    })
    return True, f"Member '{name}' added successfully."


def update_member(member_id, name=None, email=None):
    """Update member details."""
    for member in members:
        if member["member_id"] == member_id:
            if name:
                member["name"] = name
            if email:
                member["email"] = email
            return True, "Member updated successfully."
    return False, "Member not found."


def delete_member(member_id):
    """Delete a member if they have no borrowed books."""
    for i, member in enumerate(members):
        if member["member_id"] == member_id:
            if len(member["borrowed_books"]) > 0:
                return False, "Cannot delete. Member has borrowed books."
            members.pop(i)
            return True, "Member deleted successfully."
    return False, "Member not found."


# ===== BORROW/RETURN FUNCTIONS =====

def borrow_book(member_id, isbn):
    """Member can borrow up to 3 books if available."""
    # Find member
    member = None
    for m in members:
        if m["member_id"] == member_id:
            member = m
            break
    if not member:
        return False, "Member not found."

    # Check borrow limit
    if len(member["borrowed_books"]) >= 3:
        return False, "Member has already borrowed 3 books (limit reached)."

    # Check if already borrowed this book
    if isbn in member["borrowed_books"]:
        return False, "Member has already borrowed this book."

    # Check book availability
    if isbn not in books:
        return False, "Book not found."

    book = books[isbn]
    if book["available_copies"] < 1:
        return False, "No copies available."

    # Borrow the book
    book["available_copies"] -= 1
    member["borrowed_books"].append(isbn)
    return True, f"Book '{book['title']}' borrowed successfully."


def return_book(member_id, isbn):
    """Return a borrowed book."""
    # Find member
    member = None
    for m in members:
        if m["member_id"] == member_id:
            member = m
            break
    if not member:
        return False, "Member not found."

    # Check if member borrowed this book
    if isbn not in member["borrowed_books"]:
        return False, "Member hasn't borrowed this book."

    # Return the book
    if isbn in books:
        books[isbn]["available_copies"] += 1
    member["borrowed_books"].remove(isbn)
    return True, "Book returned successfully."


# ===== UTILITY FUNCTIONS =====

def get_all_books():
    """Return all books with their ISBN."""
    return [{**book, "isbn": isbn} for isbn, book in books.items()]


def get_all_members():
    """Return all members."""
    return members.copy()


def get_member(member_id):
    """Get a specific member."""
    for member in members:
        if member["member_id"] == member_id:
            return member.copy()
    return None
