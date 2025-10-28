class Book:
    def __init__(self,title, author, isbn, copies):
        self.title=title
        self.author=author
        self.isbn=isbn
        self.copies=copies

    def __str__(self):
        return f"{self.title} by {self.author} {self.isbn} has {self.copies}"        
    
    def borrow(self):
        if self.copies<=0:
            raise Exception("no book found to borrow")
        self.copies=-1

    def return_book(self):
        self.copies+=1

class library:
    def add_book(self,book):
        self.books.append(book)

    # def find_book_by_author(self,author):
    #    return [for b in self.books if b.author.lower==author.lower] 

def __len__(self):
    return(len(self.books))
