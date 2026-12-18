print("Booting DiddyOS v1.0.0...")

print("Initialising dependencies...")
import sys
try:
    from services.fileservice import *
    from services.userservice import *
    from services.appservice import *
    import json
    import os
    import hashlib
    from pathlib import Path
    from datetime import date
    heute = date.today()
    currentUser = ""
    print("Dependencies: \033[32mOK\033[0m")
except ImportError:
    print("\033[1;31mFATAL ERROR\033[0m: Some dependencies were not found. Check if they are installed properly or reinstall DiddyOS. (Code 2)")
    print("DiddyOS is closing...")
    sys.exit()
except FileNotFoundError:
    print("\033[1;31mFATAL ERROR\033[0m: Some dependencies were not found. Check if they are installed properly or reinstall DiddyOS. (Code 2)")
    print("DiddyOS is closing...")
    sys.exit()

print("Checking directory structure...")

baseDir = Path(__file__).resolve().parent
root = baseDir.parent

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