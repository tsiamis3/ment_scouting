import streamlit as st

st.set_page_config(page_title="Βασκετ Dashboard", layout="wide")

overview_page = st.Page(
    "views/team_overview.py", title="Ομάδα — Επισκόπηση", icon="🏀", default=True
)
player_page = st.Page(
    "views/player_analysis.py", title="Παίκτρια", icon="🧍‍♀️"
)

pg = st.navigation([overview_page, player_page])
pg.run()
