# Hyprland compatibility notes

The configuration targets Arch's `hyprland` 0.57.2-1 (observed in the package database on 2026-11-16). Since 0.57, the compositor's configuration is Lua-only at `~/.config/hypr/hyprland.lua`; legacy `.conf` examples are not suitable. The file uses official `hl.config`, `hl.monitor`, `hl.env`, `hl.bind`, dispatcher, animation and rule APIs.

AMD configuration deliberately stays conservative: Mesa/amdgpu defaults, native Wayland toolkit variables, no NVIDIA flags and no forced renderer/backend overrides. VRR is enabled where the display supports it; disable `misc.vrr` during session testing if the monitor flickers.

References:

- <https://archlinux.org/packages/extra/x86_64/hyprland/>
- <https://wiki.hypr.land/0.57.0/configuring/core/>
- <https://github.com/hyprwm/Hyprland/blob/main/example/hyprland.lua>
- <https://wiki.hypr.land/hypr-ecosystem/user/hyprlock/>
- <https://wiki.hypr.land/hypr-ecosystem/user/hypridle/>

