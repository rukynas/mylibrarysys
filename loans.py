from datetime import datetime, timedelta  # for handling dates and due dates
from books import Book
from users import User
from book_list import BookList
from user_list import UserList


class Loans:
    #this class manages all the borrowing and returning of books

    LOAN_PERIOD_DAYS = 14  # how many days a user can keep a book

    def __init__(self, book_list, user_list):
        #the constructor creates a new loans manager
        try:
            if not isinstance(book_list, BookList):
                raise TypeError("book_list cannot be anything other than a BookList object")
            if not isinstance(user_list, UserList):
                raise TypeError("user_list cannot be anything other than a UserList object")

            self.__book_list = book_list
            self.__user_list = user_list
            self.__loans = {}

        except TypeError as e:
            print(f"An error was encountered while creating Loans: {e}")
            raise

    def borrow_book(self, username, book_title):
        try:
            # check the user exists in the system
            user = self.__user_list.get_user_by_username(username)
            if user is None:
                print(f"Cannot borrow: the user '{username}' does not exist")
                return False

            # check the book exists in the library
            book = self.__book_list.get_book_by_title(book_title)
            if book is None:
                print(f"Cannot borrow: the book '{book_title}' does not exist")
                return False

            if book.get_available_copies() <= 0:
                print(f"Cannot borrow: no copies of '{book_title}' are available")
                return False

            # create the loan record with borrow date and due date
            borrow_date = datetime.now()
            due_date = borrow_date + timedelta(days=self.LOAN_PERIOD_DAYS)

            loan_record = {
                "book_title": book_title,
                "borrow_date": borrow_date,
                "due_date": due_date
            }

            # if the user has no loans yet we create a new list for them
            if username not in self.__loans:
                self.__loans[username] = []

            self.__loans[username].append(loan_record)

            # decrease the available copies of the book
            book.borrow_copy()

            print(f"\nThe loan was successful!")
            print(f"  User: {user.get_firstname()} {user.get_surname()} ({username})")
            print(f"  Book: {book_title}")
            print(f"  Borrowed: {borrow_date.strftime('%d/%m/%Y')}")
            print(f"  Due back: {due_date.strftime('%d/%m/%Y')}")
            return True

        except Exception as e:
            print(f"An error was encountered while borrowing: {e}")
            return False

    def return_book(self, username, book_title):
        """
        this method lets a user return a borrowed book
        it removes the loan record and increases the available copies
        """
        try:
            # check if this user has any loans at all
            if username not in self.__loans or len(self.__loans[username]) == 0:
                print(f"The user '{username}' does not have any books on loan")
                return False

            # find the specific loan for this book
            loan_found = False
            for i, loan in enumerate(self.__loans[username]):
                if loan["book_title"] == book_title:
                    self.__loans[username].pop(i)
                    loan_found = True
                    break

            if not loan_found:
                print(f"The user '{username}' does not have '{book_title}' on loan")
                return False

            # increase available copies back on the book
            book = self.__book_list.get_book_by_title(book_title)
            if book is not None:
                book.return_copy()

            print(f"The user '{username}' has returned '{book_title}'")
            return True

        except Exception as e:
            print(f"An error was encountered while returning: {e}")
            return False

    def count_user_loans(self, username):
        #this counts how many books a user is currently borrowing
        try:
            if username not in self.__loans:
                print(f"The user '{username}' has no active loans at the moment")
                return 0

            count = len(self.__loans[username])
            print(f"The user '{username}' is currently borrowing {count} books")
            return count

        except Exception as e:
            print(f"An error was encountered while counting loans: {e}")
            return 0

    def get_overdue_books(self):
        try:
            today = datetime.now()
            overdue_list = []

            print(f"\nDate: {today.strftime('%d/%m/%Y')}\n")

            found_overdue = False

            # go through all users and their loans
            for username, loans in self.__loans.items():
                for loan in loans:
                    if today > loan["due_date"]:
                        found_overdue = True

                        # get the user details through the User class methods
                        user = self.__user_list.get_user_by_username(username)
                        if user is not None:
                            user_firstname = user.get_firstname()
                            user_username = user.get_username()
                        else:
                            user_firstname = "Unknown"
                            user_username = username

                        # calculate how many days overdue
                        days_overdue = (today - loan["due_date"]).days

                        print(f"  Book: {loan['book_title']}")
                        print(f"  Username: {user_username}")
                        print(f"  First Name: {user_firstname}")
                        print(f"  Due Date: {loan['due_date'].strftime('%d/%m/%Y')}\n")
                        print(f"  Days Overdue: {days_overdue}")
                    
                        overdue_list.append({
                            "username": user_username,
                            "firstname": user_firstname,
                            "book_title": loan["book_title"],
                            "due_date": loan["due_date"],
                            "days_overdue": days_overdue
                        })

            if not found_overdue:
                print(" \n There are no overdue books at this time")

            return overdue_list

        except Exception as e:
            print(f"\nAn error was encountered while checking overdue books: {e}")
            return []

    def __str__(self):
        # displays all current loans in a readable format
        if len(self.__loans) == 0:
            return "There are no active loans at the moment"

        result = "ACTIVE LOANS\n"
        for username, loans in self.__loans.items():
            result += f"\nUser: {username}\n"
            for loan in loans:
                result += (f"  Book: {loan['book_title']}, "
                          f"Due: {loan['due_date'].strftime('%d/%m/%Y')}\n")
        return result
