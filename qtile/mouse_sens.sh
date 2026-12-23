#!/bin/bash
# Usage: mouse_sens.sh [up|down|apply]
# Scales pointer speed via the Coordinate Transformation Matrix of every real
# pointer device.  With no argument it prints the current scale, and re-applies
# the saved value if a device has reset it (wireless mice do this on reconnect).

STEP=0.1
MIN=0.1
MAX=3.0
STATE="${XDG_CACHE_HOME:-$HOME/.cache}/qtile/mouse_sens"

# Real pointers only: slave pointer devices that libinput drives.  The HID
# "Consumer Control" / "System Control" endpoints also show up as slave
# pointers but carry no motion, so matching them is what made this a no-op.
pointer_ids() {
    local id
    for id in $(xinput list --id-only); do
        xinput list "$id" 2>/dev/null | head -1 | grep -q "slave  pointer" || continue
        xinput list-props "$id" 2>/dev/null | grep -q "libinput Accel Speed" || continue
        echo "$id"
    done
}

scale_of() {
    xinput list-props "$1" | grep "Coordinate Transformation Matrix" |
        cut -d: -f2 | grep -oP '[\d.]+' | head -1
}

apply() {
    local id
    for id in $IDS; do
        xinput set-prop "$id" "Coordinate Transformation Matrix" \
            "$1" 0 0 0 "$1" 0 0 0 1
    done
    mkdir -p "$(dirname "$STATE")"
    echo "$1" > "$STATE"
}

IDS=$(pointer_ids)

if [ -z "$IDS" ]; then
    echo "N/A"
    exit 1
fi

FIRST=$(echo "$IDS" | head -1)
CURRENT=$(scale_of "$FIRST")
SAVED=$(cat "$STATE" 2>/dev/null)

case "$1" in
    up)
        apply "$(python3 -c "print(round(min($MAX, $CURRENT + $STEP), 2))")"
        ;;
    down)
        apply "$(python3 -c "print(round(max($MIN, $CURRENT - $STEP), 2))")"
        ;;
    apply)
        [ -n "$SAVED" ] && apply "$SAVED"
        ;;
    *)
        # Re-apply after a device reconnects and comes back at 1.0.
        if [ -n "$SAVED" ] && [ "$CURRENT" != "$SAVED" ]; then
            apply "$SAVED"
            CURRENT=$SAVED
        fi
        printf "%.1fx\n" "$CURRENT"
        ;;
esac
