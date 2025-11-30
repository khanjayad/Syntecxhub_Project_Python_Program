import json
import os

FILE_NAME = "books.json"


class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


class Library:
    def __init__(self):
        self.books = {}
        self.load_books()

    def load_books(self):
        if not os.path.exists(FILE_NAME):
            return
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)
                for item in data:
                    book = Book(item["id"], item["title"], item["author"], item["issued"])
                    self.books[book.book_id] = book
        except json.JSONDecodeError:
            print("⚠ Error reading JSON. Starting with empty records.")

    def save_books(self):
        with open(FILE_NAME, "w") as file:
            json.dump([b.to_dict() for b in self.books.values()], file, indent=4)

    def add_book(self, book):
        if book.book_id in self.books:
            print("❌ Error: Book ID already exists!")
            return
        self.books[book.book_id] = book
        self.save_books()
        print("✔ Book added successfully!")

    def search(self, keyword):
        result = [
            b for b in self.books.values()
            if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower()
        ]
        return result

    def issue_book(self, book_id):
        if book_id not in self.books:
            print("❌ Book not found!")
            return
        if self.books[book_id].issued:
            print("⚠ Book already issued!")
            return
        self.books[book_id].issued = True
        self.save_books()
        print("✔ Book issued successfully!")

    def return_book(self, book_id):
        if book_id not in self.books:
            print("❌ Book not found!")
            return
        if not self.books[book_id].issued:
            print("⚠ Book was not issued!")
            return
        self.books[book_id].issued = False
        self.save_books()
        print("✔ Book returned successfully!")

    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.issued)
        available = total - issued
        print("\n===== LIBRARY REPORT =====")
        print(f"Total Books     : {total}")
        print(f"Issued Books    : {issued}")
        print(f"Available Books : {available}")
        print("==========================")

    def list_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n===== BOOK INVENTORY =====")
        print(f"{'ID':<10}{'Title':<25}{'Author':<20}{'Status':<10}")
        print("-" * 65)
        for b in self.books.values():
            status = "Issued" if b.issued else "Available"
            print(f"{b.book_id:<10}{b.title:<25}{b.author:<20}{status:<10}")
        print("-" * 65)


def menu():
    library = Library()
    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. List Books")
        print("6. Report")
        print("7. Exit")
        print("=========================")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            book = Book(book_id, title, author)
            library.add_book(book)

        elif choice == "2":
            keyword = input("Enter title/author to search: ")
            results = library.search(keyword)
            if results:
                print("\nSearch Results:")
                for b in results:
                    print(f"- {b.book_id}: {b.title} by {b.author}")
            else:
                print("No matching books found.")

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)

        elif choice == "5":
            library.list_books()

        elif choice == "6":
            library.report()

        elif choice == "7":
            print("Goodbye! 👋")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    menu()
