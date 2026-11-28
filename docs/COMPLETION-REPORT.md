# Consolidated implementation audit — 2026-11-16

## Follow-up after dependency installation

All seven pending official packages are installed and `pacman -Qk` reports zero missing files.
The anime wallpaper is active: `hyprctl layers -j` confirms wallpaper surfaces on both monitors.
Neovim loads the Nightfall config headlessly; btop rendered its Nightfall palette in a test PTY.
Yazi rendered with the custom config in a test PTY; migrated its obsolete hovered option to
`[indicator].current` following the 26.9.1 documentation. Test process closed after rendering.
Control Center uses dedicated profiles for all three. New aliases: nfbtop, nfyazi, nfnvim.
Super+Shift+S now invokes interactive region capture. Capture tools are installed; no screenshot
or clipboard replacement was triggered automatically. Hypridle's DPMS commands migrated to Lua
dispatchers; current hypridle process still needs restart or a new session to read that change.
SwayNC conflict remains (dunst is running). Base portal is active, Hyprland portal inactive;
screen-sharing and unlock need user-interactive validation. No session was closed.
Root has ~26 GiB available. Earlier missing-dependency statements below are historical.

References: https://yazi-rs.github.io/docs/configuration/theme/
and https://wiki.hypr.land/hypr-ecosystem/user/hypridle/

## 1. Hardware and audit
Native Arch, AMD amdgpu, running LTS kernel 6.18.63-3-lts; Hyprland 0.57.2.
Actual root free space ~26 GiB, not the 142 GB in the design brief.
DP-2: 1920x1080/165Hz, scale 1, transform 0, position 0x0.
HDMI-A-1: 1024x768/60Hz, scale 1, transform 3, position 1920x0.
Confirmed through live hyprctl. No partition, bootloader or login-manager changes this pass.

## 2. Visual identity
Palette tokens in themes/palette.toml; render-theme.py produces consumed colors for
Waybar, Kitty and Hyprland. Other application palettes remain explicit copies and need
manual synchronization: full theme generation is not complete.
Original raster wallpaper generated via imagegen and saved in assets/original/nightfall-anime.png.
See ASSETS.md for prompt/provenance. No copyright image downloads.

## 3. Desktop
Active Hyprland Lua, modest opacity/blur, violet active border, 120–200ms animations.
Main-monitor floating Waybar with brand, five persistent workspaces, real metrics and
user-defined task label. Deliberately limited to the wide monitor to avoid cramped portrait HUD.
Rofi uses -no-config and explicit theme. Dedicated Kitty/Zsh profile preserves bspwm originals.
eza file icons, Nightfall prompt, mission shortcuts, clipboard/capture script prepared.
Fastfetch and tmux profiles smoke-tested. Neovim/Yazi configs staged, binaries absent.
GTK CSS and Qt stylesheet are staged opt-in artifacts, not globally activated or GUI-tested.
btop profile remains dependency-blocked. Power controls are deliberately absent: no unattended
logout/reboot/shutdown paths were introduced.

## 4. Anime experience
Greeter supports full/compact/silent/preview/config, 40 original phrases, random selection,
local image cache and timeout, mission fallback. New shell shows full greeting; nested shells
inherit compact flag. A global once-per-login greeting marker is not yet implemented.
Background image cannot be displayed as wallpaper until swaybg or swww exists.

## 5. Educational toolkit
SQLite history preserved; Documentation category added idempotently. No offensive actions.
nightfall-mode selects HOME/RECON/WEB/CODE/FOCUS, never automatically launches scanners.
Focus/light disables animation/blur/shadow; normal restores Nightfall defaults.
Optional tools remain manifests, not installed in bulk. Python core uses standard library.

## 6. Control center
Super+Shift+N: profiles, task label, local wallpaper/character, blur, light/normal effects,
manual tool selection, mission, storage, notifications, backup and restoration instructions.
Restore intentionally opens recovery documentation, rather than replacing live files without review.
Missing tools produce a failed launch; no auto-install path.

## 7. QA and recovery
Live Hyprland configerrors empty; --verify-config passes. Python unittest suite, shell syntax,
JSON/TOML checks, live effects roundtrip, Fastfetch/tmux smoke checks performed.
Notifications blocked: dunst in concurrent bspwm owns org.freedesktop.Notifications;
SwayNC cannot own it. Did not terminate the other session. Desktop is usable but full
integration is not declared complete.
Installer now retains first backup set on reruns and refuses backup overwrites. Restoration
preserves user-modified regular files. Existing original Starship backup retained.

## Remaining indispensable external steps
sudo needs a password. Install official candidates interactively:

    sudo pacman -S --needed btop yazi neovim grim slurp wl-clipboard swaybg

After installation, choose Fondo local in Control Center and enter:

    /home/rubi/vinek-nightfall/assets/original/nightfall-anime.png

Wallpaper starts automatically on future Hyprland sessions if swaybg is installed.
Validate GUI tools, lock/unlock and portals in a single desktop session. Never automatically
end the existing bspwm session. Backups live in backups/ and ~/.local/share/vinek-nightfall/.
