
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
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

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
BLUE = "\033[94m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input(f"\n{YELLOW}Drücke ENTER, um fortzufahren...{RESET}")


def header():
    clear()
    print(CYAN + BANNER + RESET)
    print(GREEN + "             PYTHON MULTITOOL v1.0" + RESET)
    print("-" * 70)


def title(text):
    print(f"\n{BLUE}--- {text} ---{RESET}")


def password_generator():
    title("PASSWORT GENERATOR")

    try:
        length = int(input("Passwortlänge: "))

        if not 4 <= length <= 128:
            print(RED + "Länge muss zwischen 4 und 128 liegen!" + RESET)
            return

        chars = string.ascii_letters + string.digits + "!@#$%^&*()-_+="
        password = "".join(secrets.choice(chars) for _ in range(length))

        print(GREEN + f"\nPasswort: {password}" + RESET)

    except ValueError:
        print(RED + "Ungültige Eingabe!" + RESET)


def hash_generator():
    title("HASH GENERATOR")

    text = input("Text eingeben: ").encode("utf-8")

    for algorithm in ["md5", "sha1", "sha256", "sha512"]:
        result = hashlib.new(algorithm, text).hexdigest()
        print(f"{algorithm.upper()}: {result}")


def base64_tool():
    title("BASE64 TOOL")

    print("1. Encode")
    print("2. Decode")

    choice = input("Auswahl: ")
    text = input("Text: ")

    try:
        if choice == "1":
            result = base64.b64encode(text.encode()).decode()
        elif choice == "2":
            result = base64.b64decode(
                text, validate=True
            ).decode("utf-8")
        else:
            print(RED + "Ungültige Auswahl!" + RESET)
            return

        print(GREEN + f"\nErgebnis: {result}" + RESET)

    except Exception as error:
        print(RED + f"Fehler: {error}" + RESET)


def url_tool():
    title("URL ENCODER / DECODER")

    print("1. Encode")
    print("2. Decode")

    choice = input("Auswahl: ")
    text = input("Text: ")

    if choice == "1":
        result = urllib.parse.quote(text)
    elif choice == "2":
        result = urllib.parse.unquote(text)
    else:
        print(RED + "Ungültige Auswahl!" + RESET)
        return

    print(GREEN + f"\nErgebnis: {result}" + RESET)


def dns_lookup():
    title("DNS LOOKUP")

    domain = input("Domain eingeben: ")

    try:
        results = socket.getaddrinfo(domain, None)

        addresses = sorted({
            result[4][0] for result in results
        })

        for address in addresses:
            print(GREEN + address + RESET)

    except socket.gaierror:
        print(RED + "Domain konnte nicht aufgelöst werden!" + RESET)


def ping_test():
    title("PING TEST")

    host = input("Host oder IP: ")

    if not host or any(c.isspace() for c in host):
        print(RED + "Ungültige Eingabe!" + RESET)
        return

    if os.name == "nt":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    try:
        subprocess.run(command, timeout=15, check=False)
    except FileNotFoundError:
        print(RED + "Ping-Befehl nicht gefunden!" + RESET)
    except subprocess.TimeoutExpired:
        print(RED + "Zeitüberschreitung!" + RESET)


def ip_validator():
    title("IP VALIDATOR")

    address = input("IP-Adresse: ")

    try:
        ip = ipaddress.ip_address(address)

        print(GREEN + f"IP: {ip}" + RESET)
        print(f"Version: IPv{ip.version}")
        print(f"Privat: {ip.is_private}")
        print(f"Global: {ip.is_global}")
        print(f"Loopback: {ip.is_loopback}")

    except ValueError:
        print(RED + "Keine gültige IP-Adresse!" + RESET)


def system_info():
    title("SYSTEM INFORMATION")

    print("System:", platform.system())
    print("Version:", platform.version())
    print("Architektur:", platform.machine())
    print("Python:", platform.python_version())
    print("Hostname:", socket.gethostname())

    try:
        ip = socket.gethostbyname(socket.gethostname())
        print("Lokale IP:", ip)
    except socket.gaierror:
        print("Lokale IP: Nicht verfügbar")


def text_tools():
    title("TEXT TOOLS")

    text = input("Text eingeben: ")

    print("Großbuchstaben:", text.upper())
    print("Kleinbuchstaben:", text.lower())
    print("Zeichen:", len(text))
    print("Wörter:", len(text.split()))
    print("Umgekehrt:", text[::-1])


def date_time():
    title("DATUM & UHRZEIT")

    now = datetime.datetime.now()

    print("Datum:", now.strftime("%d.%m.%Y"))
    print("Uhrzeit:", now.strftime("%H:%M:%S"))
    print("Wochentag:", now.strftime("%A"))


def menu():
    while True:
        header()

        print("""
[1] Passwort Generator
[2] Hash Generator
[3] Base64 Encoder / Decoder
[4] URL Encoder / Decoder
[5] DNS Lookup
[6] Ping Test
[7] IP Validator
[8] System Informationen
[9] Text Tools
[10] Datum & Uhrzeit

[0] Beenden
""")

        choice = input("Multitool >> ").strip()

        tools = {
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

        if choice == "0":
            print(GREEN + "\nMultitool beendet!" + RESET)
            sys.exit(0)

        tool = tools.get(choice)

        if tool:
            clear()
            tool()
            pause()
        else:
            print(RED + "Ungültige Auswahl!" + RESET)
            pause()


if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(RED + "\nProgramm beendet." + RESET)
        sys.exit(0)
