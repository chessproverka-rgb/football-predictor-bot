from utils.api_loader_footballorg import get_team_stats
from utils.features import calculate_team_strength, predict_match
import unicodedata

# Лиги, которые будем загружать
LEAGUES = {
    "PL": "Англия (Premier League)",
    "PD": "Испания (La Liga)",
    "SA": "Италия (Serie A)",
    "BL1": "Германия (Bundesliga)",
    "FL1": "Франция (Ligue 1)"
}

print("⏳ Загружаем данные из Football-Data.org...")

teams = {}

# Загружаем данные по всем лигам
for code, name in LEAGUES.items():
    print(f"→ Загружаем {name} ...")
    league_teams = get_team_stats(code)
    if league_teams:
        teams.update(league_teams)
        print(f"✅ {len(league_teams)} команд добавлено из {name}")
    else:
        print(f"⚠️ Не удалось загрузить {name}")

if not teams:
    print("❌ Ошибка: не удалось загрузить данные о командах.")
    exit()

print(f"\n⚽ Загружено всего {len(teams)} команд из {len(LEAGUES)} лиг.")
print("Формат ввода: Хозяева;Гости (например: Manchester City;Barcelona)")

# -----------------------------
# Улучшенная функция поиска команды
# -----------------------------
def normalize_text(s):
    """Убирает акценты, спецсимволы и приводит текст к нижнему регистру"""
    return ''.join(
        c for c in unicodedata.normalize('NFD', s.lower())
        if unicodedata.category(c) != 'Mn'
    ).replace("fc", "").replace("cf", "").replace(".", "").strip()

def find_team(name):
    """Ищет команду по части названия"""
    name = normalize_text(name)
    best_match = None
    for team in teams.keys():
        t_norm = normalize_text(team)
        if name in t_norm:
            return team
        if name.split()[0] in t_norm:
            best_match = team
    return best_match

# -----------------------------
# Основной цикл программы
# -----------------------------
while True:
    pair = input("\nВведите пары команд (или 'exit' для выхода): ")
    if pair.lower() == "exit":
        break

    try:
        home, away = [t.strip() for t in pair.split(";")]

        home_team = find_team(home)
        away_team = find_team(away)

        if not home_team or not away_team:
            print("⚠️ Ошибка: одна из команд не найдена.")
            print("💡 Доступные команды:")
            for t in sorted(teams.keys()):
                print("   -", t)
            continue

        home_data = teams[home_team]
        away_data = teams[away_team]

        home_strength = calculate_team_strength(home_data, home=True)
        away_strength = calculate_team_strength(away_data, home=False)

        home_prob, draw_prob, away_prob = predict_match(home_strength, away_strength)

        print(f"\nСила {home_team}: {home_strength:.2f}")
        print(f"Сила {away_team}: {away_strength:.2f}")
        print("\n📊 Вероятности:")
        print(f"{home_team} победит: {home_prob * 100:.1f}%")
        print(f"Ничья: {draw_prob * 100:.1f}%")
        print(f"{away_team} победит: {away_prob * 100:.1f}%")

    except ValueError:
        print("Ошибка: формат ввода должен быть 'Команда1;Команда2'")

