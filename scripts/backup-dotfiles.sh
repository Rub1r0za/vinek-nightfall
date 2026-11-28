#!/usr/bin/env bash
# Non-destructive preflight snapshot of the recovery desktop and shared shell apps.
set -Eeuo pipefail
XDG_DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
destination="$XDG_DATA_HOME/vinek-nightfall/preflight/$stamp"
mkdir -p -- "$destination/config"

for name in bspwm sxhkd kitty rofi; do
  source_path="$HOME/.config/$name"
  if [[ -e "$source_path" || -L "$source_path" ]]; then
    cp -a -- "$source_path" "$destination/config/$name"
  fi
done
if [[ -e "$HOME/.zshrc" || -L "$HOME/.zshrc" ]]; then
  cp -a -- "$HOME/.zshrc" "$destination/.zshrc"
fi
if [[ -e "$HOME/.config/starship.toml" || -L "$HOME/.config/starship.toml" ]]; then
  cp -a -- "$HOME/.config/starship.toml" "$destination/config/starship.toml"
fi

(
  cd -- "$destination"
  manifest="$(mktemp /tmp/vinek-checksums.XXXXXX)"
  trap 'rm -f -- "$manifest"' EXIT
  find . -type f -print0 | sort -z | xargs -0 sha256sum > "$manifest"
  cp -- "$manifest" SHA256SUMS
)
printf '%s\n' "$destination" > "$XDG_DATA_HOME/vinek-nightfall/latest-preflight"
printf 'Snapshot created: %s\n' "$destination"
printf 'Verify with: cd %q && sha256sum -c SHA256SUMS\n' "$destination"
