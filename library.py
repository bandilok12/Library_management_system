import os

BOOK_FILE = "books.txt"
ISSUED_FILE = "issued_books.txt"


def create_files():
    if not os.path.exists(BOOK_FILE):
        open(BOOK_FILE, "w").close()

    if not os.path.exists(ISSUED_FILE):
        open(ISSUED_FILE, "w").close()


def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    with open(BOOK_FILE, "a") as file:
        file.write(f"{book_id}|{title}|{author}\n")

    print("\nBook Added Successfully!\n")


def view_books():
    with open(BOOK_FILE, "r") as file:
        books = file.readlines()

    if not books:
        print("\nNo Books Available.\n")
        return

    print("\n========== AVAILABLE BOOKS ==========")

    for book in books:
        book_id, title, author = book.strip().split("|")
        print(f"{book_id} | {title} | {author}")

    print()


def search_book():
    keyword = input("Enter Book Title or Author: ").lower()

    found = False

    with open(BOOK_FILE, "r") as file:
        books = file.readlines()

    for book in books:
        book_id, title, author = book.strip().split("|")

        if keyword in title.lower() or keyword in author.lower():
            print(f"\n{book_id} | {title} | {author}")
            found = True

    if not found:
        print("\nBook Not Found.\n")


def issue_book():
    book_id = input("Enter Book ID to Issue: ")
    student = input("Enter Student Name: ")

    with open(BOOK_FILE, "r") as file:
        books = file.readlines()

    updated_books = []
    issued = False

    for book in books:
        b_id, title, author = book.strip().split("|")

        if b_id == book_id:
            with open(ISSUED_FILE, "a") as issue:
                issue.write(f"{b_id}|{title}|{author}|{student}\n")
            issued = True
        else:
            updated_books.append(book)

    with open(BOOK_FILE, "w") as file:
        file.writelines(updated_books)

    if issued:
        print("\nBook Issued Successfully!\n")
    else:
        print("\nBook ID Not Found.\n")


def return_book():
    book_id = input("Enter Book ID to Return: ")

    with open(ISSUED_FILE, "r") as file:
        books = file.readlines()

    updated_issued = []
    returned = False

    for book in books:
        b_id, title, author, student = book.strip().split("|")

        if b_id == book_id:
            with open(BOOK_FILE, "a") as library:
                library.write(f"{b_id}|{title}|{author}\n")
            returned = True
        else:
            updated_issued.append(book)

    with open(ISSUED_FILE, "w") as file:
        file.writelines(updated_issued)

    if returned:
        print("\nBook Returned Successfully!\n")
    else:
        print("\nBook ID Not Found.\n")


def view_issued_books():
    with open(ISSUED_FILE, "r") as file:
        books = file.readlines()

    if not books:
        print("\nNo Issued Books.\n")
        return

    print("\n========== ISSUED BOOKS ==========")

    for book in books:
        b_id, title, author, student = book.strip().split("|")
        print(f"{b_id} | {title} | {author} | Issued To: {student}")

    print()


def menu():
    print("===================================")
    print(" LIBRARY MANAGEMENT SYSTEM ")
    print("===================================")
    while True:
        print("\n1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Books")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            view_issued_books()

        elif choice == "7":
            print("\nThank You For Using Library Management System.")
            break

        else:
            print("\nInvalid Choice! Please Try Again.\n")


create_files()
menu()
