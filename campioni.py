"""Conta i confronti possibili nei dati di Ayo Omolewa. Uso: python3 campioni.py evidence.zip"""

from collections import Counter, defaultdict
from sys import argv
from zipfile import ZipFile

from arene import rows


def count_samples(archive):
    suspects = {
        row["tag"]: float(row["battleCount"] or 0) >= 1000 and row["star_points"] == "0"
        for row in rows(archive, "opponents")
    }
    logs = defaultdict(list)
    for row in rows(archive, "matches"):
        logs[row["player"], row["log"]].append(row)

    paired = defaultdict(Counter)
    gaps = Counter()
    for (player, _), log in logs.items():
        end = last = None
        streak = 0
        for row in sorted(log, key=lambda x: float(x["time"])):
            start = int(float(row["t_start"]))
            now = float(row["time"])
            result = int(row["res"])
            bot = suspects.get(row["o_tag"])
            if end != start:
                streak = 0
            elif result and bot is not None and now - last >= 72 * 3600:
                gaps[player] += 1
            if bot and result and abs(streak) >= 2 and row["t_lvl"] and row["o_lvl"]:
                group = player, row["t_cards"], row["t_lvl"], start // 200
                paired[group][streak > 0] += 1
            streak = streak + result if streak * result > 0 else result
            end = start + float(row["t_change"] or "nan")
            last = now

    # Solo gruppi osservati sia dopo almeno due vittorie sia dopo almeno due sconfitte.
    both = {key: counts for key, counts in paired.items() if len(counts) == 2}
    players = {key[0] for key in both}
    print("Possibili bot, partite e giocatori:", sum(sum(c.values()) for c in both.values()), len(players))
    print("Pause nel Cammino di almeno 72 ore e giocatori:", sum(gaps.values()), len(gaps))


if __name__ == "__main__":
    with ZipFile(argv[1] if len(argv) > 1 else "evidence.zip") as archive:
        count_samples(archive)
