from fastapi import FastAPI, status
from pydantic import BaseModel
from fastapi.exceptions import HTTPException

books=[
    {
        "id": 1, "title": "Book One", "author": "Author One"
    },
    {
        "id": 2, "title": "Book Two", "author": "Author Two"
    },
    {
        "id": 3, "title": "Book Three", "author": "Author Three"
    },
    {
        "id": 4, "title": "Book Four", "author": "Author Four"
    }
]    

app=FastAPI()

@app.get("/books")
def get_books():
    return books

@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
        

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")




class Book(BaseModel):
    id: int
    title: str
    author: str



@app.post("/add_book")
def add_book(book: Book):
    new_book = book.model_dump()
    books.append(new_book)
    return {"message": "Book added successfully", "book": new_book}

@app.put("/books/{book_id}")
def update_book(book_id: int, update_book: Book):
    for book in books:
        if book["id"] == book_id:
            book["title"] = update_book.title
            book["author"] = update_book.author
            return {"message": "Book updated successfully", "book": book}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")