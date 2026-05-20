#!/usr/bin/env bash
set -euo pipefail

# MonteroPen installer
# WARNING: Use only in authorized lab environments. Do not run WiFi attacks without permission.

REQUIREMENTS_FILE="requirements.txt"
SYSTEM_PACKAGES="nmap tshark apktool git whois bind9-dnsutils aircrack-ng hostapd dnsmasq tcpdump net-tools"

echo "== MonteroPen installer =="

# Detect package manager
if command -v apt-get >/dev/null 2>&1; then
  PM="apt-get"
  INSTALL_CMD="apt-get install -y --no-install-recommends"
elif command -v yum >/dev/null 2>&1; then
  PM="yum"
  INSTALL_CMD="yum install -y"
else
  echo "No supported package manager found (apt-get or yum). Install dependencies manually." >&2
  exit 1
fi

# Ensure sudo variable
if [ "$(id -u)" -ne 0 ]; then SUDO='sudo'; else SUDO=''; fi

# Ensure pip3 exists
if ! command -v pip3 >/dev/null 2>&1; then
  echo "pip3 not found. Attempting to install python3-pip via $PM"
  $SUDO $PM update -qq || true
  $SUDO $INSTALL_CMD python3-pip || true
fi

# Install Python requirements (user-local)
if [ -f "$REQUIREMENTS_FILE" ]; then
  echo "Installing Python requirements from $REQUIREMENTS_FILE (user install)..."
  python3 -m pip install --user -r "$REQUIREMENTS_FILE" || true
else
  echo "No requirements.txt found; skipping Python deps."
fi

# Install system packages (requires sudo)
echo "Installing system packages: $SYSTEM_PACKAGES"
$SUDO $PM update -qq || true
$SUDO $INSTALL_CMD $SYSTEM_PACKAGES || true

cat <<'EOF'

Installation finished.
- To run the toolkit: python3 main.py
- If you need root for certain tools (tshark, hostapd, etc.), run with sudo as appropriate.

Reminder: Only use these tools in environments you own or have permission to test.
EOF

