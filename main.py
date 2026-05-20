#!/usr/bin/env python3
"""
MonteroPen - Advanced Penetration Testing Framework
Comprehensive suite: Nmap | Wireshark | APK Scanner | Ghost Shell | iOS Hacking
ESP32 Deauth | Evil WiFi | Phishing | Firewall Management | Password Cracking
"""

import sys
import os
import subprocess
from menu import main_menu

def main():
    """Main entry point"""
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[*] Exiting MonteroPen...")
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
