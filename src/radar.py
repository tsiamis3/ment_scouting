"""
Radar chart μιας παίκτριας, κανονικοποιημένο (min-max) σε σχέση με όλη
τη λίγκα στην κανονική περίοδο. Χρησιμοποιεί Plotly για interactive
εμφάνιση μέσα στο Streamlit (hover με ακριβείς τιμές).
"""

import pandas as pd
import plotly.graph_objects as go

from src.constants import RADAR_STATS, RADAR_LABELS


def normalize_for_radar(player_stats: pd.Series, league_pool: pd.DataFrame):
    values = []
    for stat in RADAR_STATS:
        v = player_stats.get(stat, float("nan"))
        col = league_pool[stat].dropna()
        if col.empty or pd.isna(v):
            values.append(0.0)
            continue
        lo, hi = col.min(), col.max()
        values.append(0.5 if hi == lo else (v - lo) / (hi - lo))
    return values


def build_radar_figure(player_stats: pd.Series, league_pool: pd.DataFrame, title: str) -> go.Figure:
    values = normalize_for_radar(player_stats, league_pool)
    values_closed = values + values[:1]
    labels_closed = RADAR_LABELS + RADAR_LABELS[:1]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values_closed,
        theta=labels_closed,
        fill="toself",
        name=title,
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 1], showticklabels=False)),
        showlegend=False,
        title=title,
        margin=dict(l=40, r=40, t=60, b=40),
    )
    return fig
