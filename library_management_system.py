import csv
import os

BOOKS_FILE = "books.csv"
ISSUED_FILE = "issued_books.csv"

# Create files if they don't exist
if not os.path.exists(BOOKS_FILE):
    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Book ID", "Book Name"])

if not os.path.exists(ISSUED_FILE):
    with open(ISSUED_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Book ID", "Book Name", "Student Name"])


def add_book():
    book_id = input("Enter Book ID: ")
    book_name = input("Enter Book Name: ")

    with open(BOOKS_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([book_id, book_name])

    print("Book added successfully!")


def view_books():
    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\nAvailable Books:")
        found = False
        for row in reader:
            found = True
            print(f"ID: {row[0]}, Name: {row[1]}")

        if not found:
            print("No books available.")


def search_book():
    search = input("Enter Book ID or Name: ").lower()

    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        found = False
        for row in reader:
            if search == row[0].lower() or search == row[1].lower():
                print(f"Book Found -> ID: {row[0]}, Name: {row[1]}")
                found = True

        if not found:
            print("Book not found.")


def issue_book():
    book_id = input("Enter Book ID to issue: ")
    student_name = input("Enter Student Name: ")

    books = []
    issued_book = None

    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            if row[0] == book_id:
                issued_book = row
            else:
                books.append(row)

    if issued_book:
        with open(BOOKS_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(books)

        with open(ISSUED_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([issued_book[0], issued_book[1], student_name])

        print("Book issued successfully!")
    else:
        print("Book not found.")


def return_book():
    book_id = input("Enter Book ID to return: ")

    issued_books = []
    returned_book = None

    with open(ISSUED_FILE, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            if row[0] == book_id:
                returned_book = row
            else:
                issued_books.append(row)

    if returned_book:
        with open(ISSUED_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(issued_books)

        with open(BOOKS_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([returned_book[0], returned_book[1]])

        print("Book returned successfully!")
    else:
        print("Book not found in issued books.")


def delete_book():
    book_id = input("Enter Book ID to delete: ")

    books = []
    deleted = False

    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            if row[0] == book_id:
                deleted = True
            else:
                books.append(row)

    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(books)

    if deleted:
        print("Book deleted successfully!")
    else:
        print("Book not found.")


def view_issued_books():
    with open(ISSUED_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\nIssued Books:")
        found = False

        for row in reader:
            found = True
            print(f"ID: {row[0]}, Name: {row[1]}, Student: {row[2]}")

        if not found:
            print("No issued books.")


def count_books():
    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        count = sum(1 for row in reader)

    print("Total Books:", count)


while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. View Issued Books")
    print("8. Count Books")
    print("9. Exit")

    choice = input("Enter your choice: ")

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
        delete_book()
    elif choice == "7":
        view_issued_books()
    elif choice == "8":
        count_books()
    elif choice == "9":
        print("Thank you for using Library Management System!")
        break
    else:
        print("Invalid choice!")
