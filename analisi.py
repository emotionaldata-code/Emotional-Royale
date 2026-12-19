"""Confronti esplorativi sui dati di Ayo Omolewa. Solo libreria standard, Python 3.10+."""

import csv
import hashlib
import math
import random
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import fmean, stdev
from zipfile import ZipFile

from arene import rows

SHA256 = "187b6ed2319f1a777dd6b3839892e6b0e1038ce5cffe2db92b5da339cc749d04"


@dataclass(slots=True)
class Game:
    player: str
    trophies: int
    deck: str
    level: float
    opponent_deck: str
    opponent_level: float
    bot: bool | None
    win: bool | None
    gap: float | None  # ore tra gli inizi delle partite
    streak: int       # serie PRIMA della partita, positiva per le vittorie

    @property
    def valid(self):
        return self.win is not None and self.bot is not None


def sequences(archive, floors=True):
    """Un segmento per registro e giocatore. Una discontinuità interrompe anche le finestre."""
    arena_csv = archive.read("clash-royale-evidence/config/arenas.csv excerpt.txt")
    gates = {int(r["TrophyLimit"]) for r in csv.DictReader(arena_csv.decode().splitlines()[1:])}
    profiles = {r["tag"]: float(r["battleCount"] or 0) >= 1000 and r["star_points"] == "0"
                for r in rows(archive, "opponents")}
    logs = defaultdict(list)
    for r in rows(archive, "matches"):
        logs[r["player"], r["log"]].append(r)
    for (player, _), records in logs.items():
        segment = []
        end = last = None
        streak = 0
        for r in sorted(records, key=lambda x: float(x["time"])):
            start, now, result = int(r["t_start"]), float(r["time"]), int(r["res"])
            if segment and (end != start or now <= last):
                yield segment
                segment, streak = [], 0
            gap = (now - last) / 3600 if segment else None
            segment.append(Game(player, start, r["t_cards"], float(r["t_lvl"]), r["o_cards"],
                                float(r["o_lvl"]), profiles.get(r["o_tag"]),
                                result > 0 if result else None, gap, streak))
            streak = streak + result if streak * result > 0 else result
            if r["t_change"]:
                end = start + float(r["t_change"])
            elif floors and result < 0 and start in gates:
                end = start  # la prossima riga deve comunque ripartire dalla stessa soglia
            else:
                end = None
            last = now
        yield segment


def summary(label, metric, pairs, n0, n1):
    """Una coppia di medie per giocatore. IC normale sulla differenza appaiata."""
    a, b = zip(*pairs)
    delta = [y - x for x, y in pairs]
    center = fmean(delta)
    margin = 1.96 * stdev(delta) / math.sqrt(len(delta))
    values = (fmean(a), fmean(b), center, center - margin, center + margin)
    return (label, metric, len(pairs), n0, n1, *(round(x, 6) for x in values))


def paired(label, games, condition, key, metrics=("win", "bot")):
    groups = defaultdict(lambda: [[], []])
    for g in games:
        groups[g.player, key(g)][int(condition(g))].append(g)
    by_player = defaultdict(list)
    n0 = n1 = 0
    for (p, _), (a, b) in groups.items():
        if a and b:
            by_player[p].append((a, b))
            n0 += len(a)
            n1 += len(b)
    for metric in metrics:
        pairs = []
        for strata in by_player.values():
            pairs.append(tuple(fmean(fmean(getattr(g, metric) for g in s[i]) for s in strata)
                               for i in (0, 1)))
        yield summary(label, metric, pairs, n0, n1)


def match(g, width=200):
    return g.deck, g.level, g.trophies // width


def after_streak(games, strict=False):
    runs = [g for g in games if g.valid and abs(g.streak) >= 2]
    bots = [g for g in runs if g.bot]
    for width in ([200] if strict else [200, 100, 50]):
        suffix = "strict" if strict else str(width)
        for group, subset, metrics in [
            ("tutti", runs, ("bot",)),
            ("bot", bots, ("win", "opponent_level", "trophies")),
        ]:
            yield from paired(f"serie_{group}_{suffix}", subset, lambda g: g.streak < 0,
                              lambda g: match(g, width), metrics)
    if not strict:
        for name, extra in [
            ("livello", lambda g: g.opponent_level),
            ("mazzo", lambda g: g.opponent_deck),
            ("entrambi", lambda g: (g.opponent_deck, g.opponent_level)),
        ]:
            yield from paired(f"serie_bot_{name}", bots, lambda g: g.streak < 0,
                              lambda g: (match(g), extra(g)), ("win",))


def after_gap(games, strict=False):
    # La prima partita di ogni segmento non ha una pausa misurabile.
    known = [g for g in games if g.valid and g.gap is not None]
    for hours in ([72] if strict else [24, 72, 168]):
        sample = [g for g in known if g.gap < 1 or g.gap >= hours]
        suffix = "strict" if strict else str(hours)
        yield from paired(f"pausa_{suffix}", sample, lambda g: g.gap >= hours,
                          lambda g: (match(g), max(-2, min(2, g.streak))))
        if hours == 72 and not strict:
            yield from paired("pausa_72_solo_giocatore", sample, lambda g: g.gap >= hours,
                              lambda g: None)
            yield from paired("pausa_72_serie_esatta", sample, lambda g: g.gap >= hours,
                              lambda g: (match(g), g.streak))


def windows(segments):
    """Cinque partite prima e cinque dopo. Una sola pausa di almeno 72 ore per finestra."""
    for segment in segments:
        for i in range(5, len(segment) - 4):
            if segment[i].gap < 72:
                continue
            block = segment[i - 5:i + 5]
            if all(g.valid for g in block) and all(g.gap < 72 for g in block[1:5] + block[6:]):
                yield block


def around_gap(segments):
    # L'ultima partita di ogni segmento non ha un intervallo successivo osservabile.
    following = defaultdict(lambda: [[], []])
    for segment in segments:
        for current, nxt in zip(segment, segment[1:]):
            if current.valid and nxt.valid:
                following[current.player][int(not current.win)].append(nxt.gap >= 72)
    eligible = [(a, b) for a, b in following.values() if a and b]
    yield summary("pausa_dopo_sconfitta", "pausa", [(fmean(a), fmean(b)) for a, b in eligible],
                  sum(len(a) for a, _ in eligible), sum(len(b) for _, b in eligible))

    blocks = defaultdict(list)
    for block in windows(segments):
        blocks[block[0].player].append(block)
    n = sum(map(len, blocks.values()))
    for metric in ("win", "bot"):
        # Medie per posizione prima all'interno di ciascun giocatore, poi tra giocatori.
        curves = [[fmean(getattr(g, metric) for g in col) for col in zip(*v)]
                  for v in blocks.values()]
        for i, position in enumerate((*range(-5, 0), *range(1, 6))):
            pairs = [(fmean(c[:4]), c[i]) for c in curves]
            yield summary(f"finestra_{position:+}", metric, pairs, 4*n, n)
        for name, a, b in [("ultima_prima", slice(4, 5), slice(5, 6)),
                           ("cinque", slice(0, 5), slice(5, 10)),
                           ("senza_ultima", slice(0, 4), slice(5, 10))]:
            pairs = [(fmean(c[a]), fmean(c[b])) for c in curves]
            yield summary("finestra_" + name, metric, pairs,
                          len(curves[0][a])*n, len(curves[0][b])*n)


def placebo():
    """Controllo illustrativo con probabilità costante, senza adattamento o soglie."""
    rng = random.Random(72)
    runs = []
    for player in range(25000):
        t, streak = rng.randrange(5000, 13500), 0
        for _ in range(25):
            win = rng.random() < 0.72
            if abs(streak) >= 2:
                runs.append(Game(str(player), t, "", 1, "", 1, True, win, None, streak))
            sign = 1 if win else -1
            t += 30 * sign
            streak = streak + sign if streak * sign > 0 else sign
    for width in (200, 100, 50):
        yield from paired(f"simulazione_{width}", runs, lambda g: g.streak < 0,
                          lambda g: match(g, width), ("win",))


def analyze(archive, strict):
    segments = list(sequences(archive, floors=not strict))
    games = [g for segment in segments for g in segment]
    eligible = [g for g in games if g.valid and g.gap is not None and g.gap >= 72]
    print(f"{'Senza recuperi' if strict else 'Con soglie'}: {len(eligible)} pause, "
          f"{len({g.player for g in eligible})} giocatori", file=sys.stderr)
    yield from after_streak(games, strict)
    yield from after_gap(games, strict)
    if not strict:
        yield from around_gap(segments)


if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "evidence.zip")
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise SystemExit("Archivio diverso dalla versione del 12 dicembre 2026.")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("confronto metrica giocatori n_base n_test base test differenza ic95_min ic95_max".split())
    with ZipFile(path) as source:
        for strict in (False, True):
            writer.writerows(analyze(source, strict))
    writer.writerows(placebo())
