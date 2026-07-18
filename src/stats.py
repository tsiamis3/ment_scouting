"""
Λογική aggregation: mean stats ανά παίκτρια, φιλτράρισμα stage/group/team/εύρους,
συγκριτικός πίνακας κατηγοριών, και league-wide pool για την κανονικοποίηση του radar.
"""

import pandas as pd
import streamlit as st

from src.constants import (
    STATS_COLS, DATE_COL, REGULAR_SEASON_STAGE_ID, CATEGORY_DEFS, DISPLAY_COLS,
)


def filter_stage_group(players_full: pd.DataFrame, stage_id: int, group_id):
    """Φιλτράρει σε stage_id, και προαιρετικά σε group_id αν δίνεται."""
    D = players_full[players_full["stage_id"] == stage_id]
    if group_id is not None:
        D = D[D["group_id"] == group_id]
    return D.copy()


def apply_range(D: pd.DataFrame, stage_id: int, rng) -> pd.DataFrame:
    """Εφαρμόζει το φίλτρο 'τελευταία N παιχνίδια' — μόνο έχει νόημα στην κανονική περίοδο."""
    if stage_id != REGULAR_SEASON_STAGE_ID or rng == "all" or DATE_COL not in D.columns:
        return D
    D = D.sort_values(DATE_COL)
    last_dates = D[DATE_COL].drop_duplicates().tail(rng)
    return D[D[DATE_COL].isin(last_dates)]


def per_player_table(D: pd.DataFrame) -> pd.DataFrame:
    """Mean stats ανά παίκτρια (jersey+name), ταξινομημένο κατά πόντους."""
    return (
        D.groupby(["player_name", "jersey"], as_index=False)
         .agg(**{col: (col, "mean") for col in STATS_COLS + ["is_starter"]})
         .sort_values("points", ascending=False)
         .round(2)
    )


def aggregate_player_stats(D: pd.DataFrame):
    """D: δεδομένα ΜΙΑΣ παίκτριας, ήδη φιλτραρισμένα. Επιστρέφει pd.Series ή None."""
    if D.empty:
        return None

    out = {"games": D[DATE_COL].nunique() if DATE_COL in D.columns else D.shape[0]}

    mean_cols = ["points", "pir", "rebounds", "off_rebounds", "def_rebounds",
                 "assists", "steals", "blocks", "blocks_against", "turnovers",
                 "fouls", "fouls_drawn", "minutes_float", "is_starter"]
    for col in mean_cols:
        out[col] = D[col].mean()

    fg1_att, fg2_att, fg3_att = D["fg1_att"].sum(), D["fg2_att"].sum(), D["fg3_att"].sum()
    out["fg1_pct"] = D["fg1_made"].sum() / fg1_att if fg1_att > 0 else float("nan")
    out["fg2_pct"] = D["fg2_made"].sum() / fg2_att if fg2_att > 0 else float("nan")
    out["fg3_pct"] = D["fg3_made"].sum() / fg3_att if fg3_att > 0 else float("nan")

    # "ασφάλεια μπάλας" = αντίστροφο turnovers (αντιστρέφεται σωστά στην κανονικοποίηση)
    out["ball_security_raw"] = -out["turnovers"]

    return pd.Series(out)


def build_player_category_table(players_full: pd.DataFrame, team: str, player_name: str, jersey) -> pd.DataFrame:
    """Συγκριτικός πίνακας της παίκτριας σε όλες τις προκαθορισμένες κατηγορίες."""
    rows = []
    for label, stage_id, rng in CATEGORY_DEFS:
        Dc = players_full[
            (players_full["stage_id"] == stage_id)
            & (players_full["team"] == team)
            & (players_full["player_name"] == player_name)
            & (players_full["jersey"] == jersey)
        ].copy()

        if Dc.empty:
            rows.append({"Κατηγορία": label, **{c: "—" for c in DISPLAY_COLS}})
            continue

        Dc = apply_range(Dc, stage_id, rng)
        s = aggregate_player_stats(Dc)
        row = {"Κατηγορία": label}
        for c in DISPLAY_COLS:
            row[c] = round(s[c], 2) if (s is not None and pd.notna(s.get(c))) else "—"
        rows.append(row)

    return pd.DataFrame(rows)


@st.cache_data
def get_league_pool(players_full: pd.DataFrame) -> pd.DataFrame:
    """
    Per-player mean stats ΟΛΗΣ της λίγκας στην Κανονική Περίοδο.
    Χρησιμοποιείται ως εύρος αναφοράς (min-max) για την κανονικοποίηση του radar.
    """
    L = players_full[players_full["stage_id"] == REGULAR_SEASON_STAGE_ID]
    rows = []
    for (_team, _name, _jersey), g in L.groupby(["team", "player_name", "jersey"]):
        s = aggregate_player_stats(g)
        if s is not None:
            rows.append(s)
    return pd.DataFrame(rows)
