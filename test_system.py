from books import Book
from book_list import BookList
from users import User
from user_list import UserList
from loans import Loans


def run_tests():
    print("=" * 50)
    print(" TESTING - THE LIBRARY SYSTEM")
    print("-" * 20)

    #testing Book class
    print("\nTesting: Creating Books\n")
    book1 = Book("The Alchemist", "Paulo Coelho", 1988,
                 "HarperTorch", 3, "11/07/1988")
    book2 = Book("Things Fall Apart", "Chinua Achebe", 1958,
                 "Heinemann", 3, "01/05/1958")
    book3 = Book("Beloved", "Toni Morrison", 1987,
                 "Alfred A. Knopf", 2, "11/08/1987")

    print(f"  Created: {book1.get_title()} (ID: {book1.get_book_id()})")
    print(f"  Created: {book2.get_title()} (ID: {book2.get_book_id()})")
    print(f"  Created: {book3.get_title()} (ID: {book3.get_book_id()})")

    #testing BookList class
    print("\n Testing: BookList")
    book_list = BookList()
    book_list.add_book(book1)
    book_list.add_book(book2)
    book_list.add_book(book3)
    book_list.total_books()

    print("\nSearching by author 'Toni Morrison':")
    results = book_list.search_book("author", "Toni Morrison")
    for book in results:
        print(book)

    print("\nRemoving 'Beloved':")
    book_list.remove_book("Beloved")
    book_list.total_books()

    #testing User class
    print("\n--- Testing: Creating Users ---")
    user1 = User("fsani", "Fati", "Sani", "32",
                 "Orange Street", "LW1 6KE", "fati@email.com", "15/03/1990")
    user2 = User("bwon", "Bob", "Won", "15",
                 "Apple Avenue", "S1A 1AA", "bob@email.com", "01/12/1998")
    user3 = User("fdom", "Fati", "Dom", "7",
                 "Hans Street", "G11 7HP", "dfati@email.com", "22/07/1985")

    print(f"  Created: {user1.get_firstname()} {user1.get_surname()}")
    print(f"  Created: {user2.get_firstname()} {user2.get_surname()}")
    print(f"  Created: {user3.get_firstname()} {user3.get_surname()}")

    #testing UserList class
    print("\nTesting: UserList")
    user_list = UserList()
    user_list.add_user(user1)
    user_list.add_user(user2)
    user_list.add_user(user3)
    user_list.count_users()

    print("\nFinding user 'fsani':")
    found = user_list.get_user_by_username("fsani")
    if found:
        print(found)

    #testing Loans class
    print("\n Testing: Borrowing Books")
    loans = Loans(book_list, user_list)
    loans.borrow_book("fdom", "Things Fall Apart")
    loans.borrow_book("fsani", "The Alchemist")

    print("\nTesting: Counting Loans")
    loans.count_user_loans("fdom")
    loans.count_user_loans("fsani")

    print("\nTesting: Returning a Book")
    loans.return_book("fsani", "The Alchemist")
    loans.count_user_loans("fsani")

    print("\nTesting: Overdue Books")
    loans.get_overdue_books()

    print("\nTesting: Error Handling")
    print("\nTrying to create a book with empty title:")
    try:
        bad_book = Book("", "Author", 2020, "Publisher", 1, "01/01/2020")
    except ValueError:
        print("  Error was caught correctly!")

    print("\nTrying to create a user with invalid email:")
    try:
        bad_user = User("test", "Test", "User", "1", "Street", "AB1", "noemail", "01/01/2000")
    except ValueError:
        print("  Error was caught correctly!")

    print("\n----------")
    print("  ALL TESTS COMPLETED\n")
    print("-" * 30)


if __name__ == "__main__":
    run_tests()
