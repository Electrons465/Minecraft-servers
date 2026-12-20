#!/usr/bin/env python3
"""Query Minecraft Java server status and write a JSON file for the dashboard."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from mcstatus import JavaServer

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "servers.json"
OUTPUT_FILE = ROOT / "data" / "servers.json"
TIMEOUT = float(os.environ.get("MC_STATUS_TIMEOUT", "5"))


def query_server(item):
    address = item["address"]
    result = {
        "name": item["name"],
        "address": address,
        "online": False,
        "players_online": None,
        "players_max": None,
        "version": None,
        "motd": None,
        "latency_ms": None,
        "error": None,
    }
    try:
        server = JavaServer.lookup(address)
        status = server.status(timeout=TIMEOUT)
        players = status.players
        result.update({
            "online": True,
            "players_online": players.online if players else 0,
            "players_max": players.max if players else None,
            "version": status.version.name if status.version else None,
            "motd": str(status.motd).replace("\n", " ")[:180] if status.motd else None,
            "latency_ms": round(status.latency, 1),
        })
    except Exception as exc:
        result["error"] = str(exc)[:180]
    return result


def main():
    with INPUT_FILE.open(encoding="utf-8") as file:
        servers = json.load(file)

    results = [query_server(item) for item in servers]
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "servers": results,
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    online = sum(1 for server in results if server["online"])
    print(f"Consulta terminada: {online}/{len(results)} servidores online.")


if __name__ == "__main__":
    main()
