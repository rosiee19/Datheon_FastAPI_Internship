from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class BookBase(BaseModel):
    """Fields shared by every book schema."""
    title: str = Field(..., min_length=1, max_length=200, examples=["Atomic Habits"])
    author: str = Field(..., min_length=1, max_length=100, examples=["James Clear"])
    genre: str = Field(..., min_length=1, max_length=50, examples=["Self-help"])
    price: float = Field(..., gt=0, examples=[499.0], description="Price must be greater than 0")
    published_year: int = Field(..., ge=1000, le=datetime.now().year, examples=[2018])
    isbn: Optional[str] = Field(
        default=None,
        pattern=r"^\d{10}(\d{3})?$",
        examples=["9781847941831"],
        description="10 or 13 digits, no dashes",
    )
    in_stock: bool = True


class BookCreate(BookBase):
    """Request body for POST /books."""
    pass


class BookUpdate(BookBase):
    """Request body for PUT /books/{id} (full replacement)."""
    pass


class Book(BookBase):
    """What the API returns: a book plus its server-generated id."""
    id: int