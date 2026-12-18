# DiddyOS v1.0.0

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
`userservice` or `us` | Opens the integrated userservice.a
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

