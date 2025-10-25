import requests

API_KEY = "cc79f0fa8ad042d3b1415950b76c5dfa"
BASE_URL = "https://api.football-data.org/v4"

def get_team_stats(competition="PL"):
    """
    Получает таблицу команд из Football-Data.org
    competition = "PL" — Премьер-лига (можно менять на "BL1", "PD", "SA" и т.п.)
    """
    url = f"{BASE_URL}/competitions/{competition}/standings"
    headers = {"X-Auth-Token": API_KEY}

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Ошибка API: {response.status_code} — {response.text}")
        return None

    data = response.json()

    teams = {}
    for team_info in data["standings"][0]["table"]:
        team_name = team_info["team"]["name"]
        teams[team_name] = {
            "wins": team_info["won"],
            "draws": team_info["draw"],
            "losses": team_info["lost"],
            "goals_for": team_info["goalsFor"],
            "goals_against": team_info["goalsAgainst"],
            "matches": team_info["playedGames"]
        }

    print(f"✅ Загружено {len(teams)} команд через Football-Data.org API")
    return teams
