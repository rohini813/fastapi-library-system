from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# ----------------------------
# DATA
# ----------------------------

books = []
borrowed_books = []

# ----------------------------
# MODEL
# ----------------------------

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float
    available: bool = True

# ----------------------------
# HELPER FUNCTION
# ----------------------------

def find_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


# ----------------------------
# HOME ROUTE
# ----------------------------

@app.get("/")
def home():
    return {"message": "Library Book API Working"}


# ----------------------------
# ADD BOOK
# ----------------------------

@app.post("/books")
def add_book(book: Book):
    books.append(book.dict())
    return {"message": "Book added", "book": book}


# ----------------------------
# GET ALL BOOKS
# ----------------------------

@app.get("/books")
def get_books():
    return books


# ----------------------------
# COUNT BOOKS
# ----------------------------

@app.get("/books/count")
def count_books():
    return {"total_books": len(books)}


# ----------------------------
# SEARCH BOOK
# ----------------------------

@app.get("/books/search")
def search_books(keyword: Optional[str] = None):

    if keyword:
        result = [b for b in books if keyword.lower() in b["title"].lower()]
        return result

    return books


# ----------------------------
# SORT BOOKS
# ----------------------------

@app.get("/books/sort")
def sort_books():
    sorted_books = sorted(books, key=lambda x: x["price"])
    return sorted_books


# ----------------------------
# PAGINATION
# ----------------------------

@app.get("/books/page")
def pagination(skip: int = 0, limit: int = 5):
    return books[skip: skip + limit]


# ----------------------------
# GET BOOK BY ID
# ----------------------------

@app.get("/books/{book_id}")
def get_book(book_id: int):

    book = find_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


# ----------------------------
# UPDATE BOOK
# ----------------------------

@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):

    book = find_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    book.update(updated_book.dict())

    return {"message": "Book updated", "book": book}


# ----------------------------
# DELETE BOOK
# ----------------------------

@app.delete("/books/{book_id}")
def delete_book(book_id: int):

    book = find_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    books.remove(book)

    return {"message": "Book deleted"}


# ----------------------------
# BORROW BOOK
# ----------------------------

@app.post("/borrow/{book_id}")
def borrow_book(book_id: int):

    book = find_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if not book["available"]:
        raise HTTPException(status_code=400, detail="Already borrowed")

    book["available"] = False
    borrowed_books.append(book)

    return {"message": "Book borrowed"}


# ----------------------------
# RETURN BOOK
# ----------------------------

@app.post("/return/{book_id}")
def return_book(book_id: int):

    book = find_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    book["available"] = True

    return {"message": "Book returned"}


# ----------------------------
# BORROWED BOOK LIST
# ----------------------------

@app.get("/borrowed")
def borrowed_list():
    return borrowed_books


# ----------------------------
# COMBINED BROWSING
# ----------------------------

@app.get("/browse")
def browse(
    keyword: Optional[str] = None,
    sort: Optional[bool] = False,
    skip: int = 0,
    limit: int = 5,
):

    result = books

    if keyword:
        result = [b for b in result if keyword.lower() in b["title"].lower()]

    if sort:
        result = sorted(result, key=lambda x: x["price"])

    return result[skip: skip + limit]