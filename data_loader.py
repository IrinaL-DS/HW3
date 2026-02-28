import pandas as pd

def get_bmw_data(file_name='bmw.csv'):
    """
    Загружает файл bmw.csv. 
    Если файл называется иначе, можно передать другое имя в аргумент.
    """
    try:
        df = pd.read_csv(file_name)
        print(f"Готово! Данные из {file_name} подгружены.")
        return df
    except FileNotFoundError:
        print(f"Файл {file_name} не найден. Проверьте, что загрузили его в Colab.")
        return None