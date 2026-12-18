import sys
from pathlib import Path
import json
import os
import hashlib

print("Welcome to the DiddyOS v1.0.0 setup!")
while True:
    install = input("Do you want to start the installation now? (y/n): ")
    if install == "n":
        sys.exit()
    elif install == "y":
        break
    else:
        print("This is not an option.")
        continue

def hashPassword(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

install = ""
input("Before the initial installation: Please input the username and password for the first user. It will be admin by default.")
newUsername = input("Username: ")
newDisplayname = input("Display name: ")
while True:
    newPassword = input("Password: ")
    repeatPassword = input("Repeat password: ")
    if not newPassword == repeatPassword:
        print("Both password inputs do not match, Please try again.")
        continue
    else:
        repeatPassword = ""
        break

while True:
    install = input("Install now? (y/n): ")
    if install == "n":
        sys.exit()
    elif install == "y":
        break
    else:
        print("This is not an option.")
        continue

print("Starting installation...")

print("Creating directory structure...") 
root = Path(__file__).resolve().parent.parent
directoryStructure = [
    root,
    root / "ddos",
    root / "ddos" / "services",
    root / "users"
]

for _ in directoryStructure:
    Path(_).mkdir(parents=True,exist_ok=True)
    print(fr"Directory {_}: \033[32mCREATED\033[0m")
print("Directory structure: \033[32mCREATED\033[0m")

print("Creating files...")

# region MAIN.PY
main = '''print("Booting DiddyOS v1.0.0...")

print("Initialising dependencies...")
try:
    from services.fileservice import *
    from services.userservice import *
    from services.appservice import *
    import json
    import sys
    import os
    import yaml
    import hashlib
    from pathlib import Path
    from datetime import date
    heute = date.today()
    currentUser = ""
    print("Dependencies: \033[32mOK\033[0m")
except ImportError:
    print("\033[1;31mFATAL ERROR\033[0m: Some dependencies were not found. Check if they are installed properly or reinstall DiddyOS. (Code 2)")
    print("DiddyOS is closing...")

print("Checking directory structure...")

root = Path(__file__).resolve().parent.parent
print(root)

directoryStructure = [
    root,
    root / "ddos",
    root / "ddos" / "main.py",
    root / "ddos" / "services",
    root / "ddos" / "services" / "appservice.py",
    root / "ddos" / "services" / "fileservice.py",
    root / "ddos" / "services" / "users.json",
    root / "ddos" / "services" / "userservice.py",
    root / "users"
    root / "users"
]

for entry in directoryStructure:
    if not Path(entry).exists():
        print(f"\033[1;31mFATAL ERROR\033[0m: Directory {entry} does not exist! (Code 3)")
        print("DiddyOS is closing...")
        sys.exit()
    else:
        print(f"Directory {entry}: \033[32mOK\033[0m")
print("Directory structure: \033[32mOK\033[0m")

print("Starting shell...")
print()

with open(Path("services", "users.json"), "r", encoding="utf-8") as file:
    users = json.load(file)


print()
print(fr"                     DiddyOS                    ")
print(fr"   ________         _______                     ") 
print(fr"  |_____   \       /  ___  \   Version 1.0.0    ")
print(fr"   _____|  |      |  /   \  |                   ")
print(fr"  /        /      |  |   |  |  {heute.strftime('%d.%m.%Y')} ")
print(fr"  |  /‾‾‾‾‾       |  |   |  |                   ")
print(fr"  |  \_____    _  |  \   /  |  Organisation 2.0 ")
print(fr"  \        |  | |  \  ‾‾‾  /                    ")
print(fr"   ‾‾‾‾‾‾‾‾    ‾    ‾‾‾‾‾‾‾                     ")



while True:
    shellInput = input(" > ")

    if shellInput in ["userservice","us"]:
        currentUser = userservice(currentUser, root)
        continue
        
    elif currentUser == "" and shellInput in ["fileservice","fs"]:
        print(fr"You need to sign in using userservice first.")
    
    elif not currentUser == "" and shellInput in ["fileservice","fs"]:
        fileservice(currentUser, root)

    elif shellInput in ["as","appservice"]:
        appservice(currentUser, root)

    elif shellInput in ["leave","lv"]:
        print(fr"Leaving DiddyOS...")
        break

    else:
        print(fr"Invalid command. Did you type it correctly?")
'''
# endregion
with open("main.py", "w", encoding="utf-8") as mainpy:
    mainpy.write(main)
print("Main.py: \033[32mCREATED\033[0m")

# region README.MD
readme = '''# DiddyOS v1.0.0

Welcome to DiddyOS by Organisation 2.0!

To start, make sure you have installed the "PyYAML" extension first:

```python
pip install PyYAML
```

## Commands
DiddyOS features a lot of commands in variable apps and services. The integrated ones are listed down here, with a short explanation on how to use them:

### Main shell
Command|Explanation|
-----|-----|
`userservice` or `us` | Opens the integrated userservice.
`fileservice` or `fs`| Opens the integrated fileservice.
`leave` or `lv`| Closes DiddyOS.

### Userservice
Command|Explanation|
-|-
`login`|Lets you log in into your user's account.
`logout`|Logs you out of your user's account.
`whoami`|Tells you your user's name.
`leave` or `lv`|Closes the userservice and returns to the main shell.

### Fileservice
Command|Explanation
-|-
`dir`|Shows you the contents of the subdirectory-path given of the current folder. **Only works for folders and subfolders located within the current directory!**
`dir+`|Shows you the contents of the folder located at the path given. **You need to input the whole path, e.g. "C:\Windows\System32\"!**
`cd`|Changes your current directory to the subdirectory given. **Only works for folders and subfolders located within the current directory!**
`cd+`|Changes your current directory to the path given. **You need to input the whole path, e.g. "C:\Windows\System32\"!**
`mkdir`|Creates a folder at the path given with an own name.
`rd`|Shows the content of the file located at the path given.

### Appservice
Command|Explanation
-|-
`inst` or `install`|Installs an .ddi app installation file to the app folder of the logged-in user. The file can be dragged-and-dropped into the shell.
`run`|Runs an app installed in the app folder of the current user

## Error codes
DiddyOS catches some python errors to keep it from crashing and clssifies them into error codes:
Code|Explanation|Fix
-|-|-
Code 2|This error is mostly harmless and occures when some important dependencies (Python modules) where not found. |This can be fixed by (re)installing the missing dependencies.
Code 3|This error occures when the directory system (folders or crucial files) are damaged and cannot be recovered. This usually happens when folders are deleted, moved or renamed without modifying the code.|This can be fixed by checking the directory system or reinstalling DiddyOS.
Code 21|This error occures when an installed app was not found because it is not installed or corrupted.|This can be fixed by deleting and/or (re)installing the app with an .ddi file.
Code 22|This error occures when the syntax (code) of the app is broken and could not be read.|Theres not much you can do except contacting the publisher, reinstalling the app or contacting the publisher of the app.
Code 23|This error occures, when there is an zero-devision-error, type-error, name-error or an general runtime error inside of the app that appears after the syntax check.|Theres not much you can do except contacting the publisher, reinstalling the app or contacting the publisher of the app.

## License
DiddyOS - Python operating system with linux kernel
Copyright (C) 2026 Organisation 2.0

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
'''
# endregion
with open("README.md", "w", encoding="utf-8") as readmemd:
    readmemd.write(readme)
print("README.md: \033[32mCREATED\033[0m")

# region APPSERVICE.PY

appservice = '''from pathlib import Path
import os
import yaml
import json
import zipfile
import runpy


with open(Path("services", "users.json"), "r", encoding="utf-8") as file:
    users = json.load(file)

def appservice(currentUser, root):

    if currentUser == "":
        print("You need to sign in using userservice first.")
        return None
    
    print()
    print("DiddyOS appservice, Version 1.0.0, Copyright 2026 Organisation 2.0")
    print(fr"Logged in as {currentUser}.")

    while True:
        asInput = input(fr"appservice > ")

        if asInput in ["install","inst"]:
            print("Appservice installer starting...")
            appInstall = Path(input("Please input the path to your .ddi file: ").strip('"'))
            appName = input("Please input the name of your app, leave blank to use the name of your .ddi file: ")
            folderCreated = "false"
            if appName == "":
                appPath = Path(root, "users", currentUser, "apps", appInstall.stem)
                print(appPath)
                try:
                    os.mkdir(appPath)
                except FileNotFoundError:
                    print("This folder does not exist.")
                except FileExistsError:
                    print("This folder does already exist. Maybe use another name?")
                appName = appInstall.stem
                folderCreated = "true"
            elif not appName == "" and folderCreated == "true": 
                appPath = Path(root, "users", currentUser, "apps", appName)
                os.mkdir(appPath)
                if FileNotFoundError:
                    print("This folder does not exist.")
                elif FileExistsError:
                    print("This folder does already exist. Maybe use another name?")
            with zipfile.ZipFile(appInstall, "r") as zf:
                zf.extractall(appPath)
            with open(Path(root, "users", currentUser, "apps", appName, "app.json"), "r", encoding="utf-8") as file:
                appInfo = json.load(file)
            appVersion = appInfo["version"]
            appName = appInfo["name"]
            print(fr"Version {appVersion} of {appName} was successfully installed!")
            break

        elif asInput == "run":
            appFile = input("appservice run > ")
            appFolder = Path(appFile).stem
            try:
                with open(Path(root, "users", currentUser, "apps", appFolder, "app.json")) as file:
                    appInfo = json.load(file)
                with open(Path(root, "users", currentUser, "apps", appFolder, "app.ddos")) as _:
                    _
            except FileNotFoundError:
                print("\033[1;31mERROR\033[0m: This app does not exist or is damaged. Try (re)installing it or contact the publisher. (Code 21)")
                return None
            
            #if not appInfo["privilegies"] in users[currentUser]["rights"]:
            #    print("You do not have the required rights to open this app.")
            #    return None

            try:
                runpy.run_path(Path(root, "users", currentUser, "apps", appFolder, "app.ddos"), run_name="__main__")
                print(fr"{appFile} was executed successfully.")
            except SyntaxError:
                print("\033[1;31mERROR\033[0m: Syntax error in the app. Please contact the publisher of the app. (Code 22)")
            except SystemExit:
                print(fr"{appFile} was executed successfully.")
            except Exception:
                print("\033[1;31mERROR\033[0m: Runtime error in the app. Please contact the publisher of the app (Code 23)")
'''
# endregion
with open(Path("services", "appservice.py"), "w", encoding="utf-8") as appservicepy:
    appservicepy.write(appservice)
print("Appservice.py: \033[32mCREATED\033[0m")

# region FILESERVICE.PY
fileservice = '''import json
import os
import yaml
from pathlib import Path


with open(Path("services", "users.json"), "r", encoding="utf-8") as file:
    users = json.load(file)


def fileservice(currentUser, root):
    if not "user" in users[currentUser]["rights"]:
        print("You do not have the required rights to do this.")
        return None

    currentFolder = root
    print()
    print(fr"DiddyOS fileservice, Version 1.0.0")

    while True:
        fsInput = input(fr"{currentFolder}> ")

        # region dir-Funktion
        if fsInput == "dir":
            dirFolder = input(fr" {currentFolder}> dir ")
            if os.path.isdir(dirFolder):
                print(os.listdir(dirFolder))
                continue
            elif dirFolder == "":
                print(os.listdir(currentFolder))
            else:
                print("This folder does not exist.")
                continue
        # endregion

        # region cd-Funktion
        elif fsInput == "cd":
            cdFolder = input(fr" {currentFolder}> cd ")
            if os.path.isdir(currentFolder + cdFolder):
                currentFolder = currentFolder + cdFolder
            elif not os.path.isdir(currentFolder + cdFolder) and os.path.isdir(cdFolder):
                print("dödel")
                currentFolder = cdFolder
            else:
                print("This folder does not exist")
                continue
        # endregion

        # region mkdir-Funktion
        elif fsInput == "mkdir":
            mkdirFolder = input(fr" {currentFolder}> mkdir ")
            if os.path.isdir(currentFolder + mkdirFolder):
                print("This folder does already exist.")
            elif mkdirFolder in [""]:
                print("This is not a valid name.")
            else:
                os.mkdir(mkdirFolder)       
        # endregion

        # region rd-Funktion
        elif fsInput == "rd":
            rdFolder = input(fr" {currentFolder}> rd ")
            if os.path.isdir(rdFolder):
                with open(rdFolder, "r", encoding="utf-8") as preRdFile:
                    rdFile = preRdFile.read()
                    print(fr" filereadservice - {rdFolder}")
                    print()
                    print(rdFile)
            else:
                print("There is no folder with this path. Try creating it with 'mkdir'.")
                continue
        # endregion
'''
# endregion
with open(Path("services", "fileservice.py"), "w", encoding="utf-8") as fileservicepy:
    fileservicepy.write(fileservice)
print("Fileservice.py: \033[32mCREATED\033[0m")

# region USERSERVICE.PY
userservice = '''import json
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
'''
# endregion
with open(Path("services", "userservice.py"), "w", encoding="utf-8") as userservicepy:
    userservicepy.write(userservice)
print("Userservice.py: \033[32mCREATED\033[0m")
print("All files: \033[32mCREATED\033[0m")

print("Checking directories...")
for entry in directoryStructure:
    if not Path(entry).exists():
        print(f"\033[1;31mFATAL ERROR\033[0m: Directory {entry} does not exist! (Code 3)")
        print("DiddyOS is closing...")
        sys.exit()
    else:
        print(f"Directory {entry}: \033[32mOK\033[0m")
print("Directory structure: \033[32mOK\033[0m")

print("Creating user...")
users[newUsername] = {
    "display_name": newDisplayname,
    "password": hashPassword(newPassword),
    "rights": [
        "guest",
        "user",
        "admin"
    ]
}
with open(Path("services", "users.json"), "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)
print("User: \033[32mCREATED\033[0m")

print(" Installation complete. Restart by starting 'main.py'")