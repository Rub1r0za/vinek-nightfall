#!/usr/bin/env bash
# Remove only links owned by this repository and restore the latest backup set.
set -Eeuo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ ${1:-} != "--apply" ]]; then
  echo "DRY RUN: use ./uninstall.sh --apply to unlink Nightfall files and restore the last backup."
  exit 0
fi
source "$ROOT/scripts/lib.sh"
state="$XDG_DATA_HOME/vinek-nightfall/last-install"
[[ -f "$state" ]] || { echo "No recorded install." >&2; exit 1; }
stamp="$(<"$state")"
targets=(
  "$XDG_CONFIG_HOME/hypr/hyprland.lua" "$XDG_CONFIG_HOME/hypr/hyprlock.conf" "$XDG_CONFIG_HOME/hypr/hypridle.conf"
  "$XDG_CONFIG_HOME/waybar/config.jsonc" "$XDG_CONFIG_HOME/waybar/style.css"
  "$XDG_CONFIG_HOME/rofi/nightfall.rasi" "$XDG_CONFIG_HOME/swaync/config.json" "$XDG_CONFIG_HOME/swaync/style.css"
  "$XDG_CONFIG_HOME/starship.toml" "$XDG_CONFIG_HOME/kitty/nightfall.conf"
  "$XDG_CONFIG_HOME/vinek/nightfall.zsh" "$XDG_CONFIG_HOME/vinek/greeter.toml"
)
for target in "${targets[@]}"; do
  if [[ -L "$target" ]] && [[ "$(readlink -f -- "$target")" == "$ROOT"/* ]]; then
    unlink -- "$target"
  elif [[ -e "$target" || -L "$target" ]]; then
    echo "Keeping changed user file: $target" >&2
    continue
  fi
  backup="$(backup_path "$target" "$stamp")"
  if [[ -e "$backup" || -L "$backup" ]]; then mkdir -p -- "$(dirname -- "$target")"; cp -a -- "$backup" "$target"; fi
done
for name in vinek-greeter mission nightfall-mode settarget; do
  link="$HOME/.local/bin/$name"
  if [[ -L "$link" && "$(readlink -f -- "$link")" == "$ROOT/scripts/$name" ]]; then unlink -- "$link"; fi
  backup="$(backup_path "$link" "$stamp")"
  if [[ ! -e "$link" && ! -L "$link" && ( -e "$backup" || -L "$backup" ) ]]; then cp -a -- "$backup" "$link"; fi
done
echo "Nightfall links removed; backup $stamp restored where present. Backups retained for recovery."
