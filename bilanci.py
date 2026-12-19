"""Bilancio individuale delle ultime partite del Cammino nei dati di Ayo Omolewa."""

import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

from analisi import SHA256
from arene import rows


def windows(archive, size):
    config = archive.read("clash-royale-evidence/config/arenas.csv excerpt.txt")
    gates = {int(r["TrophyLimit"]) for r in csv.DictReader(config.decode().splitlines()[1:])}
    bots = {r["tag"]: float(r["battleCount"] or 0) >= 1000 and r["star_points"] == "0"
            for r in rows(archive, "opponents")}
    logs = defaultdict(list)
    for r in rows(archive, "matches"):
        if r["log"] in ("A0", "B0"):  # un registro per persona, senza il refresh parziale
            logs[r["player"], r["log"]].append(r)
    for (player, log), records in logs.items():
        if len(records) < size:
            continue
        games = []
        end = None
        for r in sorted(records, key=lambda x: float(x["time"]))[-size:]:
            start, result = int(r["t_start"]), int(r["res"])
            if not result or r["o_tag"] not in bots or (games and end != start):
                break
            if r["t_change"]:
                delta = int(float(r["t_change"]))
            elif result < 0 and start in gates:
                delta = 0
            else:
                break
            end = start + delta
            games.append((start, delta, bots[r["o_tag"]]))
        else:
            yield player, log, games


def analyze(archive, size=25):
    groups = defaultdict(Counter)
    for player, log, games in windows(archive, size):
        total = sum(d for _, d, _ in games)
        other = sum(d for _, d, bot in games if not bot)
        n = sum(bot for _, _, bot in games)
        labels = ["Tutti", log]
        if min(n, size - n) >= 5:
            labels.append("Almeno 5 per gruppo")
        if games[0][0] >= 10000:
            labels.append("Da 10.000 trofei")
        for label in labels:
            groups[label].update(players=1, up=total > 0, split=total > 0 and other < 0)
    return groups


if __name__ == "__main__":
    path = Path(sys.argv[1])
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        sys.exit("Archivio diverso da quello analizzato")
    with ZipFile(path) as archive:
        size = int(sys.argv[2]) if len(sys.argv) > 2 else 25
        if not 1 <= size <= 32:
            sys.exit("Scegli una finestra tra 1 e 32 partite")
        for label, c in analyze(archive, size).items():
            rate = f"{c['split']/c['up']:.2%}" if c["up"] else "n.d."
            print(f"{label:22} giocatori {c['players']:4}   in salita {c['up']:4}   "
                  f"saldo negativo con gli altri {c['split']:4} ({rate} di chi sale)")
