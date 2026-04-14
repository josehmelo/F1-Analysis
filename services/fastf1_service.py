import fastf1
import os

cache_dir = os.path.join(os.getcwd(), 'cache')
fastf1.Cache.enable_cache(cache_dir)


def get_race_data():
    try:
        session = fastf1.get_session(2023, 1, 'R')
        session.load()

        results = session.results

        # Nome da corrida
        race_name = session.event['EventName']

        #Top pilotos
        top_drivers = []
        for _, row in results.head(5).iterrows():
            top_drivers.append({
                "name": row["FullName"],
                "team": row["TeamName"],
                "position": int(row["Position"])
            })

        # Construtores (somando pontos)
        teams = {}

        for _, row in results.iterrows():
            team = row["TeamName"]
            points = row["Points"]

            if team not in teams:
                teams[team] = 0

            teams[team] += points

        # ordenar top equipes
        top_teams = sorted(teams.items(), key=lambda x: x[1], reverse=True)[:5]

        top_teams_formatted = [
            {"name": team, "points": pts}
            for team, pts in top_teams
        ]

        return race_name, top_drivers, top_teams_formatted

    except Exception as e:
        print("ERRO:", e)
        return None, [], []