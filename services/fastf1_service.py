import fastf1
import os
from datetime import datetime
import pandas as pd

cache_dir = os.path.join(os.getcwd(), 'cache')
os.makedirs(cache_dir, exist_ok=True)
fastf1.Cache.enable_cache(cache_dir)


def get_latest_race_data():
    try:
        current_year = datetime.now().year
        schedule = fastf1.get_event_schedule(current_year)
        now = datetime.now()

        past_races = schedule[schedule['EventDate'] < now]

        if past_races.empty:
            return None, [], [], [], []

        last_race = past_races.iloc[-1]
        round_number = int(last_race['RoundNumber'])
        race_name = last_race['EventName']

        session = fastf1.get_session(current_year, round_number, 'R')
        session.load()

        results = session.results

        if results is None or results.empty:
            return race_name, [], [], [], []

        # Top 5 pilotos da última corrida
        top_drivers = []
        for _, row in results.head(5).iterrows():
            top_drivers.append({
                "name": row["FullName"],
                "team": row["TeamName"],
                "position": int(row["Position"]),
            })

        # Classificação da corrida por equipe
        teams = {}
        for _, row in results.iterrows():
            team = row["TeamName"]
            points = float(row["Points"]) if pd.notna(row["Points"]) else 0.0

            if team not in teams:
                teams[team] = 0.0

            teams[team] += points

        top_teams = sorted(teams.items(), key=lambda x: x[1], reverse=True)[:5]
        top_teams_formatted = [
            {"name": team, "points": pts}
            for team, pts in top_teams
        ]

        # Campeonato completo de pilotos
        drivers_standings = []
        for _, row in results.iterrows():
            drivers_standings.append({
                "position": int(row["Position"]),
                "name": row["FullName"],
                "team": row["TeamName"],
                "points": float(row["Points"]) if pd.notna(row["Points"]) else 0.0,
                "status": row["Status"],
            })

        # Campeonato completo de construtores
        constructors_standings = []
        sorted_teams = sorted(teams.items(), key=lambda x: x[1], reverse=True)

        for index, (team, points) in enumerate(sorted_teams, start=1):
            constructors_standings.append({
                "position": index,
                "name": team,
                "points": points,
            })

        return (
            race_name,
            top_drivers,
            top_teams_formatted,
            drivers_standings,
            constructors_standings,
        )

    except Exception as e:
        print("ERRO:", e)
        return None, [], [], [], []