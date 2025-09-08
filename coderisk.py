import pandas as pd

# Загрузим файлы
requests_df = pd.read_csv("risks.csv")  # Excel-файл
users_df = pd.read_csv("nsirisks.csv")  # CSV-файл

# Преобразуем id → username
user_dict = dict(zip(users_df['code'], users_df['name']))

# Заменим числа в колонке 'user' на соответствующие username
requests_df['code'] = requests_df['code'].map(user_dict).fillna(requests_df['code'])

# Сохраним результат
requests_df.to_excel("Факторы риска.xlsx", index=False)
