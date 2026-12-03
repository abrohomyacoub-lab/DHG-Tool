
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import socket
import hashlib
import base64
import secrets
import string
import urllib.parse
import datetime
import platform
import subprocess
import ipaddress


# ==========================================
# COLORS
# ==========================================

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
BLUE = "\033[94m"


# ==========================================
# BANNER
# ==========================================

BANNER = r"""
██████╗ ██╗  ██╗ ██████╗
██╔══██╗██║  ██║██╔════╝
██║  ██║███████║██║  ███╗
██║  ██║██╔══██║██║   ██║
██████╔╝██║  ██║╚██████╔╝
╚═════╝ ╚═╝  ╚═╝ ╚═════╝

███╗   ███╗██╗   ██╗██╗  ████████╗██╗    ████████╗ ██████╗  ██████╗ ██╗
████╗ ████║██║   ██║██║  ╚══██╔══╝██║    ╚══██╔══╝██╔═══██╗██╔═══██╗██║
██╔████╔██║██║   ██║██║     ██║   ██║       ██║   ██║   ██║██║   ██║██║
██║╚██╔╝██║██║   ██║██║     ██║   ██║       ██║   ██║   ██║██║   ██║██║
██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║       ██║   ╚██████╔╝╚██████╔╝███████╗
╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝
"""


# ==========================================
# START SCREEN
# ==========================================

def startup():
    print(CYAN + BANNER + RESET)
    print(GREEN + "             PYTHON MULTITOOL v1.0" + RESET)
    print("-" * 70)


# ==========================================
# GENERAL FUNCTIONS
# ==========================================

def title(name):
    print(f"\n{BLUE}--- {name} ---{RESET}\n")


def pause():
    input(
        f"\n{YELLOW}ENTER drücken, um fortzufahren...{RESET}"
    )


# ==========================================
# 1. PASSWORD GENERATOR
# ==========================================

def password_generator():
    title("PASSWORD GENERATOR")

    try:
        length = int(input("Passwortlänge: "))

        if not 4 <= length <= 128:
            print(RED + "Länge muss zwischen 4 und 128 liegen!" + RESET)
            return

        chars = (
            string.ascii_letters
            + string.digits
            + "!@#$%^&*()-_+="
        )

        password = "".join(
            secrets.choice(chars)
            for _ in range(length)
        )

        print(GREEN + "\nGeneriertes Passwort:" + RESET)
        print(password)

    except ValueError:
        print(RED + "Ungültige Eingabe!" + RESET)


# ==========================================
# 2. HASH GENERATOR
# ==========================================

def hash_generator():
    title("HASH GENERATOR")

    text = input("Text eingeben: ").encode("utf-8")

    for algorithm in ["md5", "sha1", "sha256", "sha512"]:
        result = hashlib.new(
            algorithm, text
        ).hexdigest()

        print(f"\n{algorithm.upper()}: {result}")


# ==========================================
# 3. BASE64 TOOL
# ==========================================

def base64_tool():
    title("BASE64 ENCODER / DECODER")

    print("[1] Encode")
    print("[2] Decode")

    choice = input("\nAuswahl: ")
    text = input("Text: ")

    try:
        if choice == "1":
            result = base64.b64encode(
                text.encode("utf-8")
            ).decode("utf-8")

        elif choice == "2":
            result = base64.b64decode(
                text,
                validate=True
            ).decode("utf-8")

        else:
            print(RED + "Ungültige Auswahl!" + RESET)
            return

        print(GREEN + "\nErgebnis:" + RESET)
        print(result)

    except Exception as error:
        print(RED + f"Fehler: {error}" + RESET)


# ==========================================
# 4. URL ENCODER / DECODER
# ==========================================

def url_tool():
    title("URL ENCODER / DECODER")

    print("[1] Encode")
    print("[2] Decode")

    choice = input("\nAuswahl: ")
    text = input("Text: ")

    if choice == "1":
        result = urllib.parse.quote(text)

    elif choice == "2":
        result = urllib.parse.unquote(text)

    else:
        print(RED + "Ungültige Auswahl!" + RESET)
        return

    print(GREEN + "\nErgebnis:" + RESET)
    print(result)


# ==========================================
# 5. DNS LOOKUP
# ==========================================

def dns_lookup():
    title("DNS LOOKUP")

    domain = input("Domain eingeben: ").strip()

    if not domain:
        print(RED + "Bitte eine Domain eingeben!" + RESET)
        return

    try:
        results = socket.getaddrinfo(domain, None)

        addresses = sorted({
            result[4][0]
            for result in results
        })

        print(GREEN + "\nGefundene IP-Adressen:" + RESET)

        for address in addresses:
            print(address)

    except socket.gaierror:
        print(RED + "Domain konnte nicht aufgelöst werden!" + RESET)


# ==========================================
# 6. PING TEST
# ==========================================

def ping_test():
    title("PING TEST")

    host = input("Host oder IP: ").strip()

    if not host or any(c.isspace() for c in host):
        print(RED + "Ungültige Eingabe!" + RESET)
        return

    command = (
        ["ping", "-n", "4", host]
        if platform.system() == "Windows"
        else ["ping", "-c", "4", host]
    )

    try:
        subprocess.run(
            command,
            timeout=15,
            check=False
        )

    except FileNotFoundError:
        print(RED + "Ping-Befehl nicht gefunden!" + RESET)

    except subprocess.TimeoutExpired:
        print(RED + "Zeitüberschreitung!" + RESET)


# ==========================================
# 7. IP VALIDATOR
# ==========================================

def ip_validator():
    title("IP VALIDATOR")

    address = input("IP-Adresse: ").strip()

    try:
        ip = ipaddress.ip_address(address)

        print(GREEN + "\nIP INFORMATIONEN" + RESET)
        print("IP:", ip)
        print("Version:", f"IPv{ip.version}")
        print("Privat:", ip.is_private)
        print("Global:", ip.is_global)
        print("Loopback:", ip.is_loopback)

    except ValueError:
        print(RED + "Ungültige IP-Adresse!" + RESET)


# ==========================================
# 8. SYSTEM INFORMATION
# ==========================================

def system_info():
    title("SYSTEM INFORMATION")

    print("System:", platform.system())
    print("Version:", platform.version())
    print("Architektur:", platform.machine())
    print("Python:", platform.python_version())
    print("Hostname:", socket.gethostname())

    try:
        ip = socket.gethostbyname(
            socket.gethostname()
        )

        print("Lokale IP:", ip)

    except socket.gaierror:
        print("Lokale IP: Nicht verfügbar")


# ==========================================
# 9. TEXT TOOLS
# ==========================================

def text_tools():
    title("TEXT TOOLS")

    text = input("Text eingeben: ")

    print("\nGroßbuchstaben:", text.upper())
    print("Kleinbuchstaben:", text.lower())
    print("Zeichen:", len(text))
    print("Wörter:", len(text.split()))
    print("Umgekehrt:", text[::-1])


# ==========================================
# 10. DATE & TIME
# ==========================================

def date_time():
    title("DATE & TIME")

    now = datetime.datetime.now()

    print("Datum:", now.strftime("%d.%m.%Y"))
    print("Uhrzeit:", now.strftime("%H:%M:%S"))
    print("Wochentag:", now.strftime("%A"))


# ==========================================
# TOOL LIST
# ==========================================

TOOLS = {
    "1": password_generator,
    "2": hash_generator,
    "3": base64_tool,
    "4": url_tool,
    "5": dns_lookup,
    "6": ping_test,
    "7": ip_validator,
    "8": system_info,
    "9": text_tools,
    "10": date_time,
}


# ==========================================
# MENU - ONLY PRINTED ONCE
# ==========================================

def show_menu():

    print(CYAN + "\n========== MAIN MENU ==========" + RESET)

    print("""
[1]  Password Generator
[2]  Hash Generator
[3]  Base64 Encoder / Decoder
[4]  URL Encoder / Decoder
[5]  DNS Lookup
[6]  Ping Test
[7]  IP Validator
[8]  System Information
[9]  Text Tools
[10] Date & Time

[0]  Exit
""")

    print("-" * 40)


# ==========================================
# MAIN PROGRAM
# ==========================================

def menu():

    # Banner und Menü nur einmal anzeigen
    startup()
    show_menu()

    print(
        YELLOW +
        "Menü bleibt oben sichtbar. Nummer eingeben." +
        RESET
    )

    while True:

        choice = input(
            CYAN + "\nMULTITOOL >> " + RESET
        ).strip()

        # EXIT
        if choice == "0":
            print(GREEN + "\nMultitool beendet!" + RESET)
            break

        # TOOL AUSWÄHLEN
        selected_tool = TOOLS.get(choice)

        if selected_tool:

            try:
                selected_tool()

            except KeyboardInterrupt:
                print(YELLOW + "\nTool abgebrochen." + RESET)

            except Exception as error:
                print(RED + f"\nFehler: {error}" + RESET)

            pause()

        else:
            print(RED + "\nUngültige Auswahl!" + RESET)


# ==========================================
# START
# ==========================================

if __name__ == "__main__":

    try:
        menu()

    except KeyboardInterrupt:
        print(RED + "\nProgramm beendet." + RESET)
        sys.exit(0)
