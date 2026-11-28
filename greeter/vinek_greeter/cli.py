from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

DEFAULT_MESSAGES = (
    "Una terminal. Infinitas posibilidades.",
    "Lee el código. Cuestiona los valores predeterminados.",
    "Python convierte la curiosidad en herramientas.",
    "El hacking ético comienza con permiso.",
    "Los pequeños cambios construyen grandes sistemas.",
)
ASCII_ART = r"""        .- NIGHTFALL -.
      /\_/\\   .--.     OPERADOR ASCII ORIGINAL
     ( o.o )  /_/\_\    señal violeta // cielo cyan
      > ^ <   \\_\/_/"""


def interactive_allowed(env: dict[str, str] | None = None, isatty: bool | None = None) -> bool:
    env = os.environ if env is None else env
    tty = sys.stdout.isatty() if isatty is None else isatty
    return bool(tty and not env.get("SSH_CONNECTION") and not env.get("SSH_TTY")
                and env.get("TERM", "") != "dumb" and not env.get("CI"))


def load_config(path: Path) -> dict:
    if not path.exists() or tomllib is None:
        return {}
    with path.open("rb") as handle:
        return tomllib.load(handle)


def daily_message(messages: list[str] | tuple[str, ...]) -> str:
    seed = int(hashlib.sha256(date.today().isoformat().encode()).hexdigest()[:16], 16)
    return random.Random(seed).choice(messages)


def daily_mission() -> str:
    try:
        proc = subprocess.run(["mission", "random", "--daily", "--plain"], capture_output=True,
                              text=True, timeout=1, check=False)
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return "Completa un ejercicio de Python."


def show_image(path: Path, cache_dir: Path) -> bool:
    """Render a user-supplied image with Kitty; never downloads content."""
    if not path.is_file() or not os.environ.get("KITTY_WINDOW_ID") or not shutil.which("kitty"):
        return False
    cache_dir.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    cached = cache_dir / (digest + path.suffix)
    if not cached.exists():
        shutil.copyfile(path, cached)
    try:
        return subprocess.run(["kitty", "+kitten", "icat", "--align", "left",
                               str(cached)], timeout=3, check=False).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="vinek-greeter")
    p.add_argument("--config", type=Path, default=Path.home() / ".config/vinek/greeter.toml")
    p.add_argument("--compact", action="store_true")
    p.add_argument("--full", action="store_true", help="show full greeting")
    p.add_argument("--preview", action="store_true", help="show greeting without requiring a terminal")
    p.add_argument("--silent", action="store_true")
    p.add_argument("--force", action="store_true", help="render even when stdout is not interactive")
    return p


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        cfg = load_config(args.config)
    except (OSError, ValueError):
        cfg = {}
    display = cfg.get("display", {})
    if args.silent or display.get("silent", False):
        return 0
    if not (args.force or args.preview) and not interactive_allowed():
        return 0
    compact = not args.full and (args.compact or display.get("compact", False))
    bank = Path(__file__).with_name('phrases.json')
    messages = json.loads(bank.read_text()) if bank.exists() else list(DEFAULT_MESSAGES)
    messages += cfg.get("messages", {}).get("items", [])
    mission = daily_mission()
    if compact:
        print(f"NIGHTFALL // LISTO — {mission}")
        return 0
    image = cfg.get("display", {}).get("image", "")
    try:
        state = Path(os.environ.get('XDG_STATE_HOME', Path.home()/'.local/state'))/'vinek-nightfall/desktop.json'
        image = json.loads(state.read_text()).get('character', image)
    except (OSError, ValueError):
        pass
    rendered = False
    if image:
        rendered = show_image(Path(image).expanduser(), Path.home() / ".cache/vinek-greeter/images")
    if not rendered:
        print(ASCII_ART)
    print("\n\033[38;2;168;85;247mNIGHTFALL EN LÍNEA\033[0m")
    print("\nDe vuelta al laboratorio, operador.\n")
    print(f'\033[38;2;77;227;230m"{random.choice(messages)}"\033[0m')
    print(f"\nMISIÓN:\n{mission}\n\nESTADO: LISTO")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

