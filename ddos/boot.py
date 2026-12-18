#!/usr/bin/env python3
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

FLAG_FILE = "/etc/ddos_installed"
INSTALL_SCRIPT = os.path.join(BASE_DIR, "install.py")
MAIN_SCRIPT = os.path.join(BASE_DIR, "main.py")

target = MAIN_SCRIPT if os.path.exists(FLAG_FILE) else INSTALL_SCRIPT

os.execv(sys.executable, [sys.executable, target])
