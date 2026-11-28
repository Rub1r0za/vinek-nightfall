from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import sqlite3
from datetime import date, datetime, timezone
from pathlib import Path

SEED = Path(__file__).with_name("seed.json")
CATEGORIES = ["Python", "Linux", "Redes", "Seguridad web", "Active Directory", "Ingeniería inversa", "CTF", "Documentación técnica"]
DIFFICULTY = {"easy": "fácil", "medium": "intermedia"}
STATES = {"started": "iniciada", "completed": "completada"}


def db_path() -> Path:
    root = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")) / "vinek-nightfall"
    root.mkdir(parents=True, exist_ok=True)
    return root / "missions.db"


def connect(path: Path | None = None) -> sqlite3.Connection:
    path = path or db_path()
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript("""
      CREATE TABLE IF NOT EXISTS missions (
        id INTEGER PRIMARY KEY, category TEXT NOT NULL, title TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL, difficulty TEXT NOT NULL);
      CREATE TABLE IF NOT EXISTS activity (
        id INTEGER PRIMARY KEY, mission_id INTEGER NOT NULL, state TEXT NOT NULL,
        created_at TEXT NOT NULL, FOREIGN KEY(mission_id) REFERENCES missions(id));
    """)
    rows = json.loads(SEED.read_text(encoding="utf-8"))
    if conn.execute("SELECT count(*) FROM missions").fetchone()[0] == 0:
        conn.executemany("INSERT INTO missions(category,title,description,difficulty) VALUES(?,?,?,?)",
                         [(r["category"], r["title"], r["description"], r["difficulty"]) for r in rows])
        conn.commit()
    # Translate built-in missions in place: IDs and activity history stay intact.
    legacy = [r for r in rows if conn.execute('SELECT 1 FROM missions WHERE title=?', (r['legacy_title'],)).fetchone()]
    if legacy:
        backup = path.with_suffix('.pre-es.db')
        if not backup.exists():
            dest = sqlite3.connect(backup)
            try:
                conn.backup(dest)
            finally:
                dest.close()
        with conn:
            for r in legacy:
                conn.execute('UPDATE OR IGNORE missions SET category=?,title=?,description=? WHERE title=?',
                             (r['category'],r['title'],r['description'],r['legacy_title']))
    conn.execute("INSERT OR IGNORE INTO missions(category,title,description,difficulty) VALUES(?,?,?,?)",
                 ('Documentación técnica','Documenta tu laboratorio','Escribe un procedimiento reproducible de 25 minutos con alcance autorizado, requisitos y recuperación.','easy'))
    conn.commit()
    return conn


def choose(conn: sqlite3.Connection, daily: bool = False) -> sqlite3.Row:
    rows = conn.execute("SELECT * FROM missions ORDER BY id").fetchall()
    rng = random.Random()
    if daily:
        rng.seed(int(hashlib.sha256(date.today().isoformat().encode()).hexdigest()[:16], 16))
    return rng.choice(rows)


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def find(conn: sqlite3.Connection, identifier: str) -> sqlite3.Row | None:
    if identifier.isdigit():
        return conn.execute("SELECT * FROM missions WHERE id=?", (int(identifier),)).fetchone()
    return conn.execute("SELECT * FROM missions WHERE lower(title)=lower(?)", (identifier,)).fetchone()


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="mission", description="Misiones educativas locales, sin ejecución automática de herramientas")
    sub = p.add_subparsers(dest="command", required=True)
    ls = sub.add_parser("list"); ls.add_argument("--category", choices=CATEGORIES)
    rnd = sub.add_parser("random"); rnd.add_argument("--daily", action="store_true"); rnd.add_argument("--plain", action="store_true")
    for command in ("start", "complete"):
        cmd = sub.add_parser(command); cmd.add_argument("mission")
    sub.add_parser("history")
    return p


def main(argv: list[str] | None = None, path: Path | None = None) -> int:
    args = build_parser().parse_args(argv)
    conn = connect(path)
    if args.command == "list":
        query, params = "SELECT * FROM missions", ()
        if args.category: query, params = query + " WHERE category=?", (args.category,)
        for r in conn.execute(query + " ORDER BY category,id", params):
            print(f"{r['id']:>2}  [{r['category']}] {r['title']} ({DIFFICULTY.get(r['difficulty'], r['difficulty'])})")
    elif args.command == "random":
        r = choose(conn, args.daily)
        print(r["description"] if args.plain else f"{r['id']} [{r['category']}] {r['title']}\n{r['description']}")
    elif args.command in {"start", "complete"}:
        r = find(conn, args.mission)
        if not r:
            print("Misión no encontrada."); conn.close(); return 2
        state = {"start": "started", "complete": "completed"}[args.command]
        conn.execute("INSERT INTO activity(mission_id,state,created_at) VALUES(?,?,?)", (r["id"], state, timestamp()))
        conn.commit(); print(f"Misión {STATES[state]}: {r['title']}")
    else:
        for r in conn.execute("SELECT a.created_at,a.state,m.title FROM activity a JOIN missions m ON m.id=a.mission_id ORDER BY a.id DESC"):
            print(f"{r['created_at']}  {STATES.get(r['state'], r['state']):<10}  {r['title']}")
    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
