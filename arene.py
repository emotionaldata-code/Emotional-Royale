"""Confronta due distanze dal cambio arena nei CSV pubblici di Ayo Omolewa."""

import csv
import gzip
from collections import Counter, defaultdict
from pathlib import Path
from sys import argv
from zipfile import ZipFile


def rows(archive, name):
    with archive.open(f"clash-royale-evidence/{name}.csv.gz") as stream:
        with gzip.open(stream, "rt") as source:
            yield from csv.DictReader(source)


def analyze(archive):
    bots = {
        row["tag"]: float(row["battleCount"] or 0) >= 1000 and row["star_points"] == "0"
        for row in rows(archive, "opponents")
    }
    logs = defaultdict(list)
    for row in rows(archive, "matches"):
        logs[row["player"], row["log"]].append((
            float(row["time"]), int(float(row["t_start"])), int(row["res"]),
            bots.get(row["o_tag"]), float(row["t_change"] or "nan"),
        ))

    groups = defaultdict(Counter)
    for log in logs.values():
        previous = []
        end = None
        for _, trophies, result, bot, change in sorted(log):
            if trophies != end:
                previous.clear()
            # Da 5.000 a 13.499 le arene distano 500 trofei. Escludiamo il traguardo finale.
            distance = 500 - trophies % 500
            if 5000 <= trophies < 13500 and distance <= 60 and result and bot is not None:
                band = "1-30" if distance <= 30 else "31-60"
                for sequence, valid in (
                    ("tutte", True),
                    ("dopo vittoria", previous[-1:] == [1]),
                    ("dopo sconfitta e vittoria", previous[-2:] == [-1, 1]),
                ):
                    if valid:
                        groups[sequence, band].update(n=1, bots=int(bot), wins=int(result == 1))
            previous.append(result)
            end = trophies + change
    return groups


if __name__ == "__main__":
    with ZipFile(Path(argv[1] if len(argv) > 1 else "evidence.zip")) as archive:
        for (sequence, band), counts in sorted(analyze(archive).items()):
            n = counts["n"]
            print(f"{sequence:26} {band:5}   n={n:4}   "
                  f"possibili bot {counts['bots']:4} ({counts['bots']/n:.2%})   "
                  f"vittorie {counts['wins']:4} ({counts['wins']/n:.2%})")
