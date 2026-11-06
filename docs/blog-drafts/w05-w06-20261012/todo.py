import argparse
import sqlite3
from pathlib import Path

def main(argv=None):
    parser = argparse.ArgumentParser(description="Local learning todo CLI")
    parser.add_argument("--db", default="todo.sqlite3")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("title")
    sub.add_parser("list")
    done = sub.add_parser("done")
    done.add_argument("id", type=int)
    args = parser.parse_args(argv)
    if args.command == "add":
        args.title = args.title.strip()
        if not args.title or len(args.title) > 200:
            parser.error("title must contain 1 to 200 characters")
    if args.command == "done" and args.id < 1:
        parser.error("id must be positive")
    db = Path(args.db)
    try:
        with sqlite3.connect(db) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0 CHECK(done IN (0,1)))")
            if args.command == "add":
                cursor = conn.execute("INSERT INTO tasks(title) VALUES (?)", (args.title,))
                print(f"added {cursor.lastrowid}")
            elif args.command == "list":
                for row in conn.execute("SELECT id,title,done FROM tasks ORDER BY id"):
                    print(f"{row[0]}\t{'done' if row[2] else 'open'}\t{row[1]}")
            else:
                cursor = conn.execute("UPDATE tasks SET done=1 WHERE id=?", (args.id,))
                if cursor.rowcount == 0:
                    parser.error("task id not found")
                print(f"done {args.id}")
    except sqlite3.Error as exc:
        parser.exit(1, f"database error: {exc}\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
