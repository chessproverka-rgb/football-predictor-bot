def calculate_team_strength(results, a=1.0, b=0.5, c=0.3, home_bonus=0.5, home=True):
    """Вычисляет силу команды"""
    points = 3 * results["wins"] + 1 * results["draws"]
    avg_scored = results["goals_for"] / results["matches"]
    avg_conceded = results["goals_against"] / results["matches"]

    strength = a * points + b * avg_scored - c * avg_conceded
    if home:
        strength += home_bonus
    return strength


def predict_match(home_strength, away_strength):
    """Прогноз вероятностей исходов"""
    diff = abs(home_strength - away_strength)

    if diff < 1:
        draw_prob = 0.30
    elif diff < 2:
        draw_prob = 0.25
    elif diff < 3:
        draw_prob = 0.20
    else:
        draw_prob = 0.15

    total = home_strength + away_strength
    home_win_prob = 0.8 * (home_strength / total)
    away_win_prob = 0.8 * (away_strength / total)

    return home_win_prob, draw_prob, away_win_prob
