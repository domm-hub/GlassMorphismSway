#!/bin/bash

# Define your keybindings and their descriptions
# Format: "Keybinding | Description"
keybindings="
$mod+Enter      | Open Terminal (Alacritty)
$mod+d          | App Launcher (Wofi)
$mod+Shift+q    | Kill Focused Window
$mod+Shift+e    | Power Menu
$mod+f          | Toggle Fullscreen
$mod+v          | Split Vertically
$mod+h          | Split Horizontally
$mod+Space      | Toggle Floating
"

# Pipe the list into Wofi
# --dmenu: Acts as a generic menu
# --prompt: Sets the header text
# --width & --height: Adjust to fit your list
echo -e "$keybindings" | wofi --show dmenu --prompt "Sway Keybindings" --width 400 --height 300 --cache-file /dev/null

