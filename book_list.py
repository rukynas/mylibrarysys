from books import Book  # we need the Book class to work with book objects


class BookList:
    """
    this class manages a collection of Book objects
    we can add books, search for them, remove them, and count how many we have
    """

    def __init__(self):
        """
        the constructor creates an empty book collection in a dictionary
        """
        self.__books = {}

    def add_book(self, book):
        
        try:
            # make sure we received a proper Book object
            if not isinstance(book, Book):
                raise TypeError("This collection can only have Book objects")

            title = book.get_title()

            # check if this book already exists in collection
            if title in self.__books:
                print(f"There is a book with the title '{title}' in the collection")
                return

            # add the book to the collection
            self.__books[title] = book
            print(f"The book with the title '{title}' has been added to the collection")

        except TypeError as e:
            print(f"There was an error while adding book: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def search_book(self, search_type, search_value):
        
        #this searches for a book and returns a list of matching books
        
        try:
            valid_types = ["title", "author", "publisher", "publication_date"]
            if search_type not in valid_types:
                raise ValueError(f"The search type must be one of: {valid_types}")

            if not search_value or not isinstance(search_value, str):
                raise ValueError("The search value cannot not be empty")

            results = []
            """
            iterate through each book to see if it matches,
            we use .lower() so the search is not case sensitive
            """
            for title, book in self.__books.items():
                if search_type == "title" and book.get_title().lower() == search_value.lower():
                    results.append(book)
                elif search_type == "author" and book.get_author().lower() == search_value.lower():
                    results.append(book)
                elif search_type == "publisher" and book.get_publisher().lower() == search_value.lower():
                    results.append(book)
                elif search_type == "publication_date" and book.get_publication_date() == search_value:
                    results.append(book)

            #what was found will be returned
            if len(results) == 0:
                print(f"No books were found matching {search_type} = '{search_value}'")
            else:
                print(f"Found {len(results)} book(s) matching {search_type} = '{search_value}'")

            return results

        except ValueError as e:
            print(f"An error was encountered while searching: {e}")
            return []
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return []

    def remove_book(self, title):
    
        #this checks if the book exists before trying to remove it
        
        try:
            if not title or not isinstance(title, str):
                raise ValueError("The title cannot be a empty")

            if title in self.__books:
                del self.__books[title]
                print(f"The book '{title}' has been removed from the collection")
            else:
                print(f"The book '{title}' was not found in the collection")

        except ValueError as e:
            print(f"An error was encountered while removing book: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def total_books(self):
        #this method counts and returns the total number of books stored in the collection
    
        count = len(self.__books)
        print(f"The total number of books in the collection: {count}")
        return count

    def get_book_by_title(self, title):
        try:
            if title in self.__books:
                return self.__books[title]
            else:
                print(f"The book '{title}' was not found")
                return None
        except Exception as e:
            print(f"An error was encountered: {e}")
            return None

    def get_all_books(self):
        return self.__books

    def __str__(self):
        if len(self.__books) == 0:
            return "The book collection is empty at the moment"

        result = f"BOOK COLLECTION ({len(self.__books)} BOOKS)\n"
        for title, book in self.__books.items():
            result += str(book) + "\n"
        return result
