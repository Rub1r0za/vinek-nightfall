#!/usr/bin/env bash
set -Eeuo pipefail

XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
XDG_DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"
BACKUP_ROOT="$XDG_DATA_HOME/vinek-nightfall/backups"

backup_path() {
  local target=$1 stamp=$2 rel
  rel="${target#"$HOME"/}"
  printf '%s/%s/%s\n' "$BACKUP_ROOT" "$stamp" "$rel"
}

install_file() {
  local source=$1 target=$2 stamp=$3 backup
  mkdir -p -- "$(dirname -- "$target")"
  if [[ -e "$target" || -L "$target" ]]; then
    if [[ -L "$target" && "$(readlink -f -- "$target")" == "$(readlink -f -- "$source")" ]]; then return; fi
    backup="$(backup_path "$target" "$stamp")"
    if [[ -e "$backup" || -L "$backup" ]]; then
      echo "Refusing to overwrite existing backup: $backup" >&2
      return 1
    fi
    mkdir -p -- "$(dirname -- "$backup")"
    cp -a -- "$target" "$backup"
  fi
  ln -sfn -- "$source" "$target"
}
