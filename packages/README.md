# Optional toolkit

These are review-only manifests. No script in this repository invokes Pacman or an AUR helper.
Install only the tools needed for authorized labs, preferably storing project data and large VM images under `/home/rubi/labs`. Wireshark capture permissions require a separate deliberate choice; this project does not change groups or capabilities.

As of the 2026-11-16 audit, `swww` is absent from the enabled official repositories and its original upstream repository is archived. It remains optional in the AUR manifest and must not be installed without separately reviewing its PKGBUILD and maintenance status. The Hyprland config treats it as optional and starts it only when present.
