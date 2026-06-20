def add_book(catalog, book_id, title, author, year):
    """Add a new book to the catalog (dict: book_id -> (title, author, year))."""
    catalog[book_id] = (title, author, year)
    print(f"Added: [{book_id}] '{title}' by {author} ({year})")

def borrow_book(catalog, borrowed_books, book_id):
    """Borrow a book only if it exists in catalog and isn't already borrowed."""
    if book_id not in catalog:
        print(f"Cannot borrow: Book ID {book_id} does not exist.")
        return
    if book_id in borrowed_books:
        print(f"Cannot borrow: Book ID {book_id} is already borrowed.")
        return
    borrowed_books.append(book_id)
    title = catalog[book_id][0]
    print(f"Borrowed: [{book_id}] '{title}'")

def return_book(borrowed_books, book_id):
    """Return a borrowed book by removing it from the borrowed_books list."""
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print(f"Returned: Book ID {book_id}")
    else:
        print(f"Cannot return: Book ID {book_id} was not borrowed.")

def register_member(members, member_id):
    """Register a member; sets automatically ignore duplicates."""
    if member_id in members:
        print(f"Member {member_id} is already registered (ignored).")
    else:
        members.add(member_id)
        print(f"Registered member: {member_id}")

def show_available(catalog, borrowed_books):
    """Print all books currently NOT borrowed."""
    print("\nAvailable Books:")
    available_found = False
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"  [{book_id}] '{title}' by {author} ({year})")
            available_found = True
    if not available_found:
        print("  No books currently available.")

def main():
    catalog = {}
    borrowed_books = []
    members = set()

    print("--- Adding Books ---")
    add_book(catalog, 201, "Atomic Habits", "James Clear", 2018)
    add_book(catalog, 202, "The Alchemist", "Paulo Coelho", 1988)
    add_book(catalog, 203, "Sapiens", "Yuval Noah Harari", 2011)
    add_book(catalog, 204, "The Da Vinci Code", "Dan Brown", 2003)

    print("\n--- Registering Members ---")
    register_member(members, 501)
    register_member(members, 502)
    register_member(members, 503)
    register_member(members, 502)

    print("\n--- Borrowing Books ---")
    borrow_book(catalog, borrowed_books, 202)
    borrow_book(catalog, borrowed_books, 204)
    borrow_book(catalog, borrowed_books, 202)

    print("\n--- Returning Books ---")
    return_book(borrowed_books, 204)

    show_available(catalog, borrowed_books)

    print(f"\nFinal members set: {members}")
    print(f"Currently borrowed: {borrowed_books}")

if __name__ == "__main__":
    main()