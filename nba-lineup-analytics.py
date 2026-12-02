lineups = [
    {
        "name": "Core 5 (Alperen + Spacing)",
        "poss": 140,
        "pts_for": 168,
        "pts_against": 154,
        "fgm": 62,
        "tpm": 18,
        "fga": 132,
        "tov": 17,
        "orb": 34,
        "drb": 42,
        "opp_drb": 38,
        "fta": 30,
    },
    {
        "name": "Bench / Second Unit",
        "poss": 95,
        "pts_for": 102,
        "pts_against": 111,
        "fgm": 38,
        "tpm": 11,
        "fga": 92,
        "tov": 15,
        "orb": 18,
        "drb": 25,
        "opp_drb": 29,
        "fta": 19,
    },
    {
        "name": "Small Ball / Switch Lineup",
        "poss": 75,
        "pts_for": 93,
        "pts_against": 88,
        "fgm": 34,
        "tpm": 14,
        "fga": 74,
        "tov": 9,
        "orb": 12,
        "drb": 21,
        "opp_drb": 24,
        "fta": 15,
    },
]

print(f"{'Lineup':<30} {'NetRtg':>7} {'eFG%':>7} {'TOV%':>7} {'ORB%':>7} {'FTr':>7}")
print("-" * 70)

for lu in lineups:
    ortg = (lu["pts_for"] / lu["poss"]) * 100
    drtg = (lu["pts_against"] / lu["poss"]) * 100
    net_rtg = ortg - drtg

    efg = ((lu["fgm"] + 0.5 * lu["tpm"]) / lu["fga"]) * 100
    tov_pct = (lu["tov"] / (lu["fga"] + 0.44 * lu["fta"] + lu["tov"])) * 100
    orb_pct = (lu["orb"] / (lu["orb"] + lu["opp_drb"])) * 100
    ftr = lu["fta"] / lu["fga"]

    print(
        f"{lu['name']:<30} {net_rtg:>+7.1f} {efg:>6.1f}% {tov_pct:>6.1f}% {orb_pct:>6.1f}% {ftr:>7.2f}"
    )