import streamlit as st

from src.constants import STAGE_STRUCTURE, REGULAR_SEASON_STAGE_ID
from src.data_loader import load_players_full
from src.stats import filter_stage_group, apply_range, per_player_table, \
    aggregate_player_stats, build_player_category_table, get_league_pool
from src.radar import build_radar_figure

st.title("🏀 Ανάλυση Παίκτριας")

players_full = load_players_full()

# ------------------------------------------------------------------
# Επαναχρησιμοποίηση των επιλογών από τη σελίδα Ομάδα (αν υπάρχουν ήδη
# στο session_state), αλλιώς προεπιλογές. Χρησιμοποιούμε ΔΙΑΦΟΡΕΤΙΚΑ
# widget keys (με κατάληξη _p) ώστε να μη συγκρούονται με τα keys
# της σελίδας "Ομάδα".
# ------------------------------------------------------------------
with st.sidebar:
    st.header("Φίλτρα")

    stage_names = list(STAGE_STRUCTURE.keys())
    default_stage = st.session_state.get("stage_name", stage_names[0])
    stage_name = st.selectbox("Φάση", stage_names,
                               index=stage_names.index(default_stage), key="stage_name_p")
    stage_id, groups = STAGE_STRUCTURE[stage_name]

    group_id = None
    if groups is not None:
        group_names = list(groups.keys())
        default_group = st.session_state.get("group_name", group_names[0])
        group_name = st.selectbox("Υποκατηγορία", group_names,
                                   index=group_names.index(default_group)
                                   if default_group in group_names else 0,
                                   key="group_name_p")
        group_id = groups[group_name]

    D_stage_group = filter_stage_group(players_full, stage_id, group_id)
    teams = sorted(D_stage_group["team"].unique().tolist())
    default_team = st.session_state.get("team", teams[0])
    team = st.selectbox("Ομάδα", teams,
                         index=teams.index(default_team) if default_team in teams else 0,
                         key="team_p")

    rng = "all"
    if stage_id == REGULAR_SEASON_STAGE_ID:
        rng_options = [("Όλα τα παιχνίδια", "all"), ("Τελευταία 5", 5), ("Τελευταία 10", 10)]
        rng_label = st.selectbox("Εύρος", [label for label, _ in rng_options], key="rng_label_p")
        rng = dict(rng_options)[rng_label]

D_team = D_stage_group[D_stage_group["team"] == team].copy()
D_team = apply_range(D_team, stage_id, rng)

table = per_player_table(D_team)
if table.empty:
    st.warning("Δεν υπάρχουν δεδομένα παικτριών για την τρέχουσα επιλογή.")
    st.stop()

player_labels = [f"{r.player_name} (#{int(r.jersey)})" for r in table.itertuples()]
player_lookup = {f"{r.player_name} (#{int(r.jersey)})": (r.player_name, r.jersey)
                  for r in table.itertuples()}

selected_label = st.selectbox("Παίκτρια", player_labels, key="player_select")
player_name, jersey = player_lookup[selected_label]

col1, col2 = st.columns([1.3, 1])

with col1:
    st.subheader(f"{player_name} (#{int(jersey)}) — {team}")
    cat_table = build_player_category_table(players_full, team, player_name, jersey)
    st.dataframe(cat_table, use_container_width=True, hide_index=True)

with col2:
    D_current = D_team[
        (D_team["player_name"] == player_name) & (D_team["jersey"] == jersey)
    ]
    current_stats = aggregate_player_stats(D_current)

    if current_stats is not None:
        league_pool = get_league_pool(players_full)
        fig = build_radar_figure(current_stats, league_pool, f"{player_name} (#{int(jersey)})")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Δεν υπάρχουν δεδομένα για την τρέχουσα επιλογή.")
