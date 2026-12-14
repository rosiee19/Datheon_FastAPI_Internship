from itertools import count
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, status

from schemas import Book, BookCreate, BookUpdate

app = FastAPI(
    title="BookStore REST API",
    description="A simple async CRUD API for managing books, built with FastAPI and Pydantic.",
    version="1.0.0",
)

# ---- In-memory "database" (data resets when the server restarts) ----
books_db: dict[int, Book] = {}
id_counter = count(start=1)


def get_book_or_404(book_id: int) -> Book:
    book = books_db.get(book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found",
        )
    return book


def check_isbn_unique(isbn: Optional[str], exclude_id: Optional[int] = None) -> None:
    if isbn is None:
        return
    for existing in books_db.values():
        if existing.isbn == isbn and existing.id != exclude_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"A book with ISBN {isbn} already exists",
            )


@app.get("/", tags=["Health"])
async def root():
    return {"message": "BookStore API is running. Visit /docs for the interactive docs."}


# ---------------- CREATE ----------------
@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED, tags=["Books"])
async def create_book(payload: BookCreate):
    check_isbn_unique(payload.isbn)
    book_id = next(id_counter)
    book = Book(id=book_id, **payload.model_dump())
    books_db[book_id] = book
    return book


# ---------------- READ (list + filters) ----------------
@app.get("/books", response_model=list[Book], tags=["Books"])
async def list_books(
    author: Optional[str] = Query(None, description="Filter by author (partial match)"),
    genre: Optional[str] = Query(None, description="Filter by genre (exact, case-insensitive)"),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    in_stock: Optional[bool] = Query(None, description="true = only in stock"),
    search: Optional[str] = Query(None, description="Search in title"),
    skip: int = Query(0, ge=0, description="How many results to skip"),
    limit: int = Query(10, ge=1, le=100, description="Max results to return"),
):
    results = list(books_db.values())

    if author:
        results = [b for b in results if author.lower() in b.author.lower()]
    if genre:
        results = [b for b in results if b.genre.lower() == genre.lower()]
    if min_price is not None:
        results = [b for b in results if b.price >= min_price]
    if max_price is not None:
        results = [b for b in results if b.price <= max_price]
    if in_stock is not None:
        results = [b for b in results if b.in_stock == in_stock]
    if search:
        results = [b for b in results if search.lower() in b.title.lower()]

    return results[skip : skip + limit]


# ---------------- READ (single) ----------------
@app.get("/books/{book_id}", response_model=Book, tags=["Books"])
async def get_book(book_id: int):
    return get_book_or_404(book_id)


# ---------------- UPDATE ----------------
@app.put("/books/{book_id}", response_model=Book, tags=["Books"])
async def update_book(book_id: int, payload: BookUpdate):
    get_book_or_404(book_id)
    check_isbn_unique(payload.isbn, exclude_id=book_id)
    updated = Book(id=book_id, **payload.model_dump())
    books_db[book_id] = updated
    return updated


# ---------------- DELETE ----------------
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Books"])
async def delete_book(book_id: int):
    get_book_or_404(book_id)
    del books_db[book_id]