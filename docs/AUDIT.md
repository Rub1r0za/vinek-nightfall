# Read-only audit — 2026-11-16

Observed without privilege or mutation:

- Arch Linux, host `Higurama`, kernel `6.18.48-1-lts`, 15 GiB RAM and 4 GiB zram swap.
- Root: `/dev/sdb5`, ext4, 79 GiB usable, 65 GiB used, 11 GiB available (87%).
- EFI: `/dev/sdb4`, FAT32, 851 MiB available.
- Pacman cache: approximately 30 GiB.
- Installed command-line components found: Kitty 0.48.2, Rofi 2.0.0, Starship 1.26.0, Zsh 5.9.2, Python 3.14.7 and ShellCheck.
- Hyprland, Waybar, SwayNC, hyprlock, hypridle and swww were not found.

Important drift from the initial brief: `/dev/sdb6` was already ext4, label `NIGHTFALL_LABS`, UUID `d5002f7b-c806-4914-930f-d006b4cce6e0`, mounted at `/home/rubi/labs`. This repository did not cause or change that state.

