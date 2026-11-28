#!/usr/bin/env bash
# Run inside the first real Hyprland session. Read-only except opening requested UI tests.
set -Eeuo pipefail
[[ ${XDG_CURRENT_DESKTOP:-} == *Hyprland* || -n ${HYPRLAND_INSTANCE_SIGNATURE:-} ]] || {
  echo "FAIL: this is not a Hyprland session" >&2
  exit 1
}

failed=0
check_command() {
  if command -v "$1" >/dev/null 2>&1; then printf 'OK command: %s\n' "$1"; else printf 'FAIL command: %s\n' "$1"; failed=1; fi
}
for command in hyprctl kitty waybar rofi swaync-client hyprlock hypridle; do check_command "$command"; done

printf '%s\n' '--- Hyprland version ---'
hyprctl version || failed=1
printf '%s\n' '--- configuration errors ---'
errors="$(hyprctl configerrors 2>&1)" || failed=1
if [[ -n "$errors" ]]; then printf '%s\n' "$errors"; failed=1; else echo 'OK: no configuration errors'; fi
printf '%s\n' '--- monitors ---'
hyprctl monitors || failed=1
printf '%s\n' '--- desktop processes ---'
for process in waybar swaync hypridle; do
  if pgrep -xu "$UID" "$process" >/dev/null; then printf 'OK running: %s\n' "$process"; else printf 'FAIL not running: %s\n' "$process"; failed=1; fi
done

if [[ ${1:-} == "--open-apps" ]]; then
  echo "Opening Kitty and Rofi for visual confirmation. Close them manually after testing."
  kitty --class nightfall-validation &
  "$HOME/vinek-nightfall/scripts/launcher" &
fi
exit "$failed"

