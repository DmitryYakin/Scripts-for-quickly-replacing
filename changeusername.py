import pandas as pd

# Загрузим файлы
requests_df = pd.read_excel("Тверь.xlsx")  # Excel-файл
users_df = pd.read_csv("mo.csv")  # CSV-файл

# Преобразуем id → username
user_dict = dict(zip(users_df['code'], users_df['name']))

# Заменим числа в колонке 'user' на соответствующие username
requests_df['external_id_prefix'] = requests_df['external_id_prefix'].map(user_dict).fillna(requests_df['external_id_prefix'])

# Сохраним результат
requests_df.to_excel("Отчёт по Твери.xlsx", index=False)
