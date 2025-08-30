"""
    books: A list of dictionaries, each representing a book with keys:
        - "title": str
        - "pages": int
        - "genre": str

    Returns:
        - List of titles of books with less than 300 pages
        - Set of unique genres
        - Dictionary mapping title to page count
        - List of reduced page counts after applying 15% reduction
"""

books = [
    {"title": "Atomic Habits", "pages": 320, "genre": "Self-help"},
    {"title": "The Alchemist", "pages": 208, "genre": "Fiction"},
    {"title": "Sapiens", "pages": 498, "genre": "History"},
    {"title": "Ikigai", "pages": 190, "genre": "Philosophy"},
    {"title": "1984", "pages": 328, "genre": "Dystopian"},
    {"title": "The Psychology of Money", "pages": 252, "genre": "Finance"},
]


def process_books(books: list[dict]) -> tuple[list[str], set[str], dict[str, int], list[int]]:
    
    less_than_300 = [book["title"] 
                     for book in books 
                     if book["pages"] < 300]
    
    unique_genre = {book["genre"] 
                    for book in books}
    
    page_mapping = {book["title"]:book["pages"] for book in books}
    
    reduce_page_count = list(int((book["pages"]*0.85 for book in books)))
    
    return (less_than_300,unique_genre,page_mapping,reduce_page_count)
    # Your implementation here
    
print(process_books(books))
