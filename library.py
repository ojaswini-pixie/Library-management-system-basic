


books = []
def add_book(title, author):
    book = {
        'title': title,
        'author': author,
        'available': True
    }
    books.append(book)

add_book("The Great Gatsby", "F. Scott Fitzgerald")
add_book("To Kill a Mockingbird", "Harper Lee")
add_book("1984", "George Orwell")
add_book("Pride and Prejudice", "Jane Austen")
add_book("The Catcher in the Rye", "J.D. Salinger")
add_book("The Hobbit", "J.R.R. Tolkien")
add_book("Moby-Dick", "Herman Melville")
add_book("War and Peace", "Leo Tolstoy")
add_book("The Odyssey", "Homer")
add_book("Crime and Punishment", "Fyodor Dostoevsky")
add_book("The Brothers Karamazov", "Fyodor Dostoevsky")
add_book("Brave New World", "Aldous Huxley")
add_book("The Lord of the Rings", "J.R.R. Tolkien")
add_book("The Divine Comedy", "Dante Alighieri")
add_book("The Iliad", "Homer")
add_book("The Picture of Dorian Gray", "Oscar Wilde")
add_book("The Grapes of Wrath", "John Steinbeck")
add_book("The Sun Also Rises", "Ernest Hemingway")
add_book("The Old Man and the Sea", "Ernest Hemingway")
add_book("The Scarlet Letter", "Nathaniel Hawthorne")

def list_books():
    if not books:
        print("No books in the collection.")
        return
    
    print("Books in the collection:")
    
    for book in books:
        status = "Available" if book["available"] else "Not Available"
        print(f'- "{book["title"]}" by {book["author"]} |- Status: {status}')
              
              

def find_book(title):
    input_title = title.strip()
    for book in books:
        if book['title'].lower() == input_title.lower():
            print(f'Found: "{book["title"]}" by {book["author"]}')
            return
    print(f'Book "{input_title}" not found in the collection.')


def find_books_by_author(author):
    input_author = author.strip()
    found_books = [book for book in books if book['author'].lower() == input_author.lower()]
    if not found_books:
        print(f'No books by {input_author} found in the collection.')
        return
    print(f'Books by {input_author}:')
    for book in found_books:
        print(f'- "{book["title"]}"')

def borrow_book(title):
    input_title = title.strip()

    for book in books:
        if book['title'].lower() == input_title.lower():

           if book['available']:
                book['available'] = False
                print(f'You have borrowed "{book["title"]}" by {book["author"]}. Enjoy reading!')

           else:
                print(f'Sorry, "{book["title"]}" by {book["author"]} is currently not available for borrowing.')
                return
        else:
           print(f'Book "{input_title}" not found in the collection.')


def return_book(title):
    input_title = title.strip()

    for book in books:
        if book['title'].lower() == input_title.lower():

            if not book['available']:
                book['available'] = True

                print(f'You have returned "{book["title"]}". Thank you!')

            else:
                print(f'"{book["title"]}" was not borrowed.')

            return

    print(f'Book "{input_title}" not found in the collection.')

def main():
        while True:
            print("\nLibrary Management System")
            print("1. List all books")
            print("2. Find a book by title")
            print("3. Find books by author")
            print("4. Borrow a book")
            print("5. Return a book")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ")

            if choice == '1':
                list_books()
            elif choice == '2':
                title = input("Enter the title of the book: ")
                find_book(title)
            elif choice == '3':
                author = input("Enter the author's name: ")
                find_books_by_author(author)
            elif choice == '4':
                title = input("Enter the title of the book to borrow: ")
                borrow_book(title)
            elif choice == '5':
                title = input("Enter the title of the book to return: ")
                return_book(title)
            elif choice == '6':
                print("Exiting the Library Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


main()