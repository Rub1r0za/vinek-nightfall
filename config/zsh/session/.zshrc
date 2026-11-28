export PATH="$HOME/.local/bin:$PATH"
export STARSHIP_CONFIG="$HOME/vinek-nightfall/config/starship/nightfall-session.toml"
HISTFILE="$HOME/.zsh_history"
HISTSIZE=10000
SAVEHIST=10000
setopt hist_ignore_dups share_history
[[ -r /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh ]] && source /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh
[[ -r /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ]] && source /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
command -v starship >/dev/null && eval "$(starship init zsh)"
if [[ -o interactive && -t 1 && -z ${SSH_CONNECTION:-} && -z ${SSH_TTY:-} ]]; then
  if [[ -z ${VINEK_GREETER_SEEN:-} ]]; then
    export VINEK_GREETER_SEEN=1
    "$HOME/vinek-nightfall/scripts/vinek-greeter" --full
  else
    "$HOME/vinek-nightfall/scripts/vinek-greeter" --compact
  fi
fi
alias nfinfo='fastfetch --config "$HOME/vinek-nightfall/config/fastfetch/config.jsonc"'
alias nftmux='tmux -L nightfall -f "$HOME/vinek-nightfall/config/tmux/tmux.conf"'
alias nfnvim='nvim -u "$HOME/vinek-nightfall/config/nvim/init.lua"'
alias nfyazi='"$HOME/vinek-nightfall/scripts/nightfall-app" yazi'
alias nfbtop='"$HOME/vinek-nightfall/scripts/nightfall-app" btop'
if (( $+commands[eza] )); then
  alias ls='eza --icons=auto --group-directories-first'
fi
