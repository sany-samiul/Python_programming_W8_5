
import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hashPassword(Password):
    return hashlib.md5(Password.encode("UTF-8")).hexdigest()


def readCredentials():
    Credentials = []

    try:
        with open(CREDENTIALS_FILE, "r", encoding="UTF-8") as File:
            for Line in File:
                Columns = Line.strip().split(DELIMITER)

                if len(Columns) == 3:
                    Credentials.append(Columns)

    except FileNotFoundError:
        pass

    return Credentials


def register(Username, Password):
    Credentials = readCredentials()

    UserID = 0

    if Credentials:
        UserID = max(int(User[0]) for User in Credentials) + 1

    HashedPassword = hashPassword(Password)

    with open(CREDENTIALS_FILE, "a", encoding="UTF-8") as File:
        File.write(
            f"{UserID}{DELIMITER}{Username}{DELIMITER}"
            f"{HashedPassword}\n"
        )


def login(Username, Password):
    Credentials = readCredentials()
    HashedPassword = hashPassword(Password)

    for User in Credentials:
        if User[1] == Username and User[2] == HashedPassword:
            return True

    return False


def viewProfile(Username):
    Credentials = readCredentials()

    for User in Credentials:
        if User[1] == Username:
            return User

    return None


def change_password(Username, NewPassword):
    Credentials = readCredentials()
    HashedPassword = hashPassword(NewPassword)

    for User in Credentials:
        if User[1] == Username:
            User[2] = HashedPassword
            break

    with open(CREDENTIALS_FILE, "w", encoding="UTF-8") as File:
        for User in Credentials:
            File.write(DELIMITER.join(User) + "\n")
