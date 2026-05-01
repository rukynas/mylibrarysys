from books import Book
from book_list import BookList
from users import User
from user_list import UserList
from loans import Loans


def display_main_menu():
    print("\nTHE LIBRARY RECORD SYSTEM\n")
    print("1. Manage Books")
    print("2. Manage Users")
    print("3. Manage Loans")
    print("4. View All Books")
    print("5. View All Users")
    print("6. View All Loans")
    print("7. Exit")
    print("------\n")


def display_book_menu():
    print("\nBOOK MANAGEMENT\n")
    print("1. Add a new book")
    print("2. Search for a book")
    print("3. Remove a book")
    print("4. Modify a book")
    print("5. Count total books")
    print("6. Go back")


def display_user_menu():
    print("\n USER MANAGEMENT\n")
    print("1. Add a new user")
    print("2. Find a user by username")
    print("3. Remove a user by first name")
    print("4. Modify a user")
    print("5. Count total users")
    print("6. Go back")


def display_loan_menu():
    print("\n LOAN MANAGEMENT\n")
    print("1. Borrow a book")
    print("2. Return a book")
    print("3. Count a user's loans")
    print("4. View overdue books")
    print("5. Go back")


#book management functions
def add_book(book_list):
    print("\nAdd New Book\n")
    try:
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        year = int(input("Enter year (e.g. 2020): ").strip())
        publisher = input("Enter publisher: ").strip()
        num_copies = int(input("Enter number of copies: ").strip())
        pub_date = input("Enter publication date (DD/MM/YYYY): ").strip()

        new_book = Book(title, author, year, publisher, num_copies, pub_date)
        book_list.add_book(new_book)

    except ValueError as e:
        print(f"Invalid input: {e}")
    except Exception as e:
        print(f"An error has occurred: {e}")


def search_book(book_list):
    print("\n Search for a Book \n")
    print("Search by: 1) Title  2) Author  3) Publisher  4) Publication Date")

    try:
        choice = input("Enter choice (1-4): ").strip()

        search_types = {"1": "title", "2": "author", "3": "publisher", "4": "publication_date"}
        if choice not in search_types:
            print("Invalid choice. Please enter 1, 2, 3 or 4")
            return

        search_value = input(f"Enter the {search_types[choice]} to search for: ").strip()
        results = book_list.search_book(search_types[choice], search_value)

        for book in results:
            print(book)

    except Exception as e:
        print(f"An error has occurred: {e}")


def modify_book(book_list):
    #modify a book from the command line
    print("\n Modify Book \n")
    try:
        title = input("Enter the title of the book to modify: ").strip()
        book = book_list.get_book_by_title(title)

        if book is None:
            return

        print(f"\nCurrent details are \n")
        print(book)

        print("\nWhat would you like to change?\n")
        print("1. Title")
        print("2. Author")
        print("3. Year")
        print("4. Publisher")
        print("5. Number of copies")
        print("6. Cancel")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            new_val = input("Enter new title: ").strip()
            book.set_title(new_val)
        elif choice == "2":
            new_val = input("Enter new author: ").strip()
            book.set_author(new_val)
        elif choice == "3":
            new_val = int(input("Enter new year: ").strip())
            book.set_year(new_val)
        elif choice == "4":
            new_val = input("Enter new publisher: ").strip()
            book.set_publisher(new_val)
        elif choice == "5":
            new_val = int(input("Enter the new number of copies: ").strip())
            book.set_num_copies(new_val)
        elif choice == "6":
            print("Modification has been cancelled")
        else:
            print("Invalid choice")

    except ValueError:
        print("Invalid input. Please enter a valid value")
    except Exception as e:
        print(f"An error has occurred: {e}")


#user management functions
def add_user(user_list):
    print("\nAdd New User \n")
    try:
        username = input("Enter username: ").strip()
        firstname = input("Enter first name: ").strip()
        surname = input("Enter surname: ").strip()
        house_number = input("Enter house number: ").strip()
        street_name = input("Enter street name: ").strip()
        postcode = input("Enter postcode: ").strip()
        email = input("Enter email address: ").strip()
        dob = input("Enter date of birth in (DD/MM/YYYY) format: ").strip()

        new_user = User(username, firstname, surname, house_number,
                        street_name, postcode, email, dob)
        user_list.add_user(new_user)

    except ValueError as e:
        print(f"Invalid input: {e}")
    except Exception as e:
        print(f"An error has occurred: {e}")


def modify_user(user_list):
    print("\n Modify User \n")
    try:
        username = input("Enter the username of the user to modify: ").strip()
        user = user_list.get_user_by_username(username)

        if user is None:
            return

        print(f"\nCurrent details:")
        print(user)

        print("\nWhat would you like to change?\n")
        print("1. First name")
        print("2. Surname")
        print("3. House number")
        print("4. Street name")
        print("5. Postcode")
        print("6. Cancel")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            new_val = input("Enter new first name: ").strip()
            user.set_firstname(new_val)
        elif choice == "2":
            new_val = input("Enter new surname: ").strip()
            user.set_surname(new_val)
        elif choice == "3":
            new_val = input("Enter new house number: ").strip()
            user.set_house_number(new_val)
        elif choice == "4":
            new_val = input("Enter new street name: ").strip()
            user.set_street_name(new_val)
        elif choice == "5":
            new_val = input("Enter new postcode: ").strip()
            user.set_postcode(new_val)
        elif choice == "6":
            print("Modification has been cancelled")
        else:
            print("Invalid choice")

    except Exception as e:
        print(f"An error has occurred: {e}")


#borrowing functions
def borrow_book(loans):
    print("\nBorrow a Book \n")
    try:
        username = input("Enter your username: ").strip()
        book_title = input("Enter the title of the book to borrow: ").strip()
        loans.borrow_book(username, book_title)
    except Exception as e:
        print(f"An error has occurred: {e}")


def return_book(loans):
    print("\nReturn a Book\n")
    try:
        username = input("Enter your username: ").strip()
        book_title = input("Enter the title of the book to return: ").strip()
        loans.return_book(username, book_title)
    except Exception as e:
        print(f"An error has occurred: {e}")


#sample data for testing

def load_sample_data(book_list, user_list):
    print("The system pre-loads some sample data for testing purposes\n")
    print("\nLOADING SAMPLE DATA...\n")

    # create some sample books  
       
    book1 = Book("Things Fall Apart", "Chinua Achebe", 1958,
                 "Heinemann", 3, "01/05/1958")
    book2 = Book("Beloved", "Toni Morrison", 1987,
                 "Alfred A. Knopf", 2, "11/08/1987")
    book3 = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925,
                 "Scribner", 5, "10/04/1925")
    book4 = Book("The Kite Runner", "Khaled Hosseini", 2003,
                 "Riverhead Books", 4, "08/06/2003")
    book5 = Book("The Alchemist", "Paulo Coelho", 1988,
                 "HarperTorch", 3, "11/07/1988")

    book_list.add_book(book1)
    book_list.add_book(book2)
    book_list.add_book(book3)
    book_list.add_book(book4)
    book_list.add_book(book5)

    # create some sample users
    user1 = User("fsani", "Fati", "Sani", "32",
                 "Orange Street", "LW1 6KE", "fati@email.com", "15/03/1990")
    # this user also has first name Fati so we can test the duplicate warning
    user2 = User("fdom", "Fati", "Dom", "7",
                 "Hans Street", "G11 7HP", "dfati@email.com", "22/07/1985")
    user3 = User("bwon", "Bob", "Won", "15",
                 "Apple Avenue", "S1A 1AA", "bob@email.com", "01/12/1998")
    user4 = User("jmon", "Jan", "Mon", "88",
                 "Berry Road", "M1 1AE", "jan@email.com", "30/06/1992")

    user_list.add_user(user1)
    user_list.add_user(user2)
    user_list.add_user(user3)
    user_list.add_user(user4)

    print("Sample test data has been loaded!\n")


#the main program starts here

def main():
    #create empty collections
    book_list = BookList()
    user_list = UserList()

    #load sample data for testing
    load_sample_data(book_list, user_list)

    #create the loans manager
    loans = Loans(book_list, user_list)

    #borrow some books
    loans.borrow_book("fsani", "The Alchemist")
    loans.borrow_book("fdom", "Things Fall Apart")

    while True:
        display_main_menu()
        choice = input("Please enter your choice (1-7): ").strip()

        if choice == "1":
            while True:
                display_book_menu()
                book_choice = input("Please enter your choice (1-6): ").strip()

                if book_choice == "1":
                    add_book(book_list)
                elif book_choice == "2":
                    search_book(book_list)
                elif book_choice == "3":
                    title = input("Please enter the title of the book to remove: ").strip()
                    book_list.remove_book(title)
                elif book_choice == "4":
                    modify_book(book_list)
                elif book_choice == "5":
                    book_list.total_books()
                elif book_choice == "6":
                    break
                else:
                    print("Invalid selection. Please try again")

        elif choice == "2":
            while True:
                display_user_menu()
                user_choice = input("Please enter your choice (1-6): ").strip()

                if user_choice == "1":
                    add_user(user_list)
                elif user_choice == "2":
                    username = input("Please enter username to find: ").strip()
                    user = user_list.get_user_by_username(username)
                    if user:
                        print(user)
                elif user_choice == "3":
                    firstname = input("Please enter first name of user to remove: ").strip()
                    user_list.remove_user_by_firstname(firstname)
                elif user_choice == "4":
                    modify_user(user_list)
                elif user_choice == "5":
                    user_list.count_users()
                elif user_choice == "6":
                    break
                else:
                    print("Invalid selection. Please try again")

        elif choice == "3":
            while True:
                display_loan_menu()
                loan_choice = input("Please enter your choice (1-5): ").strip()

                if loan_choice == "1":
                    borrow_book(loans)
                elif loan_choice == "2":
                    return_book(loans)
                elif loan_choice == "3":
                    username = input("Please enter username: ").strip()
                    loans.count_user_loans(username)
                elif loan_choice == "4":
                    loans.get_overdue_books()
                elif loan_choice == "5":
                    break
                else:
                    print("Invalid selection. Please try again")

        elif choice == "4":
            print(book_list)

        elif choice == "5":
            print(user_list)

        elif choice == "6":
            print(loans)

        elif choice == "7":
            print("\nThank you for using the Library System. See you next time!")
            break

        else:
            print("Invalid selection. Please enter a number between 1 and 7")


if __name__ == "__main__":
    main()
