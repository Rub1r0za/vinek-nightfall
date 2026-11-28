# Source from an interactive .zshrc. Safe guards prevent SSH/automation output.
export STARSHIP_CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}/starship.toml"
if [[ -o interactive ]] && command -v starship >/dev/null 2>&1; then
  eval "$(starship init zsh)"
fi
if [[ -o interactive && -z ${SSH_CONNECTION:-} && -z ${SSH_TTY:-} && -t 1 ]] && command -v vinek-greeter >/dev/null 2>&1; then
  vinek-greeter
fi

