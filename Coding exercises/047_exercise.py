class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

# Code duplication        
class Ebook_1(Book):
    def __init__(self,title,author,file_size):
        self.title = title
        self.author = author
        self.file_size = file_size
        
# Explicit_Call

class Ebook_2(Book):
    def __init__(self,title,author,file_size):
        Book.__init__(self,title,author)
        self.file_size = file_size
        
# Super()

class Ebook_3(Book):
    def __init__(self, title, author,file_size):
        super().__init__(title, author)
        self.file_size = file_size
        

        
        