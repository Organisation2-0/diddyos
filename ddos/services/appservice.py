from pathlib import Path
import os
import json
import zipfile
import runpy


with open(Path("services", "users.json"), "r", encoding="utf-8") as file:
    users = json.load(file)

def appservice(currentUser, root):

    appDir = Path(root, "users", currentUser, "apps")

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
            