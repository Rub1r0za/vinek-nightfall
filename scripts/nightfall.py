#!/usr/bin/env python3
"""Local desktop controls; never runs scans or installs packages."""
import argparse
import html
import json
import os
from pathlib import Path
import shutil
import subprocess
from target import read_target

ROOT = Path(__file__).resolve().parents[1]
STATE = Path(os.environ.get('XDG_STATE_HOME', Path.home()/'.local/state'))/'vinek-nightfall'
NAMES = ['HOME', 'RECON', 'WEB', 'CODE', 'FOCUS']

def run(args, **kw):
    return subprocess.run(args, check=True, timeout=4, **kw)

def read_state():
    try:
        return json.loads((STATE/'desktop.json').read_text())
    except (OSError, ValueError):
        return {}

def save(s):
    STATE.mkdir(parents=True, exist_ok=True)
    tmp = STATE/'desktop.tmp'
    tmp.write_text(json.dumps(s))
    tmp.replace(STATE/'desktop.json')

def effects(mode):
    s = read_state()
    if mode in ('focus', 'light'):
        if 'previous_dnd' not in s and shutil.which('swaync-client'):
            try:
                p = run(['swaync-client','-D','-sw'], capture_output=True, text=True)
                s['previous_dnd'] = p.stdout.strip() == 'true'
            except subprocess.SubprocessError:
                pass
        if shutil.which('swaync-client'):
            try:
                run(['swaync-client','-dn','-sw'], stdout=subprocess.DEVNULL)
            except subprocess.SubprocessError:
                pass
        expr = 'hl.config({animations={enabled=false},decoration={blur={enabled=false},shadow={enabled=false}}})'
    else:
        expr = 'hl.config({animations={enabled=true},decoration={blur={enabled=true},shadow={enabled=true}}})'
        if 'previous_dnd' in s and shutil.which('swaync-client'):
            try:
                run(['swaync-client', '-dn' if s.pop('previous_dnd') else '-df','-sw'], stdout=subprocess.DEVNULL)
            except subprocess.SubprocessError:
                pass
    run(['hyprctl','eval',expr], stdout=subprocess.DEVNULL)
    s['effects'] = mode
    save(s)

def wallpaper(path, output=None):
    path = Path(path).expanduser().resolve(strict=True)
    if not path.is_file():
        raise ValueError('Select a local image file')
    if shutil.which('swaybg'):
        # Track only our child; never terminate another desktop's wallpaper process.
        s = read_state()
        overrides = s.get('wallpapers', {})
        if output:
            overrides[output] = str(path)
            default = s.get('wallpaper', str(ROOT/'assets/original/nightfall-anime.png'))
        else:
            default = str(path)
        args = ['swaybg', '-o', '*', '-i', default, '-m', 'fill']
        for monitor, image in sorted(overrides.items()):
            if Path(image).is_file():
                args += ['-o', monitor, '-i', image, '-m', 'fill']
        # Launch successfully before retiring the previous wallpaper process.
        proc = subprocess.Popen(args, start_new_session=True,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            code = proc.wait(timeout=0.2)
        except subprocess.TimeoutExpired:
            code = None
        if code is not None:
            raise ValueError(f'swaybg terminó antes de mostrar el fondo (código {code})')
        pid = s.get('wallpaper_pid')
        if pid and Path(f'/proc/{pid}/cmdline').exists():
            cmd = Path(f'/proc/{pid}/cmdline').read_bytes()
            if cmd.split(b'\0')[0].endswith(b'swaybg') and str(s.get('wallpaper','')).encode() in cmd:
                try:
                    os.kill(pid, 15)
                except ProcessLookupError:
                    pass
        s['wallpaper_pid'] = proc.pid
        s['wallpaper'] = default
        s['wallpapers'] = overrides
        save(s)
    elif shutil.which('swww'):
        run(['swww','img',str(path)] + (['--outputs', output] if output else []))
    else:
        raise ValueError('Wallpaper needs swaybg or swww; no backend installed')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=['mode','effects','blur','wallpaper','character','task','hud'])
    p.add_argument('value', nargs='?', default='')
    p.add_argument('--output', help='Monitor para el fondo, por ejemplo HDMI-A-1')
    a = p.parse_args()
    if a.action == 'mode':
        name = a.value.upper()
        if name not in NAMES:
            p.error('Unknown workspace')
        effects('focus' if name == 'FOCUS' else 'normal')
        run(['hyprctl','dispatch',f'hl.dsp.focus({{workspace={NAMES.index(name)+1}}})'])
    elif a.action == 'effects':
        if a.value not in ('normal','light','focus'):
            p.error('Use normal, light or focus')
        effects(a.value)
    elif a.action == 'blur':
        if a.value not in ('0','3','6'):
            p.error('Use 0, 3 or 6')
        run(['hyprctl','eval',f'hl.config({{decoration={{blur={{enabled={"false" if a.value == "0" else "true"},size={max(1,int(a.value))}}}}}}})'])
    elif a.action == 'wallpaper':
        wallpaper(a.value, a.output)
    elif a.action == 'character':
        path = Path(a.value).expanduser().resolve(strict=True)
        if not path.is_file():
            p.error('Select a local image')
        s = read_state(); s['character'] = str(path); save(s)
    elif a.action == 'task':
        s = read_state(); s['task'] = a.value[:80]; save(s)
    elif a.action == 'hud':
        try:
            ws = json.loads(run(['hyprctl','activeworkspace','-j'],capture_output=True,text=True).stdout)
            name = ws.get('name','NIGHTFALL')
        except (ValueError, subprocess.SubprocessError):
            name = 'NIGHTFALL'
        task = read_state().get('task','')
        target = read_target()
        label = target.get('address', '')
        if target.get('name'):
            label += ' · ' + target['name']
        text = name + (' · '+task if task else '') + (' · 󰓾 '+label if label else '')
        print(json.dumps({'text': html.escape(text), 'tooltip': html.escape('Objetivo: '+label if label else 'Perfil activo · sin objetivo seleccionado')}))

if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f'Nightfall: {exc}', file=__import__('sys').stderr)
        raise SystemExit(1)
