import os

Book_file = "liberary_books.txt"


# Add a new book to  the liberary
def add_book():
    book_id = input("enter book id:")
    title = input("enter book title: ")
    author = input("enetr the author name:")
    quantity = input("enter the quantity of the book:")

    with open(Book_file, "a") as file:
        file.write(f"{book_id},{title},{author},{quantity}\n")

    print ("book added successfully!")

# view books in the liberary
def view_books():
    title_search = input("enter the book title: ")
    with open (Book_file, "r") as file:
        books = file.readlines()
    found = False
    for book in books:
        title, author, quantity = book.strip().split(",")
        
        if title.lower()== title_search.lower():
            print(f"Title: {title}, Author: {author},quantity: {quantity}")
            found = True
            break

    if not found:
        print("book not found in the liberary")
# search a book in the liberary
def search_book():
    book_id = input("enter the book id to search:")
    found = False

    with open(Book_file, "r") as file:
        for line in  file:
            data = line.strip().split(",")

            if data[0] == book_id:
                print("\nBook Found:")
                print("ID", data[0])
                print("title", data[1])
                print("author", data[2])
                print("quantity", data[3])
                found = True
                break
    if not found:
        print("book not found")

# Issue a book from the liberary

def issue_book():
    book_id = input("enter the book id to issue:")

    updated_books = []
    found = False
    with open(Book_file, "r") as file:
        books = file.readlines()
    for book in books:
        data = book.strip().split(",")

        if data[0] == book_id:
            found = True
            quantity = int(data[3])

            if quantity > 0:
                quantity -= 1
                data[3] = str(quantity)
                print("book issued successfully!")
            else:
                print("book is not available")

        updated_books.append(",".join(data))

    with open(Book_file, "w") as file:
        for book in updated_books:
            file.write(book + "\n")
    if not found:
        print("book not found in the liberary")

# return book 
def return_book():
    book_id = input("enter the book id to return:")
    updated_books = []
    found = False

    with open(Book_file, "r") as file:
        books = file.readlines()

    for book in books:
        data = book.strip().split(",")

        if data[0] == book_id:
            found = True
            data[3] = str(int(data[3]) + 1)

        updated_books.append(",".join(data))
    with open(Book_file, "w") as file:
        for book in updated_books:
            file.write(book + "\n")

    if found:
        print("book returned successfully!")
    else:
        print("book id not found")


# delete book
def delete_book():
    book_id = input("enter the book id to delete:")

    found = False

    with open(Book_file, "r") as file:
        books = file.readlines()

    with open(Book_file, "w") as file:
        for book in books:
            data = book.strip().split(",")
        
            if data[0] != book_id:
                file.write(book)
            else:
                found = True

    if found:  
        print("book deleted successfully")
    else:
        print("book id is not found")


# Main Program

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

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
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")

   
