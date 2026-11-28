# Installation and recovery

## Dependencies still requiring approval

Review `packages/arch-official.txt`. A reasonable graphical base is Hyprland, Waybar, SwayNC, hyprlock, hypridle, swww and `xdg-desktop-portal-hyprland`; a Nerd Font is recommended for icons. The current root free space is tight, so check download/installed sizes first and install only what is needed.

Package installation, if approved later, should use the normal Arch repository as recommended upstream. This document intentionally does not wrap or execute a Pacman command.

## Apply user files

1. Create a recovery snapshot with `./scripts/backup-dotfiles.sh` and verify its `SHA256SUMS`.
2. Inspect `./install.sh` and every staged config.
3. Run `./install.sh` for its dry-run description.
4. After explicit approval to modify dotfiles, run `./install.sh --apply`.
5. Add these lines manually to existing configs only if desired:

   ```conf
   # kitty.conf
   include nightfall.conf
   ```

   ```zsh
   # .zshrc
   source "${XDG_CONFIG_HOME:-$HOME/.config}/vinek/nightfall.zsh"
   ```

The installer never edits existing Kitty or Zsh files. It backs up a target before replacing it with a symlink. It never reads or alters bspwm/sxhkd configuration.

Proceed with the TTY checklist in `FIRST_SESSION.md`; do not enable the greeter in Zsh until that session is stable.

## First graphical validation

Keep bspwm available. From a TTY, start the packaged Hyprland session manually only after package installation and review. Check `hyprctl version`, `hyprctl configerrors`, output layout, input, Waybar, notifications, lock/unlock, idle behavior and portal screen sharing. Do not make it the only login option until all checks pass.

## Restore

`./uninstall.sh` previews; `./uninstall.sh --apply` removes only repository-owned links and restores the latest recorded backup. Backups remain for recovery and can be removed manually later.
