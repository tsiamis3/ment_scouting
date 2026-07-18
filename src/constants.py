"""
Σταθερές δομές που περιγράφουν το σχήμα της διοργάνωσης
(στάδια / όμιλοι) και τις στήλες στατιστικών που χρησιμοποιούμε.
"""

# stage_name -> (stage_id, {group_name: group_id} ή None αν δεν χρειάζεται επιλογή group)
STAGE_STRUCTURE = {
    "Κανονική Περίοδος Α' Φάση": (259, {
        "1ος Όμιλος Α": 411,
        "1ος Όμιλος Β": 412,
        "2ος Όμιλος": 413,
    }),
    "Β' Φάση Play-Offs (1ος Όμιλος)": (441, {
        "1-3 Α΄& Β΄ Υποόμιλος": 598,
        "4-7 Α΄& Β΄ Υποόμιλος": 599,
    }),
    "Γ' Φάση Play-Offs (1ος Όμιλος)": (486, None),
    "Β' Φάση Play-Offs (2ος Όμιλος)": (467, {
        "1-4 Play-Offs": 639,
        "5-8 Play-Offs": 644,
    }),
    "Γ' Φάση Play-Offs (2ος Όμιλος)": (494, None),
}

REGULAR_SEASON_STAGE_ID = 259
DATE_COL = "date"

STATS_COLS = [
    "points", "pir", "rebounds", "off_rebounds", "def_rebounds",
    "assists", "steals", "blocks", "blocks_against", "turnovers", "fouls",
    "fouls_drawn", "fg1_made", "fg1_att", "fg2_made", "fg2_att", "fg3_made",
    "fg3_att", "minutes_float",
]

# Κατηγορίες που εμφανίζονται στον συγκριτικό πίνακα ανά παίκτρια
CATEGORY_DEFS = [
    ("Καν. Περίοδος - Όλα", 259, "all"),
    ("Καν. Περίοδος - Τελ. 5", 259, 5),
    ("Καν. Περίοδος - Τελ. 10", 259, 10),
    ("Play-Offs Β' (1ος Όμ.)", 441, "all"),
    ("Play-Offs Γ' (1ος Όμ.)", 486, "all"),
    ("Play-Offs Β' (2ος Όμ.)", 467, "all"),
    ("Play-Offs Γ' (2ος Όμ.)", 494, "all"),
]

DISPLAY_COLS = [
    "games", "points", "assists", "rebounds", "pir",
    "fg2_pct", "fg3_pct", "turnovers", "minutes_float",
]

RANGE_OPTIONS = [("Όλα τα παιχνίδια", "all"), ("Τελευταία 5", 5), ("Τελευταία 10", 10)]

RADAR_STATS = ["points", "assists", "rebounds", "fg2_pct", "fg3_pct", "pir", "ball_security_raw"]
RADAR_LABELS = ["Πόντοι", "Ασίστ", "Ριμπάουντ", "2Π%", "3Π%", "PIR", "Ασφάλεια Μπάλας"]
