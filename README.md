# Basketball Stats Dashboard

Streamlit dashboard για στατιστικά παικτριών ανά φάση/όμιλο/ομάδα, με
ανάλυση 1-1 παίκτριας (συγκριτικός πίνακας κατηγοριών + radar chart
κανονικοποιημένο σε όλη τη λίγκα).

## Δομή

```
basketball-dashboard/
├── app.py                     # σελίδα "Ομάδα — Επισκόπηση"
├── pages/
│   └── 1_Παίκτρια.py          # σελίδα ανάλυσης 1 παίκτριας
├── src/
│   ├── constants.py           # stage/group δομή, στήλες στατιστικών
│   ├── data_loader.py         # φόρτωση CSV, merge, normalize ταυτότητας παικτριών
│   ├── stats.py               # aggregation, category table, league pool
│   └── radar.py               # radar chart (Plotly)
├── data/
│   ├── games.csv
│   └── player_stats.csv
├── requirements.txt
└── .streamlit/config.toml
```

## Τοπική εκτέλεση

```bash
pip install -r requirements.txt
streamlit run app.py
```

Ανοίγει αυτόματα στο `http://localhost:8501`.

## Ενημέρωση δεδομένων

Αντικατέστησε τα `data/games.csv` και `data/player_stats.csv` με τα νέα
αρχεία (ίδιες στήλες) και κάνε commit/push. Το Streamlit Cloud κάνει
redeploy αυτόματα σε κάθε push στο main branch.

## Deployment (Streamlit Community Cloud — δωρεάν)

1. Ανέβασε αυτό το repo στο GitHub (public ή private).
2. Πήγαινε στο https://share.streamlit.io , σύνδεσε τον GitHub λογαριασμό σου.
3. "New app" → επίλεξε το repo, branch `main`, main file path `app.py`.
4. Deploy — σου δίνει δημόσιο link.

Κάθε φορά που κάνεις push νέα δεδομένα ή αλλαγές κώδικα, το app κάνει
αυτόματα redeploy.
