import pandas as pd

def load_team_data(file_path):
    """
    Загружает данные о командах из CSV-файла
    """
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("Файл не найден!")
        return None
