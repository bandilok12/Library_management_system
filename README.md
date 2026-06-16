# Library Management System

## Project Overview

The Library Management System is a Python-based console application developed to manage library records efficiently. The system allows users to add books, view available books, search books, issue books to students, return books, and maintain records using text files.

## Features

* Add new books
* View available books
* Search books by title or author
* Issue books to students
* Return books
* View issued books
* Automatic record management using file handling
* Menu-driven interface

## Project Structure

Library_Management_System/

├── library.py

├── books.txt

├── issued_books.txt

└── README.md

## Technologies Used

* Python 3
* Functions
* Loops
* File Handling

## Files Description

### library.py

Main source code containing all functionalities of the Library Management System.

### books.txt

Stores available books.

Format:

BookID|BookTitle|Author

Example:

101|Python Programming|John Smith

### issued_books.txt

Stores issued books information.

Format:

BookID|BookTitle|Author|StudentName

Example:

101|Python Programming|John Smith|Rahul

## How to Run

### Step 1: Install Python

Download and install Python 3 from:
https://www.python.org/downloads/

### Step 2: Open Terminal or Command Prompt

Navigate to the project directory:

cd Library_Management_System

### Step 3: Run the Program

python library.py

or

python3 library.py

### Step 4: Use the Menu

1. Add Book
2. View Books
3. Search Book
4. Issue Book
5. Return Book
6. View Issued Books
7. Exit

## Sample Output

===================================

LIBRARY MANAGEMENT SYSTEM

===================================

1. Add Book
2. View Books
3. Search Book
4. Issue Book
5. Return Book
6. View Issued Books
7. Exit

Enter Choice: 1

Enter Book ID: 101

Enter Book Title: Python Programming

Enter Author Name: John Smith

Book Added Successfully!

## Future Enhancements

* Student Login System
* Due Date Management
* Fine Calculation
* Book Categories
* ISBN Search
* Book Availability Status


