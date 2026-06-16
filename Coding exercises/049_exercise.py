class Book:
    def __init__(self, title, author):
        self._title = title
        self._author = author
        
    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, new_title):
        self._title = new_title

    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, new_author):
        self._author = new_author
    
    @property
    def full_description(self):
        return f"The {self.title} by {self.author}"

# Example usage:
b = Book("The Hobbit", "Tolkien")
print(b.title)    # The Hobbit
print(b.author)   # Tolkien

b.title = "The Silmarillion"
print(b.full_description)  # The Silmarillion by Tolkien
