#!/bin/bash
openrgb --device "B850 GAMING WIFI6" --mode static --color 000000 &

# Korean input: make right Ctrl send the Hangul keysym, then start fcitx5.
setxkbmap -layout us -option korean:rctrl_hangul
command -v fcitx5 >/dev/null && fcitx5 -d --replace &
