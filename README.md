

## 🔧 Installation

Run the bundled installer script to set up Python and common system dependencies (recommended):

```bash
# From the project root
./install.sh
# Or run with sudo if prompted
sudo ./install.sh
```

Manual alternative:

```bash
# Python deps only
python3 -m pip install --user -r requirements.txt
# Install system tools manually (Debian/Ubuntu example)
sudo apt-get update && sudo apt-get install -y nmap tshark apktool git whois bind9-dnsutils aircrack-ng hostapd dnsmasq tcpdump net-tools
```
