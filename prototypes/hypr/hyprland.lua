-- ViNEK NIGHTFALL — Hyprland 0.57.x Lua configuration.
-- This file is staged only; install.sh creates backups before linking it.
local mod = "SUPER"
local terminal = "kitty"
local menu = "rofi -no-config -show drun -theme " .. os.getenv("HOME") .. "/.config/rofi/nightfall.rasi"

hl.monitor({ output = "", mode = "preferred", position = "auto", scale = "auto" })
hl.monitor({ output = "HDMI-A-1", mode = "1024x768@60", position = "0x0", scale = 1, transform = 0 })
hl.monitor({ output = "DP-2", mode = "1920x1080@165", position = "1024x0", scale = 1, transform = 0 })

-- AMD Mesa/amdgpu: native Wayland first. No unsupported renderer overrides.
hl.env("XDG_CURRENT_DESKTOP", "Hyprland")
hl.env("XDG_SESSION_DESKTOP", "Hyprland")
hl.env("GDK_BACKEND", "wayland,x11,*")
hl.env("QT_QPA_PLATFORM", "wayland;xcb")
hl.env("QT_WAYLAND_DISABLE_WINDOWDECORATION", "1")
hl.env("MOZ_ENABLE_WAYLAND", "1")
hl.env("XCURSOR_SIZE", "24")
hl.env("HYPRCURSOR_SIZE", "24")

hl.config({
  general = {
    gaps_in = 5, gaps_out = 12, border_size = 2, layout = "dwindle",
    resize_on_border = true, allow_tearing = false,
    col = {
      active_border = { colors = { "rgba(A855F7ff)", "rgba(4DE3E6ff)" }, angle = 45 },
      inactive_border = "rgba(C4B5FD55)",
    },
  },
  decoration = {
    rounding = 12, rounding_power = 2, active_opacity = 0.96, inactive_opacity = 0.90,
    shadow = { enabled = true, range = 18, render_power = 3, color = "rgba(0A0911cc)" },
    blur = { enabled = true, size = 6, passes = 3, vibrancy = 0.18, xray = false },
  },
  animations = { enabled = true },
  input = { kb_layout = "us", follow_mouse = 1, sensitivity = 0 },
  dwindle = { preserve_split = true },
  misc = { disable_hyprland_logo = true, force_default_wallpaper = 0, vrr = 1 },
})

hl.curve("nightfall", { type = "bezier", points = { {0.22, 1}, {0.36, 1} } })
hl.animation({ leaf = "global", enabled = true, speed = 7, bezier = "nightfall" })
hl.animation({ leaf = "windows", enabled = true, speed = 5, bezier = "nightfall", style = "popin 88%" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 6, bezier = "nightfall", style = "slide" })
hl.animation({ leaf = "fade", enabled = true, speed = 4, bezier = "nightfall" })

hl.on("hyprland.start", function()
  hl.exec_cmd("command -v waybar >/dev/null && exec waybar")
  hl.exec_cmd("command -v swaync >/dev/null && exec swaync")
  hl.exec_cmd("command -v hypridle >/dev/null && exec hypridle")
  hl.exec_cmd("command -v hyprpolkitagent >/dev/null && exec hyprpolkitagent")
  hl.exec_cmd("command -v swww-daemon >/dev/null && exec swww-daemon")
end)

hl.bind(mod .. " + RETURN", hl.dsp.exec_cmd(terminal))
hl.bind(mod .. " + D", hl.dsp.exec_cmd(menu))
hl.bind(mod .. " + Q", hl.dsp.window.close())
hl.bind(mod .. " + F", hl.dsp.window.fullscreen())
hl.bind(mod .. " + V", hl.dsp.window.float({ action = "toggle" }))
hl.bind(mod .. " + L", hl.dsp.exec_cmd("hyprlock"))
hl.bind(mod .. " + N", hl.dsp.exec_cmd("swaync-client -t -sw"))
hl.bind(mod .. " + SHIFT + E", hl.dsp.exit())

hl.bind(mod .. " + left", hl.dsp.focus({ direction = "left" }))
hl.bind(mod .. " + right", hl.dsp.focus({ direction = "right" }))
hl.bind(mod .. " + up", hl.dsp.focus({ direction = "up" }))
hl.bind(mod .. " + down", hl.dsp.focus({ direction = "down" }))
for i = 1, 5 do
  hl.bind(mod .. " + " .. i, hl.dsp.focus({ workspace = i }))
  hl.bind(mod .. " + SHIFT + " .. i, hl.dsp.window.move({ workspace = i }))
end
hl.bind(mod .. " + mouse:272", hl.dsp.window.drag(), { mouse = true })
hl.bind(mod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd("wpctl set-volume -l 1 @DEFAULT_AUDIO_SINK@ 5%+"), { locked = true, repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"), { locked = true, repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"), { locked = true })

local names = { "01 HOME", "02 RECON", "03 WEB", "04 CODE", "05 FOCUS" }
for i, name in ipairs(names) do
  hl.workspace_rule({ workspace = tostring(i), default_name = name })
end
hl.workspace_rule({ workspace = "5", animation = "fade", gaps_in = 8, gaps_out = 24 })

hl.window_rule({ name = "float-dialogs", match = { title = ".*(Open File|Save File|Picture-in-Picture).*" }, float = true, center = true })
hl.window_rule({ name = "opaque-passwords", match = { class = ".*(pinentry|KeePassXC).*" }, opacity = "1.0 override" })
