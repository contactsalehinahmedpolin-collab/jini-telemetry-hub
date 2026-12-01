#!/usr/bin/env python3
"""
Configurable Executive KPI Synthesizer
Reads operational SQLite metrics + JSON revenue targets to generate a concise
1-page daily executive briefing without inventing missing numbers.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def load_config(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {
        "company": "Sapphire Lead",
        "current_mrr_usd": 0,
        "goal_mrr_usd": 50000,
        "db_path": "./data/agent-data.db",
    }


def query_counts(db_path: Path) -> dict:
    if not db_path.exists():
        return {"status": "db_not_found", "tables": {}}
    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()
    tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    counts = {}
    for t in tables:
        try:
            counts[t] = cur.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
        except sqlite3.Error:
            counts[t] = None
    conn.close()
    return {"status": "ok", "tables": counts}


def synthesize(config: dict) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    mrr = config.get("current_mrr_usd", 0)
    goal = max(config.get("goal_mrr_usd", 1), 1)
    pct = (mrr / goal) * 100
    db_info = query_counts(Path(config.get("db_path", "./data/agent-data.db")))
    lines = [
        f"# Executive KPI Brief — {config.get('company', 'Agency')}",
        f"_Generated: {now}_",
        "",
        f"- **Current MRR:** ${mrr:,.0f}",
        f"- **Target MRR:** ${goal:,.0f} ({pct:.1f}% to goal)",
        f"- **Telemetry DB Status:** `{db_info['status']}`",
    ]
    if db_info["tables"]:
        lines.append("")
        lines.append("## Live Table Counts")
        for tbl, cnt in sorted(db_info["tables"].items()):
            lines.append(f"- `{tbl}`: {cnt}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate executive KPI brief.")
    parser.add_argument("--config", type=Path, default=Path("config.example.json"))
    args = parser.parse_args()
    print(synthesize(load_config(args.config)))


if __name__ == "__main__":
    main()
