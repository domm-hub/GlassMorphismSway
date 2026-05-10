#!/bin/bash
# 1. Get the current workspace number (e.g., "1")
WS_NUM=$(swaymsg -t get_workspaces | jq -r '.[] | select(.focused==true).name' | cut -d: -f1)

# 2. Open wofi with a list of your favorite emojis/icons
# You can add as many as you want to this list
CHOICE=$(echo -e " Browser\n Term\n Music\n   Discord\n Code\nNone" | wofi --dmenu -p "Select Icon for WS $WS_NUM")

# 3. Rename or Reset
if [ "$CHOICE" == "None" ]; then
    swaymsg rename workspace to "$WS_NUM"
elif [ -n "$CHOICE" ]; then
    # Extract only the first character (the icon)
    ICON=$(echo "$CHOICE" | awk '{print $1}')
    swaymsg rename workspace to "$ICON"
fi

