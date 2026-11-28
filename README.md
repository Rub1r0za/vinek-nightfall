# ViNEK NIGHTFALL

Current implementation and real-session status: [consolidated report](docs/COMPLETION-REPORT.md).
The historical preparation notes below predate deployment; consult that report for current dependencies and blockers.

A staged, reversible Arch Linux/Hyprland workstation configuration with an offline terminal greeter and educational mission tracker. The repository does **not** install packages, edit active dotfiles, enable services, modify disks, or start Hyprland by itself.

## Status

- Target: Arch package `hyprland` 0.57.2, using the Lua-only `hyprland.lua` format.
- Current machine audit: Hyprland and its desktop companions were not installed when this repository was generated.
- bspwm remains untouched and is the recovery desktop.
- Graphical operation is **prepared, not verified in a real Hyprland session**.

## Safe preview

```sh
./install.sh
PYTHONPATH=greeter:missions python -m vinek_greeter.cli --force --compact
PYTHONPATH=greeter:missions python -m vinek_missions.cli list
```

Read [docs/INSTALL.md](docs/INSTALL.md) before applying anything. `./install.sh --apply` is an explicit, non-root action that backs up conflicting targets and creates links; do not run it until you approve changing your active user configuration.

## Layout

- `config/`: Hyprland Lua, Waybar, Kitty theme fragment, Rofi, SwayNC, hyprlock, hypridle, Starship and guarded Zsh integration.
- `greeter/`: dependency-free Python greeter with TOML, compact/silent modes and local Kitty image cache.
- `missions/`: dependency-free SQLite educational mission CLI.
- `scripts/`: read-only storage verifier and explicit workspace selector.
- `packages/`: optional official/AUR manifests; never installed automatically.
- `tests/`: unit and static-safety tests.
- `assets/original/`: original text art only; add user-owned imagery here.

## Palette

Background `#0A0911`, surface `#181424`, violet `#A855F7`, lilac `#C4B5FD`, cyan `#4DE3E6`, rose `#FF5C9D`, foreground `#F1EAFF`.

