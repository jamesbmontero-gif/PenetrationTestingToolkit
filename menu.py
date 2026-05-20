"""
Menu System for Penetration Testing Toolkit - MonteroPen
Pure Python implementation without external dependencies
"""

from tools.esp32_deauth import ESP32Marauder, EvilWiFi

# ANSI Color codes
class C:
    R = '\033[91m'     # Red
    G = '\033[92m'     # Green
    Y = '\033[93m'     # Yellow
    C = '\033[96m'     # Cyan
    W = '\033[97m'     # White
    X = '\033[0m'      # Reset

def print_banner():
    """Print MonteroPen banner"""
    print(f"""
{C.R}
███╗   ███╗ ██████╗ ███╗   ██╗████████╗███████╗██████╗  ██████╗ ██████╗ ███████╗███╗   ██╗
████╗ ████║██╔═══██╗████╗  ██║╚══██╔══╝██╔════╝██╔══██╗██╔═══██╗██╔══██╗██╔════╝████╗  ██║
██╔████╔██║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝██║   ██║██████╔╝█████╗  ██╔██╗ ██║
██║╚██╔╝██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗██║   ██║██╔═══╝ ██╔══╝  ██║╚██╗██║
██║ ╚═╝ ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║╚██████╔╝██║     ███████╗██║ ╚████║
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═══╝
{C.X}
{C.R}╔══════════════════════════════════════════════════════════════════════════════════╗
║                  {C.W}MONTEROPEN v2.0 - PENETRATION TESTING FRAMEWORK{C.R}                 ║
║                    {C.Y}Advanced Security Assessment & Exploitation Platform{C.R}            ║
╚══════════════════════════════════════════════════════════════════════════════════╝{C.X}
""")

def print_menu():
    """Print main menu with descriptions"""
    print(f"\n{C.C}{'='*100}{C.X}")
    print(f"{C.Y}[MAIN MENU - MonteroPen]{C.X}")
    print(f"{C.C}{'='*100}{C.X}")
    print(f"{C.G}1{C.X}.  Nmap Scanner              │ {C.W}Network reconnaissance, port scanning, service detection{C.X}")
    print(f"{C.G}2{C.X}.  Wireshark (TShark)         │ {C.W}Capture & analyze network packets in real-time{C.X}")
    print(f"{C.G}3{C.X}.  Packet Sniffer             │ {C.W}Live interface packet capture with protocol filtering{C.X}")
    print(f"{C.G}4{C.X}.  APK Scanner                │ {C.W}Android app analysis - permissions, vulnerabilities, decompile{C.X}")
    print(f"{C.G}5{C.X}.  Packet Analyzer            │ {C.W}Deep packet inspection - extract data, analyze patterns{C.X}")
    print(f"{C.G}6{C.X}.  Ghost Shell                │ {C.W}Reverse shell handler, remote execution, file transfer{C.X}")
    print(f"{C.G}7{C.X}.  Phishing Simulator         │ {C.W}Email spoofing, phishing pages, credential harvesting{C.X}")
    print(f"{C.G}8{C.X}.  iOS Hacking Suite          │ {C.W}Passcode bypass, Face ID spoof, iCloud unlock, 2FA bypass{C.X}")
    print(f"{C.G}9{C.X}.  Password Generator         │ {C.W}Wordlist creation, brute force, hash cracking, verification bypass{C.X}")
    print(f"{C.G}10{C.X}. Firewall Manager           │ {C.W}Rebuild firewall, hardening, intrusion detection, DDoS protection{C.X}")
    print(f"{C.G}11{C.X}. Hacking Tools              │ {C.W}Exploitation, privilege escalation, lateral movement, anti-forensics{C.X}")
    print(f"{C.G}12{C.X}. ESP32 Marauder (Deauth)    │ {C.W}WiFi deauthentication, beacon spam, evil twin attacks{C.X}")
    print(f"{C.G}13{C.X}. Evil WiFi                  │ {C.W}Captive portal, DNS spoofing, SSL strip, credential capture{C.X}")
    print(f"{C.G}14{C.X}. Army Knife                 │ {C.W}IP utilities, DNS, WHOIS, banner grab, SSL analysis{C.X}")
    print(f"{C.G}15{C.X}. Help                       │ {C.W}Show comprehensive help guide{C.X}")
    print(f"{C.R}0{C.X}.  Exit                       │ {C.W}Close the toolkit{C.X}")
    print(f"{C.C}{'='*100}{C.X}")

def print_help():
    """Print help information"""
    print(f"""
{C.R}╔══════════════════════════════════════════════════════════════════════════════════╗
║{C.Y}                    MONTEROPEN - COMPREHENSIVE HELP GUIDE{C.R}                     ║
╚══════════════════════════════════════════════════════════════════════════════════╝{C.X}

{C.C}[WIRELESS ATTACK MODULES]{C.X}

12. {C.G}ESP32 MARAUDER DEAUTH{C.X}
    {C.W}Purpose:{C.X} WiFi deauthentication and wireless attacks via ESP32
    {C.W}Features:{C.X}
    ├─ Deauthentication attacks (disconnect clients from networks)
    ├─ Beacon frame flooding (create fake networks/SSID overflow)
    ├─ Probe request flooding (network congestion)
    ├─ Evil twin / rogue access point creation
    ├─ Custom WiFi frame injection
    └─ Multiple attack modes with configurable duration

13. {C.G}EVIL WIFI{C.X}
    {C.W}Purpose:{C.X} Advanced WiFi attack framework
    {C.W}Features:{C.X}
    ├─ Captive portal for credential harvesting
    ├─ DNS spoofing & traffic redirection
    ├─ SSL/TLS stripping attacks (downgrade HTTPS to HTTP)
    ├─ Man-in-the-middle interception
    ├─ Credential harvester with service cloning
    └─ Protocol downgrade attacks

{C.Y}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{C.X}
{C.Y}Wireless Attack Examples:{C.X}
   • esp32-marauder scan-networks        (Discover nearby WiFi)
   • esp32-marauder deauth 192.168.1.1   (Disconnect all clients)
   • esp32-marauder evil-twin "FreeWiFi" (Create rogue AP)
   • evil-wifi captive-portal facebook   (Harvest credentials)
   • evil-wifi dns-spoof google.com      (Redirect traffic)

{C.R}[!] WARNING: WiFi attacks are illegal without proper authorization!{C.X}
{C.R}[!] Only use in controlled environments you own or have written permission for!{C.X}
""")

def main_menu():
    """Main menu loop"""
    print_banner()
    
    while True:
        print_menu()
        choice = input(f"\n{C.C}[*] Enter your choice: {C.X}").strip()
        
        try:
            if choice == '0':
                print(f"\n{C.R}[*] Exiting MonteroPen...{C.X}")
                break
            elif choice == '1':
                print(f"{C.Y}[*] Nmap Scanner - Coming soon{C.X}")
            elif choice == '2':
                print(f"{C.Y}[*] Wireshark - Coming soon{C.X}")
            elif choice == '3':
                print(f"{C.Y}[*] Packet Sniffer - Coming soon{C.X}")
            elif choice == '4':
                print(f"{C.Y}[*] APK Scanner - Coming soon{C.X}")
            elif choice == '5':
                print(f"{C.Y}[*] Packet Analyzer - Coming soon{C.X}")
            elif choice == '6':
                print(f"{C.Y}[*] Ghost Shell - Coming soon{C.X}")
            elif choice == '7':
                print(f"{C.Y}[*] Phishing Simulator - Coming soon{C.X}")
            elif choice == '8':
                print(f"{C.Y}[*] iOS Hacking Suite - Coming soon{C.X}")
            elif choice == '9':
                print(f"{C.Y}[*] Password Generator - Coming soon{C.X}")
            elif choice == '10':
                print(f"{C.Y}[*] Firewall Manager - Coming soon{C.X}")
            elif choice == '11':
                hacking_tools_menu()
            elif choice == '12':
                esp32 = ESP32Marauder()
                esp32.run()
            elif choice == '13':
                evil = EvilWiFi()
                evil.run()
            elif choice == '14':
                army_knife_menu()
            elif choice == '15':
                print_help()
            else:
                print(f"{C.R}[!] Invalid choice. Please try again.{C.X}")
        except KeyboardInterrupt:
            print(f"\n{C.Y}[*] Interrupted by user{C.X}")
        except Exception as e:
            print(f"{C.R}[!] Error: {e}{C.X}")

def hacking_tools_menu():
    """Hacking Tools multi-purpose menu"""
    print(f"\n{C.C}{'='*100}{C.X}")
    print(f"{C.Y}[HACKING TOOLS SUITE]{C.X}")
    print(f"{C.C}{'='*100}{C.X}")
    print(f"{C.G}1{C.X}.  Port Enumeration           │ {C.W}Aggressive port discovery & service probing{C.X}")
    print(f"{C.G}2{C.X}.  Vulnerability Exploitation │ {C.W}Execute known exploits & CVE payloads{C.X}")
    print(f"{C.G}3{C.X}.  Privilege Escalation       │ {C.W}Elevate user privileges (local & remote){C.X}")
    print(f"{C.G}4{C.X}.  Lateral Movement           │ {C.W}Navigate through network & systems{C.X}")
    print(f"{C.G}5{C.X}.  Data Exfiltration          │ {C.W}Extract & compress sensitive data{C.X}")
    print(f"{C.G}6{C.X}.  Log Tampering              │ {C.W}Modify & delete audit logs{C.X}")
    print(f"{C.G}7{C.X}.  Anti-Forensics             │ {C.W}Cover tracks & remove evidence{C.X}")
    print(f"{C.G}8{C.X}.  Malware Generator          │ {C.W}Create custom payloads & shells{C.X}")
    print(f"{C.R}0{C.X}.  Back                       │ {C.W}Return to main menu{C.X}")
    print(f"{C.C}{'='*100}{C.X}")
    
    choice = input(f"\n{C.C}[*] Enter your choice: {C.X}").strip()
    
    if choice == '0':
        return
    
    tools = {
        '1': 'Port Enumeration',
        '2': 'Vulnerability Exploitation',
        '3': 'Privilege Escalation',
        '4': 'Lateral Movement',
        '5': 'Data Exfiltration',
        '6': 'Log Tampering',
        '7': 'Anti-Forensics',
        '8': 'Malware Generator'
    }
    
    if choice in tools:
        print(f"\n{C.Y}[*] Loading {tools[choice]}...{C.X}")
        print(f"{C.Y}[*] Interface launching...{C.X}")

def army_knife_menu():
    """Army Knife utility menu with descriptions"""
    print(f"\n{C.C}{'='*100}{C.X}")
    print(f"{C.Y}[ARMY KNIFE UTILITIES]{C.X}")
    print(f"{C.C}{'='*100}{C.X}")
    print(f"{C.G}1{C.X}.  Port Scanner               │ {C.W}Scan specific ports on target systems{C.X}")
    print(f"{C.G}2{C.X}.  DNS Resolver               │ {C.W}Resolve domains to IPs & reverse lookup{C.X}")
    print(f"{C.G}3{C.X}.  WHOIS Lookup               │ {C.W}Query WHOIS database for domain & IP info{C.X}")
    print(f"{C.G}4{C.X}.  Banner Grab                │ {C.W}Extract service banners for identification{C.X}")
    print(f"{C.G}5{C.X}.  IP Utilities               │ {C.W}IP validation, parsing & address analysis{C.X}")
    print(f"{C.G}6{C.X}.  SSL Certificate Analyzer   │ {C.W}Extract & analyze SSL/TLS certificates{C.X}")
    print(f"{C.G}7{C.X}.  Network Calculator         │ {C.W}Calculate CIDR blocks & subnet ranges{C.X}")
    print(f"{C.R}0{C.X}.  Back                       │ {C.W}Return to main menu{C.X}")
    print(f"{C.C}{'='*100}{C.X}")
    
    choice = input(f"\n{C.C}[*] Enter your choice: {C.X}").strip()
    
    if choice == '0':
        return
    
    if choice in ['1', '2', '3', '4', '5', '6', '7']:
        print(f"\n{C.Y}[*] Loading utility...{C.X}")
        print(f"{C.Y}[*] Interface launching...{C.X}")
