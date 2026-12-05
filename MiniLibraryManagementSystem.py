# ✅ Project 6: Mini Library Management System
# Practice dictionaries, sets, loops, and string methods.

# Library dictionary:

# library = {
#     "Python101": "Available",
#     "DataScience": "Available",
#     "Algorithms": "Available"
# }
# Menu options:

# 1 - Add Book
# 2 - Borrow Book
# 3 - Return Book
# 4 - View All Books
# 5 - Exit
# Features:

# Add new book (Available)
# Borrow → Borrowed
# Return → Available
# Show all books + statistics
# Exit

# 👉 Extra:
# Make book names case-insensitive (lower()).
# Track borrowed books in a set.
# Prevent adding duplicate books.

library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Available"
}
borrow_library = set()

while True:
    print("\n--- MINI LIBRARY ---")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        book_name = input("Enter book name: ").strip().lower()
        if book_name in library:
            print("This book already exists!")
        else:
            library[book_name] = "Available"
            print("Book added successfully!")

    elif choice == "2":
        book_name = input("Enter book name: ").strip().lower()
        if book_name not in library:
            print("Book not found!")
        elif library[book_name] == "Borrowed":
            print("This book is already borrowed!")
        else:
            library[book_name] = "Borrowed"
            borrow_library.add(book_name)
            print("Book borrowed successfully!")

    elif choice == "3":
        book_name = input("Enter book name: ").strip().lower()
        if book_name not in library:
            print("Book not found!")
        elif library[book_name] == "Available":
            print("Book is already available!")
        else:
            library[book_name] = "Available"
            borrow_library.discard(book_name)
            print("Book returned successfully!")

    elif choice == "4":
        print("All books:")
        for name, status in library.items():
            print(f"{name}: {status}")
        print(f"Total books: {len(library)}")
        print(f"Borrowed books: {len(borrow_library)}")
        print(f"Available books: {len(library) - len(borrow_library)}")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")