"""Render laptop-specific files inside the checkout, preserving the desktop profile."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
dest = root / ".laptop"
for name in ("config/hypr/hyprland.lua", "config/waybar/config.jsonc",
             "config/waybar/style.css", "greeter/greeter.toml"):
    data = (root / name).read_text().replace("/home/rubi/vinek-nightfall", str(root))
    if name.endswith(".lua"):
        first = data.index("for i, name in ipairs(names)")
        last = data.index("hl.window_rule", first)
        data = data[:first] + '''for i, name in ipairs(names) do
  hl.workspace_rule({ workspace = tostring(i), default_name = name })
  hl.bind(mod .. " + " .. i, hl.dsp.focus({ workspace = i }))
end

''' + data[last:]
        data = "\n".join(line for line in data.splitlines() if not any(
            output in line for output in ('monitor = "DP-2"', 'monitor = "HDMI-A-1"',
            'output = "HDMI-A-1"', 'output = "DP-2"'))) + "\n"
        data = data.replace('monitor and monitor.name == "HDMI-A-1" and i + 10 or i', 'i')
    if name.endswith(".jsonc"):
        config = json.loads(data)
        config.pop("output", None)
        data = json.dumps(config, ensure_ascii=False, indent=2)
    path = dest / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)
