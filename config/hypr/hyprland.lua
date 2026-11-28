-- ViNEK NIGHTFALL — Hyprland 0.57.x Lua configuration.
-- This file is staged only; install.sh creates backups before linking it.
local mod = "SUPER"
local palette = dofile(os.getenv("HOME") .. "/vinek-nightfall/config/hypr/colors.lua")
local terminal = os.getenv("HOME") .. "/vinek-nightfall/scripts/nightfall-terminal"
local menu = os.getenv("HOME") .. "/vinek-nightfall/scripts/launcher"

hl.monitor({ output = "", mode = "preferred", position = "auto", scale = "auto" })
hl.monitor({ output = "HDMI-A-1", mode = "1024x768@60", position = "1920x0", scale = 1, transform = 3 })
hl.monitor({ output = "DP-2", mode = "1920x1080@165", position = "0x0", scale = 1, transform = 0 })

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
      active_border = "rgb(" .. palette.violet:sub(2) .. ")",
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
hl.animation({ leaf = "global", enabled = true, speed = 1.8, bezier = "nightfall" })
hl.animation({ leaf = "windows", enabled = true, speed = 1.8, bezier = "nightfall", style = "popin 95%" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 2, bezier = "nightfall", style = "slide" })
hl.animation({ leaf = "fade", enabled = true, speed = 1.2, bezier = "nightfall" })

hl.on("hyprland.start", function()
  hl.exec_cmd(os.getenv("HOME") .. "/vinek-nightfall/scripts/session-start")
  hl.exec_cmd("command -v waybar >/dev/null && exec waybar")
  hl.exec_cmd("command -v swaync >/dev/null && exec swaync")
  hl.exec_cmd("command -v hypridle >/dev/null && exec hypridle")
  hl.exec_cmd("/usr/lib/hyprpolkitagent/hyprpolkitagent")
  hl.exec_cmd("command -v swww-daemon >/dev/null && exec swww-daemon")
end)

hl.bind(mod .. " + RETURN", hl.dsp.exec_cmd(terminal))
hl.bind(mod .. " + D", hl.dsp.exec_cmd(menu))
hl.bind(mod .. " + B", hl.dsp.exec_cmd("firefox"))
hl.bind(mod .. " + E", hl.dsp.exec_cmd("thunar"))
hl.bind(mod .. " + SHIFT + S", hl.dsp.exec_cmd(os.getenv("HOME") .. "/vinek-nightfall/scripts/screenshot"))
hl.bind(mod .. " + SHIFT + F", hl.dsp.exec_cmd(os.getenv("HOME") .. "/vinek-nightfall/scripts/nightfall-mode focus"))
hl.bind(mod .. " + SHIFT + M", hl.dsp.exec_cmd("kitty --hold " .. os.getenv("HOME") .. "/vinek-nightfall/scripts/mission random --daily"))
hl.bind(mod .. " + SHIFT + N", hl.dsp.exec_cmd(os.getenv("HOME") .. "/vinek-nightfall/scripts/control-center"))
hl.bind(mod .. " + Q", hl.dsp.window.close())
hl.bind(mod .. " + W", hl.dsp.window.close())
hl.bind(mod .. " + F", hl.dsp.window.fullscreen())
hl.bind(mod .. " + V", hl.dsp.window.float({ action = "toggle" }))
hl.bind(mod .. " + L", hl.dsp.exec_cmd("hyprlock"))
hl.bind(mod .. " + N", hl.dsp.exec_cmd("swaync-client -t -sw"))
hl.bind(mod .. " + SHIFT + E", hl.dsp.exit())

hl.bind(mod .. " + left", hl.dsp.focus({ direction = "left" }))
hl.bind(mod .. " + right", hl.dsp.focus({ direction = "right" }))
hl.bind(mod .. " + up", hl.dsp.focus({ direction = "up" }))
hl.bind(mod .. " + down", hl.dsp.focus({ direction = "down" }))
hl.bind(mod .. " + SHIFT + left", hl.dsp.window.move({ monitor = "DP-2" }))
hl.bind(mod .. " + SHIFT + right", hl.dsp.window.move({ monitor = "HDMI-A-1" }))
for i = 1, 5 do
  hl.bind(mod .. " + SHIFT + " .. i, function()
    local monitor = hl.get_active_monitor()
    local target = monitor and monitor.name == "HDMI-A-1" and i + 10 or i
    hl.dispatch(hl.dsp.window.move({ workspace = target }))
  end)
end
hl.bind(mod .. " + mouse:272", hl.dsp.window.drag(), { mouse = true })
hl.bind(mod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd("wpctl set-volume -l 1 @DEFAULT_AUDIO_SINK@ 5%+"), { locked = true, repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"), { locked = true, repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"), { locked = true })

local names = { "01 HOME", "02 RECON", "03 WEB", "04 CODE", "05 FOCUS" }
for i, name in ipairs(names) do
  local focus_style = i == 5
  for _, output in ipairs({ "DP-2", "HDMI-A-1" }) do
    local id = output == "DP-2" and i or i + 10
    hl.workspace_rule({
      workspace = tostring(id), monitor = output, default = i == 1,
      default_name = name, animation = focus_style and "fade" or nil,
      gaps_in = focus_style and 8 or nil, gaps_out = focus_style and 24 or nil,
    })
  end
end

local function sync_desktop(id)
  if not id or id < 1 or id > 5 then return end
  local secondary = hl.get_monitor("HDMI-A-1")
  if secondary and (not secondary.active_workspace or secondary.active_workspace.id ~= id + 10) then
    secondary:set_workspace(id + 10)
  end
end

for id = 1, 5 do
  hl.bind(mod .. " + " .. id, function()
    local primary = hl.get_monitor("DP-2")
    if primary then
      primary:set_workspace(id)
      sync_desktop(id)
    else
      local secondary = hl.get_monitor("HDMI-A-1")
      if secondary then secondary:set_workspace(id + 10) end
    end
  end)
end

hl.on("workspace.active", function(workspace)
  sync_desktop(workspace.id)
end)

local function sync_from_primary()
  local workspace = hl.get_active_workspace("DP-2")
  if workspace then sync_desktop(workspace.id) end
end
hl.on("config.reloaded", sync_from_primary)
hl.on("hyprland.start", sync_from_primary)
hl.on("monitor.added", sync_from_primary)
hl.timer(sync_from_primary, { timeout = 150, type = "repeat" })

hl.window_rule({ name = "float-dialogs", match = { title = ".*(Open File|Save File|Picture-in-Picture).*" }, float = true, center = true })
hl.window_rule({ name = "opaque-passwords", match = { class = ".*(pinentry|KeePassXC).*" }, opacity = "1.0 override" })
