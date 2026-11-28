#!/usr/bin/env python3
"""Generate theme consumers from themes/palette.toml; rerunnable offline."""
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]
p = tomllib.loads((ROOT/'themes/palette.toml').read_text())['nightfall']
assert all(len(c)==7 and c.startswith('#') and int(c[1:],16)>=0 for c in p.values())
names = {'bg':'background','surface':'surface','violet':'violet','lilac':'lilac','cyan':'cyan','rose':'rose','fg':'foreground'}
css = '\n'.join(f'@define-color {n} {p[k]};' for n,k in names.items())+'\n'
(ROOT/'config/waybar/colors.css').write_text(css)
kitty = '\n'.join(f'{k} {p[v]}' for k,v in {'foreground':'foreground','background':'background','cursor':'cyan','selection_background':'lilac','active_border_color':'violet'}.items())+'\n'
(ROOT/'config/kitty/colors.conf').write_text(kitty)
lua = 'return {'+', '.join(f'{k}="{v}"' for k,v in p.items())+'}\n'
(ROOT/'config/hypr/colors.lua').write_text(lua)
print('Rendered Waybar, Kitty, Hyprland tokens')
