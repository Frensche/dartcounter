#!/bin/sh
# Macht die Fenster-Titelleisten unter labwc (Raspberry Pi OS ab Bookworm) dunkel - passend zum Dartcounter.
# Wirkt für alle Programme auf diesem Rechner. Rückgängig: ./setup/titelleiste-dunkel.sh --zurueck
set -e
DIR="$HOME/.config/labwc"
FILE="$DIR/themerc-override"
BACKUP="$FILE.vor-dartcounter"

if [ "$1" = "--zurueck" ]; then
    if [ -f "$BACKUP" ]; then mv "$BACKUP" "$FILE"; else rm -f "$FILE"; fi
    labwc --reconfigure 2>/dev/null || true
    echo "Titelleisten wieder wie vorher."
    exit 0
fi

mkdir -p "$DIR"
if [ -f "$FILE" ] && [ ! -f "$BACKUP" ]; then
    cp "$FILE" "$BACKUP"
    echo "Bisherige Einstellung gesichert: $BACKUP"
fi
cat > "$FILE" <<'THEME'
# Dunkle Titelleisten (Dartcounter TSV Feichten)
window.active.title.bg.color: #1d1d20
window.inactive.title.bg.color: #2b2d31
window.active.label.text.color: #ffffff
window.inactive.label.text.color: #c9ccd1
window.active.button.unpressed.image.color: #ffffff
window.inactive.button.unpressed.image.color: #c9ccd1
window.active.border.color: #b5081a
window.inactive.border.color: #2b2d31
THEME
if labwc --reconfigure 2>/dev/null; then
    echo "Fertig - die Titelleisten sind jetzt dunkel."
else
    echo "Gespeichert. Wirksam nach dem nächsten Ab- und Anmelden (oder Neustart)."
fi
