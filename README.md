# 📚 Library Management System

A simple, menu-driven Library Management System built using Python. This project demonstrates fundamental Python programming concepts through a practical application that allows users to manage a collection of books, track their availability, and handle borrowing and returning operations.

## ✨ Features

- **Add Books:** Add books to the library collection with their titles and authors.
- **View Books:** Display all books along with their availability status.
- **Search Books:** Find books by title.
- **Search by Author:** Retrieve all books written by a particular author.
- **Borrow Books:** Borrow an available book and automatically update its availability status.
- **Return Books:** Return borrowed books and make them available again.
- **Availability Tracking:** Prevent users from borrowing an already borrowed book or returning a book that is already available.

## 🛠️ Technologies Used

- Python 3
- Built-in Python data structures (Lists and Dictionaries)
- Conditional Statements
- Loops and Functions
- String Manipulation

## 📂 Project Structure

```text
Library-Management-System/
│
├── library.py
└── README.md
```

## ⚙️ How It Works

The application maintains a collection of books using a Python list of dictionaries.

Each book contains the following attributes:

```python
{
    "title": "The Hobbit",
    "author": "J.R.R. Tolkien",
    "available": True
}
```

The `available` attribute tracks whether a book can be borrowed.

- `True`: The book is available.
- `False`: The book is currently borrowed.

When a book is borrowed or returned, its availability status is updated without removing it from the library collection.

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your system.

Check your Python version:

```bash
python --version
```

### Installation

1. Clone this repository:

```bash
git clone [text](https://github.com/ojaswini-pixie/Library-management-system-basic)
```

2. Navigate to the project directory:

```bash
cd Library-Management-System
```

3. Run the Python program:

```bash
python library.py
```

## 🎯 Learning Objectives

This project was developed to apply fundamental Python concepts to a real-world scenario, including:

- Creating and managing functions.
- Working with lists and dictionaries.
- Implementing conditional logic and loops.
- Searching and filtering records.
- Managing application state using Boolean values.
- Handling user input and validating operations.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- Interactive command-line menu.
- Persistent storage using JSON or SQLite.
- User login and registration.
- Tracking which user borrowed each book.
- Support for multiple copies of the same book.
- Borrowing history and due-date tracking.

## 👩‍💻 Author

**Ojaswini Chakravarthy**

GitHub: [Your GitHub Profile]([text](https://github.com/ojaswini-pixie))

---

*Built as a hands-on Python project to strengthen programming fundamentals and explore application development.*