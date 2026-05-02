from pathlib import Path
import sqlite3
import pandas as pd

DB_PATH = Path(__file__).parent / "game_platform.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS russian_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        product TEXT,
        region TEXT,
        price REAL,
        demand REAL,
        year INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS simulations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        game_name TEXT,
        player1 TEXT,
        player2 TEXT,
        payoff1 REAL,
        payoff2 REAL,
        equilibrium TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_dataset(df):
    conn = get_connection()
    df.to_sql("russian_data", conn, if_exists="replace", index=False)
    conn.close()


def load_dataset():
    conn = get_connection()
    try:
        df = pd.read_sql("SELECT * FROM russian_data", conn)
    except:
        df = pd.DataFrame()
    conn.close()
    return df


def save_simulation(game, p1, p2, payoff1, payoff2, eq):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO simulations (game_name, player1, player2, payoff1, payoff2, equilibrium)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (game, p1, p2, payoff1, payoff2, eq))
    conn.commit()
    conn.close()


def load_simulations():
    conn = get_connection()
    try:
        df = pd.read_sql("SELECT * FROM simulations", conn)
    except:
        df = pd.DataFrame()
    conn.close()
    return df