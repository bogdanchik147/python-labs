
import pandas as pd
import numpy as np
import plotly.express as px



df = pd.read_csv("train.csv")

print("первые 5 строк:")
print(df.head())

print("\nразмер таблицы:")
print(df.shape)

print("\nтипы данных:")
print(df.dtypes)

print("\nописательная статистика:")
print(df.describe())



print("\nПРОПУЩЕННЫЕ ЗНАЧЕНИЯ:")
print(df.isnull().sum())

print("\nОБЩЕЕ КОЛИЧЕСТВО ПРОПУСКОВ:")
print(df.isnull().sum().sum())


# 3. ЗАПОЛНЕНИЕ ПРОПУЩЕННЫХ ЗНАЧЕНИЙ


numeric_columns = df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    df[column] = df[column].fillna(df[column].mode()[0])

print("\nПРОПУСКИ ПОСЛЕ ЗАПОЛНЕНИЯ:")
print(df.isnull().sum())




print("\nКОЛИЧЕСТВО ДУБЛИКАТОВ:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Размер таблицы после удаления дубликатов:")
print(df.shape)



correlation = df.select_dtypes(include=np.number).corr()

print("\nМАТРИЦА КОРРЕЛЯЦИИ:")
print(correlation)

fig = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Матрица корреляции числовых признаков"
)

fig.update_layout(template="plotly_white")
fig.show()



# 6. СОЗДАНИЕ НОВОГО ЧИСЛОВОГО СТОЛБЦА



df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

print("\nНОВЫЙ СТОЛБЕЦ FAMILY SIZE:")
print(df[["SibSp", "Parch", "FamilySize"]].head())


# 7. ГРУППИРОВКА ПО КАТЕГОРИАЛЬНОМУ ПРИЗНАКУ

# Главный категориальный признак - класс билета
# Ключевой числовой показатель - стоимость билета

grouped = df.groupby("Pclass")["Fare"].agg(
    ["count", "mean", "median"]
)

print("\nГРУППИРОВКА ПО КЛАССАМ БИЛЕТОВ:")
print(grouped)


# 8. ПОСТРОЕНИЕ СВОДНОЙ ТАБЛИЦЫ


pivot_table = pd.pivot_table(
    df,
    index="Pclass",
    columns="Sex",
    values="Fare",
    aggfunc="mean"
)

print("\nСВОДНАЯ ТАБЛИЦА:")
print(pivot_table)



# 9. ПОИСК ТОП-5 ЛУЧШИХ ОБЪЕКТОВ
# Условие фильтрации:


filtered_df = df[
    (df["Survived"] == 1) &
    (df["Age"] >= 18)
]


top_5 = filtered_df.nlargest(5, "Fare")

print("\nТОП-5 ПАССАЖИРОВ ПО СТОИМОСТИ БИЛЕТА:")
print(
    top_5[
        ["Name", "Age", "Sex", "Pclass", "Fare", "Survived"]
    ]
)


fig = px.bar(
    grouped,
    x=grouped.index,
    y="mean",
    text_auto=".2f",
    title="Средняя стоимость билета по классам",
    labels={
        "x": "Класс билета",
        "mean": "Средняя стоимость билета"
    }
)

fig.update_layout(template="plotly_white")
fig.show()


fig = px.box(
    df,
    x="Pclass",
    y="Fare",
    color="Pclass",
    title="Распределение стоимости билетов по классам",
    labels={
        "Pclass": "Класс билета",
        "Fare": "Стоимость билета"
    }
)

fig.update_layout(template="plotly_white")
fig.show()



# 12. ТОЧЕЧНАЯ ДИАГРАММА С ЛИНИЕЙ ТРЕНДА

fig = px.scatter(
    df,
    x="Age",
    y="Fare",
    trendline="ols",
    title="Зависимость стоимости билета от возраста",
    labels={
        "Age": "Возраст пассажира",
        "Fare": "Стоимость билета"
    },
    opacity=0.6
)

fig.update_layout(template="plotly_white")
fig.show()



# ТЕПЛОВАЯ КАРТА СВОДНОЙ ТАБЛИЦЫ


fig = px.imshow(
    pivot_table,
    text_auto=".2f",
    color_continuous_scale="Viridis",
    title="Тепловая карта средней стоимости билетов"
)

fig.update_layout(
    template="plotly_white",
    xaxis_title="Пол пассажира",
    yaxis_title="Класс билета"
)

fig.show()


# 14. СОХРАНЕНИЕ ОБРАБОТАННЫХ ДАННЫХ

df.to_csv("titanic_processed.csv", index=False)

