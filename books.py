from fastapi import FastAPI

app = FastAPI()

BOOKS = [
    {"title": "Book 1", "author": "Author 1", "subject": "Subject 1", "rating": 4.5},
    {"title": "Book 2", "author": "Author 2", "subject": "Subject 2", "rating": 4.5},
    {"title": "Book 3", "author": "Author 3", "subject": "Subject 3", "rating": 4.5},
    {"title": "Book 4", "author": "Author 4", "subject": "Subject 4", "rating": 4.5},
    {"title": "Book 5", "author": "Author 5", "subject": "Subject 5", "rating": 4.5},
    {"title": "Book 6", "author": "Author 6", "subject": "Subject 6", "rating": 4.5},
    {"title": "Book 7", "author": "Author 7", "subject": "Subject 7", "rating": 4.5},
    {"title": "Book 8", "author": "Author 8", "subject": "Subject 8", "rating": 4.5},
    {"title": "Book 9", "author": "Author 9", "subject": "Subject 9", "rating": 4.5},
    {"title": "Book 10", "author": "Author 10", "subject": "Subject 10", "rating": 4.5},
]

@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}  