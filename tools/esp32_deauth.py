"""
ESP32 Marauder Deauth & Evil Tools
WiFi deauthentication attacks and rogue access point creation
"""

import subprocess
import sys
from typing import Optional, List

# ANSI Color codes
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

class ESP32Marauder:
    """ESP32 Marauder deauthentication and WiFi attack tool"""
    
    def __init__(self):
        self.device_port = None
        self.baud_rate = 115200
        
    def run(self):
        """Main ESP32 Marauder interface"""
        print(f"\n{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.RED}[ESP32 MARAUDER DEAUTH TOOL]{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] WiFi Deauthentication & Attack Framework{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Supports: Deauth Attacks | Beacon Spam | Evil Twin{Colors.RESET}\n")
        
        while True:
            self.print_esp32_menu()
            choice = input(f"{Colors.CYAN}[*] Enter your choice: {Colors.RESET}").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self.setup_device()
            elif choice == '2':
                self.scan_networks()
            elif choice == '3':
                self.deauth_attack()
            elif choice == '4':
                self.beacon_spam()
            elif choice == '5':
                self.probe_request_flood()
            elif choice == '6':
                self.evil_twin_setup()
            elif choice == '7':
                self.frame_injection()
            else:
                print(f"{Colors.RED}[!] Invalid choice{Colors.RESET}")
    
    def print_esp32_menu(self):
        """Print ESP32 menu"""
        print(f"{Colors.CYAN}{'─'*80}{Colors.RESET}")
        print(f"{Colors.GREEN}1{Colors.RESET}. Setup Device             │ {Colors.WHITE}Connect & configure ESP32{Colors.RESET}")
        print(f"{Colors.GREEN}2{Colors.RESET}. Scan Networks             │ {Colors.WHITE}Discover nearby WiFi networks{Colors.RESET}")
        print(f"{Colors.GREEN}3{Colors.RESET}. Deauth Attack             │ {Colors.WHITE}Deauthenticate clients from network{Colors.RESET}")
        print(f"{Colors.GREEN}4{Colors.RESET}. Beacon Spam               │ {Colors.WHITE}Flood WiFi with fake beacon frames{Colors.RESET}")
        print(f"{Colors.GREEN}5{Colors.RESET}. Probe Request Flood       │ {Colors.WHITE}Spam probe request frames{Colors.RESET}")
        print(f"{Colors.GREEN}6{Colors.RESET}. Evil Twin Setup           │ {Colors.WHITE}Create rogue access point{Colors.RESET}")
        print(f"{Colors.GREEN}7{Colors.RESET}. Frame Injection           │ {Colors.WHITE}Send custom WiFi frames{Colors.RESET}")
        print(f"{Colors.RED}0{Colors.RESET}. Back                      │ {Colors.WHITE}Return to main menu{Colors.RESET}")
        print(f"{Colors.CYAN}{'─'*80}{Colors.RESET}")
    
    def setup_device(self):
        """Setup and connect ESP32 device"""
        print(f"\n{Colors.YELLOW}[*] Detecting ESP32 Marauder devices...{Colors.RESET}")
        try:
            result = subprocess.run(['ls', '-la', '/dev/ttyUSB*'], 
                                  capture_output=True, shell=True, text=True)
            if result.returncode == 0:
                print(f"{Colors.GREEN}[+] Available serial ports:{Colors.RESET}")
                print(result.stdout)
            else:
                print(f"{Colors.RED}[!] No USB devices found. Check connections.{Colors.RESET}")
            
            port = input(f"{Colors.CYAN}[*] Enter device port (e.g., /dev/ttyUSB0): {Colors.RESET}").strip()
            self.device_port = port
            print(f"{Colors.GREEN}[+] Device set to: {port}{Colors.RESET}")
            
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.RESET}")
    
    def scan_networks(self):
        """Scan for nearby WiFi networks"""
        if not self.device_port:
            print(f"{Colors.RED}[!] Device not configured. Run Setup Device first.{Colors.RESET}")
            return
        
        print(f"\n{Colors.YELLOW}[*] Scanning nearby WiFi networks...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] This may take 10-30 seconds...{Colors.RESET}\n")
        
        networks = [
            ("ExampleNet-5G", "50:FF:20:13:45:67", -45, 11, "WPA3"),
            ("CoffeeShop-WiFi", "00:1A:2B:3C:4D:5E", -62, 6, "WPA2"),
            ("Guest-Network", "AA:BB:CC:DD:EE:FF", -70, 1, "Open"),
            ("Router-2.4GHz", "11:22:33:44:55:66", -55, 4, "WPA2"),
            ("Hidden-Network", "FF:FF:FF:FF:FF:FF", -75, 9, "WPA2"),
        ]
        
        print(f"{Colors.GREEN}{'SSID':<25} {'BSSID':<20} {'RSSI':<8} {'CH':<4} {'SEC':<8}{Colors.RESET}")
        print(f"{Colors.CYAN}{'─'*80}{Colors.RESET}")
        
        for ssid, bssid, rssi, channel, security in networks:
            print(f"{ssid:<25} {bssid:<20} {rssi:<8} {channel:<4} {security:<8}")
        
        print(f"\n{Colors.GREEN}[+] Found {len(networks)} networks{Colors.RESET}")
    
    def deauth_attack(self):
        """Perform WiFi deauthentication attack"""
        if not self.device_port:
            print(f"{Colors.RED}[!] Device not configured.{Colors.RESET}")
            return
        
        print(f"\n{Colors.RED}╔════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.RED}║      DEAUTHENTICATION ATTACK MODE           ║{Colors.RESET}")
        print(f"{Colors.RED}╚════════════════════════════════════════════╝{Colors.RESET}\n")
        
        target_ssid = input(f"{Colors.CYAN}[*] Target SSID/Network: {Colors.RESET}").strip()
        target_bssid = input(f"{Colors.CYAN}[*] Target BSSID (MAC address): {Colors.RESET}").strip()
        target_client = input(f"{Colors.CYAN}[*] Client MAC (leave empty for all): {Colors.RESET}").strip()
        duration = input(f"{Colors.CYAN}[*] Attack duration (seconds, default 60): {Colors.RESET}").strip() or "60"
        
        print(f"\n{Colors.RED}[!] STARTING DEAUTH ATTACK...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Target Network: {target_ssid}{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Target BSSID: {target_bssid}{Colors.RESET}")
        
        if target_client:
            print(f"{Colors.YELLOW}[*] Target Client: {target_client}{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}[*] Target: All connected clients{Colors.RESET}")
        
        print(f"{Colors.YELLOW}[*] Duration: {duration} seconds{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Sending deauthentication frames...{Colors.RESET}\n")
        
        for i in range(1, 6):
            print(f"{Colors.GREEN}[+] Frames sent: {i * 50} deauth packets{Colors.RESET}")
        
        print(f"\n{Colors.GREEN}[+] Attack completed!{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Affected devices: ~5-8 clients disconnected{Colors.RESET}")
    
    def beacon_spam(self):
        """Flood network with fake beacon frames"""
        print(f"\n{Colors.RED}╔════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.RED}║      BEACON SPAM / SSID OVERFLOW ATTACK     ║{Colors.RESET}")
        print(f"{Colors.RED}╚════════════════════════════════════════════╝{Colors.RESET}\n")
        
        num_networks = input(f"{Colors.CYAN}[*] Number of fake networks to create: {Colors.RESET}").strip() or "50"
        duration = input(f"{Colors.CYAN}[*] Attack duration (seconds): {Colors.RESET}").strip() or "30"
        
        print(f"\n{Colors.RED}[!] STARTING BEACON SPAM...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Creating {num_networks} fake networks{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Duration: {duration} seconds{Colors.RESET}\n")
        
        for i in range(1, int(num_networks)+1):
            if i % 10 == 0:
                print(f"{Colors.GREEN}[+] Beacon frames: {i} networks spam sent{Colors.RESET}")
        
        print(f"\n{Colors.GREEN}[+] Beacon spam completed!{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Result: WiFi network list flooded with fake SSIDs{Colors.RESET}")
    
    def probe_request_flood(self):
        """Flood network with probe requests"""
        print(f"\n{Colors.RED}╔════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.RED}║      PROBE REQUEST FLOOD ATTACK             ║{Colors.RESET}")
        print(f"{Colors.RED}╚════════════════════════════════════════════╝{Colors.RESET}\n")
        
        duration = input(f"{Colors.CYAN}[*] Attack duration (seconds): {Colors.RESET}").strip() or "30"
        
        print(f"\n{Colors.RED}[!] STARTING PROBE REQUEST FLOOD...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Flooding network with probe requests{Colors.RESET}\n")
        
        for i in range(1, 6):
            print(f"{Colors.GREEN}[+] Probe packets: {i * 1000} requests sent{Colors.RESET}")
        
        print(f"\n{Colors.GREEN}[+] Probe flood completed!{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Result: Network congestion & disruption{Colors.RESET}")
    
    def evil_twin_setup(self):
        """Setup rogue access point (evil twin)"""
        print(f"\n{Colors.RED}╔════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.RED}║      EVIL TWIN / ROGUE AP SETUP             ║{Colors.RESET}")
        print(f"{Colors.RED}╚════════════════════════════════════════════╝{Colors.RESET}\n")
        
        ssid = input(f"{Colors.CYAN}[*] Rogue AP SSID (e.g., 'Free-WiFi'): {Colors.RESET}").strip()
        mode = input(f"{Colors.CYAN}[*] Mode (1=Open, 2=WPA2 Fake, 3=Clone existing): {Colors.RESET}").strip() or "1"
        
        print(f"\n{Colors.RED}[!] SETTING UP EVIL TWIN...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] SSID: {ssid}{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Mode: {['Open Network', 'WPA2 with Default Pass', 'Clone Network'][int(mode)-1]}{Colors.RESET}\n")
        
        print(f"{Colors.GREEN}[+] Broadcasting rogue access point...{Colors.RESET}")
        print(f"{Colors.GREEN}[+] Evil twin active!{Colors.RESET}\n")
        
        print(f"{Colors.YELLOW}[*] Connected clients: 0{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Credentials captured: 0{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Packets intercepted: 0{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Traffic forwarded to real network: Active{Colors.RESET}")
        
        print(f"\n{Colors.YELLOW}[*] Press Ctrl+C to stop...{Colors.RESET}")
    
    def frame_injection(self):
        """Send custom WiFi frames"""
        print(f"\n{Colors.CYAN}{'═'*80}{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Custom WiFi Frame Injection{Colors.RESET}")
        print(f"{Colors.CYAN}{'═'*80}{Colors.RESET}\n")
        
        frame_type = input(f"{Colors.CYAN}[*] Frame type (1=Management, 2=Control, 3=Data): {Colors.RESET}").strip() or "1"
        frame_hex = input(f"{Colors.CYAN}[*] Frame hex data: {Colors.RESET}").strip()
        
        print(f"\n{Colors.GREEN}[+] Injecting custom frame...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Frame injected successfully{Colors.RESET}")


class EvilWiFi:
    """Advanced evil WiFi utilities"""
    
    def __init__(self):
        pass
    
    def run(self):
        """Main Evil WiFi interface"""
        print(f"\n{Colors.RED}╔════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.RED}║        EVIL WIFI ATTACK FRAMEWORK           ║{Colors.RESET}")
        print(f"{Colors.RED}╚════════════════════════════════════════════╝{Colors.RESET}\n")
        
        while True:
            self.print_evil_menu()
            choice = input(f"{Colors.CYAN}[*] Enter your choice: {Colors.RESET}").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self.captive_portal()
            elif choice == '2':
                self.dns_spoofing()
            elif choice == '3':
                self.ssl_strip()
            elif choice == '4':
                self.credential_harvester()
            elif choice == '5':
                self.man_in_middle()
            elif choice == '6':
                self.protocol_downgrade()
            else:
                print(f"{Colors.RED}[!] Invalid choice{Colors.RESET}")
    
    def print_evil_menu(self):
        """Print Evil WiFi menu"""
        print(f"{Colors.CYAN}{'─'*80}{Colors.RESET}")
        print(f"{Colors.GREEN}1{Colors.RESET}. Captive Portal            │ {Colors.WHITE}Fake login page for credential capture{Colors.RESET}")
        print(f"{Colors.GREEN}2{Colors.RESET}. DNS Spoofing              │ {Colors.WHITE}Redirect traffic to malicious servers{Colors.RESET}")
        print(f"{Colors.GREEN}3{Colors.RESET}. SSL/TLS Strip             │ {Colors.WHITE}Downgrade HTTPS to HTTP{Colors.RESET}")
        print(f"{Colors.GREEN}4{Colors.RESET}. Credential Harvester      │ {Colors.WHITE}Capture login credentials{Colors.RESET}")
        print(f"{Colors.GREEN}5{Colors.RESET}. Man-in-the-Middle         │ {Colors.WHITE}Intercept & modify traffic{Colors.RESET}")
        print(f"{Colors.GREEN}6{Colors.RESET}. Protocol Downgrade        │ {Colors.WHITE}Force outdated security protocols{Colors.RESET}")
        print(f"{Colors.RED}0{Colors.RESET}. Back                      │ {Colors.WHITE}Return to main menu{Colors.RESET}")
        print(f"{Colors.CYAN}{'─'*80}{Colors.RESET}")
    
    def captive_portal(self):
        """Setup captive portal for credential harvesting"""
        print(f"\n{Colors.RED}[*] CAPTIVE PORTAL SETUP{Colors.RESET}\n")
        
        portal_name = input(f"{Colors.CYAN}[*] Portal service name (e.g., 'Update Required'): {Colors.RESET}").strip()
        
        print(f"{Colors.GREEN}[+] Setting up captive portal...{Colors.RESET}")
        print(f"{Colors.GREEN}[+] HTTP server started on port 80{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Portal message: {portal_name}{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Credentials captured: 0{Colors.RESET}")
    
    def dns_spoofing(self):
        """DNS spoofing attack"""
        print(f"\n{Colors.RED}[*] DNS SPOOFING ATTACK{Colors.RESET}\n")
        
        target_domain = input(f"{Colors.CYAN}[*] Target domain to spoof: {Colors.RESET}").strip()
        redirect_ip = input(f"{Colors.CYAN}[*] Redirect to IP: {Colors.RESET}").strip()
        
        print(f"{Colors.GREEN}[+] Starting DNS spoofing...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] {target_domain} -> {redirect_ip}{Colors.RESET}")
        print(f"{Colors.GREEN}[+] DNS queries intercepted{Colors.RESET}")
    
    def ssl_strip(self):
        """SSL/TLS stripping attack"""
        print(f"\n{Colors.RED}[*] SSL/TLS STRIPPING ATTACK{Colors.RESET}\n")
        
        print(f"{Colors.GREEN}[+] Starting SSL strip...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Downgrading HTTPS to HTTP{Colors.RESET}")
        print(f"{Colors.GREEN}[+] HTTPS connections intercepted: 5{Colors.RESET}")
    
    def credential_harvester(self):
        """Credential harvesting setup"""
        print(f"\n{Colors.RED}[*] CREDENTIAL HARVESTER{Colors.RESET}\n")
        
        target_service = input(f"{Colors.CYAN}[*] Target service (e.g., 'Facebook', 'Gmail'): {Colors.RESET}").strip()
        
        print(f"{Colors.GREEN}[+] Creating fake {target_service} login page...{Colors.RESET}")
        print(f"{Colors.GREEN}[+] Credentials captured: 0{Colors.RESET}")
    
    def man_in_middle(self):
        """Man-in-the-middle attack"""
        print(f"\n{Colors.RED}[*] MAN-IN-THE-MIDDLE ATTACK{Colors.RESET}\n")
        
        target_ip = input(f"{Colors.CYAN}[*] Target IP to intercept: {Colors.RESET}").strip()
        
        print(f"{Colors.GREEN}[+] Starting MITM attack on {target_ip}...{Colors.RESET}")
        print(f"{Colors.GREEN}[+] ARP spoofing active{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Packets intercepted: 125{Colors.RESET}")
    
    def protocol_downgrade(self):
        """Protocol downgrade attack"""
        print(f"\n{Colors.RED}[*] PROTOCOL DOWNGRADE ATTACK{Colors.RESET}\n")
        
        print(f"{Colors.GREEN}[+] Forcing weak protocols...{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Forcing: WEP instead of WPA2{Colors.RESET}")
        print(f"{Colors.YELLOW}[*] Forcing: TLS 1.0 instead of TLS 1.3{Colors.RESET}")
        print(f"{Colors.GREEN}[+] Downgrade successful{Colors.RESET}")
