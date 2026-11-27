
import loginLib


def userMenu(Username):
    LoggedIn = True

    while LoggedIn:
        print("User options:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")

        Choice = input("Your choice: ")

        if Choice == "1":
            Profile = loginLib.viewProfile(Username)

            if Profile:
                print("User profile:")
                print(f"ID: {Profile[0]}")
                print(f"Username: {Profile[1]}")

        elif Choice == "2":
            print("Password change is not implemented.")

        elif Choice == "0":
            LoggedIn = False
            print("Logging out.")

        else:
            print("Invalid choice.")


def main():
    print("Program starting.")

    Running = True

    while Running:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")

        Choice = input("Your choice: ")

        if Choice == "1":
            Username = input("Insert username: ")
            Password = input("Insert password: ")

            if loginLib.login(Username, Password):
                print("Login successful!")
                userMenu(Username)
            else:
                print("Login failed!")

        elif Choice == "2":
            Username = input("Insert username: ")
            Password = input("Insert password: ")

            loginLib.register(Username, Password)
            print("User registration completed!")

        elif Choice == "0":
            Running = False
            print("Exiting program.")

        else:
            print("Invalid choice.")

    print("Program ending.")


if __name__ == "__main__":
    main()
