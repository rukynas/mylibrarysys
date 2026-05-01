class User:
    """
    this class represents a library member where each user has
    a username, name, address, email and date of birth
    """

    def __init__(self, username, firstname, surname, house_number,
                 street_name, postcode, email, date_of_birth):
        try:
            if not username or not isinstance(username, str):
                raise ValueError("The username cannot be empty")
            self.__username = username

            if not firstname or not isinstance(firstname, str):
                raise ValueError("The first name cannot be empty")
            self.__firstname = firstname

            if not surname or not isinstance(surname, str):
                raise ValueError("The surname cannot be empty")
            self.__surname = surname
            if not house_number:
                raise ValueError("The house number cannot be empty")
            self.__house_number = str(house_number)

            if not street_name or not isinstance(street_name, str):
                raise ValueError("The street name cannot be empty")
            self.__street_name = street_name

            if not postcode or not isinstance(postcode, str):
                raise ValueError("The postcode cannot be empty")
            self.__postcode = postcode
            
            if not email or "@" not in email:#checks email has @
                raise ValueError("The email must contain the '@' symbol")
            self.__email = email

            if not date_of_birth or not isinstance(date_of_birth, str):
                raise ValueError("The date of birth must be in DD/MM/YYYY format")
            self.__date_of_birth = date_of_birth

        except ValueError as e:
            print(f"An error was encountered while creating user: {e}")
            raise

    # the getter methods below return a specific attribute

    def get_username(self):
        return self.__username

    def get_firstname(self):
        return self.__firstname

    def get_surname(self):
        return self.__surname

    def get_house_number(self):
        return self.__house_number

    def get_street_name(self):
        return self.__street_name

    def get_postcode(self):
        return self.__postcode

    def get_email(self):
        return self.__email

    def get_date_of_birth(self):
        return self.__date_of_birth

    # the set methods below let us edit a specific attribute

    def set_firstname(self, new_firstname):
        try:
            if not new_firstname or not isinstance(new_firstname, str):
                raise ValueError("The first name cannot be empty")
            self.__firstname = new_firstname
            print(f"The first name has been updated to: {new_firstname}")
        except ValueError as e:
            print(f"An error was encountered while setting first name: {e}")

    def set_surname(self, new_surname):
        try:
            if not new_surname or not isinstance(new_surname, str):
                raise ValueError("The surname cannot be empty")
            self.__surname = new_surname
            print(f"The surname has been updated to: {new_surname}")
        except ValueError as e:
            print(f"An error was encountered while setting surname: {e}")

    def set_email(self, new_email):
        try:
            if not new_email or "@" not in new_email:
                raise ValueError("The email must contain an '@' symbol")
            self.__email = new_email
            print(f"The email has been updated to: {new_email}")
        except ValueError as e:
            print(f"An error was encountered while setting email: {e}")

    def set_date_of_birth(self, new_dob):
        try:
            if not new_dob or not isinstance(new_dob, str):
                raise ValueError("The date of birth cannot be empty")
            self.__date_of_birth = new_dob
            print(f"The date of birth has been updated to {new_dob}")
        except ValueError as e:
            print(f"An error was encountered while setting date of birth: {e}")

    def set_house_number(self, new_house_number):
        try:
            if not new_house_number:
                raise ValueError("The house number cannot be empty")
            self.__house_number = str(new_house_number)
            print(f"The house number has been updated to {new_house_number}")
        except ValueError as e:
            print(f"An error was encountered while setting house number: {e}")

    def set_street_name(self, new_street_name):
        try:
            if not new_street_name or not isinstance(new_street_name, str):
                raise ValueError("The street name cannot be empty")
            self.__street_name = new_street_name
            print(f"The street name has been updated to {new_street_name}")
        except ValueError as e:
            print(f"An error was encountered while setting street name: {e}")

    def set_postcode(self, new_postcode):
        try:
            if not new_postcode or not isinstance(new_postcode, str):
                raise ValueError("The postcode cannot be empty")
            self.__postcode = new_postcode
            print(f"The postcode has been updated to {new_postcode}")
        except ValueError as e:
            print(f"An error was encountered while setting postcode: {e}")

    def __str__(self):
        return (
            f"  The username: {self.__username}\n"
            f"  The name: {self.__firstname} {self.__surname}\n"
            f"  The address: {self.__house_number} {self.__street_name}, {self.__postcode}\n"
            f"  The email: {self.__email}\n"
            f"  The date of birth: {self.__date_of_birth}"
        )
