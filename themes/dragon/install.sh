#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "$(id -u)" -ne 0 ]; then echo "Run: sudo sh install.sh"; exit 1; fi
command -v update-grub >/dev/null
test -f /boot/grub/grub.cfg
mkdir -p /boot/grub/themes/wintux11-dragon /etc/default/grub.d
cp -R wintux11-dragon/. /boot/grub/themes/wintux11-dragon/
cat > /etc/default/grub.d/99-wintux11.cfg <<'CONFIG'
GRUB_THEME="/boot/grub/themes/wintux11-dragon/theme.txt"
GRUB_GFXMODE=1920x1200
GRUB_TIMEOUT_STYLE=menu
GRUB_TIMEOUT=8
CONFIG
update-grub
