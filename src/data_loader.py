"""
Φόρτωση των CSV, merge games+players, υπολογισμός minutes_float,
και ενοποίηση ταυτότητας παικτριών (ίδιο jersey -> ίδιο όνομα και αντίστροφα).

Όλα τα βαριά βήματα είναι cached (st.cache_data) ώστε να τρέχουν
μία φορά ανά αλλαγή των αρχείων CSV, όχι σε κάθε interaction.
"""

import pandas as pd
import streamlit as st

from src.constants import STATS_COLS

GAMES_PATH = "data/games.csv"
PLAYERS_PATH = "data/player_stats.csv"


def minutes_to_float(time_str):
    """Μετατρέπει 'HH:MM:SS' -> λεπτά ως float (π.χ. '00:16:51' -> 16.85)."""
    if pd.isna(time_str):
        return None
    h, m, s = map(int, str(time_str).split(":"))
    return h * 60 + m + s / 60


def _normalize_player_identity(D: pd.DataFrame) -> pd.DataFrame:
    """
    Ενοποιεί player_name / jersey ανά ΟΜΑΔΑ (το jersey είναι μοναδικό
    μέσα σε μία ομάδα, όχι σε όλη τη λίγκα). Διορθώνει περιπτώσεις όπου
    η ίδια παίκτρια καταγράφηκε με ελαφρώς διαφορετικό όνομα σε κάποιο ματς.
    """
    parts = []
    for team_name, g in D.groupby("team"):
        g = g.copy()
        jersey_to_name = g.groupby("jersey")["player_name"].agg(lambda x: x.value_counts().idxmax())
        g["player_name"] = g["jersey"].map(jersey_to_name)
        name_to_jersey = g.groupby("player_name")["jersey"].agg(lambda x: x.value_counts().idxmax())
        g["jersey"] = g["player_name"].map(name_to_jersey)
        g["team"] = team_name
        parts.append(g)
    return pd.concat(parts, ignore_index=True)


@st.cache_data
def load_players_full() -> pd.DataFrame:
    """Φορτώνει, κάνει merge, καθαρίζει τύπους και ενοποιεί ταυτότητες παικτριών."""
    games = pd.read_csv(GAMES_PATH, encoding="utf-8-sig")
    players = pd.read_csv(PLAYERS_PATH, encoding="utf-8-sig")

    players_full = players.merge(
        games[["game_id", "stage_id", "group_id", "date", "home_team", "away_team",
               "home_score", "away_score"]],
        on="game_id",
        how="left",
    )

    players_full = _normalize_player_identity(players_full)

    players_full["minutes_float"] = players_full["minutes"].apply(minutes_to_float)
    for col in STATS_COLS + ["is_starter"]:
        players_full[col] = pd.to_numeric(players_full[col], errors="coerce")

    return players_full
