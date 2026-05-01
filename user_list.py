from users import User  # we need the User class to work with user objects


class UserList:

    def __init__(self):
        #the constructor creates an empty user collection in a dictionary
        self.__users = {}

    def add_user(self, user):
        #this adds a User object to the collection
        try:
            if not isinstance(user, User):
                raise TypeError("This collection can only have User objects")

            username = user.get_username()

            # check if this username already exists
            if username in self.__users:
                print(f"There is a user with the username '{username}' in the collection")
                return

            self.__users[username] = user
            print(f"The user '{username}' has been added to the collection")

        except TypeError as e:
            print(f"There was an error while adding user: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def remove_user_by_firstname(self, firstname):
        """
        this method removes a user by their first name
        if there are two or more users with the same first name
        it will warn and ask which one to remove
        """
        try:
            if not firstname or not isinstance(firstname, str):
                raise ValueError("The first name cannot be empty")

            # find all users that match this first name
            matching_users = []
            for username, user in self.__users.items():
                if user.get_firstname().lower() == firstname.lower():
                    matching_users.append(user)

            if len(matching_users) == 0:
                print(f"No user was found with the first name '{firstname}'")
                return

            if len(matching_users) > 1:
                print(f"\n There are {len(matching_users)} users with the first name '{firstname}'")
                print("Please choose which user to remove by username:")
                for user in matching_users:
                    print(f"  - Username: {user.get_username()}, "
                          f"Name: {user.get_firstname()} {user.get_surname()}")

                chosen_username = input("Enter the username to remove: ").strip()
                if chosen_username in self.__users:
                    del self.__users[chosen_username]
                    print(f"The user '{chosen_username}' has been removed")
                else:
                    print(f"The username '{chosen_username}' was not found")
            else:
                username_to_remove = matching_users[0].get_username()
                del self.__users[username_to_remove]
                print(f"The user '{username_to_remove}' ({firstname}) has been removed")

        except ValueError as e:
            print(f"An error was encountered while removing user: {e}")
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")

    def count_users(self):
        #this counts and returns the total number of users in the collection
        count = len(self.__users)
        print(f"The total number of users in the collection is {count}")
        return count

    def get_user_by_username(self, username):
        try:
            if not username or not isinstance(username, str):
                raise ValueError("The username cannot be empty")

            if username in self.__users:
                user = self.__users[username]
                print(f"User found: {user.get_firstname()} {user.get_surname()}")
                return user
            else:
                print(f"No user was found with the username '{username}'")
                return None

        except ValueError as e:
            print(f"An error was encountered while finding user: {e}")
            return None
        except Exception as e:
            print(f"An unexpected error has occurred: {e}")
            return None

    def get_all_users(self):
        #this returns the entire dictionary of users
        return self.__users

    def __str__(self):
        # it displays all users in a readable format
        if len(self.__users) == 0:
            return "The user collection is empty at the moment"

        result = f"USER COLLECTION ({len(self.__users)} USERS)\n"
        for username, user in self.__users.items():
            result += str(user) + "\n" + "-" * 40 + "\n"
        return result
