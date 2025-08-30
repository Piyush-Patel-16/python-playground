library_books = {
    "Fiction": ["Book1", "Book2", "Book3"],
    "Science": ["Book2", "Book4"],
    "History": ["Book1", "Book5"]
}


all_books = {books 
             for i in library_books.values() 
             for books in i}

genres_with_book2 = {genres 
                     for genres , book_ in library_books.items() 
                     if "Book2" in book_}

print(all_books)

print(genres_with_book2)