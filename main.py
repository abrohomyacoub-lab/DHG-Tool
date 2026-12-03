import os
import sys
import socket
import platform
import urllib.request
import json

# Farb-Codes (funktionieren auf Linux, iSH und modernen Windows-Terminals)
ROT = "\033[91m"
GRUEN = "\033[92m"
CYAN = "\033[96m"
WEISS = "\033[97m"
RESET = "\033[0m"

# Aktiviert Farben auch in älteren Windows CMD-Fenstern
if os.name == 'nt':
    os.system('')

BANNER = rf"""{WEISS}
██████╗ ██╗  ██╗ ██████╗                              
██╔══██╗██║  ██║██╔════╝                              
██║  ██║███████║██║  ███╗                             
██║  ██║██╔══██║██║   ██║                             
██████╔╝██║  ██║╚██████╔╝                             
╚═════╝ ╚═╝  ╚═╝ ╚═════╝                              
                                                      
██╗  ██╗ █████╗  ██████╗██╗  ██╗██╗███╗   ██╗ ██████╗ 
██║  ██║██╔══██╗██╔════╝██║ ██╔╝██║████╗  ██║██╔════╝ 
███████║███████║██║     █████╔╝ ██║██╔██╗ ██║██║  ███╗
██╔══██║██╔══██║██║     ██╔═██╗ ██║██║╚██╗██║██║   ██║
██║  ██║██║  ██║╚██████╗██║  ██╗██║██║ ╚████║╚██████╔╝
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ 
                                                      
████████╗ ██████╗  ██████╗ ██╗                        
╚══██╔══╝██╔═══██╗██╔═══██╗██║                        
   ██║   ██║   ██║██║   ██║██║                        
   ██║   ██║   ██║██║   ██║██║                        
   ██║   ╚██████╔╝╚██████╔╝███████╗                   
   ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝{RESET}
"""

def bildschirm_leeren():
    # Leert den Bildschirm zuverlässig auf iSH, Linux und Windows
    print("\033[H\033[J", end="")
    os.system('cls' if os.name == 'nt' else 'clear')


def ip_lookup():
    ziel = input(f"\n{CYAN}[?] Domain oder IP eingeben (leer = eigene IP): {RESET}").strip()
    url = f"http://ip-api.com{ziel}"
    try:
        req = urllib.request.urlopen(url, timeout=5)
        daten = json.loads(req.read().decode('utf-8'))
        if daten.get("status") == "success":
            print(f"\n{GRUEN}[+] IP:       {WEISS}{daten.get('query')}")
            print(f"{GRUEN}[+] Land:     {WEISS}{daten.get('country')} ({daten.get('city')})")
            print(f"{GRUEN}[+] Anbieter: {WEISS}{daten.get('isp')}{RESET}")
        else:
            print(f"{ROT}[!] Keine Daten gefunden.{RESET}")
    except Exception as e:
        print(f"{ROT}[!] Fehler bei der Abfrage: {e}{RESET}")
    input(f"\n{CYAN}Drücke Enter für das Menü...{RESET}")

def port_scanner():
    ziel = input(f"\n{CYAN}[?] Ziel-IP oder Domain (z. B. scanme.nmap.org): {RESET}").strip()
    ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080]
    print(f"{WEISS}[*] Scanne {ziel}...{RESET}\n")
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        if sock.connect_ex((ziel, port)) == 0:
            print(f"{GRUEN}[+] Port {port} ist OFFEN{RESET}")
        sock.close()
    input(f"\n{CYAN}Scan beendet. Drücke Enter...{RESET}")

def hauptmenue():
    while True:
        bildschirm_leeren()
        print(BANNER)
        print(f"{WEISS}======================================================{RESET}")
        print(f" {ROT}[1]{WEISS} IP & Geo-Location Lookup")
        print(f" {ROT}[2]{WEISS} Schneller Port-Scanner")
        print(f" {ROT}[3]{WEISS} System-Info anzeigen")
        print(f" {ROT}[0]{WEISS} Beenden")
        print(f"{WEISS}======================================================{RESET}")
        
        wahl = input(f"{ROT}DHG > {RESET}").strip()
        
        if wahl == "1":
            ip_lookup()
        elif wahl == "2":
            port_scanner()
        elif wahl == "3":
            print(f"\n{GRUEN}[+] OS:{WEISS} {platform.system()} {platform.release()} ({platform.machine()}){RESET}")
            input(f"\n{CYAN}Drücke Enter...{RESET}")
        elif wahl == "0":
            print(f"{ROT}Beende DHG Hacking Tool...{RESET}")
            sys.exit()
        else:
            input(f"{ROT}[!] Ungültige Auswahl! Enter drücken...{RESET}")

if __name__ == "__main__":
    hauptmenue()
