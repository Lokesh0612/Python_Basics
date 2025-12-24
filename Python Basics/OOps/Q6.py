"""Q6. Create a class Book with:
•	instance attributes title, author
•	a class variable total_books
•	a class method from_string(cls, book_str) that creates an object from "title-author" format
•	a static method is_valid_title(title) that checks if title has at least 3 characters
•	increment total_books for every book created
Demonstrate:
•	Creating books using both the constructor and the class method
•	Validating titles before creation
"""
class Book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
    @classmethod
    def from_string(cls,book_str):
        cls.total_books += 1
        title,author=book_str.split("-")
        cls.total_books+=1
        return cls(title,author)
    @staticmethod
    def is_valid_title(title):
        if len(title)>3:
            return True
        return False
obj=Book.from_string("fghj-jhgfcx")
print(obj.total_books) #1
obj1=Book.from_string("A-B")
print(obj.total_books) #2
obj2=Book.from_string("A-hjB")
print(obj.total_books) #3
obj12=obj.is_valid_title("df")
print(obj12)