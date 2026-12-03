#!/usr/bin/env python3
"""
DHG Tool – ein menügesteuertes Python-Multitool.

Enthält:
  Tools:
    - System-Infos (OS, CPU, RAM, Platte)
    - Netzwerk-Infos (lokale IP, Ping)
    - Datei-Hash (MD5 / SHA256)
    - Datei-Konverter (CSV <-> JSON)
    - Backup (Ordner/Datei als ZIP sichern)

  Advanced Tools:
    - IP sperren / entsperren / Liste anzeigen (lokale Firewall)
    - Einfacher Portscan (NUR für eigene/erlaubte Hosts!)
    - Logdatei anzeigen (letzte N Zeilen)

Ausführen:
    python3 dhg_tool.py

Für die Firewall-Funktionen (IP sperren/entsperren) werden
Administrator-/Root-Rechte benötigt.
"""

import csv
import hashlib
import ipaddress
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import zipfile
from datetime import datetime

# ---------------------------------------------------------------------
# Branding
# ---------------------------------------------------------------------

BANNER = r"""
 ____  _   _  ____   _____           _
|  _ \| | | |/ ___| |_   _|__   ___ | |
| | | | |_| | |  _    | |/ _ \ / _ \| |
| |_| |  _  | |_| |   | | (_) | (_) | |
|____/|_| |_|\____|   |_|\___/ \___/|_|
"""

VERSION = "v1.0"
AUTHOR = "@DHG"

RULE_PREFIX = "DHG_BLOCK_"  # Präfix für eigene Firewall-Regeln


# ---------------------------------------------------------------------
# Hilfsfunktionen: Ein-/Ausgabe
# ---------------------------------------------------------------------

def clear_screen():
    os.system("cls" if platform.system() == "Windows" else "clear")


def pause():
    input("\nWeiter mit [Enter] ...")


def print_header(title: str):
    clear_screen()
    print(BANNER)
    print(f"[ DHG Tool | {VERSION} | von {AUTHOR} ]")
    print(f"--- {title} ---\n")


# ---------------------------------------------------------------------
# TOOLS – System-Infos
# ---------------------------------------------------------------------

def show_system_info():
    print_header("System-Infos")
    print(f"Betriebssystem : {platform.system()} {platform.release()}")
    print(f"Version        : {platform.version()}")
    print(f"Architektur    : {platform.machine()}")
    print(f"Prozessor      : {platform.processor() or 'unbekannt'}")
    print(f"Hostname       : {socket.gethostname()}")
    print(f"Python-Version : {platform.python_version()}")

    total, used, free = shutil.disk_usage(os.path.abspath(os.sep))
    print(f"\nFestplatte gesamt : {total // (2**30)} GB")
    print(f"Festplatte belegt : {used // (2**30)} GB")
    print(f"Festplatte frei   : {free // (2**30)} GB")

    try:
        import psutil  # optional, falls installiert
        mem = psutil.virtual_memory()
        print(f"\nRAM gesamt : {mem.total // (2**20)} MB")
        print(f"RAM frei   : {mem.available // (2**20)} MB")
    except ImportError:
        print("\n(RAM-Details benötigen das optionale Paket 'psutil')")

    pause()
