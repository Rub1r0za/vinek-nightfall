#!/usr/bin/env bash
# Non-root, opt-in installer. Defaults to a dry run and never installs packages.
set -Eeuo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROFILE=$ROOT
if [[ ${1:-} == "--laptop" ]]; then
  [[ $ROOT == "$HOME/vinek-nightfall" ]] || { echo "Clona en ~/vinek-nightfall"; exit 1; }
  python "$ROOT/scripts/laptop-profile.py"
  Hyprland --verify-config --config "$ROOT/.laptop/config/hypr/hyprland.lua" || exit 1
  PROFILE="$ROOT/.laptop"
elif [[ ${1:-} != "--apply" ]]; then
  cat <<EOF
DRY RUN: no files changed.
Would link staged Nightfall configuration into \${XDG_CONFIG_HOME:-\$HOME/.config},
backing up every existing target under \${XDG_DATA_HOME:-\$HOME/.local/share}/vinek-nightfall/backups/.
Would link vinek-greeter, mission, nightfall-mode and settarget into \$HOME/.local/bin.

Review docs/INSTALL.md, then run: ./install.sh --apply
EOF
  exit 0
fi
source "$ROOT/scripts/lib.sh"
state="$XDG_DATA_HOME/vinek-nightfall/last-install"
if [[ -f "$state" ]]; then stamp="$(<"$state")"; else stamp="$(date -u +%Y%m%dT%H%M%SZ)"; fi
mkdir -p -- "$BACKUP_ROOT/$stamp"
printf '%s\n' "$stamp" > "$XDG_DATA_HOME/vinek-nightfall/last-install"

install_file "$PROFILE/config/hypr/hyprland.lua" "$XDG_CONFIG_HOME/hypr/hyprland.lua" "$stamp"
install_file "$ROOT/config/hypr/hyprlock.conf" "$XDG_CONFIG_HOME/hypr/hyprlock.conf" "$stamp"
install_file "$ROOT/config/hypr/hypridle.conf" "$XDG_CONFIG_HOME/hypr/hypridle.conf" "$stamp"
install_file "$PROFILE/config/waybar/config.jsonc" "$XDG_CONFIG_HOME/waybar/config.jsonc" "$stamp"
install_file "$PROFILE/config/waybar/style.css" "$XDG_CONFIG_HOME/waybar/style.css" "$stamp"
install_file "$ROOT/config/rofi/nightfall.rasi" "$XDG_CONFIG_HOME/rofi/nightfall.rasi" "$stamp"
install_file "$ROOT/config/swaync/config.json" "$XDG_CONFIG_HOME/swaync/config.json" "$stamp"
install_file "$ROOT/config/swaync/style.css" "$XDG_CONFIG_HOME/swaync/style.css" "$stamp"
install_file "$ROOT/config/starship/starship.toml" "$XDG_CONFIG_HOME/starship.toml" "$stamp"
install_file "$ROOT/config/kitty/nightfall.conf" "$XDG_CONFIG_HOME/kitty/nightfall.conf" "$stamp"
install_file "$ROOT/config/zsh/nightfall.zsh" "$XDG_CONFIG_HOME/vinek/nightfall.zsh" "$stamp"
install_file "$PROFILE/greeter/greeter.toml" "$XDG_CONFIG_HOME/vinek/greeter.toml" "$stamp"

mkdir -p -- "$HOME/.local/bin"
for name in vinek-greeter mission nightfall-mode settarget; do
  install_file "$ROOT/scripts/$name" "$HOME/.local/bin/$name" "$stamp"
done
printf 'Applied user configuration. Backup set: %s\n' "$BACKUP_ROOT/$stamp"
printf 'bspwm/sxhkd files were not read, modified, or removed. No service was enabled.\n'
