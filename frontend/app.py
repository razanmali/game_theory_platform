import streamlit as st
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.game_theory import GAMES, analyze_game
from backend.data_loader import load_csv
from backend.visualizations import heatmap, price_chart, scatter

from db.database import (
    init_database,
    insert_dataset,
    load_dataset,
    save_simulation,
    load_simulations
)

init_database()

st.title("Платформа теории игр")

menu = st.sidebar.selectbox("Меню", [
    "Главная",
    "Загрузка данных",
    "Игры",
    "Аналитика",
    "История"
])

if menu == "Главная":
    st.write("Анализ стратегий и ценообразования")

elif menu == "Загрузка данных":
    file = st.file_uploader("CSV файл")

    if file:
        df = load_csv(file)
        insert_dataset(df)
        st.success("Загружено")
        st.dataframe(df)

elif menu == "Игры":
    game_name = st.selectbox("Игра", list(GAMES.keys()))
    game = GAMES[game_name]

    st.plotly_chart(heatmap(game["p1"], game["strategies"], "Игрок 1"))
    st.plotly_chart(heatmap(game["p2"], game["strategies"], "Игрок 2"))

    result = analyze_game(game)

    st.write("Равновесия Нэша:")
    st.write(result)

    if result:
        r = result[0]
        if st.button("Сохранить"):
            save_simulation(
                game_name,
                r["p1"],
                r["p2"],
                r["payoff1"],
                r["payoff2"],
                "Nash"
            )

elif menu == "Аналитика":
    df = load_dataset()

    if not df.empty:
        st.plotly_chart(price_chart(df))
        st.plotly_chart(scatter(df))
    else:
        st.warning("Нет данных")

elif menu == "История":
    st.dataframe(load_simulations())