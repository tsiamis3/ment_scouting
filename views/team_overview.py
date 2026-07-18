import streamlit as st

from src.constants import STAGE_STRUCTURE, REGULAR_SEASON_STAGE_ID, RANGE_OPTIONS
from src.data_loader import load_players_full
from src.stats import filter_stage_group, apply_range, per_player_table

st.title("🏀 Επισκόπηση Ομάδας")

players_full = load_players_full()

# ------------------------------------------------------------------
# Επιλογείς (sidebar) — τα widgets με key= αποθηκεύουν μόνα τους την
# τιμή τους στο st.session_state[key], οπότε ΔΕΝ τα ξαναγράφουμε εμείς
# χειροκίνητα (αυτό προκαλούσε το StreamlitAPIException).
# ------------------------------------------------------------------
with st.sidebar:
    st.header("Φίλτρα")

    stage_name = st.selectbox("Φάση", list(STAGE_STRUCTURE.keys()), key="stage_name")
    stage_id, groups = STAGE_STRUCTURE[stage_name]

    group_id = None
    if groups is not None:
        group_name = st.selectbox("Υποκατηγορία", list(groups.keys()), key="group_name")
        group_id = groups[group_name]

    D_stage_group = filter_stage_group(players_full, stage_id, group_id)

    teams = sorted(D_stage_group["team"].unique().tolist())
    team = st.selectbox("Ομάδα", teams, key="team")

    rng = "all"
    if stage_id == REGULAR_SEASON_STAGE_ID:
        rng_label = st.selectbox(
            "Εύρος", [label for label, _ in RANGE_OPTIONS], key="rng_label"
        )
        rng = dict(RANGE_OPTIONS)[rng_label]

# Μόνο τιμές που ΔΕΝ ανήκουν ήδη σε κάποιο widget key αποθηκεύονται εδώ.
st.session_state["stage_id"] = stage_id
st.session_state["group_id"] = group_id
st.session_state["rng"] = rng

# ------------------------------------------------------------------
# Πίνακας ομάδας
# ------------------------------------------------------------------
D_team = D_stage_group[D_stage_group["team"] == team].copy()
D_team = apply_range(D_team, stage_id, rng)

table = per_player_table(D_team)

n_games = D_team["date"].nunique() if "date" in D_team.columns else D_team.shape[0]
st.subheader(f"{team} — Αγώνες στο δείγμα: {n_games}")
st.dataframe(table, use_container_width=True, hide_index=True)

st.caption("Πήγαινε στη σελίδα **Παίκτρια** (αριστερό μενού) για ανάλυση 1-1 παίκτριας με radar chart.")
