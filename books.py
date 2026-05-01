import random  # we use this to generate random book IDs
from datetime import date  #this to work with dates

class Book:
    """  
    in this class each book has a randomly generated unque ID (so every book is unique),
    title, author, year, publisher, number of total copies and available copies, publication date
    """

    def __init__(self, title, author, year, publisher, num_copies, publication_date):
        """
        the constructor will run when we create a new book object
        the parameters are made private using __ encapsulation in oop 
        
        """
        try:
            self.__book_id = random.randint(1000,9999) #will generate a random id between 1000 and 9999

            #stores title and make sure its not empty, will do the same to the rest
            if not title or not isinstance(title, str):
                raise ValueError("The title must not be empty string")
            self.__title = title

            if not author or not isinstance(author, str):
                raise ValueError("The author must not be an empty string")
            self.__author = author
            
            if not isinstance(year, int) or year < 0:
                raise ValueError("The year must be a whole number") #input must be whole number
            self.__year = year

            if not publisher or not isinstance(publisher, str):
                raise ValueError("Publisher cannot not be empty string")
            self.__publisher = publisher

            # Store number of copies - must be at least 1
            if not isinstance(num_copies, int) or num_copies < 1:
                raise ValueError("The number of copies must be minimum 1")
            self.__num_copies = num_copies

            # Available copies starts the same as total copies
            self.__available_copies = num_copies

            # Store the publication date as a string
            if not publication_date or not isinstance(publication_date, str):
                raise ValueError("Please give publication date in DD/MM/YYYY format")
            self.__publication_date = publication_date
            
        # If something goes wrong, the error message will be displayed   
        except ValueError as e:
            print(f"An error was encountered while creating book: {e}")
            raise
        
   #the set methods below let us modify a specific attribute

    def set_title(self, new_title):
        #this is to change the book's title
        try:
            if not new_title or not isinstance(new_title, str):
                raise ValueError("The title must not be an empty string")
            self.__title = new_title
            print(f"The title has been updated to: {new_title}")
        except ValueError as e:
            print(f"An error was encountered while setting title: {e}")

    def set_author(self, new_author):
        try:
            if not new_author or not isinstance(new_author, str):
                raise ValueError("The author must not be an empty string")
            self.__author = new_author
            print(f"The author has been updated to: {new_author}")
        except ValueError as e:
            print(f"An error was encountered while setting author: {e}")

    def set_year(self, new_year):
        try:
            if not isinstance(new_year, int) or new_year < 0:
                raise ValueError("The year must be a whole number")
            self.__year = new_year
            print(f"The year has been updated to: {new_year}")
        except ValueError as e:
            print(f"An error was encountered while setting year: {e}")

    def set_publisher(self, new_publisher):
        try:
            if not new_publisher or not isinstance(new_publisher, str):
                raise ValueError("The publisher must not be an empty string")
            self.__publisher = new_publisher
            print(f"The publisher has been updated to: {new_publisher}")
        except ValueError as e:
            print(f"An error was encountered while setting publisher: {e}")

    def set_num_copies(self, new_num_copies):
        try:
            if not isinstance(new_num_copies, int) or new_num_copies < 0:
                raise ValueError("The number of copies must be a greater than zero")
            self.__num_copies = new_num_copies
            print(f"The number of copies has been updated to: {new_num_copies}")
        except ValueError as e:
            print(f"An error was encountered while setting number of copies: {e}")

    def set_publication_date(self, new_date):
        try:
            if not new_date or not isinstance(new_date, str):
                raise ValueError("The publication date must not be an empty string")
            self.__publication_date = new_date
            print(f"The publication date has been updated to: {new_date}")
        except ValueError as e:
            print(f"An error was encountered while setting publication date: {e}")

    # The getter methods below returns a specific attribute

    def get_book_id(self):
         return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_year(self):
        return self.__year

    def get_publisher(self):
        return self.__publisher

    def get_num_copies(self):
        return self.__num_copies

    def get_available_copies(self):
        return self.__available_copies

    def get_publication_date(self):
        return self.__publication_date

    def borrow_copy(self):
        #decreases available copies by 1 when someone borrows the book
        try:
            if self.__available_copies <= 0:
                print(f"Sorry, no copies of '{self.__title}' are available right now")
                return False
            self.__available_copies -= 1
            return True
        except Exception as e:
            print(f"An error was encountered while borrowing copy: {e}")
            return False

    def return_copy(self):
        #increases available copies by 1 when someone returns the book
        try:
            if self.__available_copies >= self.__num_copies:
                print("Cannot return more copies than the library owns")
                return False
            self.__available_copies += 1
            return True
        except Exception as e:
            print(f"An error was encountered while returning copy: {e}")
            return False

    def __str__(self):
        
        return (
            f"  The book ID: {self.__book_id}\n"
            f"  The title: {self.__title}\n"
            f"  The author: {self.__author}\n"
            f"  The year: {self.__year}\n"
            f"  The Publisher: {self.__publisher}\n"
            f"  The total number of copies: {self.__num_copies}\n"
            f"  The number of available Copies: {self.__available_copies}\n"
            f"  the publication date: {self.__publication_date}"
        )
