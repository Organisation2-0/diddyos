import json
import hashlib
import hmac
from pathlib import Path


with open(Path("services", "users.json"), "r", encoding="utf-8") as file:
    users = json.load(file)


def userservice(currentUser, root):
    
    print()
    print("DiddyOS userservice, Version 1.0.0")
    
    while True:
        usInput = input(fr"userservice > ")

        # region login-funtion
        if usInput == "login":
            username = input("Username: ")
            password = input("Password: ")
            if username in users and hmac.compare_digest(users[username]["password"], hashPassword(password)):
                print(f"Welcome, {users[username]["display_name"]}!")
                return username
            else:
                print("Wrong username or password.")
        # endregion

        # region logout-function
        elif usInput == "logout":
            print("You have been logged out.")
            username = ""
            return username
        # endregion

        # region whoami-function
        elif usInput == "whoami":
            if username in users:
                print(f"You are logged in as {users[username]['display_name']}.")
            else:
                print("You are not logged in. Log in using userservice first.")
        # endregion

        # region lv-function
        elif usInput in ["lv","leave"]:
            print("Userservice is closing...")
            break
        # endregion

        elif usInput == "create":
            if "admin" in  users[currentUser]["rights"]:
                newUsername = input("New user's username: ")
                newDisplayname = input("New user's displayname: ")
                newPassword = input("New user's password: ")
                newRights = input("New user's rights (e.g. guest,user,admin): ").split(",")
                if newUsername in users:
                    print("This user does already exist.")
                users[newUsername] = {
                    "display_name": newDisplayname,
                    "password": hashPassword(newPassword),
                    "rights": newRights
                }
                with open(Path("services", "users.json"), "w", encoding="utf-8") as file:
                    json.dump(users, file, indent=4, ensure_ascii="false")
                Path(root, "users", newUsername, "apps").mkdir(parents=True, exist_ok=True)
                print("User created successfully.")
            else:
                print("You do not have the required rights to do this.")
        else:
            print("Invalid command. Did you type it correctly?")

def hashPassword(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()