import pandas as pd

# Загрузим файлы
requests_df = pd.read_excel("Запросы за последние сутки.xlsx")  # Excel-файл
users_df = pd.read_csv("users2.csv")  # CSV-файл

# Преобразуем id → username
user_dict = dict(zip(users_df['id'], users_df['username']))

# Заменим числа в колонке 'user' на соответствующие username
requests_df['user'] = requests_df['user'].map(user_dict).fillna(requests_df['user'])

# Сохраним результат
requests_df.to_excel("Запросы_с_именами_за26.xlsx", index=False)
