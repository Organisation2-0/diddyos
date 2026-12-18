import json
import os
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
