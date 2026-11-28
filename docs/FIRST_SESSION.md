# First Hyprland session from TTY

Prerequisites: the official package transaction completed successfully, `./install.sh --apply` was explicitly approved, and the backup hashes pass.

1. Keep the current bspwm session available and save work.
2. Switch to a free TTY with `Ctrl+Alt+F3` and log in as `rubi`.
3. Start one temporary session directly:

   ```sh
   start-hyprland
   ```

   This neither changes GRUB nor installs/enables a display manager. Exit with `Super+Shift+E` to return to the TTY.

4. Inside Hyprland, open Kitty with `Super+Return` and run:

   ```sh
   /home/rubi/vinek-nightfall/scripts/validate-hypr-session.sh
   /home/rubi/vinek-nightfall/scripts/validate-hypr-session.sh --open-apps
   ```

5. Verify output mode/refresh, input, Kitty, Rofi, Waybar modules, SwayNC, lock/unlock, idle behavior and portals. `hyprctl configerrors` must be empty.
6. If startup fails, return to the TTY, capture `~/.local/share/hyprland/hyprland.log` if present, and run `./uninstall.sh --apply`. bspwm remains selectable through `/usr/share/xsessions/bspwm.desktop`.

Do not integrate the Zsh greeter until this graphical checklist passes.

